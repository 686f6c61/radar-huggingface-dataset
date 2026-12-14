# inviolus/erdem-asr-tr-baseline

## Resumen

DictarisASR (anteriormente Turkish Whisper-Command ASR) es un proyecto de reconocimiento de voz en turco orientado a TinyML, desarrollado por el usuario inviolus. El repositorio alberga dos lineas de trabajo bien diferenciadas: un clasificador de comandos de 12 etiquetas destinado a ejecutarse en microcontroladores (ESP32) y un baseline de investigacion de CTC a nivel de caracter sobre Mozilla Common Voice y FLEURS. El objetivo declarado no es la transcripcion general de voz, sino la clasificacion fiable de un conjunto fijo de comandos cortos en turco, incluso susurrados a volumen muy bajo.

La rama de investigacion ha avanzado mas que la de produccion. La familia DictarisASR v2.5 esta compuesta por cinco modelos CTC de convolucion 1D que van desde 84,7 KB (Pico) hasta 272,6 KB (Large), con bloque cuello de botella, activacion ReLU6, perdida CTC intermedia que no anade bytes al fichero exportado y stride=2. El modelo v2 Flagship (176,9 KB) se ha ejecutado en un ESP32-P4 real a 630,46 ms por cada 4 s de audio, unas 6,34 veces mas rapido que tiempo real, con un arena de 44,9 KB.

El estado del proyecto es explicitamente intermedio: el pipeline del clasificador de comandos y su contrato de datos estan definidos y programados, pero la grabacion del conjunto de comandos real y la superacion del umbral de precision aun no se han producido. El baseline CTC abierto, en cambio, ya publica cifras de CER en varios conjuntos de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv1D CTC (familia v2.5); BiGRU en baseline v11 |
| Parametros totales | no disponible (tamano de fichero de 84,7 KB a 272,6 KB segun variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio: ventanas de 1 s para comandos, 4 s en la demo ESP32-P4) |
| Tipos de cuantizacion | float32 y full-int8 (exportacion TFLite) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | TFLite (keras/tflite); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La rama de despliegue es un clasificador de 12 etiquetas fijas (unknown, silence, wake, menu_open, back, wifi_scan, wifi_monitor, bluetooth_scan, rfid_read, ir_send, errors_show, cancel) sobre clips de 1 segundo a 16 kHz. El conjunto se divide por hablante (speaker-disjoint) para que ninguna voz aparezca simultaneamente en entrenamiento y validacion. Las clases unknown y silence son negativas obligatorias para distinguir "no es un comando" de "comando no reconocido".

La rama de investigacion entrena CTC a nivel de caracter sobre Mozilla Common Voice 17.0 y FLEURS, con el split oficial train/dev de Mozilla preservado tal cual. La familia v2.5 incorpora un bloque cuello de botella, ReLU6, stride=2 y una perdida CTC intermedia que no incrementa el tamano del fichero exportado. El baseline anterior, BiGRU v11, alcanza un 45,6 % de CER. No se documentan en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se aplico RLHF o DPO (no procede en un modelo CTC de ASR).

## Capacidades

- Clasificacion de 12 comandos fijos en turco, incluido el wake word "hey flipper".
- Deteccion de silencio y de comandos desconocidos mediante clases negativas dedicadas.
- Reconocimiento robusto a susurros y volumen muy bajo (objetivo declarado del proyecto).
- Transcripcion abierta a nivel de caracter en turco (rama CTC de investigacion, no destinada a produccion).
- Inferencia completamente offline en microcontrolador, sin conexion de red.
- Exportacion a TFLite float e int8 para despliegue en ESP32 y ESP32-P4.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla del reconocimiento de voz.

## Casos de uso

- Control por voz de un dispositivo portatil tipo Flipper: el clasificador mapea cada comando a una accion de menu concreta (abrir menu, escanear wifi, leer RFID, enviar IR) sin conexion, gracias a su huella de menos de 300 KB.
- Interfaces de voz en microcontroladores con restricciones severas de memoria: el modelo v2 Flagship ocupa 176,9 KB y usa un arena de 44,9 KB, por lo que cabe en un ESP32-P4 con margen para el resto del firmware.
- Activacion por wake word en dispositivos de bajo consumo: la clase wake permite mantener el dispositivo en escucha continua con inferencia local.
- Investigacion en ASR de bajos recursos para turco: la rama CTC sirve como baseline reproducible sobre Common Voice y FLEURS para comparar arquitecturas ligeras.
- Evaluacion de tecnicas de compresion (cuantizacion int8, cuello de botella, stride) en modelos de voz: la familia v2.5 ofrece cinco tamanos comparables con CER medido en float e int8.
- Prototipado de asistentes de voz embebidos en entornos sin red (industrial, campo, privacidad estricta), donde enviar audio a la nube no es viable.
- Docencia y experimentacion TinyML: el pipeline completo (preparacion de datos, entrenamiento, exportacion TFLite) esta scriptado y es reproducible localmente.

