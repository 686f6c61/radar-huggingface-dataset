# AMAImediacom/MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit

## Resumen

MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit es una cuantización en 4 bits para MLX de MOSS-Transcribe-Diarize, un modelo de la familia MOSS orientado a transcripción de voz con diarización de hablantes (identificación de quién habla en cada momento). El modelo original pertenece a OpenMOSS-Team, mientras que esta conversión y empaquetado han sido realizados por AMAImedia (Ilia Bolotnikov) como parte de su plataforma NOESIS Professional Multilingual Dubbing Automation Platform.

La relevancia de esta ficha radica en que ofrece una versión optimizada para Apple Silicon (M1 y posteriores) mediante MLX y Metal, manteniendo los pesos no cuantizados, escalas y sesgos en FP16 y almacenando los pesos cuantizados en grupos afines de 4 bits con `group_size=64`. El repositorio ocupa 931 MB en un único shard `model.safetensors` con 880 tensores F16 y 197 tensores U32, lo que facilita la inferencia local en equipos macOS con memoria unificada.

La arquitectura declarada es `MossTranscribeDiarizeForConditionalGeneration`, con código personalizado (`custom_code`) que requiere cargar los ficheros Python incluidos en el repositorio. La licencia heredada del repositorio original es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MossTranscribeDiarizeForConditionalGeneration (transformer con código personalizado, orientado a audio y diarización) |
| Parametros totales | 0.9B (según el nombre del repositorio; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con `group_size=64`; pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del repositorio original OpenMOSS-Team/MOSS-Transcribe-Diarize) |
| Formato de pesos | safetensors (1 shard, `model.safetensors`), formato MLX |
| Tamano del repositorio | 931 MB (1.0 GB según metadatos de HF) |
| Libreria | mlx |
| Runtime objetivo | `mlx_audio` / pipelines de audio compatibles con MLX en macOS Apple Silicon |
| Precisión de config.json | `bfloat16` (dtype declarado), pesos almacenados en F16 y U32 |
| Conteo de tensores | F16=880, U32=197 |
| Fecha de creación | 2026-12-22 |
| Ultima actualización | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `MossTranscribeDiarizeForConditionalGeneration`, definida en los ficheros `modeling_moss_transcribe_diarize.py` y `configuration_moss_transcribe_diarize.py` incluidos en el repositorio. Está diseñado para tareas de transcripción de audio con diarización, es decir, generación de texto a partir de audio identificando simultáneamente los turnos de cada hablante. El repositorio incluye un `preprocessor_config.json`, `processor_config.json` y `processing_moss_transcribe_diarize.py`, lo que confirma que el pipeline espera entradas de audio preprocesadas y un procesador específico.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras. La cuantización realizada por AMAImedia no es una conversión genérica a BF16 4-bit: mantiene los tensores no cuantizados, escalas y sesgos en FP16 y aplica almacenamiento afín de 4 bits con desquantización en tiempo de ejecución en MLX, con el objetivo declarado de preservar la calidad cercana al original reduciendo la huella de memoria. El `config.json` declara `group_size=64` para la cuantización.

## Capacidades

- Transcripción de voz a texto a partir de audio.
- Diarización de hablantes: identificación de turnos y separación de interlocutores en una grabación.
- Generación condicional sobre audio (`ForConditionalGeneration`), adecuada para tareas de reconocimiento y etiquetado de hablantes.
- Integración con pipelines de audio en MLX (`mlx_audio`) para macOS Apple Silicon.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.
- Capacidades de visión: no disponible (el modelo es de audio).

## Casos de uso

- Transcripción de reuniones con atribución de hablantes: el modelo puede procesar audio de una reunión y devolver el texto segmentado por interlocutor, lo que permite generar actas automáticas con quién dijo qué.
- Subtitulado y doblaje automatizado: encaja en la plataforma NOESIS de AMAImedia para flujos de doblaje multilingüe, donde la diarización previa es necesaria para asignar voces o traductores por personaje.
- Análisis de llamadas de atención al cliente: permite separar agente y cliente en grabaciones y extraer transcripciones etiquetadas para auditoría de calidad o cumplimiento.
- Generación de transcripciones para podcasts y entrevistas: la diarización facilita la edición posterior y la creación de capítulos o resúmenes con marcas de hablante.
- Accesibilidad y documentación de audio: conversión de grabaciones (clases, conferencias, juicios) en texto estructurado por participante para archivo y búsqueda.
- Pipelines de investigación en procesamiento de habla: evaluación local en Apple Silicon de modelos de diarización sin depender de GPU dedicadas, gracias a la cuantización MLX 4-bit.
- Prototipado en macOS: desarrolladores que necesitan probar flujos de transcripción con diarización en portátiles M1/M2/M3 sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 931 MB en disco; en inferencia, el modelo de 0.9B en 4 bits con pesos no cuantizados en FP16 debería caber holgadamente en menos de 2 GB de memoria unificada, aunque no se proporciona una cifra oficial.
- GPU recomendadas: Apple Silicon M1 y posteriores (M1 Max mencionado explícitamente por el autor). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Compatibilidad con GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no aplica a RTX 4090/A100/H100 por el formato MLX.
- Opciones de despliegue: `mlx_lm.load` / `generate` para modelos causales y `mlx_audio` o pipelines de audio compatibles con MLX para arquitecturas de habla. No se requiere GGUF ni una segunda copia del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit (esta ficha) | 0.9B (no verificado) | no disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (original) | 0.9B (según nombre) | no disponible | Apache 2.0 | safetensors (upstream) | Hugging Face |
| Otras alternativas de diarización (p. ej. pyannote, WhisperX) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de la misma categoría (diarización y transcripción) no está disponible en la información proporcionada; solo se conoce el repositorio original del que deriva esta cuantización.

## Limitaciones y advertencias

- El recuento de parámetros (0.9B) proviene del nombre del repositorio y no está verificado; no debe inferirse el tamaño exacto de los pesos ni la VRAM a partir de él.
- La cuantización a 4 bits introduce una pérdida de precisión respecto al modelo original; el autor afirma preservar calidad cercana al original, pero no se aportan métricas que lo respalden.
- Requiere `custom_code`: es necesario confiar en los ficheros Python incluidos (`modeling_moss_transcribe_diarize.py`, `configuration_moss_transcribe_diarize.py`, `processing_moss_transcribe_diarize.py`) y ejecutarlos con `trust_remote_code` o equivalente.
- El modelo está empaquetado específicamente para MLX y Apple Silicon; no es directamente usable en entornos CUDA, vLLM, llama.cpp u Ollama sin reconversión.
- No se dispone de información sobre sesgos, idiomas soportados, tasas de alucinación ni comportamiento en audio ruidoso o con solapamiento de hablantes.
- La licencia Apache 2.0 se hereda del repositorio original; conviene verificar el fichero `LICENSE` incluido y las condiciones del modelo upstream antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No se han publicado benchmarks ni evaluaciones independientes de esta cuantización.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit
- Repositorio original: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Organización AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty: https://boosty.to/amaimediacom
- DonateX: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
