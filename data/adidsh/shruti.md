# adidsh/Shruti

## Resumen

Shruti es un modelo de reconocimiento automático del habla (ASR) de 55 millones de parámetros desarrollado por Udgam Labs. Deriva del modelo base Cactus Whistle de Cactus Compute (Apache-2.0), sobre el que se han reentrenado todos los pesos con 2.732 horas de audio indio con licencia abierta y se ha ampliado el vocabulario con 714 piezas en devanagari. Su objetivo es transcribir voz en hindi, inglés e hinglish (código mezclado) en el propio dispositivo, sin conexión y con un peso de solo 29,5 MB en cuantización de 4 bits.

El modelo destaca por manejar de forma natural el code-switching habitual en la India: las palabras hindi salen en devanagari y las inglesas se mantienen en latín, tal y como se escribe el hinglish en la práctica. Se ejecuta mediante el motor Cactus en escritorio, móvil y WebAssembly, y también existe una versión ONNX para ONNX Runtime y sherpa-onnx.

Su relevancia actual radica en la combinación de tamaño (55M, apto para dispositivos con 80 MB de memoria), funcionamiento completamente offline y buen rendimiento en hinglish (35,21 % de WER en MUCS Hinglish, frente a 57-64 % de alternativas mucho más grandes). Se publica bajo licencia Apache-2.0, lo que facilita su uso comercial y su integración en aplicaciones distribuidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (8 capas de encoder y 8 de decoder, ancho 512) |
| Parametros totales | 55M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (acepta audio de 16 kHz de cualquier duración) |
| Tipos de cuantizacion | 4 bits con activaciones de 8 bits (`shruti.cact`, 29,5 MB); fp32 en safetensors (222 MB); distribucion ONNX adicional con cuantizacion no disponible |
| Idiomas soportados | Hindi (devanagari), ingles (latino en minusculas) e hinglish (code-mixed). Los demás idiomas del modelo base (aleman, frances, espanol, italiano, neerlandes, polaco) no fueron evaluados |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (formato del motor Cactus) y `.safetensors` (fp32); tambien disponible en ONNX |

## Arquitectura y entrenamiento

Shruti parte del modelo Cactus Whistle (Apache-2.0), una arquitectura encoder-decoder de 55M de parametros con 8 capas de encoder y 8 de decoder y ancho 512. Udgam Labs reentreno los 55M de pesos sobre 2.732 horas de habla india de licencia abierta y amplio el vocabulario con 714 piezas de devanagari para permitir la salida en script nativo. Los conjuntos de datos empleados incluyen IndicVoices (ai4bharat), Vaani-transcription-part (ARTPARK-IISc), Shrutilipi, NPTEL, Kathbath y Rural_Women_ASR_v2 (ai4bharat), Common Voice 17.0 (fixie-ai), LibriSpeech (openslr), FLEURS (Google) y MUCS-Hinglish.

La salida del modelo es directa: texto en devanagari para el hindi y en latino minuscula para el ingles, lo que reproduce la forma en que los usuarios escriben hinglish. El motor de inferencia Cactus (Apache-2.0) esta disponible para macOS, Linux, Windows, Android, iOS y WebAssembly, e incluye deteccion automatica de idioma, soporte de palabras clave (`keywords`) y marcas de tiempo por palabra (`word_timestamps`). No se detalla en la informacion disponible si el reentrenamiento incluyo RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en hindi (devanagari), ingles (latino minuscula) e hinglish con cambios de idioma dentro de la misma frase.
- Deteccion automatica del idioma del audio; opcion de forzar ingles (`language="en"`) para audio totalmente en ingles.
- Entrada de audio de 16 kHz de cualquier duracion.
- Reconocimiento en streaming palabra a palabra (`--audio-stream` en la CLI, `cactus_stream_transcribe_process` en la biblioteca C).
- Soporte de palabras clave (`keywords`) para favorecer nombres o terminos concretos.
- Marcas de tiempo a nivel de palabra (`word_timestamps=True`).
- Ejecucion offline sin red en el motor de linea de comandos y en WebAssembly (la biblioteca Python envia telemetria anonima por defecto, desactivable con `CACTUS_TELEMETRY=0`).
- Despliegue multiplataforma: escritorio, Android, iOS, navegador (WebAssembly de un solo hilo, sin cabeceras de servidor especiales) y ONNX Runtime / sherpa-onnx.
- No se informa de capacidades de vision, audio generativo ni tool calling.

