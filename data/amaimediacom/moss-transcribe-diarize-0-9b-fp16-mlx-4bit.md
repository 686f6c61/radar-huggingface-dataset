# AMAImediacom/MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit

## Resumen

MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit es una cuantización en 4 bits preparada para MLX (MacOS sobre Apple Silicon) del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize, una arquitectura de tipo `MossTranscribeDiarizeForConditionalGeneration` orientada a transcripción de voz con diarización de hablantes. La conversión la publica el usuario AMAImediacom (Ilia Bolotnikov) como parte de su plataforma NOESIS de doblaje multilingüe automatizado, y no es una conversión genérica BF16: las escalas, sesgos y pesos no cuantizados se conservan en FP16, mientras que los pesos cuantizados usan almacenamiento afín de 4 bits con grupo de 64 y desquantización en tiempo de ejecución dentro de MLX.

El modelo base ocupa unos 931 MB en disco en esta distribución (1,0 GB de repositorio), con un único shard `model.safetensors` y cabeceras que declaran F16 en 880 tensores y U32 en 197. Es relevante porque permite ejecutar transcripción con separación de interlocutores en hardware Apple Silicon de consumo (M1 y posteriores) sin necesidad de copias GGUF adicionales, cargando la carpeta directamente con `mlx_lm` o con los cargadores de `mlx_audio` para arquitecturas de audio.

La ficha se ha elaborado con datos limitados: la model card del repositorio es esencialmente un paquete de cuantización y procedencia, por lo que varios parámetros de arquitectura, entrenamiento y benchmarks se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MossTranscribeDiarizeForConditionalGeneration (transcripción de audio con diarización; detalles internos no disponibles) |
| Parámetros totales | 0.9B (según el identificador del modelo; recuento de parámetros sin verificar) |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits afín, group_size=64; pesos no cuantizados, escalas y sesgos en FP16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (heredada del repositorio original, según la model card) |
| Formato de pesos | safetensors (MLX; 1 shard `model.safetensors`, F16=880 tensores, U32=197 tensores) |

Datos adicionales: biblioteca `mlx`, dtype declarado en `config.json` como `bfloat16`, 19 archivos en el nivel superior (incluye `chat_template.jinja`, `processor_config.json`, `preprocessor_config.json` y scripts `modeling_moss_transcribe_diarize.py`). Fecha de creación del repositorio: 22/12/2026; última actualización: 24/12/2026. Modelo base: OpenMOSS-Team/MOSS-Transcribe-Diarize (fecha original de publicación: 19/05/2026).

## Arquitectura y entrenamiento

La arquitectura declarada es `MossTranscribeDiarizeForConditionalGeneration`, un modelo condicional de generación orientado a audio que combina transcripción con diarización (identificación de qué segmento pertenece a qué hablante). La model card del paquete de cuantización no documenta la estructura interna (número de capas, atención, encoder de audio ni mecanismo de diarización), ni el número de tokens de entrenamiento, la composición del dataset o el uso de técnicas de alineamiento como RLHF o DPO.

La innovación relevante de esta publicación es la cuantización: conversión a 4 bits afín con `group_size=64`, manteniendo en FP16 todos los tensores no cuantizados, escalas y sesgos que la conversión original dejaba en FP16, y conservando un único fichero safetensors sin necesidad de artefactos GGUF ni duplicados del modelo. El objetivo declarado es reducir la huella de memoria manteniendo una calidad cercana al original en inferencia local sobre Apple Silicon mediante MLX/Metal.

## Capacidades

