# BananaPeelLabs/peel-listen-1

## Resumen

Peel Listen 1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por BananaPeelLabs, pensado para ejecutarse íntegramente en dispositivo (on-device) sin GPU. Se trata de un ajuste fino de SpeedASR-v1-65M, con arquitectura zipformer-transducer y 65 millones de parámetros, distribuido en formato ONNX para el runtime sherpa-onnx. Su versión más pequeña ocupa 46 MB de descarga y la variante mayor 71 MB.

El modelo resuelve la transcripción de voz en inglés en entornos con recursos muy limitados: asistentes de voz domésticos, aplicaciones de escritorio y dispositivos embebidos. Según la model card, la versión de 71 MB promedia un 93,5 % de precisión en las siete pruebas públicas en inglés del Open ASR Leaderboard, por encima de Whisper large-v3 (92,2 %) con una huella 67 veces menor. La versión de 46 MB alcanza un 93,2 %.

Su relevancia actual radica en la combinación de tamaño, precisión y robustez frente al ruido: declara un 81,9 % de precisión en comandos de voz con ruido, frente al 71,4 % del siguiente mejor de los seis modelos pequeños evaluados por el autor. El modelo fue creado para el asistente de voz doméstico Peel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer-transducer (sherpa-onnx) |
| Parametros totales | 65 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; procesa audio de cualquier duración según la model card) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; variantes de 46 MB y 71 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Peel Listen 1 emplea una arquitectura zipformer-transducer, una variante de transformer con encoder eficiente orientada a reconocimiento de voz, implementada sobre el runtime sherpa-onnx. Cuenta con 65 millones de parámetros y se distribuye como modelo ONNX listo para inferencia en CPU. Es un ajuste fino del modelo SpeedASR-v1-65M de SpeedAudio261119.

Los datos de entrenamiento citados en la model card incluyen los conjuntos LoquaciousSet (speechbrain), LibriSpeech ASR (OpenSLR), AMI (edinburghcstr), NOTSOFAR (Microsoft), LJ Speech (keithito), MASSIVE (AmazonScience) y oasst1 (OpenAssistant). La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales más allá de la propia arquitectura zipformer-transducer y su empaquetado ONNX para ejecución local.

## Capacidades

- Transcripción de voz en inglés a texto (speech-to-text) en tiempo real o por lotes.
- Ejecución on-device en CPU sin GPU, con inferencia offline tras la primera descarga.
- Reconocimiento robusto en entornos ruidosos (comandos de voz con ruido: 81,9 % de precisión según el autor).
- Soporte de transcripción desde micrófono en streaming, con aparición de palabras mientras se habla y cierre de frase al pausar.
- Personalización de vocabulario mediante la opción `words` para nombres propios y términos técnicos (por ejemplo "Bob Seger", "Kubernetes").
- Control del formato numérico: `digits=False` escribe números en palabras ("fifty three") en lugar de cifras ("53").
- Entrada desde archivo (WAV, MP3, FLAC, OGG; M4A con ffmpeg), bytes o arrays NumPy con tasa de muestreo configurable (por defecto 16.000 muestras por segundo).
- No soporta otros idiomas distintos del inglés.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de salida.

## Casos de uso

- Asistente de voz doméstico: el modelo permite capturar comandos en inglés ("Set alarm for seven a.m.") en local, sin conexión ni GPU, integrándose en un asistente tipo Peel con latencia de unos 0,2 segundos para grabaciones de 10 segundos en un PC de escritorio.
- Dictado en aplicaciones de escritorio: gracias a la transcripción en streaming desde micrófono y al cierre de frase por pausa, se puede integrar en editores de texto o herramientas de notas para dictado offline.
- Subtitulado y transcripción por lotes: soporta archivos WAV, MP3, FLAC y OGG (y M4A con ffmpeg), lo que permite procesar grabaciones de reuniones o entrevistas en equipos convencionales.
- Comandos de voz en entornos ruidosos: su precisión declarada del 81,9 % en comandos con ruido lo hace adecuado para dispositivos de hogar o automoción con ruido de fondo.
- Aplicaciones móviles y embebidas: la versión de 46 MB y la ejecución en CPU sin GPU permiten desplegar ASR en dispositivos con memoria y cómputo restringidos.
- Personalización de vocabulario técnico: la opción `words` permite mejorar la transcripción de nombres propios, marcas o términos de dominio (por ejemplo, "Kubernetes") en pipelines de captura de notas o atención al cliente.
- Procesado de audio en pipelines Python: la API `PeelListen` acepta rutas, bytes o arrays NumPy de cualquier duración, facilitando su integración en scripts de análisis o preprocesado de datos.

## Benchmarks y rendimiento

La model card no presenta una tabla detallada de benchmarks por tarea, pero sí cifras agregadas en las siete pruebas públicas en inglés del Open ASR Leaderboard y en una prueba propia de comandos con ruido. Los datos disponibles son:

