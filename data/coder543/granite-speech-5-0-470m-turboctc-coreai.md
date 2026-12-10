# coder543/granite-speech-5.0-470m-turboctc-coreai

## Resumen

Granite Speech 5.0 470M TurboCTC para Glade es una conversión del reconocedor de voz CTC multilingüe de IBM, publicada por el usuario coder543 para el runtime Core AI de Apple. El modelo original, ibm-granite/granite-speech-5.0-470m-turboctc, es un sistema de reconocimiento automático del habla (ASR) de 470 millones de parámetros que transcribe audio con puntuación y capitalización nativas en siete idiomas: inglés, francés, alemán, español, portugués, italiano y japonés.

La conversión no es un simple cambio de formato: los pesos se han cuantizado a int8 con activaciones en FP16 y se han empaquetado como assets `.aimodel` que se especializan para el dispositivo en el primer uso. El grafo no acepta audio en bruto, sino características log-mel y delta específicas del modelo junto con una máscara de validez, por lo que requiere un frontend anfitrión y un decodificador CTC con tokenizador.

Su relevancia práctica radica en que permite ejecutar ASR multilingüe de calidad en hardware Apple Silicon (Mac y iPhone) con aceleración en la Neural Engine, con velocidades medidas de hasta 466× RTFx en un M5 Max y un WER normalizado de Whisper del 2,43 % sobre el discurso de JFK de 18 minutos. La licencia Apache 2.0 del modelo original se mantiene en estos pesos convertidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder CTC con atención relativa en forma Fourier (modelo base); grafo Core AI convertido |
| Parametros totales | 470 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; capacidad en buckets de 3072 frames de entrada (50 frames/s, aprox. 60 s por petición) |
| Tipos de cuantizacion | int8 en pesos, FP16 en activaciones; proyecciones de salida de convolución y pesos de proyección de posición relativa retenidos en FP16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | assets `.aimodel` (Core AI); no safetensors ni GGUF |
| Tamano del repositorio | 2,1 GB |
| Payload en runtime | aprox. 510,6 MB |
| Requisitos de plataforma | Core AI sobre Apple Silicon físico, macOS 27 o iOS 27 |

## Arquitectura y entrenamiento

El modelo base es un reconocedor CTC (Connectionist Temporal Classification) de IBM con 470 millones de parámetros. La conversión emplea atención relativa en forma Fourier, que conserva todos los desplazamientos y frecuencias sin reducción de ventana de atención ni de contexto. Los pesos se cuantizan a int8 y las activaciones se mantienen en FP16; las proyecciones de salida de convolución y, cuando `preserve_relative` está activo en los metadatos, las proyecciones de posición relativa conservan pesos FP16.

El grafo procesa características log-mel y delta con una máscara de validez, con buckets de capacidad de 3072 frames a 50 frames por segundo, lo que equivale a unos 60 segundos por petición. Las grabaciones más largas deben dividirse en enunciados acotados sin descartar audio; el frontend de Glade realiza una planificación de chunks por límites de silencio. Los assets `.aimodel` no están precompilados (`.aimodelc`): la compilación y la colocación de ejecución dependen del sistema operativo y del dispositivo, con un coste de preparación observado de 95,9 s en un M3 MacBook Air y 105,6 s en un iPhone 15 Pro Max en el primer uso. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla multilingüe en inglés, francés, alemán, español, portugués, italiano y japonés.
- Puntuación y capitalización nativas en la salida, sin postprocesado externo.
- Decodificación CTC con colapso de tokens y tokenizador propio.
- Procesamiento por chunks con planificación en límites de silencio para grabaciones largas.
- Ejecución acelerada en la Neural Engine (ANE) de Apple Silicon, con cero intervalos de GPU del proceso objetivo en las capturas de archivo completo.
- Dos peticiones de encoder concurrentes permitidas en vuelo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y entrevistas en Mac: el modelo procesa grabaciones de 18 minutos en 2,35 s en un M5 Max (466,1× RTFx), incluyendo lectura de audio, planificación de chunks y limpieza, lo que permite transcripciones casi instantáneas en local.
- Subtitulado y actas multilingües: al cubrir siete idiomas con puntuación nativa, se puede usar para generar actas en español, francés o alemán sin pasar por un modelo de puntuación adicional.
- Dictado en aplicaciones iOS: con un payload de 510,6 MB y ejecución en ANE, encaja en apps de iPhone que necesitan transcripción offline sin enviar audio a la nube.
- Indexación y búsqueda de archivos de audio: la velocidad de 445,3× RTFx en un M3 permite transcribir archivos completos por lotes para construir índices de búsqueda sobre grabaciones históricas.
- Accesibilidad y subtítulos en tiempo real: la latencia de 0,128 s para un extracto de 20 segundos en un M3 MacBook Air hace viable la transcripción de baja latencia en aplicaciones de accesibilidad.
- Procesamiento de llamadas de atención al cliente: la planificación por límites de silencio y la decodificación CTC permiten segmentar conversaciones largas y transcribirlas por turnos sin perder audio.
- Investigación en ASR multilingüe: al ser Apache 2.0 y ejecutarse en hardware de consumo Apple, sirve como baseline reproducible para experimentos de cuantización y despliegue en dispositivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER normalizado Whisper (dispositivo, M3 / iPhone) | 54/2.220 (2,43 %) |
| WER normalizado Whisper (checkpoint FP32 original, Transformers 5.16.1) | 53/2.220 (2,39 %) |
| RTFx M3 MacBook Air, extracto de 20 s | 156,7× (0,128 s) |
| RTFx M3 MacBook Air, archivo completo 18 min 15 s | 445,3× (2,459 s) |
| RTFx iPhone 15 Pro Max, extracto de 20 s | 141,3× (0,142 s) |
| RTFx iPhone 15 Pro Max, archivo completo | 297,3× (3,684 s) |
| RTFx M5 Max, archivo completo (mediana de 3 pasadas) | 466,1× (2,350 s) |
| RTFx M5 Max, control con PCM precargado | 497,3× (2,202 s) |
| Preparación inicial M3 MacBook Air | 95,9 s (cacheada: 0,070 s) |
| Preparación inicial iPhone 15 Pro Max | 105,6 s (cacheada: 0,092 s) |
| Huella pico del proceso cliente | 862,3 MB (Mac) / 873,0 MB (iPhone) |