## Casos de uso

- Atencion al cliente en movil para usuarios de hinglish: la aplicacion transcribe en el dispositivo conversaciones mezcladas hindi-ingles sin enviar audio a la nube, lo que reduce costes y preserva la privacidad; el rendimiento en hinglish (35,21 % de WER) frente a alternativas de 481 MB (57,51 %) lo hace especialmente adecuado cuando la mezcla de idiomas domina.
- Aplicaciones de notas de voz offline: un telefono o portatil sin conexion puede transcribir dictados en hindi o ingles usando 80 MB de memoria y unos 80 MB de citas en un Samsung Galaxy F62 de 2021 (aproximadamente un segundo por frase), por ejemplo en zonas rurales o durante viajes.
- Transcripcion web en el navegador: mediante la compilacion WebAssembly single-thread se pueden ofrecer formularios o buscadores basados en voz sin servidor ni internet, util para portales educativos o administrativos indios.
- Procesado por lotes de contenido educativo en hindi: el modelo se ha entrenado con NPTEL y Shrutilipi, por lo que es adecuado para transcribir clases grabadas o audios de baja calidad en entornos con infraestructura limitada, a un coste minimo por ser offline y de 29,5 MB.
- Integracion en aplicaciones moviles de accesibilidad: con la biblioteca C del motor Cactus (`cactus.h`) se puede incrustar `shruti.cact` en apps Android o iOS para dictado y lectura asistida, reservando dos hilos en dispositivos con dos nucleos rapidos.
- Pipelines de subtitulado rapido en servidores de bajo presupuesto: la versión ONNX (Shruti ONNX) se ejecuta en ONNX Runtime o sherpa-onnx, permitiendo generar subtitulos para clips cortos de ingles (WER de 5,95 % en LibriSpeech) o hindi con CPU y sin GPU.
- Prototipado en navegador y demostraciones interactivas: el espacio de Hugging Face y la pagina de Udgam Labs permiten probar el modelo sobre audio propio en segundos, util para validar requisitos antes de integrarlo.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, %; menor es mejor), medida por Udgam Labs el 2026-10-18/19 con el mismo normalizador de texto y scorer para todos los modelos. Shruti se ejecuto en el motor on-device (5-beam); el resto en GPU o Mac con los ajustes de decodificacion recogidos en la documentacion. n/c: no comparable (el modelo solo genera escritura romanizada); "—": no medido.

| Modelo | Tamano | Monsoon Hindi | FLEURS Hindi | Lahaja (acentos hindi) | MUCS Hinglish | Svarah (ingles indio) | LibriSpeech (ingles) | Palabras inventadas en 100 clips silenciosos |
|---|---|---|---|---|---|---|---|---|
| Shruti | 29,5 MB | 20,46 | 19,92 | 26,28 | 35,21 | 22,47 | 5,95 | 0 |
| Koyal-hi-120M | 481 MB | 11,64 | 9,56 | 18,70 | 57,51 | Solo hindi | Solo hindi | 0 |
| IndicConformer Hindi (fp32) | 482 MB | 15,31 | 11,31 | 13,18 | 64,48 | Solo hindi | Solo hindi | 88 |
| Vosk small Hindi + Indian English | 139 MB | 35,75 | 18,0 | — | — | — | — | — |

## Requisitos de hardware

