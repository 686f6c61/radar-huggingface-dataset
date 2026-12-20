# Kaousheik/tempo-ablation-both

## Resumen

TEMPO es un modelo de lenguaje de audio de gran tamaño (large audio-language model, LALM) desarrollado por Kaousheik Jayakumar (Universidad de Maryland) como parte de la investigación «TEMPO: Temporally-grounded Multi-task Post-training for Large Audio-Language Models». Se trata de un checkpoint de ablación específico, correspondiente a la variante «+ Both» de la Tabla 3 del artículo, que combina la pérdida Gaussiana y el proyector multimodal sensible al tiempo. El modelo se construye sobre Audio Flamingo 3 de NVIDIA, que a su vez combina un encoder de audio Whisper-large congelado con un modelo de lenguaje Qwen2-7B, y añade un proyector temporal que intercala tokens de timestamp con el texto generado.

La relevancia de este modelo radica en su capacidad para resolver múltiples tareas de audio con anclaje temporal explícito: transcripción de varios hablantes, diarización de hablantes, grounding temporal de audio, descripción densa de audio y descripción de música con marcas de tiempo. El modelo utiliza un vocabulario de aproximadamente 601 tokens de timestamp con resolución de 0,1 segundos, lo que permite generar respuestas que intercalan texto y marcas temporales. Está pensado para investigación académica no comercial, ya que hereda la licencia de investigación exclusiva de NVIDIA.

