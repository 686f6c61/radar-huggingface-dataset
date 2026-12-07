# ghostwriter-app/parakeet-tdt-0.6b-v2-gguf

## Resumen

Parakeet TDT 0.6B V2 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado originalmente por NVIDIA, aquí distribuido como conversión a formato GGUF por el usuario ghostwriter-app para su uso con la librería transcribe.cpp. Se trata de un modelo de 617,8 millones de parámetros basado en la arquitectura FastConformer con decodificador transducer TDT (Token-and-Duration Transducer), diseñado para transcripción offline de audio de alta calidad con puntuación, mayúsculas y marcas de tiempo a nivel de token.

El modelo resuelve el problema de la transcripción de voz a texto precisa y eficiente en inglés, operando sobre audio WAV mono a 16 kHz y produciendo transcripciones con timestamps opcionales. Su relevancia actual radica en que la conversión GGUF permite ejecutar el modelo en hardware de consumo mediante transcribe.cpp, con cuantizaciones que van desde 475 MB (Q4_K_M) hasta 2,47 GB (F32), manteniendo una tasa de error de palabra (WER) muy baja (1,68% en F32, 1,72% en Q4_K_M sobre LibriSpeech test-clean).

La arquitectura FastConformer-TDT emplea atención completa, lo que permite transcribir segmentos de audio de hasta 24 minutos en una sola pasada. El modelo no es de streaming, no soporta multilingüe (solo inglés) y no incluye detección de idioma ni traducción. Para capacidades multilingües, el autor remite a la versión v3 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT/RNNT (decoder transducer) |
| Parametros totales | 617.869.958 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de hasta 24 minutos en una sola pasada |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF |
| Libreria | transcribe.cpp |
| Tarea | automatic-speech-recognition |
| Entrada | WAV mono 16 kHz |
| Timestamps | a nivel de token |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |
| Tamano del repo | 6.1 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer en su variante XL, un encoder Conformer optimizado para eficiencia computacional en tareas de ASR, combinado con un decodificador transducer TDT (Token-and-Duration Transducer). El decodificador TDT predice conjuntamente tokens y duraciones, lo que mejora la eficiencia del decodificado frente a los transductores RNNT clásicos. El encoder utiliza atención completa, lo que habilita la transcripción de segmentos largos de audio (hasta 24 minutos) en una única pasada sin necesidad de fragmentación.

La decodificación es greedy transducer sin modelo de lenguaje externo. Según la model card, el modelo fue entrenado con datos que le permiten manejar con robustez números hablados y transcripción de letras de canciones, además de generar puntuación y mayúsculas automáticamente. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset. La conversión GGUF fue validada contra la referencia NeMo en el commit bf0d0b7 de transcribe.cpp, con el modelo base fijado en el commit 1b149a3 (fechado el 2026-04-15).

## Capacidades

- Transcripción de voz a texto en inglés con alta precisión (WER de 1,68% en LibriSpeech test-clean con F32).
- Generación automática de puntuación y mayúsculas en la transcripción.
- Predicción de marcas de tiempo a nivel de token (timestamps opcionales).
- Manejo robusto de números hablados y transcripción de letras de canciones.
- Procesamiento de segmentos de audio de hasta 24 minutos en una sola pasada.
- Decodificación greedy transducer sin modelo de lenguaje externo.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No soporta streaming (procesamiento offline).
- No incluye detección de idioma ni traducción.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar grabaciones de hasta 24 minutos en una sola pasada, generando transcripciones con puntuación, mayúsculas y timestamps que facilitan la revisión y la búsqueda dentro del texto.
- Subtitulado de vídeo y audio: gracias a los timestamps a nivel de token, se pueden generar subtítulos sincronizados para contenido en inglés, integrándose en pipelines de postproducción.
- Archivado y búsqueda de contenido audio: transcripción de grandes volúmenes de audio (podcasts, entrevistas, clases) para hacerlos indexables y buscables, con la ventaja de ejecutarse en hardware de consumo gracias a las cuantizaciones pequeñas (475 MB en Q4_K_M).
- Asistentes de voz y notas de voz: integración en aplicaciones de toma de notas que convierten dictados en inglés en texto con formato, ejecutándose localmente en CPU o GPU de consumo mediante transcribe.cpp.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido en inglés, con despliegue local que evita enviar audio a servicios en la nube.
- Análisis de llamadas y atención al cliente: transcripción de grabaciones de llamadas en inglés para su posterior análisis de calidad, con timestamps que permiten localizar momentos concretos de la conversación.
- Investigación en ASR: uso como modelo de referencia o base para experimentos de reconocimiento del habla, con la ventaja de disponer de cuantizaciones validadas numéricamente contra la referencia NeMo.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean (%) | 1,68 | 1,68 | 1,69 | 1,70 | 1,70 | 1,72 |
| WER FLEURS en (%) | no disponible | no disponible | 4,11 | no disponible | no disponible | no disponible |