- Peso en disco: 29,5 MB en cuantizacion de 4 bits (`shruti.cact`) o 222 MB en fp32 (`.safetensors`).
- Memoria en ejecucion: aproximadamente 80 MB en un movil Samsung Galaxy F62 de 2021, segun el autor.
- Velocidad en dispositivo: aproximadamente un segundo por frase en ese mismo telefono con dos hilos.
- GPU recomendadas: no aplica; el motor Cactus esta pensado para ejecucion en CPU en escritorio, movil y navegador. Para la version ONNX puede usarse CPU; no se han publicado cifras de GPU.
- Cabe en cualquier dispositivo consumer actual, incluidos moviles de gama media de hace varios anos; no requiere GPU dedicada.
- Opciones de despliegue: motor Cactus (CLI, biblioteca C, Python `cactus-compute`, WebAssembly), ONNX Runtime y sherpa-onnx mediante Shruti ONNX.
- Latencia y throughput: no se han publicado datos de throughput (audio procesado por segundo); la unica referencia disponible es de aproximadamente un segundo por frase en el Galaxy F62.
- Nota de telemetria: la biblioteca Python envia recuentos anonimos de uso salvo que se defina `CACTUS_TELEMETRY=0`; la CLI y el build WebAssembly no hacen llamadas de red.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Monsoon Hindi (WER) | MUCS Hinglish (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti | 55M / 29,5 MB | Hindi, ingles, hinglish | 20,46 | 35,21 | Apache-2.0 | HF, ONNX, WebAssembly |
| Koyal-hi-120M | 120M / 481 MB | Hindi | 11,64 | 57,51 | no disponible | Hugging Face |
| IndicConformer Hindi | no disponible / 482 MB (fp32) | Hindi | 15,31 | 64,48 | no disponible | Hugging Face (ONNX) |
| Vosk small Hindi + Indian English | no disponible / 139 MB | Hindi e ingles indio | 35,75 | no disponible | no disponible | alphacephei.com/vosk/models |

Shruti es el unico de los comparados que cubre hinglish de forma nativa y el unico con version WebAssembly y cuantizacion de 4 bits. Koyal e IndicConformer obtienen mejores resultados en hindi puro y FLEURS Hindi, pero no son comparables en los conjuntos de hinglish (los modelos de solo hindi no son evaluables directamente). Frente a Vosk, Shruti ofrece mejor WER en Monsoon Hindi y un tamano cuatro veces menor.

## Limitaciones y advertencias

- Precisión en hindi puro: los WER de Shruti en Monsoon (20,46) y FLEURS Hindi (19,92) son peores que los de Koyal-hi-120M (11,64 y 9,56) y IndicConformer (15,31 y 11,31); si el caso de uso es solo hindi y no importa el tamano, estos modelos pueden ser preferibles.
- Acentos hindi: Lahaja muestra 26,28 % de WER frente a 18,70 % y 13,18 % de las alternativas, lo que indica peor robustez ante acentos regionales.
- Idiomas del modelo base: los otros idiomas de Whistle (aleman, frances, espanol, italiano, neerlandes, polaco) no fueron evaluados y probablemente son mas debiles tras el reentrenamiento.
- Idioma del decoder: obligar `language="en"` solo es adecuado para audio totalmente en ingles; en audio mixto la deteccion automatica de idioma es la opcion prevista.
- Escritura: la salida usa devanagari para hindi y latino en minuscula para ingles; si la aplicacion necesita transliteracion a latino para el hindi, habra que post-procesar.
- Alucinaciones en silencio: el autor no observo palabras inventadas en 100 clips silenciosos (0), pero no hay datos sobre otros tipos de ruido o audio fuera de dominio.
- Telemetria: la biblioteca Python envia recuentos de uso anonimos por defecto; hay que configurar `CACTUS_TELEMETRY=0` si la aplicacion exige cero llamadas de red.
- Licencia: Apache-2.0 permite uso comercial con atribucion; el modelo base Cactus Whistle tambien es Apache-2.0, pero no se detallan las condiciones de las licencias de los datasets de entrenamiento mas alla de la informacion de la model card.
- Recomendaciones para moviles: el propio autor sugiere usar dos hilos en telefonos con dos nucleos rapidos.
- No se han publicado resultados de benchmarks de tool calling, razonamiento ni otras tareas distintas de ASR porque el modelo no las soporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adidsh/Shruti
- Variante ONNX: https://huggingface.co/udgamlabs/Shruti-ONNX
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios del motor Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador: https://udgamlabs.com/models/shruti
- Codigo y ejemplos: https://github.com/udgamlabs/shruti
- Informe tecnico: https://udgamlabs.com/research/shruti
- Evaluacion comparativa: eval/comparison.md (en el repositorio de codigo)
- Koyal-hi-120M: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- IndicConformer Hindi ONNX: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-hi-onnx
- Modelos Vosk: https://alphacephei.com/vosk/models