## Benchmarks y rendimiento

Resultados publicados en la model card para la familia v2.5 (CER, %):

| Modelo | Tamano | FLEURS float | FLEURS int8 | Common Voice float | Common Voice int8 | MediaSpeech TR float | MediaSpeech TR int8 |
|---|---|---|---|---|---|---|---|
| v2.5 Large | 272,6 KB | 24,52 | 27,76 | 29,58 | 31,68 | 30,68 | 33,85 |
| v2.5 Mid | 221,9 KB | no disponible | 29,69 | no disponible | no disponible | no disponible | no disponible |
| BiGRU v11 | no disponible | no disponible | no disponible | 45,6 | no disponible | no disponible | no disponible |

Rendimiento en hardware: v2 Flagship (176,9 KB) ejecuta 4 s de audio en 630,46 ms en un ESP32-P4 real (6,34 veces mas rapido que tiempo real) con un arena de 44,9 KB.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en microcontroladores, no en GPU.
- Memoria en dispositivo: arena de 44,9 KB para v2 Flagship; fichero de modelo de 84,7 KB a 272,6 KB segun variante.
- Hardware objetivo: ESP32-P4 (verificado); ESP32-C6 mencionado como candidato pero sin microfono en el dispositivo original; el autor indica que la placa objetivo final no esta decidida.
- Cabe en cualquier microcontrolador con suficiente flash y RAM para TFLite Micro; no requiere GPU de consumo.
- Despliegue: TFLite / TFLite Micro; el entrenamiento usa TensorFlow y Keras en Python.
- Latencia: 630,46 ms por 4 s de audio en ESP32-P4 (v2 Flagship).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | CER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictarisASR v2.5 Large | 272,6 KB | ventanas de audio | 24,52 % (FLEURS float) | MIT | Hugging Face (inviolus/DictarisASR) |
| DictarisASR v2 Flagship | 176,9 KB | ventanas de audio | no disponible | MIT | Hugging Face (inviolus/DictarisASR) |
| Whisper tiny (referencia) | ~39 M parametros | 30 s de audio | no disponible en esta ficha | MIT | OpenAI / Hugging Face |

No se dispone en la informacion proporcionada de comparativas directas con otros modelos TinyML de ASR en turco. Whisper tiny se incluye solo como referencia de orden de magnitud; no se han verificado sus cifras de CER en turco dentro de esta ficha.

## Limitaciones y advertencias

- El clasificador de comandos no esta entrenado todavia: el autor declara que la grabacion del dataset y la superacion del umbral de precision no se han producido.
- La placa objetivo final no esta decidida; el ESP32-C6 del dispositivo original no tiene microfono.
- El baseline CTC es explicitamente de investigacion y no debe usarse en produccion segun la propia model card.
- El CER del baseline es alto (24,52 % en el mejor caso float sobre FLEURS), por lo que la transcripcion abierta tiene una calidad limitada.
- Solo soporta turco; no hay capacidades multilingues.
- Riesgo de confusion entre comandos acusticamente proximos y de falsos positivos en la clase wake; las clases unknown y silence mitigan pero no eliminan este riesgo.
- El orden de etiquetas de commands.v1.json queda fijado una vez desplegado el modelo; cambiarlo invalida los pesos entrenados.
- La licencia MIT permite uso comercial, pero parte de los datos de entrenamiento son grabaciones personales no publicadas, lo que limita la reproducibilidad exacta de los resultados.
- No se publican pesos en safetensors ni GGUF; el ecosistema de despliegue se limita a TFLite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inviolus/erdem-asr-tr-baseline
- Familia DictarisASR v2.5: https://huggingface.co/inviolus/DictarisASR
- Repositorio del dispositivo makeshift-flipper: https://github.com/ErdemWilkinson/makeshift-flipper
- Dataset Mozilla Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
