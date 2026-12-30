# Huan111111/Dendron

## Resumen

Dendron es una familia de modelos de lenguaje desarrollada por Qingyuan Wu (investigador independiente) que explora mezcladores de secuencia líquidos de tiempo continuo con dendritas activas y codificación predictiva. El repositorio `Huan111111/Dendron` aloja la documentación, el paper técnico, los kernels Triton y los pesos delta de `Dendron-3.5-4B`, una variante híbrida construida sobre `Qwen/Qwen3.5-4B` en la que se sustituyen las 24 capas `Gated DeltaNet` del modelo base por mezcladores líquidos diagonald de tiempo continuo.

El modelo principal de este repositorio, `Dendron-3.5-4B`, tiene 4,11B de parámetros (frente a los 4,54B del profesor `Qwen3.5-4B`) y se obtiene mediante destilación sobre 40,96M de tokens. Su propuesta central es la compresión extrema del estado recurrente: reduce el estado recurrente de 24 capas de 49,500 MiB a 0,527 MiB (un factor de 93,9x), lo que se traduce en un ahorro de 1,53 GiB de estado con tamaño de lote 32. Es relevante ahora porque propone una alternativa concreta a la memoria cuadrática de la atención y al coste de estado de los modelos híbridos, con código abierto y kernels Triton sin compilación C++.

La ficha se centra en `Dendron-3.5-4B`, pero conviene tener presente que el proyecto incluye además modelos entrenados desde cero (15,7M, 38,3M, 150M y 400M) y un `Dendron-3B` sobre `Qwen2.5-3B-Instruct` con licencia distinta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: `Qwen3.5-4B` con las 24 capas `Gated DeltaNet` sustituidas por mezcladores líquidos diagonald de tiempo continuo con dendritas activas (modo B) |
| Parametros totales | 4,11B (4,54B en el profesor `Qwen3.5-4B`; reducción de 429,1M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el modelo base es `Qwen/Qwen3.5-4B`; la ventana efectiva no se especifica en la información disponible) |
| Tipos de cuantizacion | No disponible (el repositorio declara pesos en PyTorch y un checkpoint de 15,7M en `.pt`; no se documentan formatos cuantizados) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`/shards; pesos delta sobre el modelo base). Se menciona un script de subida de shards; no se confirma safetensors ni GGUF |

## Arquitectura y entrenamiento

`Dendron-3.5-4B` parte de `Qwen/Qwen3.5-4B` y aplica una "transplantación quirúrgica": reemplaza las 24 capas `Gated DeltaNet` del modelo base por mezcladores de secuencia líquidos de tiempo continuo con estado diagonal. Los MLP del profesor permanecen congelados y las nuevas ramas se adaptan mediante destilación sobre 40,96M de tokens. Esta sustitución recorta los parámetros del mezclador lineal en un 42,44% (de 1.011,5M a 582,4M) y comprime el estado recurrente de 24 capas de matrices outer-product 2D en FP32 (49,500 MiB) a vectores líquidos diagonales 1D en FP16 (0,527 MiB).

El componente de "dendritas activas" se implementa con una puerta de coincidencia `NMDA-4` escalada en anchura y con una sorpresa coseno normalizada por escala (`S_cos`) como señal de codificación predictiva. Se proporcionan tres kernels Triton CUDA con pasadas hacia atrás analíticas: escaneo líquido continuo en tiempo paralelo por bloques, la puerta de coincidencia y el error de codificación predictiva coseno normalizado. Según el autor, no requieren compilación de `causal-conv1d`.

El proyecto también documenta un régimen "modo A" (dendritas activas dentro de cada FFN, usado en los modelos entrenados desde cero como `Dendron-400M`) y un "modo B" (dendritas confinadas a las ramas mezcladoras transplantadas, usado en `Dendron-3.5-4B`), con comportamientos distintos en la detección de sorpresa. La model card no detalla la composición del dataset de destilación ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a preguntas de conocimiento (evaluado en `C-Eval` ZH, `ARC-Easy`, `HellaSwag` y `Winogrande`).
- Modelado de secuencias largas con estado recurrente constante y reducido (0,357 MiB de estado líquido en los modelos entrenados desde cero; 0,527 MiB en `Dendron-3.5-4B` para 24 capas).
- Detección de sorpresa predictiva mediante error coseno normalizado por escala, utilizable como señal auxiliar de incertidumbre o desviación semántica.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas reproducible para evaluar mezcladores líquidos diagonald frente a `Gated DeltaNet` con los mismos MLP congelados y pesos delta públicos, lo que permite comparar compresión de estado frente a capacidad de coreferencia.
- Servicio de generación de texto con lotes grandes y contexto largo: con 1,53 GiB menos de estado a `B=32` y 0,527 MiB de estado recurrente por capa, es adecuado para despliegues con muchos usuarios concurrentes donde el estado de la caché es el cuello de botella.
- Experimentos de destilación y transferencia: el pipeline de sustitución de 24 capas y el código de inferencia (`p16_qwen35_dendron_4b.py`) permiten reutilizar la metodología sobre otros modelos base de la familia Qwen.
- Filtrado de desviaciones semánticas en generación: la señal de sorpresa coseno normalizada se puede integrar en pipelines de monitorización para marcar respuestas que se desvían del contexto, con la cautela de que en modo B su AUROC aislada baja a 0,4675.
- Benchmarking de kernels Triton en GPU: los tres kernels con backward analítico permiten medir throughput y uso de memoria en tarjetas CUDA sin dependencias de compilación C++.
- Evaluación comparativa de modelos bilingües inglés-chino en entornos académicos: el modelo reporta `C-Eval` ZH de 49,4%, ligeramente superior al profesor (48,1%), lo que lo hace útil como referencia en estudios de compresión que priorizan retención en chino.

## Benchmarks y rendimiento

Resultados publicados por el autor para `Dendron-3.5-4B` frente al profesor `Qwen/Qwen3.5-4B` (evaluación con `n=100`/`79`, según la model card):

| Benchmark | Dendron-3.5-4B | Qwen3.5-4B (profesor) |
|---|---|---|
| C-Eval ZH | 49,4% | 48,1% |
| ARC-Easy | 61,0% | 67,0% |
| HellaSwag | 61,0% | 67,0% |
| Winogrande | 57,0% | 72,0% |
| AUROC sorpresa coseno (agregada, modo B) | 0,4675 | no aplica |
| AUROC NLL de salida (agregada, modo B) | 0,7825 | no aplica |

Sobre los modelos entrenados desde cero del mismo proyecto, la model card reporta: `HellaSwag` 42,5% (normalizado) y `ARC-E` 50,0% (bruto) para `Dendron-400M`; reducción de `-66,3%` a `-71,0%` de VRAM de entrenamiento y `+36,9%` de throughput frente a `Llama`-SDPA a 4K en los modelos de 15,7M/38,3M; y `-74,94%` de caché total a 4K (de 582,75 a 146,05 MiB) en `Dendron-400M`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Para un modelo de 4,11B en FP16 se sitúa en el entorno de 8-9 GB de pesos, pero el autor no publica cifras de inferencia; los datos reportados son de entrenamiento y de estado recurrente (1,53 GiB ahorrados a `B=32`).
- GPU recomendadas: no disponible; los kernels Triton requieren GPU NVIDIA con soporte CUDA.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de pesos de 4,11B en FP16 es compatible con tarjetas de 16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: módulo de inferencia propio en PyTorch (`p16_qwen35_dendron_4b.py`) y kernels Triton. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para `Dendron-3.5-4B`. En los modelos pequeños del proyecto se reporta `+36,9%` de throughput frente a `Llama`-SDPA a 4K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Dendron-3.5-4B` | 4,11B | No disponible | C-Eval ZH 49,4%; ARC-E 61,0%; HellaSwag 61,0%; Winogrande 57,0% | Apache-2.0 | Pesos delta y código en `Huan111111/Dendron` y GitHub |
| `Qwen/Qwen3.5-4B` (profesor) | 4,54B | No disponible | C-Eval ZH 48,1%; ARC-E 67,0%; HellaSwag 67,0%; Winogrande 72,0% | Apache-2.0 (según la model card de Dendron) | Hugging Face |
| `Dendron-400M` | 389,34M | No disponible | HellaSwag 42,5% norm.; ARC-E 50,0% bruto | Apache-2.0 | Mismo repositorio y GitHub |
| `Dendron-3B` | No disponible | No disponible | No disponible | Qwen Research License | Separado de este repositorio |

