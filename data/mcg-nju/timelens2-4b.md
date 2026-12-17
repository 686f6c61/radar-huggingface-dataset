# MCG-NJU/TimeLens2-4B

## Resumen

TimeLens2-4B es un modelo multimodal de lenguaje (MLLM) especializado en *temporal grounding* sobre video, desarrollado por MCG-NJU (Multimedia Computing Group de la Universidad de Nanjing). Dado un video y una consulta textual, el modelo devuelve el o los intervalos temporales (en segundos) que contienen la evidencia visual relevante para esa consulta. Está construido como un ajuste fino de Qwen3-VL-4B-Instruct, por lo que hereda su arquitectura de vision-language transformer y su tokenizador.

El modelo se presenta junto al artículo TimeLens2: Generalist Video Temporal Grounding with Multimodal LLMs, aceptado en ICLR 2027 (arXiv:2607.17423). Con aproximadamente 4.000 millones de parámetros, reporta un promedio de 47,7 mIoU en siete benchmarks de temporal grounding, superando a modelos de mayor tamaño y a baselines propietarios según la model card. Su relevancia radica en ofrecer una solución compacta y de licencia Apache 2.0 para una tarea que habitualmente requiere modelos mucho más grandes, lo que facilita el despliegue en infraestructura moderada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL, base Qwen3-VL-4B-Instruct) |
| Parámetros totales | ~4B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,7 GB) |

## Arquitectura y entrenamiento

TimeLens2-4B es un ajuste fino de Qwen3-VL-4B-Instruct, un modelo multimodal de arquitectura transformer que procesa simultáneamente entradas de video (secuencias de frames muestreadas a una tasa configurable, 2,0 fps en el ejemplo de inferencia) y texto. El pipeline declarado es `video-text-to-text` y la librería de referencia es `transformers` (versión ≥ 4.57.0 según la model card), con soporte de `flash_attention_2` y de las utilidades `qwen-vl-utils` para el procesamiento de video.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal documentada es la formulación de la tarea: el modelo genera directamente un array JSON de pares `[start, end]` en segundos, lo que permite resolver temporal grounding generalista (múltiples intervalos por consulta) dentro de un único paso autoregresivo, sin cabezas específicas de detección temporal. El artículo asociado (ICLR 2027) es la referencia para los detalles de entrenamiento.

## Capacidades

- Temporal grounding sobre video: devuelve intervalos `[inicio, fin]` en segundos para una consulta textual, incluyendo múltiples intervalos cuando la evidencia aparece en varios momentos.
- Comprensión video-texto: procesa video muestreado a fps configurable (2,0 fps en el ejemplo) con control de resolución mediante `min_pixels`, `max_pixels` y `total_pixels`.
- Generación estructurada: produce salida en formato JSON array de pares de tiempos, adecuada para consumo programático.
- Razonamiento multimodal heredado de Qwen3-VL-4B-Instruct (comprensión de imagen y texto), aunque el ajuste está orientado a grounding temporal.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda de momentos en archivos de video: indexar un catálogo de videos y, dada una consulta en lenguaje natural ("un hombre abre la nevera"), recuperar los intervalos exactos donde ocurre el evento para generar clips o marcas de tiempo.
- Edición y postproducción automatizada: localizar tomas concretas dentro de material bruto para construir líneas de corte o resaltados sin revisión manual completa.
- Moderación de contenido: detectar y marcar intervalos donde aparece contenido sujeto a revisión, devolviendo los rangos temporales para revisión humana posterior.
- Análisis de vigilancia y video industrial: localizar eventos concretos (una persona entrando en una zona, una acción sobre una máquina) en grabaciones largas y devolver los tramos relevantes.
- Accesibilidad y subtitulado asistido: alinear descripciones textuales con los segmentos de video correspondientes para generar capítulos o descripciones con marcas temporales.
- Anotación de datasets de video: acelerar el etiquetado de intervalos temporales en pipelines de curación de datos, usando la salida JSON como propuesta inicial revisable.
- Integración en pipelines de recuperación de video (video RAG): usar los intervalos devueltos como paso de localización antes de pasar los clips a un modelo de resumen o QA.

## Benchmarks y rendimiento

La model card reporta un promedio de **47,7 mIoU** en siete benchmarks de temporal grounding. Los resultados por benchmark se presentan en una imagen SVG (`assets/benchmark_results.svg`) que no está disponible como datos numéricos en la información proporcionada, por lo que no se detallan cifras individuales ni comparativas por dataset.

| Métrica | Valor |
|---|---|
| Promedio mIoU (7 benchmarks de temporal grounding) | 47,7 |
| Resultados por benchmark | No disponibles como datos numéricos |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repo pesa 9,7 GB en safetensors, lo que orienta sobre el tamaño en precisión alta, pero no se especifica la cuantización ni la VRAM exacta.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de inferencia usa `device_map="auto"` y `flash_attention_2`, compatible con GPUs NVIDIA Ampere o superiores.
- Cabida en GPU de consumo: no confirmado en la información proporcionada; con ~4B parámetros es plausible en GPUs de 24 GB en precisión reducida, pero no hay dato oficial.
- Opciones de despliegue: `transformers` (≥ 4.57.0) con `accelerate`, `qwen-vl-utils[decord]` y `flash-attn`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeLens2-4B | ~4B | No disponible | 47,7 mIoU promedio (7 benchmarks) | Apache 2.0 | Hugging Face (MCG-NJU) |
| Qwen3-VL-4B-Instruct (base) | ~4B | No disponible | No disponible para temporal grounding | No disponible en la información | Hugging Face (Qwen) |
| Alternativas de grounding temporal de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card afirma que TimeLens2-4B supera a modelos de mayor tamaño y a baselines propietarios, pero no se enumeran los modelos comparados ni sus cifras en la información proporcionada.

## Limitaciones y advertencias

- La salida depende del formato solicitado en el prompt (JSON array de pares `[start, end]`); desviaciones del formato pueden requerir post-procesado.
- El muestreo a 2,0 fps y los límites de píxeles (`max_pixels`, `total_pixels`) condicionan la precisión temporal en videos con eventos muy breves o de alta resolución.
- No se documentan sesgos conocidos ni tasas de alucinación en la información proporcionada.
- Idiomas soportados no especificados; el ajuste está orientado a consultas en inglés según el ejemplo de la model card.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene verificar las obligaciones de la licencia del modelo base Qwen3-VL-4B-Instruct.
- El recuento de parámetros (~4B) procede del nombre del modelo y está marcado como no verificado; no debe usarse para inferir VRAM exacta.
- Para producción, validar el comportamiento en dominios de video distintos al de entrenamiento y establecer revisión humana en tareas sensibles (moderación, vigilancia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MCG-NJU/TimeLens2-4B
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Imagen de resultados de benchmarks: https://huggingface.co/MCG-NJU/TimeLens2-4B/resolve/main/assets/benchmark_results.svg