| Modelo | Tamano de descarga | Precisión media (7 pruebas públicas EN) | Precisión en comandos con ruido |
|---|---|---|---|
| Peel Listen 1 (71 MB) | 71 MB | 93,5 % | no disponible |
| Peel Listen 1 (46 MB) | 46 MB | 93,2 % | 81,9 % |
| SpeedASR | 77 MB | 93,1 % | no disponible |
| Whisper large-v3 | 3,1 GB | 92,2 % | no disponible |
| Canary | 3,9 GB | 92,1 % | no disponible |
| VibeVoice ASR | 16,7 GB | 91,8 % | no disponible |
| Whisper turbo | 1,6 GB | 91,6 % | no disponible |
| TinyASR (Telegram) | 32 MB | 85,3 % | no disponible |
| Parakeet 110M | 136 MB | no disponible | no disponible |
| Whisper small | 376 MB | no disponible | no disponible |

Según el autor, el siguiente mejor modelo pequeño en la prueba de comandos con ruido (de seis modelos evaluados) alcanza un 71,4 % de precisión. El listado del Open ASR Leaderboard incluye 59 modelos abiertos; todos los que superan a Peel Listen 1 requieren descargas de 156 MB o más. No se proporcionan resultados individuales de MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en un procesador convencional sin tarjeta gráfica.
- Memoria: la descarga del modelo es de 46 MB (versión pequeña) o 71 MB (versión mayor); el espacio en disco y RAM necesarios son del orden de decenas de megabytes, aunque no se publican cifras exactas de pico de memoria.
- GPU: no requiere GPU; no se documentan requisitos ni rendimiento en A100, H100 o RTX 4090.
- Latencia: según la model card, una grabación de 10 segundos tarda aproximadamente 0,2 segundos en un PC de escritorio.
- Throughput: no disponible.
- Despliegue: runtime sherpa-onnx con Python (`pip install sherpa-onnx soundfile numpy huggingface_hub`); no se documentan opciones para vLLM, llama.cpp, Ollama o TGI, que no aplican a este formato.
- Demo en navegador: descarga 61 MB la primera vez y después se ejecuta en el equipo del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano descarga | Precisión media (7 pruebas EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Peel Listen 1 | 65 M | 46-71 MB | 93,2-93,5 % | Apache 2.0 | ONNX / sherpa-onnx |
| SpeedASR-v1-65M | 65 M | 77 MB | 93,1 % | no disponible | Hugging Face |
| TinyASR (Telegram) | no disponible | 32 MB | 85,3 % | no disponible | no disponible |
| Parakeet 110M | 110 M | 136 MB | no disponible | no disponible | no disponible |
| Whisper large-v3 | no disponible | 3,1 GB | 92,2 % | no disponible en esta ficha | ampliamente disponible |
| Canary | no disponible | 3,9 GB | 92,1 % | no disponible | ampliamente disponible |

Frente a modelos del mismo orden de magnitud, Peel Listen 1 supera a SpeedASR-v1-65M en precisión media (93,5 % frente a 93,1 % con la versión de 71 MB) y reduce el tamaño de descarga; también supera en precisión a TinyASR (85,3 %) y Parakeet 110M en la muestra específica de ruido revisada. Frente a modelos mucho mayores como Whisper large-v3 o Canary, mantiene una precisión superior con una huella entre 44 y 67 veces menor, aunque carece de soporte multilingüe.

## Limitaciones y advertencias

- Solo soporta inglés; no está diseñado para otros idiomas.
- Puede cometer errores de transcripción: la propia model card muestra el caso de una grabación con dos voces superpuestas en la que transcribe ambas ("And what a coat sir. Set alarm for 7 am.").
- La robustez frente al ruido es declarada por el autor (81,9 % en comandos con ruido) y no se ha verificado de forma independiente en esta ficha.
- El modelo está pensado para reconocimiento del habla (transcripción literal de audio), no para generar respuestas ni mantener diálogos; no es un modelo de lenguaje generativo.
- No se documentan medidas de mitigación de sesgos lingüísticos; al estar entrenado con datasets públicos mayoritariamente de inglés estadounidense y de lectura, puede presentar sesgos de acento y dominio.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; conviene revisar las licencias de los datasets de origen si se redistribuyen derivados.
- El repositorio ocupa 0,1 GB y la API propone dos variantes de tamaño (46 MB y 71 MB); no se documenta el modo de cuantización de cada una.
- La primera ejecución descarga el modelo de internet; las posteriores funcionan sin conexión.

## Enlaces

- Hugging Face: https://huggingface.co/BananaPeelLabs/peel-listen-1
- Demo en el navegador (Space): https://huggingface.co/spaces/BananaPeelLabs/peel-listen-1
- Documentación: https://peel.bot/docs/models/listen-1
- Modelo base: https://huggingface.co/SpeedAudio261119/SpeedASR-v1-65M
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Descarga de ffmpeg: https://ffmpeg.org/download.html
- Foro de comunidad: https://huggingface.co/BananaPeelLabs/peel-listen-1/discussions
