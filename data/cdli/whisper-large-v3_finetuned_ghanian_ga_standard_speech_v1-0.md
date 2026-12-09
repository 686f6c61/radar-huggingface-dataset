# cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v1.0

## Resumen

Whisper large-v3 fine-tuneado para reconocimiento automático de habla (ASR) del ga, una lengua kwa hablada en el sureste de Ghana (y zonas limítrofes de Togo), dentro del esfuerzo del proyecto CDLI por cubrir lenguas infrarepresentadas en los sistemas ASR comerciales. El modelo parte de `openai/whisper-large-v3` y ha sido ajustado sobre el corpus `cdli/ghanian_ga_standard_speech_v1.0`, un conjunto de habla estándar (no patológica) en ga.

La arquitectura es la de Whisper large-v3: transformer encoder-decoder de tipo seq2seq con 1.543.490.560 parámetros, entrada de audio a 16 kHz procesada como espectrograma log-Mel de 128 canales y ventana de contexto de 30 segundos por segmento. Se ajustaron todos los parámetros (encoder, decoder y proyección de salida) con SpecAugment activado.

La relevancia es doble: por un lado, ofrece un WER estándar a nivel de corpus de 0,16 sobre el split de test (2.025 ejemplos, 22 hablantes), una cifra notable para una lengua de bajos recursos; por otro, documenta un enfoque reproducible (decodificación con el ajuste de idioma `yo`, el más cercano a ga entre los soportados por Whisper) que otros equipos pueden replicar para lenguas sin cobertura nativa en Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en fp32/fp16) |
| Idiomas soportados | ga (ga de Ghana), con decodificacion forzada a `language=yo` |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Whisper large-v3 es un transformer encoder-decoder entrenado originalmente por OpenAI sobre 680.000 horas de audio supervisado débilmente y 5 millones de horas de audio sin supervisión, con 32 capas de encoder y 32 de decoder, dimensión oculta 1280 y 20 cabezas de atención. Este fine-tune mantiene esa arquitectura y ajusta la totalidad de los pesos sobre el split de entrenamiento de `cdli/ghanian_ga_standard_speech_v1.0`, usando el split de desarrollo para seleccionar el mejor checkpoint. Se activa SpecAugment durante el ajuste fino.

La innovación práctica no está en la arquitectura sino en el procedimiento: como Whisper no incluye ga entre sus 99 idiomas, el modelo se decodifica forzando el token de idioma `yo` (yoruba), la lengua soportada más cercana tipológicamente. Esto evita que el modelo derive hacia un idioma equivocado y es un truco reutilizable para otras lenguas kwa o del golfo de Guinea. La evaluación se hizo con búsqueda greedy (`num_beams=1`, `do_sample=False`), `task=transcribe` y normalización `BasicTextNormalizer`, excluyendo utterances de más de 30 segundos.

## Capacidades

- Transcripción de voz a texto en ga estándar (habla no patológica), con salida en ortografía ga.
- Reconocimiento robusto a variación entre hablantes: el test cubre 22 hablantes con WER por hablante entre 0,07 y 0,24.
- Manejo de utterances cortas y medias (hasta 30 segundos); las más largas quedan fuera del alcance nativo.
- Decodificación greedy determinista, adecuada para pipelines de transcripción por lotes.
- No soporta tool calling, function calling ni razonamiento multi-step: es un modelo puramente ASR.
- No tiene modo thinking, visión ni audio más allá de la transcripción.
- Capacidad multilingüe limitada al ga en la práctica; el token `yo` se usa solo como ancla de decodificación, no como capacidad real de traducción.

## Casos de uso

- Subtitulado y transcripción de archivos de audio en ga para medios locales o radios comunitarias: el modelo procesa segmentos de hasta 30 segundos y permite generar subtítulos con un WER de 0,16, suficiente para revisión humana posterior.
- Digitalización de entrevistas orales y patrimonio inmaterial en comunidades ga: transcripción por lotes con decodificación greedy, sin necesidad de GPU de gama alta.
- Atención ciudadana y servicios públicos en Ghana: transcripción de llamadas o mensajes de voz en ga para su enrutamiento o análisis, usando el modelo como primer paso de un pipeline ASR + NLP.
- Investigación lingüística y documentación de la lengua ga: generación de transcripciones alineadas con audio para corpus anotados, con la ventaja de que el modelo está entrenado sobre habla estándar y no patológica.
- Accesibilidad: conversión de voz a texto para personas con dificultades motoras que hablen ga, integrándolo en interfaces de dictado.
- Evaluación comparativa de ASR de bajos recursos: sirve como baseline reproducible (mismo split, mismas métricas, decodificación documentada) para medir mejoras de otros fine-tunes sobre ga.
- Preprocesado para sistemas de diálogo por voz en ga: transcripción previa a un módulo de intención, aprovechando que el modelo es determinista y de latencia predecible.

