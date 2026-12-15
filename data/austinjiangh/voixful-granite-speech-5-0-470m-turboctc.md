# AustinJiangH/voixful-granite-speech-5.0-470m-turboctc

## Resumen

`voixful-granite-speech-5.0-470m-turboctc` es una conversión a Apple Core AI (`.aimodel`) del modelo de reconocimiento automático del habla `ibm-granite/granite-speech-5.0-470m-turboctc` de IBM, publicada por el usuario AustinJiangH para el motor Voixful y la aplicación de dictado PrivoVoice. El modelo original es un conformer de 470 millones de parámetros con atención por bloques y cabeza CTC, entrenado para inglés, que procesa una ventana de audio completa en un único grafo sin bucle de decodificación.

La relevancia de esta versión reside en su orientación a inferencia en dispositivo (on-device) sobre Apple Silicon: pesos cuantizados a int8 (una escala por cada 32 canales de entrada en cada capa Linear), activaciones en fp16, BatchNorm plegada en la convolución depthwise y el extractor de características (STFT, mel, log, deltas y apilado de tramas) integrado en el propio grafo en fp32. El resultado es un consumo de memoria pico de 0,35 GB y latencias de 10,1 ms para un clip de 10,0 s y 21,5 ms para uno de 25,7 s en un Apple M5 Pro, entre un 9 % y un 28 % más rápido que la build equivalente en MLX.

Esta build v2 se generó a partir del checkpoint reeditado por IBM el 21 de octubre de 2026, que añade texto con mayúsculas y puntuación y un vocabulario SentencePiece con byte-fallback. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con atención por bloques y cabeza CTC |
| Parametros totales | 470 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 5, 10, 20 y 30 s (funciones `ctc_256`, `ctc_512`, `ctc_1024`, `ctc_1536`) |
| Tipos de cuantizacion | int8 en pesos (una escala por 32 canales de entrada en cada Linear); activaciones fp16; softmax CTC intermedia en fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI (`.aimodel`: `main.mlirb`, `main.hash`, `metadata.json`, `turboctc.json`, `tokens.json`) |
| Tamano del repo | 0,9 GB (descarga de la build: 566 MB) |
| Modelo base | ibm-granite/granite-speech-5.0-470m-turboctc |
| Libreria | voixful |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo base es un conformer de 470 M de parámetros con atención por bloques y cabeza CTC, diseñado para transcribir audio en una sola pasada por ventana sin bucle autorregresivo de decodificación. La conversión a Core AI reexpresa la atención por bloques como una única llamada compuesta de scaled-dot-product attention, con el término de posición relativa de Shaw y la máscara de padding de claves como máscara aditiva, y fusiona las proyecciones q/k/v. Además, pliega la BatchNorm en la convolución depthwise y el factor 0,5 de la feed-forward en los pesos, y mantiene el extractor de características completo (STFT, mel, log, deltas y frame stacking) dentro del grafo en fp32, de modo que el host solo colapsa repeticiones y blancos de la salida CTC.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La build v2 se generó a partir del checkpoint reeditado por IBM el 21 de octubre de 2026, que introduce salida con mayúsculas y puntuación y un vocabulario SentencePiece con byte-fallback; la build anterior, hecha sobre el checkpoint previo, producía texto en minúsculas sin puntuación.

## Capacidades

- Reconocimiento automático del habla en inglés con salida CTC (ids por trama que el host colapsa en texto).
- Salida con mayúsculas y puntuación gracias al checkpoint reeditado y al vocabulario SentencePiece con byte-fallback.
- Procesamiento de ventanas de audio de 5, 10, 20 y 30 s mediante funciones dedicadas (`ctc_256`, `ctc_512`, `ctc_1024`, `ctc_1536`), con entrada de audio crudo a 16 kHz y su longitud real.
- Extracción de características integrada en el grafo (STFT, mel, log, deltas, frame stacking), sin preprocesado en el host.
- Inferencia en un único grafo por ventana, sin bucle de decodificación.
- Ejecución on-device en Apple Silicon mediante Core AI.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio generativo ni otras modalidades distintas de ASR.

## Casos de uso

- Dictado en dispositivo: la aplicación PrivoVoice puede transcribir voz a texto en macOS sobre Apple Silicon sin enviar audio a la nube, con un pico de memoria de 0,35 GB y latencias de decenas de milisegundos por clip.
- Subtitulado y transcripción de reuniones en inglés: las ventanas de hasta 30 s permiten procesar fragmentos de audio de forma secuencial con una sola pasada CTC por ventana.
- Asistentes de voz locales: al ejecutarse en Core AI con memoria reducida, encaja en flujos de captura de voz continua donde la latencia de transcripción debe ser inferior a 100 ms.
- Herramientas de accesibilidad: transcripción de voz a texto para personas con discapacidad motora en equipos Apple, sin dependencia de servicios externos.
- Procesado por lotes de grabaciones en inglés: la ausencia de bucle de decodificación simplifica el despliegue en pipelines que transcriben muchos clips cortos.
- Integración en motores de búsqueda de audio: la salida CTC por trama y el vocabulario en `tokens.json` permiten detokenizar en el host y alimentar índices de texto.
- Evaluación comparativa de motores de inferencia: sirve como referencia para medir el rendimiento de Core AI frente a MLX en tareas de ASR.