Las pruebas se realizaron con 21 chunks sin pérdida de hasta 60 segundos cada uno y dos peticiones de encoder concurrentes. En las capturas de archivo completo se registraron 21 predicciones en ANE y cero intervalos de GPU del proceso objetivo en cada dispositivo. Las comprobaciones sintéticas en siete idiomas conservan las palabras del FP32 en los siete casos; cinco transcripciones coinciden exactamente, mientras que difieren la puntuación en francés y la capitalización en alemán. No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon físico con Core AI sobre macOS 27 o iOS 27. No hay soporte para GPU NVIDIA, AMD ni CPU x86.
- Memoria: payload en runtime de aprox. 510,6 MB; huella pico del proceso cliente de 862,3 MB en Mac y 873,0 MB en iPhone, excluyendo asignaciones del driver/servicio ANE.
- Dispositivos validados: M3 MacBook Air de 16 GB, iPhone 15 Pro Max y MacBook Pro con M5 Max (18 núcleos de CPU, 40 de GPU, 64 GB) en modo High Power.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) porque el formato `.aimodel` es específico de Core AI.
- Despliegue: runtime Glade con CLI Release; los assets se especializan en el primer uso y la compilación depende del sistema operativo y del dispositivo.
- Latencia y throughput: 445,3× RTFx en M3 MacBook Air y 466,1× RTFx en M5 Max para audio de 18 minutos; 141,3× en iPhone 15 Pro Max.
- Almacenamiento: snapshot del Hub de 2,1 GB; conviene verificar los checksums proporcionados por el Hub tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / plataforma | Licencia | WER / rendimiento |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC (Core AI, esta ficha) | 470 M | 7 | `.aimodel`, Apple Silicon | Apache 2.0 | 2,43 % WER; hasta 466× RTFx en M5 Max |
| ibm-granite/granite-speech-5.0-470m-turboctc (original) | 470 M | 7 | Transformers FP32 | Apache 2.0 | 2,39 % WER en los mismos chunks; sin aceleración ANE |
| Whisper large-v3 | 1.550 M | ~99 | Safetensors, GGUF, múltiples runtimes | MIT | no disponible en la información proporcionada |
| Whisper small | 244 M | ~99 | Safetensors, GGUF, múltiples runtimes | MIT | no disponible en la información proporcionada |

La comparación con Whisper se ofrece solo como referencia de categoría; no se dispone de cifras de WER ni de RTFx de esos modelos en la información proporcionada, por lo que no se establece una comparación cuantitativa.

## Limitaciones y advertencias

- Dependencia total de Apple Silicon y Core AI: el modelo no es ejecutable en otras plataformas ni con runtimes estándar como vLLM, llama.cpp, Ollama o TGI.
- El grafo no acepta audio en bruto; requiere un frontend que calcule log-mel/delta y una máscara de validez, además de un decodificador CTC y tokenizador propios.
- Límite de 3072 frames (aprox. 60 s) por petición: las grabaciones más largas deben trocearse con planificación por límites de silencio para no descartar audio.
- Coste de preparación inicial de 95,9 s en M3 y 105,6 s en iPhone 15 Pro Max; la expulsión de la caché del compilador puede obligar a repetirla.
- Las transcripciones pueden diferir entre dispositivos aunque el WER agregado coincida; se observaron diferencias de puntuación en francés y de capitalización en alemán en las pruebas sintéticas.
- Las comprobaciones multilingües son limitadas (siete clips sintéticos) y no constituyen un benchmark amplio de precisión.
- Riesgo de alucinación y errores propios de ASR en audio con ruido, acentos no representados o solapamiento de hablantes; no se documentan sesgos específicos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en dispositivos u OS distintos de los medidos.
- El rendimiento medido corresponde a versiones concretas de macOS/iOS y a un bundle específico; no garantiza la misma colocación en ANE en otros dispositivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/coder543/granite-speech-5.0-470m-turboctc-coreai
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Revisión del modelo base usada en la conversión: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc/tree/1dd23f46f6d4e6eae2531982ba2e33220086dd97
