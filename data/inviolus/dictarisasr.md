# inviolus/DictarisASR

## Resumen

DictarisASR es un modelo de reconocimiento automático del habla (ASR) en turco desarrollado por el usuario inviolus, diseñado específicamente para ejecutarse de forma totalmente desconectada en microcontroladores de la familia ESP32. A diferencia de los sistemas ASR generales, su objetivo es clasificar de forma fiable un conjunto cerrado de comandos cortos en turco, incluyendo susurros a muy bajo volumen, como entrada de voz para el proyecto de firmware makeshift-flipper. El repositorio alberga dos rutas de entrenamiento diferenciadas: un clasificador de comandos de 12 etiquetas (objetivo de despliegue) y una línea base de investigación CTC a nivel de carácter sobre Mozilla Common Voice.

La arquitectura empleada es una red convolucional 1D con cuello de botella CTC (conv1d_ctc_turkish_asr_tinyml), con activación ReLU6 y CTC intermedio de 0 bytes, stride=2, y cuantización completa a int8 para su despliegue en TFLite. La familia publicada, DictarisASR v2.5, se organiza en cinco niveles Pareto que van desde un modelo Pico de 84,7 KB hasta un modelo Large de 272,6 KB. El modelo Flagship de 176,9 KB ha sido verificado en un ESP32-P4 real, procesando 4 segundos de audio en 630,46 ms (6,34 veces más rápido que tiempo real) con un arena de 44,9 KB.

El modelo es relevante por su extrema eficiencia: demuestra que es posible ejecutar ASR en dispositivos con recursos de memoria y cómputo muy limitados, sin conexión a red y con licencia MIT. No obstante, conviene subrayar que el pipeline del clasificador de comandos todavía no ha completado la grabación del dataset real ni superado la puerta de precisión definida, por lo que el estado de despliegue del objetivo principal aún está pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D CTC (conv1d_ctc_turkish_asr_tinyml), ReLU6, CTC intermedio de 0 bytes, stride=2 |
| Parametros totales | No disponible (tamaños de artefacto: 84,7 KB Pico; 176,9 KB Flagship; 221,9 KB Mid; 272,6 KB Large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 4 s en la verificación Flagship; clips de 1 s en el clasificador de comandos) |
| Tipos de cuantizacion | Float32 (FP32) e int8 completa (full-int8) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (exportado desde Keras/TensorFlow); repo en formato tflite |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional 1D con decodificación CTC a nivel de carácter, diseñada bajo el paradigma TinyML. Incorpora activación ReLU6 (habitual en modelos cuantizados), un CTC intermedio de 0 bytes y stride=2 para reducir la resolución temporal y el coste computacional. La familia v2.5 se estructura como un frente de Pareto de cinco niveles (Pico, Small, Mid, Flagship, Large) que permite elegir el compromiso entre tamaño y precisión. El modelo Flagship de 176,9 KB se ha verificado en hardware real ESP32-P4 con un arena de 44,9 KB.

En cuanto a los datos, la línea base CTC se entrena sobre Mozilla Common Voice 17.0 y Google FLEURS en turco, preservando el split oficial train/dev de Mozilla. Existen scripts separados para importar Common Voice Scripted Speech y Spontaneous Speech, así como para construir subconjuntos validados por metadatos. El clasificador de comandos (objetivo de despliegue) usa clips de 1 segundo a 16 kHz con 12 etiquetas fijas y split disjunto por hablante, pero su dataset real aún no se ha grabado. No se documenta en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Reconocimiento de voz en turco a nivel de carácter mediante CTC (línea base de investigación).
- Clasificación de un conjunto fijo de 12 comandos de voz: unknown, silence, wake ("hey flipper"), menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel.
- Detección de susurros a muy bajo volumen (objetivo declarado del clasificador de comandos).
- Clases negativas obligatorias (unknown y silence) para distinguir "no es un comando" de "comando no reconocido".
- Ejecución totalmente offline en microcontroladores (ESP32, ESP32-P4, ESP32-C6).
- Cuantización completa a int8 para despliegue en TFLite.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Control por voz de menús en firmware de dispositivos portátiles: el clasificador de comandos mapea frases turcas fijas a acciones del menú de makeshift-flipper (abrir menú, volver, escanear wifi, leer RFID, enviar IR), adecuado por su tamaño de decenas de KB y ejecución offline.
- Reconocimiento de wake word ("hey flipper") en dispositivos de bajo consumo: el modelo puede permanecer escuchando de forma continua en un ESP32 sin conexión, gracias a su reducida huella de memoria (arena de 44,9 KB en Flagship).
- Interfaces de voz en entornos sin red: al ejecutarse íntegramente en el microcontrolador, es apto para dispositivos aislados o con requisitos de privacidad donde el audio no debe salir del dispositivo.
- Detección de comandos susurrados en contextos de bajo volumen: el pipeline contempla explícitamente el entrenamiento con susurros, útil en escenarios donde el usuario no puede hablar con claridad.
- Transcripción de voz a texto en turco para investigación: la línea base CTC sobre Common Voice y FLEURS permite evaluar hasta dónde llega un modelo desde cero con datos públicos y personales, como referencia antes de confiar en las cifras del clasificador.
- Prototipado de ASR TinyML en placas ESP32-P4: el modelo Flagship verificado a 630,46 ms por 4 s de audio (6,34× tiempo real) sirve como referencia de rendimiento para desarrolladores que evalúen desplegar ASR en microcontroladores.
- Clasificación de comandos con rechazo de clases desconocidas: las clases unknown y silence permiten integrar el modelo en sistemas que deben ignorar ruido o habla no reconocida sin disparar acciones erróneas.