## Benchmarks y rendimiento

Rendimiento medido en Apple M5 Pro (64 GB), macOS 27, GPU mediante Core AI, modelo cargado, mediana de 10 ejecuciones en caliente tras 2 descartadas, desde muestras de 16 kHz hasta texto. Clips: FLEURS `en_us` test, filas 110 (10,0 s) y 300 (25,7 s). Medición del 2026-12-09.

| Clip | Esta build | MLX (bf16) | Diferencia |
|---|---|---|---|
| 10,0 s | 10,1 ms | 14,0 ms | 28 % más rápida |
| 25,7 s | 21,5 ms | 23,7 ms | 9 % más rápida |

| Clip | Build anterior (palette4, checkpoint previo) | Esta build | Mejora |
|---|---|---|---|
| 10,0 s | 33,4 ms | 10,1 ms | 3,3× |
| 25,7 s | 78,2 ms | 21,5 ms | 3,6× |

| Métrica | Build anterior | Esta build |
|---|---|---|
| Tamano de descarga | 272 MB | 566 MB |
| Memoria pico | 1,02 GB | 0,35 GB |
| Primera carga (en frío) | 4,3 s | 6,3 s |

Precisión: texto idéntico al pipeline fp32 upstream (`generate` sobre audio sin padding) en 21 de 23 clips de prueba en inglés. Las dos diferencias son `M--16` → `M--1teen` y `Reentry` → `Re-entry`. La build anterior coincidía en 0 de 23 clips frente al checkpoint actual. La build MLX no fue medida.

## Requisitos de hardware

- Memoria pico en inferencia: 0,35 GB según la medición del autor en Apple M5 Pro.
- Hardware objetivo: Apple Silicon (medido en Apple M5 Pro de 64 GB) con macOS 27.
- No está pensado para GPU NVIDIA ni para ejecución en servidor con vLLM, TGI o llama.cpp; el formato `.aimodel` es específico de Apple Core AI.
- Opciones de despliegue: motor Voixful (versión posterior a 0.6.0; rama `speed-vs-mlx` hasta la siguiente release) mediante `voixful transcribe clip.wav --model granite-speech-5.0-470m-turboctc-v2.aimodel`.
- Latencia: 10,1 ms para 10,0 s de audio y 21,5 ms para 25,7 s en caliente; primera carga en frío de 6,3 s.
- Throughput estimado: no disponible de forma explícita; a partir de las latencias medidas, el procesamiento es muy superior al tiempo real (del orden de 1000× para clips de 10 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| voixful-granite-speech-5.0-470m-turboctc (esta build) | 470 M | 5 / 10 / 20 / 30 s | Apple Core AI `.aimodel` | Apache-2.0 | int8, fp16, on-device; 10,1 ms en clip de 10 s (M5 Pro) |
| ibm-granite/granite-speech-5.0-470m-turboctc (upstream) | 470 M | no disponible | no disponible | Apache-2.0 | Checkpoint original fp32; referencia de precisión |
| Build MLX del mismo modelo (mlx-audio 0.6.10, bf16) | 470 M | no disponible | MLX | Apache-2.0 | 14,0 ms en clip de 10 s; 28 % más lenta que esta build |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Requiere macOS 27 en Apple Silicon y una versión de Voixful posterior a 0.6.0 (rama `speed-vs-mlx` hasta la próxima release); no es desplegable en otras plataformas.
- El formato `.aimodel` es propietario de Core AI; no hay pesos en safetensors ni GGUF en este repositorio.
- La precisión no es idéntica al pipeline fp32 upstream: 2 de 23 clips presentan diferencias de transcripción (`M--16` → `M--1teen`, `Reentry` → `Re-entry`).
- La cuantización int8 introduce un error no cuantificado formalmente más allá de la comparación textual anterior.
- Al ser un modelo CTC sin modelo de lenguaje externo, la salida puede contener errores en nombres propios, siglas y términos técnicos.
- El repositorio tiene 47 descargas y 0 likes; es una conversión de terceros, no una publicación oficial de IBM, aunque la licencia Apache-2.0 se mantiene.
- No se han documentado sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/AustinJiangH/voixful-granite-speech-5.0-470m-turboctc
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Motor Voixful: https://github.com/AustinJiangH/voixful
- Aplicación PrivoVoice: https://github.com/AustinJiangH/PrivoVoice
- Dataset FLEURS (CC-BY-4.0): no disponible en la información proporcionada