| Métrica de velocidad (RTF) | CPU | Metal | Vulkan |
|---|---|---|---|
| Apple M4 Max | 37,72 | 224,12 | no disponible |
| AMD Ryzen 4750U | 14,27 | no disponible | 27,44 |

Notas: el WER de LibriSpeech test-clean se midió sobre las 2.620 utterances completas, batch size 1, sin timestamps. El baseline F32 es 1,68% y el dato autodeclarado por NVIDIA en el mismo split es 1,69%, por lo que las conversiones F32 y Q8_0 coinciden con la referencia dentro del redondeo. El modelo original reporta un RTFx de 3380 en el leaderboard HF-Open-ASR con batch size 128.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead. F32: ~2,47 GB; F16: ~1,24 GB; Q8_0: ~730 MB; Q4_K_M: ~475 MB.
- GPU recomendadas: cualquier GPU con suficiente memoria para la cuantización elegida; el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en todas las cuantizaciones (Q4_K_M en 475 MB cabe en cualquier GPU con 2 GB o más).
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake), con soporte de CPU, Metal (Apple) y Vulkan.
- Latencia y throughput: RTF de 37,72 en CPU y 224,12 en Metal sobre Apple M4 Max; RTF de 14,27 en CPU y 27,44 en Vulkan sobre AMD Ryzen 4750U. El modelo original reporta RTFx de 3380 en HF-Open-ASR con batch size 128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v2 (este) | 617,9 M | hasta 24 min | en | 1,68% (F32) | CC-BY-4.0 | GGUF |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible | no disponible | 25 idiomas europeos | no disponible | no disponible | no disponible |
| Whisper large-v3 | no disponible | 30 s por ventana | multilingüe | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos con otros modelos en la información proporcionada. La comparativa con Whisper large-v3 se incluye como referencia de categoría, pero sus cifras no están disponibles en la información facilitada.

## Limitaciones y advertencias

- Solo soporta inglés: no es multilingüe y no incluye detección de idioma ni traducción. Para otros idiomas, el autor remite a parakeet-tdt-0.6b-v3.
- No es un modelo de streaming: el procesamiento es offline, no apto para transcripción en tiempo real continua.
- Requiere audio de entrada en WAV mono a 16 kHz; es necesario convertir otros formatos previamente con herramientas como ffmpeg.
- Riesgo de alucinación inherente a los modelos ASR: puede generar texto incorrecto en audio con ruido, acentos no estándar o solapamiento de hablantes.
- Sesgos conocidos: no se detallan en la información disponible, pero al ser un modelo entrenado principalmente con datos en inglés, puede tener peor rendimiento con acentos no nativos o variantes dialectales.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- La conversión GGUF está vinculada a un commit concreto del modelo base (1b149a3) y validada contra un commit concreto de transcribe.cpp (bf0d0b7); cambios futuros en cualquiera de los dos pueden afectar la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopción y validación por la comunidad es aún incipiente.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso, al ser un modelo ASR y no un LLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/parakeet-tdt-0.6b-v2-gguf
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Modelo multilingüe v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-tdt-0.6b-v2.md
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2/commit/1b149a3
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/bf0d0b7
- Demo del modelo original: https://huggingface.co/spaces/nvidia/parakeet-tdt-0.6b-v2
- Documentación NeMo ASR: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper arXiv:2406.00899: https://arxiv.org/abs/2406.00899
- Paper arXiv:2410.01036: https://arxiv.org/abs/2410.01036
- Paper arXiv:2505.13404: https://arxiv.org/abs/2505.13404