## Benchmarks y rendimiento

Resultados publicados en la model card para la familia v2.5 (tasa de error de carácter, CER):

| Modelo | Tamano | FLEURS TR (FP32 / int8) | Common Voice (FP32 / int8) | MediaSpeech TR (FP32 / int8) |
|---|---|---|---|---|
| v2.5 Large | 272,6 KB | 24,52% / 27,76% | 29,58% / 31,68% | 30,68% / 33,85% |
| v2.5 Mid | 221,9 KB | no disponible / 27,05% | no disponible / 29,69% | no disponible |
| v11 BiGRU (legacy) | no disponible | no disponible | 45,6% CER | no disponible |

Rendimiento en hardware (Flagship 176,9 KB, ESP32-P4 real): 630,46 ms por 4 s de audio, 6,34× tiempo real, arena de 44,9 KB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo está pensado para microcontroladores. El artefacto Flagship ocupa 176,9 KB y requiere un arena de 44,9 KB en el ESP32-P4.
- GPU recomendadas: no aplica para inferencia en dispositivo. El entrenamiento se realiza con TensorFlow/Keras y puede ejecutarse en CPU o GPU convencionales (no se especifican modelos concretos).
- Cabe en consumer GPU: sí, con enorme holgura, dado el tamaño de decenas o cientos de KB; también cabe en microcontroladores ESP32 y ESP32-P4.
- Opciones de despliegue: TFLite (exportación desde Keras mediante export_tflite.py); el pipeline de entrenamiento usa TensorFlow/Keras. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 630,46 ms por 4 s de audio en ESP32-P4 (6,34× tiempo real) para el Flagship de 176,9 KB.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR v2.5 Large | 272,6 KB | ventana de audio ~4 s | 24,52% CER FLEURS TR (FP32) | MIT | Hugging Face |
| DictarisASR v11 BiGRU (legacy) | no disponible | no disponible | 45,6% CER (Common Voice) | MIT | Hugging Face |
| Whisper (variantes pequeñas) | del orden de decenas de millones de parametros | 30 s de audio | no disponible en esta informacion | MIT | Hugging Face / OpenAI |
| Modelos ASR TinyML genéricos para ESP32 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de comparativas numéricas con alternativas de la misma categoría (ASR TinyML en turco); los datos de Whisper y de modelos genéricos no están disponibles.

## Limitaciones y advertencias

- El pipeline del clasificador de comandos (objetivo de despliegue) está definido y scriptado, pero la grabación del dataset real y la superación de la puerta de precisión aún no se han producido; el modelo desplegable no está validado.
- La línea base CTC es explícitamente de investigación y no es el objetivo de despliegue según la propia model card.
- El modelo solo soporta turco; no hay capacidades multilingües.
- El conjunto de comandos es fijo (12 etiquetas); el orden de etiquetas no debe modificarse una vez desplegado el modelo en un dispositivo.
- Riesgo de errores de clasificación entre comandos y clases negativas, especialmente en condiciones de ruido o volumen muy bajo.
- Al ser un modelo desde cero entrenado con datos públicos y personales limitados, su precisión es modesta (CER de ~24-34% en la línea base), muy lejos de sistemas ASR generales.
- El hardware objetivo definitivo no está decidido (el dispositivo original perdió el micrófono); la placa destino puede cambiar.
- Licencia MIT, que permite uso comercial, pero conviene verificar las licencias de los datasets subyacentes (Common Voice, FLEURS) para usos derivados.
- Parte de los datos de entrenamiento son grabaciones de voz personales y no se publican; la reproducibilidad completa no es posible sin acceso a esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/DictarisASR
- Proyecto makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
