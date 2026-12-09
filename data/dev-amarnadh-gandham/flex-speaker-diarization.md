# dev-amarnadh-gandham/flex-speaker-diarization

## Resumen

Flex-speaker-diarization es un pipeline de inferencia en Python que combina transcripción automática del habla con diarización de hablantes (identificación de quién habla en cada momento). Lo desarrolla el usuario independiente dev-amarnadh-gandham y se apoya en dos checkpoints preentrenados: Indic-Transcribe Flex de Bodhan AI / AI4Bharat para la transcripción y pyannote/speaker-diarization-community-1 para la segmentación por hablante. El repositorio empaqueta ambos pesos, su configuración de inferencia y el cargador Python, con un tamano total de aproximadamente 4,9 GB.

El modelo resuelve un problema concreto: producir transcripciones con etiquetas de hablante y marcas temporales a partir de un único fichero de audio, sin necesidad de orquestar manualmente dos modelos separados. La salida incluye segmentos con inicio, fin, etiqueta de hablante y texto, además de la transcripción completa y la duración del audio.

Es relevante para flujos de trabajo de reuniones, atención al cliente y análisis de conversaciones donde se necesita saber quién dijo qué. El pipeline acepta WAV, FLAC y MP3 de hasta 30 minutos, admite modos de salida nativo, mixto y romanizado de Flex, y puede ejecutarse en CPU o GPU. La licencia es "other", con términos heredados de los componentes upstream detallados en el fichero de avisos de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: modelo de ASR (Indic-Transcribe Flex) + modelo de diarización (pyannote Community-1) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada de hasta 30 minutos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (Flex soporta detección automática de idioma y modos native, mixed y romanized); lista concreta no disponible |
| Licencia | other (términos heredados de los componentes upstream) |
| Formato de pesos | safetensors (repo de 4,9 GB) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: compone dos sistemas preentrenados. Por un lado, Indic-Transcribe Flex (Bodhan AI / AI4Bharat) actúa como motor de reconocimiento automático del habla, con soporte para salida nativa, mixta y romanizada y detección automática de idioma. Por otro, pyannote/speaker-diarization-community-1 realiza la segmentación por hablante sobre el audio original. El pipeline identifica los turnos de habla en la grabación y transcribe cada turno con Flex, de modo que la diarización se resuelve antes de la transcripción y no al revés.

El cargador (clase `SpeakerTranscriber`) orquesta ambos componentes, permite fijar el número de hablantes o estimarlo automáticamente, y admite ejecución en GPU mediante `diarization_device="cuda"`. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, técnicas de alineación forzada ni procesos de RLHF o DPO, ya que se trata de un ensamblado de checkpoints existentes. Tampoco se especifica la innovación técnica interna de cada componente más allá de lo indicado.

## Capacidades