El checkpoint incluye los pesos completos fusionados (con LoRA ya aplicado) y un archivo adicional `time_proj.pt` con el estado del proyector temporal, que es obligatorio cargar por separado para que el modelo funcione correctamente. El repositorio tiene un tamaño de 16,6 GB y el modelo pesa 8.271.605.248 parámetros en formato safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Flamingo 3 (encoder Whisper-large congelado + Qwen2-7B) con proyector multimodal temporal y 601 tokens de timestamp a 0,1 s |
| Parametros totales | 8.271.605.248 (8,27 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponibles (heredado de Qwen2-7B, probablemente multilingüe, pero no se especifica) |
| Licencia | nvidia-research-only (solo investigación académica no comercial) |
| Formato de pesos | safetensors (pesos completos fusionados) + `time_proj.pt` para el proyector temporal |

## Arquitectura y entrenamiento

El modelo se basa en Audio Flamingo 3 de NVIDIA, cuya arquitectura combina un encoder de audio Whisper-large congelado con un modelo de lenguaje Qwen2-7B. Sobre esta base, TEMPO añade un proyector multimodal sensible al tiempo que incorpora codificaciones sinusoidales de reloj de pared (wall-clock) para representar la posición temporal de los eventos de audio. El modelo utiliza un vocabulario de tokens de timestamp (alrededor de 601 tokens) con resolución de 0,1 segundos, que se intercalan con el texto generado para anclar las predicciones temporalmente.

El entrenamiento se realizó en varias etapas sobre el dataset propio `Kaousheik/tempo`, que contiene cinco configuraciones de tareas con particiones `synthetic_stage1`, `sft_stage2`, `rl`, `val` y `evaluation`. El checkpoint «+ Both» corresponde a la receta de post-entrenamiento completa, que incluye la pérdida Gaussiana (Gaussian loss) y el proyector temporal. Se trata de un modelo de ablación diseñado para validar la contribución conjunta de ambas innovaciones. Los pesos se publican con LoRA ya fusionado en los pesos completos, y el proyector temporal se distribuye por separado en `time_proj.pt`.

## Capacidades

- Transcripción de audio multi-hablante (ASR): genera transcripciones intercaladas con tokens de timestamp que marcan cuándo se habla cada segmento.
- Diarización de hablantes: identifica qué hablante está activo en cada intervalo temporal.
- Grounding temporal de audio: localiza eventos o sonidos en la línea de tiempo, devolviendo intervalos `<|t0|> to <|t1|>`.
- Descripción densa de audio: genera descripciones detalladas de eventos sonoros con sus correspondientes marcas temporales.
- Descripción de música con marcas de tiempo: produce anotaciones de instrumentos, tempo, acordes y estadísticas en intervalos específicos.
- Soporte de tareas mediante tags en el prompt: cada tarea se selecciona con una etiqueta específica (`[speech:asr]`, `[speech:diar]`, `[audio:ground]`, `[audio:caption]`, `[audio:music]`).

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo puede transcribir conversaciones de varios hablantes e indicar los intervalos de tiempo en los que interviene cada persona, lo que facilita la búsqueda de citas textuales en grabaciones largas.
- Análisis de audio forense: la capacidad de grounding temporal permite localizar con precisión eventos sonoros concretos (disparos, gritos, alarmas) en grabaciones de vigilancia o entrevistas.
- Generación de subtítulos densos para vídeo: se puede usar para crear descripciones de audio sincronizadas con la línea de tiempo, útil para accesibilidad o para indexar contenido audiovisual.
- Anotación de música automática: el modo de descripción musical con marcas temporales permite etiquetar instrumentos, acordes y cambios de tempo en pistas de audio, útil para bibliotecas musicales o sistemas de recomendación.
- Diarización de hablantes en podcasts y entrevistas: el modelo puede separar y etiquetar a los participantes con sus intervalos de intervención, facilitando la generación de índices de contenido.
- Investigación en modelos de audio: sirve como punto de partida para experimentos de post-entrenamiento de LALM, ya que está diseñado para evaluar el impacto de la pérdida Gaussiana y el proyector temporal en el rendimiento.

## Benchmarks y rendimiento

El autor reporta los siguientes resultados en la model card (correspondientes a la variante «+ Both» de la Tabla 3):

| Métrica | Valor |
|---|---|
| DER (detección de error de diarización) | 79,3 |
| mIoU (grounding temporal) | 37,5 |
| dense-cap eF1 (descripción densa) | 49,7 |
| grounding F1 | 38,7 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Estos valores son los reportados por el autor en el repositorio y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 16,6 GB en disco, por lo que la inferencia en precisión completa requerirá aproximadamente 17-20 GB de VRAM (incluyendo los estados del modelo y el proyector temporal). No se proporcionan cuantizaciones, por lo que no hay estimaciones para versiones reducidas.
- GPU recomendadas: se requiere una GPU con al menos 24 GB de VRAM, como una NVIDIA RTX 3090/4090, A100 40GB, o H100. Las GPUs de consumo con 16 GB (RTX 4080, RTX 3080) podrían no ser suficientes sin cuantización.
- Opciones de despliegue: no se especifican herramientas de inferencia compatibles. Dado que se basa en Qwen2-7B y Audio Flamingo 3, podría integrarse con frameworks como vLLM o TGI, pero no hay garantías. La carga requiere manejar el `time_proj.pt` por separado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la información proporcionada. El modelo es un ajuste fino de Audio Flamingo 3, por lo que su comparación natural sería con el modelo base de NVIDIA, pero no se publican métricas de ese modelo en el repositorio. Tampoco se encuentran referencias a modelos similares en los resultados de búsqueda. Se indica «no disponible» para comparativas.

## Limitaciones y advertencias

- Licencia de uso restringido: el modelo se distribuye bajo la licencia `nvidia-research-only`, lo que limita su uso exclusivamente a investigación académica no comercial. Cualquier uso comercial está prohibido.
- Derivado de un modelo con licencia restrictiva: al estar basado en Audio Flamingo 3 de NVIDIA, las condiciones de esa licencia se aplican también a este checkpoint.
- Datos de entrenamiento con licencias mixtas: los corpus de entrenamiento (AMI, ICSI, AudioSet Strong, TACOS, Slakh2100, LibriSpeech) son CC BY 4.0, pero ESC-50 es CC BY-NC 3.0, lo que podría restringir el uso comercial de los datos subyacentes.
- Riesgo de alucinación temporal: como todos los modelos de lenguaje, puede generar timestamps incorrectos o descripciones inventadas, especialmente en audio con ruido o solapamiento de voces.
- Idiomas soportados no documentados: no se especifica qué idiomas se soportan de forma fiable; se asume que hereda las capacidades de Qwen2-7B, pero no hay garantías.
- Sin cuantizaciones oficiales: no se publican versiones GGUF o cuantizadas, lo que limita su despliegue en hardware de consumo.
- Dependencia del proyector temporal: el modelo no funciona sin cargar el archivo `time_proj.pt`, que se distribuye por separado. Si no se carga, la salida será incorrecta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kaousheik/tempo-ablation-both
- Dataset de entrenamiento: https://huggingface.co/datasets/Kaousheik/tempo
- Modelo base Audio Flamingo 3 de NVIDIA: https://huggingface.co/nvidia/audio-flamingo-3
- Perfil del autor en Hugging Face: https://huggingface.co/Kaousheik
- Página de investigación del autor: https://kaousheik-26.github.io/research/
- Perfil de Google Scholar del autor: https://scholar.google.com/citations?user=Yc8bSDIAAAAJ&hl=en

Nota: no se ha encontrado el artículo o paper correspondiente en la información proporcionada.</think>## Resumen

TEMPO es un modelo de lenguaje de audio (large audio-language model, LALM) desarrollado por Kaousheik Jayakumar, investigador de la Universidad de Maryland, como parte del proyecto «TEMPO: Temporally-grounded Multi-task Post-training for Large Audio-Language Models». Este checkpoint concreto, denominado `tempo-ablation-both`, corresponde a la variante «+ Both» de la Tabla 3 del artículo, que combina la pérdida Gaussiana y el proyector multimodal sensible al tiempo. Se construye sobre Audio Flamingo 3 de NVIDIA, que integra un encoder Whisper-large congelado y un modelo de lenguaje Qwen2-7B, con un proyector multimodal que introduce 601 tokens de timestamp con resolución de 0,1 segundos.

La relevancia de este modelo reside en su capacidad para resolver varias tareas de audio con anclaje temporal explícito: transcripción de varios hablantes, diarización de hablantes, grounding temporal de audio, descripción densa de audio y descripción de música con marcas de tiempo. Está diseñado para investigación académica no comercial, ya que hereda la licencia `nvidia-research-only` de Audio Flamingo 3. El checkpoint se publica con pesos completos fusionados (LoRA aplicado) y un archivo adicional `time_proj.pt` con el estado del proyector temporal, que es imprescindible para el funcionamiento correcto del modelo.
