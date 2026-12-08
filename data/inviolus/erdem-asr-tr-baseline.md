# inviolus/erdem-asr-tr-baseline

## Resumen

DictarisASR (anteriormente Turkish Whisper-Command ASR) es un proyecto de reconocimiento de voz en turco orientado a TinyML, publicado por el autor independiente inviolus. El objetivo no es un sistema de transcripcion general, sino un clasificador de comandos cortos y fijos en turco que pueda ejecutarse completamente offline en un microcontrolador (ESP32, ESP32-P4). El repositorio incluye dos rutas de entrenamiento: un clasificador de 12 etiquetas (objetivo de despliegue) y una linea base de CTC a nivel de caracter sobre Mozilla Common Voice, que el propio autor describe como investigacion y no como producto.

La familia publicada como DictarisASR v2.5 abarca cinco variantes (Pico de 84,7 KB hasta Large de 272,6 KB) con arquitectura 1D-Conv bottleneck CTC, ReLU6, CTC intermedio de 0 bytes y stride=2. La variante Flagship (176,9 KB) se ha verificado en un ESP32-P4 real a 630,46 ms por 4 s de audio (6,34x tiempo real) con un arena de 44,9 KB. La variante Large baja del 25 % de CER en FP32 sobre FLEURS turco (24,52 %) y del 28 % en int8 completo (27,76 %).

Es relevante ahora porque demuestra que un ASR CTC en turco puede caber en cientos de kilobytes y ejecutarse en microcontroladores sin conexion, un nicho poco cubierto por los modelos ASR convencionales. El estado del clasificador de comandos, sin embargo, es incompleto: el pipeline y el contrato de datos estan definidos, pero la grabacion del dataset de comandos y la superacion del umbral de precision aun no se han producido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 1D-Conv bottleneck CTC (ReLU6, CTC intermedio 0 bytes, stride=2) |
| Parametros totales | No disponible (tamano en disco de 84,7 KB a 272,6 KB segun variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (audio de entrada de hasta 4 s por inferencia) |
| Tipos de cuantizacion | FP32 y full-int8 (export via TFLite) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (float y full-int8) |
| Frecuencia de muestreo | 16 kHz, mono, PCM 16 bits |
| Etiquetas del clasificador | 12 (unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel) |
| Hardware objetivo | ESP32, ESP32-P4 (verificado), ESP32-C6 (sin microfono) |
| Libreria | tflite / keras |

## Arquitectura y entrenamiento

La ruta de despliegue es un clasificador de etiquetas fijas sobre clips de 1 segundo a 16 kHz que distingue 12 clases, incluidas las negativas obligatorias `unknown` y `silence`. El modelo se entrena en Keras y se exporta a TFLite full-int8 mediante `export_tflite.py`. La particion train/validacion es speaker-disjoint: una misma voz nunca aparece en ambos conjuntos. El orden de las etiquetas en `commands.v1.json` es fijo porque el indice de salida del modelo entrenado lo sigue.

La ruta de linea base (CTC) usa una arquitectura 1D-Conv con cuello de botella, activacion ReLU6, CTC intermedio de 0 bytes y stride=2, entrenada a nivel de caracter sobre Mozilla Common Voice 17.0 y evaluada tambien en FLEURS y MediaSpeech TR. Los scripts (`train_asr_common_voice.py`, `train_asr_smoke.py`) declaran explicitamente que no son el objetivo de despliegue. La familia v2.5 se presenta como un frente de Pareto de cinco niveles (Pico, Small, Mid, Large, Flagship) con tamanos de 84,7 KB a 272,6 KB. No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplicable en un CTC supervisado).

## Capacidades

- Clasificacion de 12 comandos fijos en turco, incluyendo voz susurrada a volumen muy bajo.
- Deteccion de clases negativas `unknown` y `silence` para distinguir "no es un comando" de "comando no reconocido".
- Transcripcion CTC abierta a nivel de caracter en turco (linea base de investigacion, no despliegue).
- Inferencia completamente offline en microcontrolador, sin conexion de red.
- Cuantizacion full-int8 con perdida acotada de precision respecto a FP32.
- No soporta tool calling, function calling, agentes, vision, audio de entrada distinto de voz ni modo thinking: el alcance es reconocimiento de voz embebido.
- Multilingue: solo turco.

## Casos de uso

