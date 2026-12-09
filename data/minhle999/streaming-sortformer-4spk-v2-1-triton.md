# MinhLe999/streaming-sortformer-4spk-v2.1-triton

## Resumen

Streaming Sortformer 4spk v2.1 Triton es una adaptación del checkpoint `nvidia/diar_streaming_sortformer_4spk-v2.1` empaquetada como repositorio de modelos para NVIDIA Triton Inference Server. El modelo original es un sistema de diarización de hablantes (speaker diarization) en streaming desarrollado por NVIDIA sobre NeMo, capaz de detectar hasta cuatro hablantes simultáneos en audio mono a 16 kHz. Esta adaptación, firmada por el usuario MinhLe999, exporta la red a ONNX y reimplementa el preprocesado y postprocesado de NeMo en PyTorch puro, de modo que NeMo no es necesario en tiempo de servicio.

La relevancia de esta ficha radica en que convierte un modelo de investigación dependiente de un framework pesado (NeMo) en un artefacto desplegable sobre Triton, con backend Python y ONNX Runtime. Esto facilita su integración en pipelines de producción donde ya exista infraestructura Triton, sin arrastrar toda la pila de NeMo. El repositorio ocupa 0,5 GB y está estructurado en seis submodelos encadenados mediante ensemble y BLS (Business Logic Scripting).

