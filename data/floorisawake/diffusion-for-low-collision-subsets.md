# FloorIsAwake/diffusion-for-low-collision-subsets

## Resumen

SmallJumpDiffusion es un generador compacto de subconjuntos de enteros con baja colision, publicado por el autor FloorIsAwake como artefacto de investigación reproducible. Se trata de un modelo de difusión discreta enmascarada (masked discrete diffusion) con arquitectura convolucional residual 1D, condicionado mediante presión de colisión calculada con triple-correlación FFT de orden O(M log M). Su objetivo es muestrear subconjuntos finitos `A` de `{1, ..., 512}` con cardinalidad fija `J = 48` que minimicen colisiones aditivas (cuádruplas `a + b = c + d` y progresiones aritméticas de tres términos).

El modelo acompaña al paper *When Does Diffusion Amortize Combinatorial Subset Design?*, un análisis empírico sobre cuándo la difusión amortiza el diseño combinatorio de subconjuntos. Es relevante precisamente por su alcance limitado: el propio autor documenta que el modelo no supera a heurísticas sin parámetros ni a tablas de profesor cacheadas, lo que lo convierte en un caso de estudio sobre los límites de la amortización generativa en optimización combinatoria.

Con solo 70.945 parámetros (70.705 en la variante deduplicada), el modelo es deliberadamente pequeño y su interés es metodológico, no de rendimiento bruto. El repositorio incluye checkpoints retrenados de forma reproducible, configuración exacta, métricas auditadas y código de inferencia autocontenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convolucional residual 1D con difusión discreta enmascarada (masked-unmasking) |
| Parametros totales | 70.945 (variante `both`); 70.705 (variante `single`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre tensores de tamaño fijo M=512) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | No aplica (modelo numérico, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Cardinalidad objetivo | J = 48 |
| Rango del universo | {1, ..., 512} |
| Canales de entrada | 6 (fft_mode="both") o 5 (fft_mode="single") |
| Pasos de muestreo por defecto | 16 |
| Temperatura por defecto | 0.6 |

## Arquitectura y entrenamiento

El modelo es una red convolucional residual 1D que implementa un proceso de difusión discreta con enmascaramiento (masked diffusion). El estado latente es una secuencia de 512 posiciones que representa la pertenencia o no de cada entero al subconjunto, y el proceso de muestreo desenmascara iterativamente posiciones a lo largo de 16 pasos. La red está condicionada por canales de presión de colisión derivados de triple-correlación FFT: `sum_p` y `diff_p` en la variante de dos canales, o solo uno en la variante deduplicada.

El entrenamiento se realizó con semilla `202612`, sobre 120 subconjuntos profesor generados con recocido simulado (SA-1200) y 400 pasos de AdamW. La función objetivo combina el recuento de colisiones aperiódicas `C_tot(A) = 3·Q_4(A) + 2·T_3(A)` con dos términos de regularización sobre la distribución de elementos (varianza y media). No se reporta uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

Una innovación destacable es el uso explícito de primitivas FFT para calcular la presión de colisión, lo que permite condicionar el muestreo con señales algebraicas globales. No obstante, la auditoría del propio autor revela que los dos canales FFT (`sum_p`, `diff_p`) son algebraicamente idénticos, motivando la variante deduplicada de un solo canal.

## Capacidades

- Generación de subconjuntos de enteros de cardinalidad fija (J=48) sobre el universo {1, ..., 512} con bajo recuento de colisiones aditivas.
- Muestreo por lotes (batch sampling) de múltiples subconjuntos en paralelo.
- Condicionamiento mediante canales de presión de colisión calculados con FFT.
- Control de diversidad mediante temperatura y número de pasos de desenmascaramiento.
- Puntuación exacta de colisiones (4-ciclos y progresiones aritméticas) incluida en el script de inferencia.
- No soporta tool calling, function calling, agentes ni capacidades multilingües: es un modelo numérico especializado, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio.

## Casos de uso

- Auditoría metodológica de difusión combinatoria: sirve como referencia reproducible para estudiar si la difusión amortiza el diseño de subconjuntos frente a heurísticas clásicas, gracias a sus checkpoints y métricas versionadas.
- Investigación en conjuntos de Sidon y combinatoria aditiva: permite experimentar con generación neuronal de subconjuntos con baja colisión en un rango controlado (M=512, J=48).
- Reproducción de experimentos: el repositorio incluye configuración exacta, sumas SHA-256 y semillas, lo que facilita replicar resultados en entornos de investigación.
- Comparación de baselines: útil para contrastar el coste y la calidad de un generador entrenado frente a recocido simulado, aleatorio uniforme o heurísticas FFT-greedy.
- Docencia sobre difusión discreta: modelo pequeño (70k parámetros) e inteligible que ilustra el proceso de enmascaramiento y desenmascaramiento en un dominio no lingüístico.
- Estudio de ablaciones arquitectónicas: la variante de un solo canal FFT permite analizar el impacto de eliminar canales redundantes en el condicionamiento.

## Benchmarks y rendimiento

Evaluado a M=512, J=48, steps=16, temp=0.6:

| Método | Media `total_4cyc` | Energía compuesta media | Notas |
|---|---:|---:|---|
| Run original reportado (n=24) | 1681,29 | 1737,99 | Sin checkpoint guardado |
| Reproducción fiel 2-FFT (n=24) | 1668,96 ± 21,5 | 1726,79 ± 20,31 | 24/24 únicos, 0 coincidencias exactas con entrenamiento |
| Auditoría multi-semilla 2-FFT (n=72) | 1688,96 | 1743,73 ± 10,66 | GPU B=24: 0,2342 ms/tabla; B=1: 4,6098 ms |
| Auditoría multi-semilla 1-FFT dedup (n=72) | 1668,46 | 1727,43 ± 7,32 | Elimina canal FFT redundante |
| Aleatorio uniforme (n=72) | 2406,31 | 2445,8 | Expectativa analítica: 2388,48 4-ciclos |
| Profesor SA-1200 (n=72) | 1643,60 | 1700,1 | C99 -O3 en 1 core: 0,185 ms/tabla |
| FFT-Greedy GPU 0 parámetros (n=72) | 1610,93 | 1669,92 | Sin entrenamiento; B=24: 0,1072 ms/tabla |
| Mejor subconjunto profesor cacheado (n=72) | 1600,00 | 1656,16 | Coste marginal cero si basta un subconjunto |

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, inferior a 1 GB; el modelo tiene 70.945 parámetros y opera sobre tensores de 512 posiciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; el autor reporta mediciones en GPU con lotes de 24.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch nativo con `model.py` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia reportada: 0,2342 ms por tabla con lote B=24 en GPU; 4,6098 ms con B=1. La heurística FFT-Greedy sin parámetros logra 0,1072 ms/tabla con B=24, es decir, menor latencia que el modelo entrenado.

## Comparativa con modelos similares

| Método | Parámetros | Entrenamiento | Energía media | Latencia (B=24) | Licencia |
|---|---|---:|---:|---:|---|
| SmallJumpDiffusion (2-FFT) | 70.945 | 400 pasos AdamW | 1743,73 | 0,2342 ms/tabla | No disponible |
| SmallJumpDiffusion (1-FFT) | 70.705 | 400 pasos AdamW | 1727,43 | No disponible | No disponible |
| FFT-Greedy | 0 | Ninguno | 1669,92 | 0,1072 ms/tabla | No aplica |
| Profesor SA-1200 | 0 | Recocido simulado | 1700,1 | 0,185 ms/tabla | No aplica |

No se conocen otros modelos neuronales públicos comparables para esta tarea específica de generación de subconjuntos de baja colisión.

## Limitaciones y advertencias

- El propio autor documenta que el modelo no supera a baselines: el mejor subconjunto profesor cacheado (energía 1656,16) y la heurística FFT-Greedy sin parámetros (1669,92) logran menor energía que el modelo entrenado (1743,73).
- Los dos canales FFT (`sum_p`, `diff_p`) son algebraicamente idénticos, lo que introduce redundancia en el condicionamiento.
- Entrenado exclusivamente para (M=512, J=48); la transferencia zero-shot a cardinalidades más dispersas (por ejemplo, J=24) degrada sustancialmente (captura de hueco del 9,1%).
- No está pensado para sustituir tablas óptimas cacheadas ni métodos sin entrenamiento.
- Licencia no especificada: no se garantiza el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sobreajuste a la distribución del profesor SA-1200; el autor reporta 0 coincidencias exactas con el entrenamiento en la reproducción, pero el espacio de subconjuntos es enorme y la evaluación es limitada (n=24 a n=72).
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento general, y no admite tool calling.
- Artefacto de investigación: no hay garantías de mantenimiento, soporte ni estabilidad de la API.

## Enlaces

- Hugging Face: https://huggingface.co/FloorIsAwake/diffusion-for-low-collision-subsets
- Paper (PDF): https://github.com/FloorIsGround/research-papers/blob/main/papers/diffusion-for-low-collision-subsets/paper/main.pdf
- Código y suite de reproducción: https://github.com/FloorIsGround/research-papers/tree/main/papers/diffusion-for-low-collision-subsets
- Colección de papers de investigación: https://github.com/FloorIsGround/research-papers
