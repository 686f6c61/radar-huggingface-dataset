# dots-studio/dots.scribe-fp8

## Resumen

dots.scribe-fp8 es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes, desarrollado por dots-studio como un fine-tuning del modelo Qwen/Qwen3-Omni-30B-A3B-Instruct. Su objetivo principal es resolver el problema de la "fiesta cocktail": transcribir conversaciones con múltiples hablantes que se solapan, identificando quién habló, cuándo y qué dijo en un único objeto JSON validado. Está disponible en precisión FP8 y licencia Apache 2.0.

El modelo se apoya en la arquitectura MoE del Thinker de Qwen3-Omni (30B parámetros totales, ~3B activos) e introduce una técnica propia denominada TM2S (anclas temporales en segundos en texto plano dentro del span de tokens de audio) para lograr referencias temporales densas en ventanas largas. Destaca por su alta recall en detección de solapamiento: 91,90 % en el benchmark ciego CHiME-8 NOTSOFAR-1 y 84,57 % en seis splits de reuniones bilingües, con un DER de 5,43 % y 6,28 % respectivamente.

Es relevante ahora porque los modelos ASR end-to-end habituales tienden a descartar o fusionar el cross-talk; dots.scribe lo modela explícitamente como segmentos solapados en el tiempo, sin ventanas deslizantes ni diarizadores externos, y ofrece exportadores integrados a RTTM, SRT y VTT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen3-Omni MoE Thinker (transformer multimodal audio-texto) |
| Parametros totales | 31.719.205.488 (~31,7 B) |
| Parametros activos | ~3 B (según nomenclatura 30B-A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint publicado); BF16 disponible en checkpoint separado |
| Idiomas soportados | Chino (zh), inglés (en); la model card menciona además cantonés y code-switching en la evaluación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM) |

## Arquitectura y entrenamiento

dots.scribe se construye como un fine-tuning sobre Qwen/Qwen3-Omni-30B-A3B-Instruct, un modelo Mixture-of-Experts multimodal con unos 31,7 B de parámetros totales y aproximadamente 3 B activos por token. La innovación técnica propia es TM2S (temporal grounding): inserta anclas de tiempo en segundos en texto plano dentro del span de tokens de audio, lo que permite obtener referencias temporales densas en ventanas de audio largas sin recurrir a ventanas deslizantes.

El modelo se entrena específicamente para detección de solapamiento y diarización con atribución de hablante (speaker-attributed ASR), devolviendo un contrato JSON estricto `{speaker_count, segments[]}` con exportadores nativos a RTTM, SRT y VTT. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO. La evaluación se realiza end-to-end sin diarizadores externos sobre CHiME-8 NOTSOFAR-1 (160 sesiones ciegas de canal único) y seis splits de reuniones bilingües (AMI, AliMeeting, AISHELL-4; 2.359 grabaciones).

## Capacidades

- Reconocimiento automático del habla multihablante con diarización y atribución de hablante en una sola pasada.
- Detección explícita de habla solapada (overlapping speech) como segmentos separados con solapamiento temporal.
- Anclaje temporal denso mediante TM2S (anclas en segundos en texto plano).
- Salida estructurada en JSON validado (`{speaker_count, segments[]}`) con exportación integrada a RTTM, SRT y VTT.
- Soporte multilingüe en chino, inglés, cantonés y code-switching.
- Compatible con vLLM 0.32.0 para despliegue unificado de los checkpoints BF16 y FP8; backend alternativo en Transformers.
- Capacidad base multimodal heredada de Qwen3-Omni (texto y audio); la model card no detalla tool calling, function calling ni modo thinking para este fine-tuning.

## Casos de uso