La arquitectura subyacente es un FastConformer con encoder Transformer y cuatro salidas sigmoideas, entrenado principalmente con voz en inglés y limitado a cuatro hablantes. La adaptación es independiente y no está afiliada ni respaldada por NVIDIA, aunque hereda la NVIDIA Open Model License del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + encoder Transformer, 4 salidas sigmoideas (Sortformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | streaming; chunk de 188 frames, cache de hablante de 188 frames, frames de 80 ms |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el autor no documenta cuantizaciones) |
| Idiomas soportados | principalmente ingles (segun la model card original) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | ONNX + backend Python (repo Triton de 0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un sistema de diarización end-to-end basado en Sortformer: un front end de subsampling que reduce la resolución temporal (128 bins log-mel a 512 dimensiones, factor x8) seguido de un encoder FastConformer con Transformer y una cabeza con cuatro salidas sigmoideas, una por hablante potencial. La salida son probabilidades de actividad por hablante en frames de 80 ms, que el postprocesado convierte en segmentos con umbral de onset/offset de 0,5.

En esta adaptación concreta, la red se exportó a ONNX y la lógica de preprocesado (filtro mel de 128 bins, ventana) y postprocesado (umbralizado a segmentos) se reimplementó en PyTorch puro, junto con la lógica de cache de hablante en orden de llegada para el modo streaming. El repositorio incluye `runtime_assets.json`/`.npz` con las constantes extraídas del checkpoint original. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card remite al checkpoint original de NVIDIA para esos detalles.

## Capacidades

- Diarización de hablantes en streaming: identifica hasta cuatro hablantes y produce segmentos con inicio, fin e índice de hablante.
- Detección de actividad de voz (VAD) implícita por hablante, dado el pipeline `voice-activity-detection`.
- Salida de probabilidades por frame (80 ms) para cuatro hablantes, útil para umbralizar de forma personalizada.
- Procesamiento de grabaciones largas: la extracción de features se hace en bloques de 240 s para acotar memoria, pero la diarización corre sobre la grabación completa con una única cache de hablante.
- Despliegue sin NeMo en tiempo de servicio: solo requiere `torch` y `numpy` en los backends Python.
- No soporta tool calling, function calling, agentes, visión ni audio más allá del procesado de señal descrito.

## Casos de uso

- Transcripción con etiquetado de hablante: encadenar este modelo con un ASR para atribuir cada segmento transcrito a un hablante concreto en reuniones de hasta cuatro participantes; el modo streaming permite emitir etiquetas a medida que llega el audio.
- Análisis de reuniones y actas: separar intervenciones por hablante para generar resúmenes por participante o métricas de tiempo de habla, aprovechando la salida de segmentos `start_sec, end_sec, speaker_index`.
- Moderación y análisis de call centers: detectar cuántos interlocutores hay en una llamada y segmentar turnos para auditoría de calidad, con la ventaja de que el modelo corre sobre Triton junto al resto de modelos del stack.
- Pipelines de subtitulado en directo: al ser streaming con chunks de 188 frames, puede alimentar un sistema de subtítulos que etiquete quién habla en cada momento en emisiones de hasta cuatro locutores.
- Investigación en diarización: servir como baseline reproducible sobre Triton para comparar con otros sistemas, dado que el repositorio expone los submodelos por separado (preprocess, preencode, head, postprocess).
- Preprocesado para sistemas de reconocimiento biométrico o de voz: la salida de actividad por hablante sirve para enrutar segmentos a modelos de identificación de voz o de verificación de hablante.
- Despliegue en infraestructura Triton existente: equipos que ya operan Triton pueden añadir este repositorio como ensemble sin introducir NeMo ni dependencias pesadas, solo `torch` y `numpy`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta adaptación remite al checkpoint original de NVIDIA para datos de evaluación, y no incluye métricas propias (DER, latencia, throughput) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repo (0,5 GB) sugiere un modelo pequeño, pero no se confirma la huella en memoria.
- GPU recomendadas: no disponible; el despliegue documentado usa `docker run --gpus all` con la imagen `nvcr.io/nvidia/tritonserver:26.02-py3`, lo que implica una GPU compatible con CUDA.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del artefacto es plausible, pero no hay dato oficial.
- Opciones de despliegue: NVIDIA Triton Inference Server con backend Python y ONNX Runtime; el repositorio está diseñado específicamente para Triton, no para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el modo streaming con chunks de 188 frames y frames de 80 ms define la granularidad temporal, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Streaming Sortformer 4spk v2.1 Triton (esta ficha) | no disponible | Streaming, hasta 4 hablantes | NVIDIA Open Model License | Hugging Face, repo Triton |
| nvidia/diar_streaming_sortformer_4spk-v2.1 | no disponible | Streaming, hasta 4 hablantes | NVIDIA Open Model License | Hugging Face, NeMo |
| pyannote/speaker-diarization-3.1 | no disponible | Offline, número de hablantes variable | Licencia propia de pyannote | Hugging Face, pyannote.audio |

La comparación con pyannote se ofrece como referencia de categoría, pero no se dispone de métricas numéricas comparativas en la información proporcionada. La diferencia clave de esta adaptación frente al checkpoint original es el empaquetado para Triton sin NeMo, no el rendimiento del modelo.

## Limitaciones y advertencias

- Límite duro de cuatro hablantes: no detecta más de cuatro voces simultáneas.
- Entrenado principalmente con voz en inglés; el rendimiento en otros idiomas no está garantizado.
- Es una adaptación independiente: no está afiliada ni respaldada por NVIDIA, por lo que la calidad del empaquetado no está validada por el autor original.
- No se publican benchmarks propios de esta adaptación; el rendimiento debe validarse contra el checkpoint original antes de usarlo en producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos/negativos en la detección de actividad por hablante, dependientes del umbral de 0,5.
- La licencia NVIDIA Open Model License impone condiciones de uso comercial; debe revisarse el `LICENSE.pdf` y el `NOTICE` incluidos antes de desplegar.
- El despliegue está acotado a Triton; no hay soporte documentado para otros runtimes.
- La extracción de features en bloques de 240 s acota memoria, pero conviene verificar el comportamiento en grabaciones muy largas con cambios frecuentes de hablante.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/MinhLe999/streaming-sortformer-4spk-v2.1-triton
- Modelo base: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Paper Sortformer: https://arxiv.org/abs/2409.06656
- Paper Streaming Sortformer: https://arxiv.org/abs/2507.18446
- NVIDIA NeMo (repositorio): https://github.com/NVIDIA/NeMo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