- Transcripción de audio a texto (capacidad inferida del nombre del modelo y de la arquitectura `MossTranscribeDiarize`).
- Diarización de hablantes: atribución de segmentos de audio a distintas voces, según la nomenclatura del modelo.
- Inferencia local en Apple Silicon mediante MLX, con desquantización dinámica.
- Compatibilidad con procesadores de audio incluidos en el repositorio (`preprocessor_config.json`, `processor_config.json`).
- Plantilla de chat y tokenizador incluidos (`chat_template.jinja`, `tokenizer.json`, `vocab.json`).
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).
- Tool calling, uso de agentes, razonamiento multi-paso, visión o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Transcripción de reuniones y entrevistas: cargar el modelo con `mlx_audio` en un Mac con chip Apple Silicon y procesar ficheros de audio para obtener texto anotado por hablante, aprovechando la cuantización de 4 bits para mantener la memoria contenida en equipos de consumo.
- Automatización de doblaje: es el escenario declarado por el empaquetador (plataforma NOESIS de doblaje multilingüe automatizada); la salida con diarización permite segmentar guiones por personaje antes de la traducción y el doblaje.
- Subtitulado de contenido con múltiples locutores: el emparejamiento de transcripción y diarización simplifica la generación de subtítulos que distinguen quién habla en pódcast, vídeos o retransmisiones.
- Anotación de audio para investigación en procesamiento de habla: obtener transcripciones etiquetadas por hablante en local, sin subir datos a servicios en la nube, para construir o validar corpus.
- Asistentes locales en MacOS: integración en aplicaciones nativas de Apple Silicon usando MLX como runtime, evitando dependencias de CUDA o de APIs remotas.
- Prototipado en portátiles Apple: los 931 MB de la carpeta permiten pruebas rápidas de pipelines de audio-ASR en máquinas con memoria unificada limitada, sin descargar el modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del paquete de cuantización no incluye métricas de tasa de error de palabras (WER), DER (diarization error rate) ni comparaciones con el modelo original en FP16/BF16.

## Requisitos de hardware

- VRAM/memoria estimada: la carpeta pesa 931 MB (repositorio de 1,0 GB), por lo que la huella en memoria durante la carga será del orden de esa cifra más las activaciones; no se publica una estimación oficial de memoria de inferencia.
- GPU recomendadas: el paquete está orientado a Apple Silicon (M1 y posteriores, incluido M1 Max citado expresamente en la model card) mediante MLX/Metal. No es un paquete CUDA y no se declara soporte para A100, H100 o RTX 4090.
- GPU de consumo: compatible con chips Apple M-series; no aplica a GPU NVIDIA o AMD sin conversión adicional (no disponible).
- Opciones de despliegue: `mlx_lm` para modelos causales/traducción y `mlx_audio` o cargadores MLX compatibles con audio para modelos de habla y TTS; se carga la carpeta directamente sin necesidad de GGUF ni de una segunda copia del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMAImediacom/MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit | 0.9B (sin verificar) | no disponible | safetensors MLX 4-bit | Apache 2.0 (heredada) | Hugging Face, 60 descargas |
| OpenMOSS-Team/MOSS-Transcribe-Diarize (modelo base) | no disponible | no disponible | no disponible | Apache 2.0 según la card del paquete | Hugging Face |
| Otras alternativas de transcripción con diarización (p. ej. Whisper + pyannote) | no disponibles | no disponibles | no disponible | no disponibles | no disponibles |

No se dispone de datos de rendimiento ni de especificaciones detalladas de terceros en la información proporcionada, por lo que la comparación cuantitativa no disponible.

## Limitaciones y advertencias

- La información publicada es muy escasa: no hay lista de idiomas, longitud de contexto, métricas de calidad ni descripción del entrenamiento, lo que impide validar el comportamiento del modelo en producción sin pruebas propias.
- El recuento de parámetros (0.9B) procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Al ser una cuantización de 4 bits, puede existir degradación de calidad respecto al modelo original en FP16/BF16; no se han publicado evaluaciones comparativas.
- Riesgo de alucinación y errores de transcripción inherente a modelos de reconocimiento automático de habla: no disponible, no se documentan tasas de error.
- La diarización puede confundir hablantes con timbres similares o en audio con solapamiento de voces; no hay datos publicados sobre su robustez.
- Restricción de plataforma: el paquete está preparado para MLX/Metal en macOS Apple Silicon; no es directamente utilizable en entornos CUDA ni en servidores Linux sin GPU Apple.
- La licencia Apache 2.0 se declara como heredada del repositorio original; conviene verificar el fichero `LICENSE` y la licencia del modelo base antes de uso comercial.
- La model card del repositorio es una página de empaquetado con llamadas a donaciones y no documenta detalles del modelo base; no se ha verificado la existencia de notas adicionales en el repositorio de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/MOSS-Transcribe-Diarize-0.9B-FP16-MLX-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Organización: https://www.amaimedia.com
- X/Twitter: https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones (Boosty): https://boosty.to/amaimediacom
- Donaciones (DonateX): https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- Donaciones (DonationAlerts): https://www.donationalerts.com/r/djbionicl
