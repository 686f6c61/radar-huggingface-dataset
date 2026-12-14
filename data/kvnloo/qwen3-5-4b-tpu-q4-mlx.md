# kvnloo/Qwen3.5-4B-TPU-Q4-MLX

## Resumen

`kvnloo/Qwen3.5-4B-TPU-Q4-MLX` es una cuantización de 4 bits del modelo base `Qwen/Qwen3.5-4B` publicada por el usuario kvnloo. El artefacto está empaquetado en formato MLX (`mlx_packed_affine`) con un tamaño de 3,08 GiB, y se presenta como una release "TPU-optimized" obtenida mediante una receta de GPTQ-affine Q4 con grupo de 64 sobre 200 capas lineales, usando MLX 0.32.5. El modelo base pertenece a la familia Qwen3.5 de 4B parámetros desarrollada por Alibaba Qwen.

La relevancia de esta ficha es limitada: se trata de una cuantización derivada, no de un modelo original, con un único descargador y sin likes en el momento de la consulta, publicada en diciembre de 2026. Su interés técnico reside en la receta de cuantización (GPTQ con calibración mixta clínica, médica, general, código y matemáticas) y en las métricas de fidelidad reportadas (KL de 0,025 frente a la línea base RTN, top-1 de 0,9356). La licencia Apache 2.0 del modelo base se mantiene.

No se dispone de información sobre la arquitectura interna del modelo base, su longitud de contexto, idiomas soportados ni datos de entrenamiento más allá de lo indicado en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; la model card no detalla la arquitectura) |
| Parametros totales | no disponible (el identificador indica 4B, pero el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, GPTQ-affine Q4 con grupo de 64, empaquetado MLX (`mlx_packed_affine`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, biblioteca `mlx`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base `Qwen/Qwen3.5-4B` ni sus datos de entrenamiento. Lo que sí documenta el cuantizador es la receta aplicada: cuantización GPTQ-affine de 4 bits con grupo de 64 sobre 200 capas lineales, ejecutada con MLX 0.32.5 y empaquetada en el formato `mlx_packed_affine`. El corpus de calibración, denominado `v2_med_corpus`, combina datos clínicos, wiki médica, generales, código y matemáticas, con la particularidad de ser disjunto respecto a las fuentes y sin "lockbox".

La release declara una certificación de "air-gap" estricto frente a datos de competición, empleando únicamente benchmarks públicos y corpus de calibración con licencia. El repositorio incluye un `release_manifest.json` con checksums SHA-256 por archivo, un `quant_inventory.json` y recibos de restauración independientes. Las métricas de fidelidad reportadas son: `gate0_max_abs_dlogit` de 0,002, `gate0_top1` de 1,0, `search_a_kl` de 0,02524 (un 42 % inferior a RTN), `search_a_top1` de 0,9356, `search_b_kl` de 0,02893 y un pico de GPU en M5 de 1,95 GiB.

## Capacidades

No se documentan capacidades específicas del modelo en la información disponible. Al tratarse de una cuantización de `Qwen/Qwen3.5-4B`, las capacidades serían las del modelo base, pero la model card no las enumera. No hay mención a tool calling, agentes, modo de razonamiento, visión, audio ni capacidades multilingües.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 3,08 GiB permiten ejecutar el modelo en equipos con memoria unificada moderada mediante la biblioteca MLX, con un pico de GPU reportado de 1,95 GiB en un chip M5.
- Prototipado de aplicaciones de texto en macOS: al estar empaquetado en MLX, se integra directamente en pipelines de desarrollo para macOS sin necesidad de conversión adicional.
- Evaluación de recetas de cuantización: el repositorio incluye métricas de fidelidad (KL, top-1) y manifiestos de procedencia, lo que lo hace útil como referencia para comparar técnicas GPTQ-affine frente a RTN.
- Reproducción de calibración: el corpus `v2_med_corpus` y la receta documentada permiten reproducir el proceso de cuantización en entornos de investigación.
- Despliegue en entornos con requisitos de trazabilidad: los checksums SHA-256 y los recibos de restauración facilitan la verificación de integridad en pipelines regulados.
- Experimentación con modelos de 4B en tareas generales de generación de texto: el modelo base Qwen3.5-4B es el sustrato, aunque sus capacidades concretas no están documentadas en esta ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| gate0_max_abs_dlogit | 0,002 |
| gate0_top1 | 1,0 |
| m5_max_peak_gpu_gib | 1,95 |
| search_a_kl | 0,02524 |
| search_a_kl_vs_rtn_pct | -42,0 |
| search_a_top1 | 0,9356 |
| search_b_kl | 0,02893 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,3 GB y los pesos empaquetados 3,08 GiB; el pico de GPU medido en un chip M5 es de 1,95 GiB.
- GPU recomendadas: no se especifican. El formato MLX está orientado a Apple Silicon (serie M). No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el pico medido es de 1,95 GiB en M5).
- Opciones de despliegue: biblioteca MLX (versión 0.32.5 citada en la receta). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Se trata de una cuantización derivada, no de un modelo original; su comportamiento depende del modelo base `Qwen/Qwen3.5-4B`, cuyas características no se documentan aquí.
- El recuento de parámetros no está verificado; el identificador sugiere 4B, pero no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los corpus de calibración citados.
- El modelo tiene un único descargador y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- El formato MLX limita el despliegue a entornos Apple Silicon; no hay pesos GGUF ni safetensors estándar para otras plataformas.
- Las métricas de fidelidad reportadas (KL, top-1) son internas del cuantizador y no equivalen a benchmarks de capacidades del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kvnloo/Qwen3.5-4B-TPU-Q4-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
