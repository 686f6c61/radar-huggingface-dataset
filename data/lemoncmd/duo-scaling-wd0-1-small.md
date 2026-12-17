# lemoncmd/duo-scaling-wd0.1-small

## Resumen

`lemoncmd/duo-scaling-wd0.1-small` es un repositorio de investigación que contiene cinco modelos de difusión discreta de lenguaje (uniform-state discrete diffusion, implementación `duo_base`) entrenados con la misma arquitectura y configuración, variando únicamente la fracción del conjunto de datos de entrenamiento (10 %, 25 %, 50 %, 75 % y 100 % de OpenWebText). El objetivo es estudiar leyes de escalado respecto al tamaño de datos y el efecto del weight decay (0,1) sobre la trayectoria de entrenamiento.

Los modelos emplean un backbone DiT (Diffusion Transformer) de 169.627.218 parámetros, contexto de 1.024 tokens y tokenizador GPT-2 (vocabulario de 50.258 entradas, embeddings no atados). El repositorio publica checkpoints completos a lo largo de la trayectoria (35 por ejecución), junto con métricas de entrenamiento/validación, normas de pesos y la permutación que define los subconjuntos anidados. No es un modelo listo para producción: es material de análisis científico sobre scaling laws, con entrenamiento pausado antes del objetivo de 1.000.000 de pasos.