- Transcripción automática del habla con etiquetas de hablante (`SPEAKER_00`, `SPEAKER_01`, etc.) y marcas temporales en segundos.
- Diarización de hablantes con estimación automática del número de participantes o fijación manual mediante `num_speakers`.
- Detección automática de idioma y modos de salida `native`, `mixed` y `romanized` heredados de Flex.
- Procesamiento de ficheros WAV, FLAC y MP3 de hasta 30 minutos.
- Tolerancia a pausas de hasta un segundo entre turnos consecutivos del mismo hablante.
- Ejecución offline una vez descargado el bundle e instaladas las dependencias.
- Ejecución en CPU o GPU (CUDA para PyTorch/torchaudio y para pyannote).
- Endpoint de inferencia dedicado mediante un handler personalizado que acepta JSON con audio en base64 y parámetros `lang`, `mode` y `num_speakers`.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Actas de reuniones: transcribir una reunión de hasta 30 minutos y obtener segmentos etiquetados por hablante con marcas temporales, lo que permite generar resúmenes atribuidos a cada participante y revisar intervenciones concretas por segundo.
- Atención al cliente: procesar grabaciones de llamadas para separar agente y cliente, analizar tiempos de respuesta y auditar el cumplimiento de guiones sin necesidad de anotación manual.
- Investigación cualitativa: transcribir entrevistas semiestructuradas con dos o más informantes, manteniendo la atribución de cada respuesta para el análisis temático posterior.
- Subtitulado y accesibilidad: generar transcripciones con identificación de interlocutor para vídeos de formación, pódcast o material educativo, usando el handler de endpoint para integrarlo en un pipeline de publicación.
- Análisis de conversaciones multilingües: aprovechar la detección automática de idioma y el modo romanizado de Flex para transcribir conversaciones con mezcla de lenguas, habituales en contextos de India y diáspora.
- Moderación y cumplimiento: revisar grabaciones de centros de llamadas para detectar intervenciones superpuestas o incidencias, apoyándose en la diarización previa a la transcripción.
- Integración en backend propio: desplegar el handler como endpoint dedicado que recibe audio en base64 y devuelve `text`, `duration` y `segments`, facilitando su consumo desde aplicaciones web o servicios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El bundle completo ocupa aproximadamente 4,9 GB, por lo que se necesita al menos ese espacio en disco más el de dependencias (PyTorch, torchaudio, pyannote).
- VRAM estimada para inferencia: no disponible de forma explícita; el tamano del repo sugiere que la carga en GPU requiere varios GB, pero no se detalla.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que Flex usa CUDA automáticamente cuando está disponible y que pyannote puede ejecutarse en GPU pasando `diarization_device="cuda"`.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: inferencia local mediante el cargador Python incluido, endpoint dedicado de Hugging Face con el handler personalizado, y demo ZeroGPU privada para ficheros de hasta tres minutos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flex-speaker-diarization | Pipeline ASR + diarización | Hasta 30 min de audio | Multilingüe (detección automática) | other | Hugging Face, 0 descargas |
| pyannote/speaker-diarization-community-1 | Diarización sola | no disponible | no disponible | no disponible | Hugging Face |
| bodhan-ai/indic-transcribe-flex | ASR solo | no disponible | Multilingüe (native, mixed, romanized) | no disponible | Hugging Face |
| Whisper (variantes) | ASR solo, sin diarización nativa | Ventanas de 30 s | Multilingüe | MIT / Apache según variante | Amplia |

La ventaja diferencial de este pipeline frente a usar Whisper o Flex por separado es la atribución de hablante integrada; frente a pyannote aislado, añade la transcripción. No se dispone de datos de rendimiento comparativo para cuantificar la diferencia.

## Limitaciones y advertencias

- El habla superpuesta (varias personas hablando a la vez) puede reducir la precisión de la transcripción, según advierte el propio autor.
- La estimación automática del número de hablantes puede fallar en grabaciones con ruido, voces similares o participantes que intervienen muy poco.
- Las etiquetas de hablante están acotadas a cada grabación; no se mantiene una identidad de hablante entre ficheros distintos.
- El límite de 30 minutos por fichero obliga a trocear grabaciones más largas, con el riesgo de cortar turnos y perder coherencia entre fragmentos.
- La licencia "other" exige revisar los términos de los componentes upstream (Flex y pyannote) antes de un uso comercial; no se garantiza disponibilidad para producción sin esa comprobación.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se documentan sesgos específicos ni cobertura idiomática detallada, lo que dificulta evaluar su idoneidad para idiomas distintos de los cubiertos por Flex.
- El modelo tiene 0 descargas y 0 likes, sin validación comunitaria ni benchmarks publicados; conviene tratarlo como experimental.
- La demo ZeroGPU está limitada a tres minutos y es privada, por lo que no sirve como validación a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev-amarnadh-gandham/flex-speaker-diarization
- Demo ZeroGPU: https://huggingface.co/spaces/dev-amarnadh-gandham/flex-speaker-diarization-demo
- Modelo base de ASR: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Modelo base de diarización: https://huggingface.co/pyannote/speaker-diarization-community-1
- Guía de handlers personalizados para Inference Endpoints: https://huggingface.co/docs/inference-endpoints/guides/custom_handler