## Benchmarks y rendimiento

Evaluación sobre el split `test` de `cdli/ghanian_ga_standard_speech_v1.0`: 2.025 ejemplos, 22 hablantes, utterances de hasta 30 segundos, `language=yo`, `task=transcribe`, greedy.

| Modelo | WER estándar (corpus) | WER medio por utterance |
|---|---|---|
| Este modelo | 0,16 | 0,16 |

Desglose por hablante (WER medio por utterance):

| speaker_id | n_utterances | Avg WER |
|---|---|---|
| 496 | 107 | 0,12 |
| 520 | 82 | 0,20 |
| 531 | 95 | 0,14 |
| 533 | 115 | 0,16 |
| 538 | 66 | 0,12 |
| 541 | 133 | 0,21 |
| 545 | 47 | 0,15 |
| 546 | 93 | 0,17 |
| 562 | 107 | 0,14 |
| 579 | 114 | 0,24 |
| 587 | 86 | 0,13 |
| 602 | 115 | 0,12 |
| 622 | 40 | 0,11 |
| 625 | 63 | 0,11 |
| 644 | 133 | 0,16 |
| 651 | 64 | 0,11 |
| 666 | 73 | 0,19 |
| 675 | 105 | 0,20 |
| 693 | 106 | 0,24 |
| 707 | 124 | 0,07 |
| 736 | 111 | 0,15 |
| 780 | 46 | 0,20 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,2 GB en fp16 (1.543 M de parámetros × 2 bytes más activaciones y buffers de audio); ~3,1 GB en int8; ~1,6 GB en int4 si se convierte a GGUF.
- GPU recomendadas: A100 o H100 para transcripción masiva por lotes con mayor throughput; RTX 4090, RTX 3090 o L4 para producción en un solo nodo; RTX 3060 de 12 GB o superior para desarrollo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 8 GB conviene cuantizar a int8.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), vLLM no aplica (no es LLM), TGI no soporta ASR de forma nativa, faster-whisper y whisper.cpp/llama.cpp con conversión a GGML/GGUF, y Ollama no lo soporta de forma estándar.
- Latencia y throughput: no disponibles en la información proporcionada; con greedy y `num_beams=1` la latencia es la mínima posible para Whisper large-v3, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER en ga | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Whisper large-v3 fine-tune ga) | 1.543 M | 30 s de audio | 0,16 (corpus) | cc-by-sa-4.0 | Hugging Face, 36 descargas |
| openai/whisper-large-v3 (base) | 1.543 M | 30 s de audio | no disponible para ga (no cubre el idioma) | MIT | Hugging Face, ampliamente usado |
| whisper-small | 244 M | 30 s de audio | no disponible para ga | MIT | Hugging Face |

No se conocen otros fine-tunes públicos de Whisper para ga en la información disponible, por lo que la comparación con alternativas específicas para esta lengua queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo con habla estándar (no patológica); el rendimiento puede degradarse con habla con alteraciones o con ruido de fondo intenso.
- El WER de 0,16 implica que aproximadamente una de cada seis palabras se transcribe mal: no es apto para transcripción sin revisión en contextos legales o médicos.
- El modelo se decodifica forzando `language=yo`; si se usa con otro token de idioma, los resultados pueden degradarse de forma impredecible.
- Sesgo de dominio y de hablantes: el test tiene 22 hablantes y procede de un único corpus; la generalización a otras variedades de ga o a hablantes fuera del corpus no está medida.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio ininteligible: puede generar texto plausible no presente en el audio.
- Limitación de contexto: utterances de más de 30 segundos deben segmentarse manualmente antes de la inferencia.
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- Solo disponible en safetensors; no se publican versiones GGUF ni cuantizadas, por lo que la conversión corre a cargo del usuario.
- Uso de 36 descargas y 0 likes: ecosistema muy pequeño, sin validación independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cdli/whisper-large-v3_finetuned_ghanian_ga_standard_speech_v1.0
- Dataset de fine-tune: https://huggingface.co/datasets/cdli/ghanian_ga_standard_speech_v1.0
- Página de CDLI en Hugging Face: https://huggingface.co/cdli
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Web del proyecto CDLI: https://cdli.earth/