La relevancia radica en que permite reproducir y analizar curvas de pérdida frente a normas de peso y complejidad espectral (Bartlett `log_R`), en la línea de trabajos sobre sesgo implícito y leyes de escalado, con estado de reanudación exacto (datos, ruido y learning rate dependen solo del paso).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con difusión discreta uniform-state (`duo_base`) |
| Parámetros totales | 169.627.218 (backbone) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (checkpoints en precisión de entrenamiento, bf16 mixto) |
| Idiomas soportados | no disponible (entrenado solo con OpenWebText en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch Lightning `.ckpt` (raw + EMA + estado del optimizador) |

## Arquitectura y entrenamiento

Backbone DiT con configuración `small`, 169.627.218 parámetros, contexto de 1.024 tokens, tokenizador GPT-2 (50.258 tokens) y embeddings no atados. El algoritmo es `duo_base`: difusión discreta uniform-state entrenada con el NELBO exacto y un schedule de ruido log-lineal, sin currículum ni destilación.

Optimización idéntica en las cinco ejecuciones: AdamW con learning rate 3e-4 constante tras 2.500 pasos de warm-up, weight decay 0,1 desacoplado (un solo grupo de parámetros, por lo que también se decaen sesgos, pesos de LayerNorm y embeddings), gradient clipping 1.0, EMA con decaimiento 0,9999, precisión mixta bf16, batch global de 512 secuencias de 1.024 tokens, semilla 1 y objetivo de 1.000.000 pasos. Los datos son OpenWebText (revisión `79d93d7`), tokenizado con GPT-2 y empaquetado en bloques de 1.024 tokens (8.730.942 bloques de entrenamiento; los últimos 100.000 documentos forman validación). Cada fracción *f* usa los primeros `floor(f x N + 0.5)` bloques de una permutación fija (semilla 20250927), de modo que los subconjuntos son anidados y también anidan con el estudio de weight decay 0 (`duo-scaling-small`).

El código es una versión modificada de `s-sahoo/duo` (rama scaling-study, commit `7ac5b2294c36`). El entrenamiento está pausado antes del objetivo: la fracción 0,1 alcanzó el paso 478.640 (94 horas), 0,25 el 222.980 (43 h), 0,5 el 222.580 (43 h), 0,75 el 253.720 (47 h) y 1,0 el 254.640 (47 h). El NELBO de validación (EMA, split completo de 110.464 bloques, ruido fijo cada 5.000 pasos) es 3,3461; 3,3763; 3,3719; 3,3599 y 3,3607 nats/token respectivamente.

## Capacidades

- Generación de texto mediante muestreo de difusión discreta (no autoregresiva).
- Modelado de lenguaje y evaluación de NELBO en tokens de OpenWebText.
- Análisis de trayectorias de entrenamiento: checkpoints con pesos raw y EMA, estado del optimizador y del sampler para reanudación exacta.
- Extracción de normas de pesos por matriz (norma espectral, Frobenius, L1, normas (2,1) por fila y columna) y complejidad espectral de Bartlett (`log_R`).
- Reproducción de subconjuntos anidados mediante la permutación publicada.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles (datos exclusivamente en inglés).

## Casos de uso

- Estudio de leyes de escalado en datos: comparar el NELBO de validación de las cinco fracciones (10 % a 100 %) para ajustar curvas pérdida-datos con el mismo presupuesto de pasos y arquitectura.
- Análisis de sesgo implícito y weight decay: usar los checkpoints y `norms/*.jsonl` para relacionar norma de pesos, complejidad espectral y pérdida de test a lo largo del entrenamiento.
- Reproducción de experimentos: reanudar desde `checkpoints/last.ckpt` con estado de datos, ruido y learning rate deterministas por paso.
- Investigación en difusión discreta de lenguaje: evaluar el algoritmo `duo_base` (NELBO exacto, schedule log-lineal) frente a modelos autorregresivos en el mismo tokenizador y contexto.
- Benchmarking de eficiencia de muestreo: medir calidad de generación con distinto número de pasos de difusión sobre los checkpoints intermedios.
- Docencia y validación metodológica: estudiar cómo el orden de datos independiente del layout de GPU permite comparaciones reproducibles entre segmentos H100 y H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son el NELBO de validación por fracción:

| Fracción | Bloques de entrenamiento | Paso | Épocas | NELBO val (nats/token) | Horas de entrenamiento |
|---|---|---|---|---|---|
| 0,10 | 873.094 | 475.000 | 279 | 3,3461 | 94 |
| 0,25 | 2.182.736 | 200.000 | 47 | 3,3763 | 43 |
| 0,50 | 4.365.471 | 200.000 | 23 | 3,3719 | 43 |
| 0,75 | 6.548.207 | 250.000 | 20 | 3,3599 | 47 |
| 1,00 | 8.730.942 | 250.000 | 15 | 3,3607 | 47 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 169,6 M de parámetros, en bf16 los pesos ocupan aproximadamente 0,34 GB y en fp32 unos 0,68 GB, a lo que se suman activaciones para contexto de 1.024 tokens.
- GPU recomendadas: el entrenamiento se ejecutó en H100 y H200 (registrado por segmento en `segments.jsonl`); para inferencia no se especifican GPU concretas.
- GPU de consumo: por tamaño de parámetros, el modelo cabe en GPU de consumo (por ejemplo, RTX 4090 o inferiores) en bf16, aunque no hay cifras publicadas de VRAM pico.
- Opciones de despliegue: los checkpoints son PyTorch Lightning `.ckpt` con estado del optimizador y del sampler; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento por ejecución (43-94 horas) se mezcla entre H100 y H200, por lo que no es directamente comparable.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de difusión discreta ni con modelos autorregresivos de tamaño similar. Como referencia interna del mismo autor, existe el estudio `duo-scaling-small` con weight decay 0, que comparte permutación de datos y configuración, pero no se aportan métricas comparativas en esta ficha.

## Limitaciones y advertencias

- No es un modelo de producción: el entrenamiento está pausado antes del objetivo de 1.000.000 de pasos y no se ha evaluado en tareas downstream.
- Solo se entrenó con OpenWebText en inglés; no hay cobertura multilingüe ni datos de otros dominios.
- Riesgo de alucinación y sesgos: no evaluados; al ser un modelo de investigación sin alineamiento (no se menciona RLHF/DPO), no hay garantías de seguridad ni de factualidad.
- El tiempo de pared (`train_hours`) mezcla segmentos en H100 y H200; para comparaciones temporales deben usarse pasos o normalizar por tipo de GPU.
- `trainer/loss` en las métricas corresponde a un micro-batch en una GPU y depende del layout; las comparaciones entre ejecuciones deben hacerse con `val/nll`.
- La fracción 0,10 comenzó como piloto y se adoptó sin cambios; su configuración resuelta coincide con el resto salvo los nombres de wandb.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no está validado para ello y carece de documentación de uso responsable.
- El tamaño del repositorio (283,9 GB) y los checkpoints con estado del optimizador dificultan su descarga y despliegue en entornos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/lemoncmd/duo-scaling-wd0.1-small
- Repositorio base del código: https://github.com/s-sahoo/duo
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