- Actas de reuniones multiparte: transcribir reuniones de hasta 10+ minutos con varios participantes que se interrumpen, generando actas con marcas de tiempo y hablante en SRT o JSON. El modelo mantiene un DER de 6,28 % en los splits de reuniones bilingües.
- Subtitulado con identificación de hablante: exportar directamente a SRT/VTT con etiquetas de hablante y tiempos precisos, útil para medios y accesibilidad.
- Análisis de llamadas de atención al cliente: detectar solapamientos entre agente y cliente para medir interrupciones y calidad de la conversación, aprovechando la recall del 91,9 % en habla solapada.
- Sistemas de actas judiciales o médicas: transcripción con atribución de hablante en entornos con cross-talk, donde la identificación errónea de quién habla tiene consecuencias legales o clínicas.
- Investigación en diarización y ASR: benchmark reproducible sobre CHiME-8 NOTSOFAR-1, AMI, AliMeeting y AISHELL-4 con métricas SOR@0.6s, DER@0.25s y tcp@5s.
- Pipelines de análisis de audio en producción: servir con vLLM 0.32.0 en FP8 para reducir huella de memoria manteniendo el mismo launcher que BF16, integrándose en colas de procesamiento por lotes.
- Indexación y búsqueda de contenido audiovisual: generar transcripciones JSON con hablante y tiempos para alimentar motores de búsqueda o sistemas RAG sobre grabaciones.

## Benchmarks y rendimiento

| Benchmark | SOR@0.6s (↑) | DER@0.25s (↓) | tcp@5s (↓) |
|---|---|---|---|
| CHiME-8 NOTSOFAR-1 (ciego, canal único, 160 sesiones) | 91,90 % (otros: 19,6 %–85,4 %) | 5,43 % | 23,25 % |
| 6 splits de reuniones bilingües (AMI, AliMeeting, AISHELL-4; 2.359 clips) | 84,57 % (otros: 17,2 %–63,5 %) | 6,28 % | 14,62 % |

La model card advierte de que los resultados corresponden a la evaluación original y que el número de hablantes y las marcas de tiempo pueden variar según la precisión del checkpoint y el runtime. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que el modelo es específico de ASR y diarización.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,5 GB en FP8; se requiere al menos ~35 GB de VRAM para cargar el checkpoint completo en FP8, y aproximadamente el doble en BF16.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para FP8/BF16 con margen; en consumer GPU no cabe en una sola tarjeta de 24 GB (RTX 4090) sin cuantización adicional no publicada.
- Opciones de despliegue: vLLM 0.32.0 (launcher unificado para BF16 y FP8 con TM2S) y backend Transformers opcional. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con modelos concretos de ASR y diarización (por ejemplo, Whisper large-v3, Parakeet o pyannote). La model card únicamente indica que, en SOR@0.6s, los modelos competidores end-to-end se sitúan entre el 19,6 % y el 85,4 % en CHiME-8 NOTSOFAR-1 y entre el 17,2 % y el 63,5 % en los splits de reuniones, sin nombrarlos. No se dispone de datos de parámetros, contexto, licencia ni disponibilidad de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el número de hablantes y las marcas de tiempo pueden variar según la precisión del checkpoint (FP8 frente a BF16) y el runtime empleado.
- El soporte de idiomas documentado se centra en chino, inglés, cantonés y code-switching; el rendimiento en otros idiomas no está evaluado.
- No se especifica la longitud máxima de audio procesable ni la ventana de contexto del modelo.
- Riesgo de alucinación en segmentos con audio degradado o solapamiento extremo no cuantificado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones del modelo base Qwen3-Omni.
- El despliegue recomendado depende de vLLM 0.32.0; versiones distintas pueden no soportar TM2S.
- No se ha publicado informe técnico (marcado como "coming soon") ni detalles del dataset de entrenamiento.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/dots-studio/dots.scribe-fp8
- Hugging Face (BF16): https://huggingface.co/dots-studio/dots.scribe
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe
- GitHub: https://github.com/studio-dots-ai/dots.scribe
- Documentación de uso: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/USAGE.md
- Demo interactiva: https://studio-dots-ai.github.io/dots.scribe/
- Web de dots studio: https://studio.dots.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