## Limitaciones y advertencias

- Caída acusada en coreferencia: pierde 15,0 puntos en `Winogrande` (72,0% a 57,0%, `p=0,025`) por la compresión agresiva del mezclador lineal (-42,44% de parámetros en esas capas).
- La señal de sorpresa coseno pierde capacidad en modo B: AUROC agregada de 0,4675 frente a 1,000 en modo A; el autor recomienda usar el NLL de salida (0,7825) como señal principal en `Dendron-3.5-4B`.
- Trampa de repetición: las secuencias repetitivas de tokens producen error de predicción bajo (AUROC de 0,00 a 0,25) y deben filtrarse con comprobaciones de entropía léxica, no solo con sorpresa predictiva local.
- Idiomas: solo inglés y chino; no hay evaluación en castellano ni en otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; se recomienda prudencia en producción.
- Licencia: `Dendron-3.5-4B` es Apache-2.0, pero el `Dendron-3B` del proyecto hereda la Qwen Research License y se distribuye por separado; verificar qué pesos se despliegan.
- Madurez: el repositorio tiene 0 descargas y 0 likes, con fecha de creación y actualización el 30/12/2026; es un artefacto de investigación sin validación independiente publicada.
- El tamaño del repositorio figura como 0,0 GB, por lo que los pesos delta pueden no estar efectivamente subidos y habría que generarlos o descargarlos desde la carpeta de Google Drive que menciona el autor.
- El SHA-1 del `.pt` incluido en el README está truncado, lo que impide su verificación.

## Enlaces

- Hugging Face: https://huggingface.co/Huan111111/Dendron
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (Zenodo, DOI): https://doi.org/10.5281/zenodo.25793180
- Repositorio GitHub: https://github.com/hkhvk70-dot/dendron
- Licencia Apache-2.0: https://opensource.org/licenses/Apache-2.0
