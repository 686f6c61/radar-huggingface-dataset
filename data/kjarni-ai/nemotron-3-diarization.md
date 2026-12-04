# kjarni-ai/Nemotron-3-Diarization

## Resumen

Nemotron 3 Diarization es un modelo de diarización de hablantes (identificación de quién habla y cuándo) desarrollado originalmente por NVIDIA y redistribuido sin modificaciones por kjarni-ai para su uso con la librería Kjarni. El modelo segmenta audio en turnos de habla y asigna una etiqueta de hablante a cada segmento, con capacidad de hasta ocho hablantes simultáneos. Se integra como componente de posprocesado sobre transcripciones generadas por modelos ASR como Whisper o Qwen3-ASR, etiquetando tanto segmentos completos como palabras individuales.

La relevancia de esta ficha radica en su modo de despliegue: Kjarni ejecuta el modelo de forma nativa en CPU sin requerir NeMo, PyTorch ni CUDA, lo que reduce drásticamente la fricción de integración en producción. El modelo pesa aproximadamente 400 MB (99,2 millones de parámetros en safetensors) y se descarga en el primer uso. La arquitectura subyacente es un Streaming Sortformer, según las etiquetas del repositorio, orientada a diarización en flujo continuo.

Esta distribución concreta (kjarni-ai/Nemotron-3-Diarization) no aporta cambios en los pesos: los ficheros `model.safetensors`, `config.json` y `processor_config.json` son idénticos byte a byte a los del modelo original de NVIDIA. Su valor es, por tanto, de empaquetado y compatibilidad con el ecosistema Kjarni, no de mejora del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer (diarizacion de hablantes; segun tags del repo) |
| Parametros totales | 99.226.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no detalla variantes GGUF u otras) |
| Idiomas soportados | no disponible (el modelo opera sobre audio; los ejemplos de la model card usan ingles) |
| Licencia | openmdw-1.1 (etiquetada como "other" en metadatos de Hugging Face) |
| Formato de pesos | safetensors (mas config.json y processor_config.json) |

## Arquitectura y entrenamiento

El modelo se basa en Streaming Sortformer, una arquitectura de diarización de hablantes diseñada para procesar audio en flujo y asignar etiquetas de hablante a lo largo del tiempo. La model card no detalla la composición del dataset de entrenamiento, el número de tokens de audio ni si hubo etapas de ajuste fino supervisado con anotaciones de hablante. Tampoco se especifican innovaciones adicionales más allá de la propia naturaleza streaming del Sortformer.

El pipeline declarado en Hugging Face es `voice-activity-detection`, y las etiquetas incluyen `speaker-diarization`, `streaming-sortformer`, `speech-recognition`, `transcription` y `offline`. La redistribución de kjarni-ai no modifica los pesos ni la configuración: el autor indica que los ficheros son idénticos byte a byte a los del modelo original de NVIDIA. La integración con Kjarni añade una capa de inferencia nativa en CPU (sin NeMo, PyTorch ni CUDA) y una verificación de equivalencia numérica frente a la implementación de transformers 5.25.1 (`Nemotron3DiarizationForAudioFrameClassification`, f32 en CPU), con diferencias en probabilidades de hablante inferiores a 0,002 y desviaciones en los límites de inicio y fin de cada hablante inferiores a 15 ms.

## Capacidades

- Diarización de hablantes: identifica quién habla en cada momento, con soporte de hasta ocho hablantes.
- Etiquetado a nivel de segmento y de palabra: cada palabra de la transcripción recibe un hablante, y los turnos que cambian a mitad de segmento se dividen en el punto de cambio.
- Integración con ASR: funciona sobre transcripciones de cualquier modelo Whisper o Qwen3-ASR disponible en Kjarni.
- Numeración estable de hablantes: los hablantes se numeran desde 0 en orden de primera aparición y conservan su número si vuelven a hablar.
- Salida en formatos de subtítulos: SRT y WebVTT incluyen el nombre del hablante en cada cue.
- Ejecución en CPU: el modelo de hablantes corre en CPU; en un Intel Core i7-13700 añade unos 2,7 segundos a una muestra de 35 segundos.
- Aceleración opcional por GPU: `--gpu` o `device="gpu"` mueve el modelo de voz (la mayor parte de la carga) a GPU mediante Vulkan, Metal o DirectX 12.
- Soporte multi-lenguaje de programación: CLI, Python, Rust, C#, C++ (C++23) y Go.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.
- Capacidades de visión o audio generativo: no disponibles.

## Casos de uso