- Control por voz de un dispositivo portatil tipo Flipper: el clasificador mapea comandos como `wifi_scan`, `bluetooth_scan` o `rfid_read` a acciones de menu, con inferencia local en el ESP32 sin depender de la nube.
- Activacion por wake word ("hey flipper"): la clase `wake` permite despertar el dispositivo con consumo minimo y sin enviar audio a un servidor.
- Interfaces para entornos con conectividad nula o restringida: al ejecutarse en un microcontrolador de pocos cientos de KB, funciona en campo, en interiores sin red o en dispositivos aislados.
- Reconocimiento de voz susurrada en contextos de bajo ruido: el entrenamiento contempla susurros a volumen muy bajo, util en entornos donde no se puede hablar alto.
- Sustitucion de pulsaciones en dispositivos sin pantalla tactil o con botones limitados, mediante un conjunto cerrado de ordenes.
- Investigacion en ASR TinyML: la linea base CTC v2.5 sirve para medir cuanto puede comprimirse un reconocedor de turco antes de degradar el CER, con puntos de referencia en FLEURS, Common Voice y MediaSpeech TR.
- Prototipado de hardware con ESP32-P4: la variante Flagship verificada a 630 ms por 4 s de audio permite validar latencias reales antes de invertir en un producto.

## Benchmarks y rendimiento

Resultados de la linea base CTC v2.5 publicados en la model card (CER, menor es mejor):

| Variante | Tamano | FLEURS TR FP32 | FLEURS TR int8 | Common Voice FP32 | Common Voice int8 | MediaSpeech TR FP32 | MediaSpeech TR int8 |
|---|---|---|---|---|---|---|---|
| Large | 272,6 KB | 24,52 % | 27,76 % | 29,58 % | 31,68 % | 30,68 % | 33,85 % |
| Mid | 221,9 KB | No disponible | 29,69 % (full-int8) | No disponible | 27,05 % (full-int8) | No disponible | No disponible |
| Flagship | 176,9 KB | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |
| Legacy BiGRU v11 | No disponible | No disponible | No disponible | 45,6 % | No disponible | No disponible | No disponible |

Rendimiento en hardware real: Flagship (176,9 KB) verificado en ESP32-P4 a 630,46 ms por 4 s de audio, equivalente a 6,34x tiempo real, con arena de 44,9 KB.

No se han publicado resultados de benchmarks del clasificador de comandos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es TFLite int8 para microcontrolador, no para GPU.
- Memoria en dispositivo: arena de 44,9 KB en la variante Flagship; el resto de variantes no publica su arena.
- Hardware verificado: ESP32-P4. Objetivo original: ESP32-C6 (descartado por carecer de microfono). Otras variantes ESP32 no verificadas en la informacion disponible.
- No cabe ni esta pensado para GPU de consumo (RTX 4090, A100, H100); el entrenamiento se realiza en Python/TensorFlow en estacion de trabajo, no se especifica hardware de entrenamiento.
- Despliegue: TFLite Micro / TFLite en firmware ESP-IDF; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 630,46 ms por 4 s de audio (6,34x tiempo real) en ESP32-P4 con la variante Flagship.
- Throughput: no disponible para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| DictarisASR v2.5 | CTC 1D-Conv TinyML | 84,7 KB - 272,6 KB | audio 4 s | MIT | ESP32 / TFLite |
| Whisper (tiny/base) | Transformer encoder-decoder | decenas de MB | 30 s | MIT | GPU/CPU, no MCU |
| wav2vec2 / XLS-R | Transformer auto-supervisado | cientos de MB | audio variable | MIT / CC-BY-NC segun variante | GPU/CPU |
| Vosk (modelos pequenos) | Kaldi-based | decenas de MB | audio continuo | Apache 2.0 | CPU/Android |

La comparativa con Whisper, wav2vec2 y Vosk es cualitativa: no se dispone en la informacion proporcionada de resultados de CER comparables en turco para esos modelos bajo el mismo protocolo de evaluacion. La diferencia principal es de escala: DictarisASR opera en cientos de kilobytes y microcontrolador, mientras que los alternativos requieren CPU o GPU y decenas o cientos de MB.

## Limitaciones y advertencias

- El clasificador de comandos, que es el objetivo de despliegue, no esta entrenado ni validado: falta grabar el dataset de comandos y superar el umbral de precision.
- La linea base CTC no es el modelo de produccion; el propio autor lo declara como investigacion.
- Solo turco; no hay soporte multilingue.
- Vocabulario cerrado de 12 etiquetas en la ruta de despliegue: no transcribe habla libre.
- El hardware objetivo definitivo no esta decidido; el ESP32-C6 original se descarto por no tener microfono.
- Riesgo de confusion entre clases negativas y comandos validos si el dataset de comandos no cubre suficiente variabilidad de hablantes y estilos.
- No hay datos publicados sobre sesgos por acento, edad o genero en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias de precision ni de soporte.
- El repositorio tiene 0,0 GB y 282 descargas: ecosistema muy pequeno, sin validacion externa conocida.
- Parte del dataset es voz personal y no se publica; la reproducibilidad completa no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- Modelo DictarisASR v2.5: https://huggingface.co/inviolus/DictarisASR
- Repositorio makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