- Transcripción de reuniones con atribución de hablante: el modelo etiqueta cada intervención de una reunión grabada, permitiendo generar actas donde se distingue quién dijo qué, con hasta ocho participantes y sin infraestructura GPU dedicada.
- Subtitulado de entrevistas y podcasts: combinado con Whisper o Qwen3-ASR, produce ficheros SRT o WebVTT con el hablante indicado en cada cue, listos para publicación o revisión editorial.
- Análisis de llamadas de atención al cliente: la diarización permite separar la voz del agente y la del cliente en grabaciones de call center, facilitando métricas de tiempo de habla y análisis de conversación por rol.
- Investigación cualitativa y transcripción de entrevistas: investigadores pueden procesar entrevistas semiestructuradas en local, sin enviar audio a servicios en la nube, obteniendo transcripciones con hablantes diferenciados para análisis posterior.
- Generación de actas y documentación de sesiones formativas: en webinars o clases grabadas, el modelo separa ponente y asistentes, permitiendo construir resúmenes con atribución correcta de intervenciones.
- Pipelinas de accesibilidad y archivo audiovisual: digitalización de fondos de audio con múltiples locutores, generando transcripciones etiquetadas que mejoran la búsqueda y la accesibilidad del contenido.
- Procesamiento por lotes en CPU: al no requerir CUDA ni PyTorch, el modelo puede desplegarse en servidores sin GPU o en entornos con recursos limitados para tareas de diarización masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una verificación de equivalencia frente a transformers 5.25.1 en una muestra de 35 segundos, con diferencias de probabilidad inferiores a 0,002 y desviaciones de límites temporales inferiores a 15 ms. También indica que en un Intel Core i7-13700 el modelo añade aproximadamente 2,7 segundos de procesamiento a esa muestra de 35 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo de diarización corre en CPU por defecto; el tamaño del repo es de 0,4 GB, por lo que la huella en memoria es reducida. No se especifica VRAM concreta para ejecución en GPU.
- GPU recomendadas: no disponibles de forma explícita; la aceleración opcional usa Vulkan, Metal o DirectX 12, lo que sugiere compatibilidad con GPUs de consumo y profesionales sin requerir CUDA.
- Cabe en GPU de consumo: sí, según el tamaño del modelo (0,4 GB) y el soporte de Vulkan/Metal/DirectX 12; no se detallan modelos concretos.
- Opciones de despliegue: Kjarni (CLI, Python, Rust, C#, C++, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput: en CPU (Intel Core i7-13700), aproximadamente 2,7 segundos adicionales sobre una muestra de 35 segundos. No se proporcionan cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Nemotron-3-Diarization | 99,2 M | no disponible | Diarizacion de hablantes | openmdw-1.1 | Hugging Face (redistribucion de NVIDIA) |
| nvidia/Nemotron-3-Diarization | no disponible en la informacion | no disponible | Diarizacion de hablantes | no disponible en la informacion | Hugging Face (original) |
| pyannote/speaker-diarization | no disponible en la informacion | no disponible | Diarizacion de hablantes | no disponible en la informacion | Hugging Face |

La informacion proporcionada no incluye datos de rendimiento comparativo entre estos modelos, por lo que la comparativa se limita a parametros y disponibilidad. No se dispone de cifras de benchmarks que permitan contrastar calidad de diarizacion frente a alternativas.

## Limitaciones y advertencias

- Maximo de ocho hablantes: el modelo no esta disenado para escenarios con mas de ocho voces simultaneas o solapadas.
- Idiomas: la model card no especifica la cobertura linguistica del modelo de diarizacion; los ejemplos usan audio en ingles. No se garantiza un rendimiento equivalente en otros idiomas.
- Dependencia de un ASR externo: el modelo no transcribe por si mismo; necesita un modelo Whisper o Qwen3-ASR en Kjarni para generar el texto que luego etiqueta.
- Licencia openmdw-1.1: es una licencia "other" que debe revisarse antes de uso comercial; no se detallan en la informacion las restricciones concretas.
- Riesgo de confusion en voces similares: la diarizacion puede fallar en hablantes con timbres muy parecidos o en audio con ruido de fondo, solapamientos o cambios frecuentes de turno.
- Verificacion limitada: la equivalencia con la implementacion de NVIDIA se comprueba en una unica muestra de 35 segundos; no hay validacion publicada sobre corpus amplios.
- Modelo redistribuido sin cambios: cualquier limitacion del modelo original de NVIDIA se hereda en esta distribucion.
- Sin datos de benchmarks publicos: no es posible estimar el error de diarizacion (DER) ni comparar con alternativas a partir de la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Modelo base original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Tests de equivalencia con NVIDIA: https://github.com/kjarni-ai/kjarni/blob/main/crates/kjarni-models/tests/nemotron_diarization.rs
- Fixture de ejemplo: https://github.com/kjarni-ai/kjarni/raw/main/crates/kjarni/tests/fixtures/two_speakers.flac
- Paper referenciado en tags (arXiv:2611.12246): https://arxiv.org/abs/2611.12246
