# mikasa0231/Haas-ja-v1.0-dialogue-sherpa-onnx-int8-fast

## Resumen

Haas-ja-v1.0-dialogue-sherpa-onnx-int8-fast es una conversion no oficial del encoder del modelo de reconocimiento automatico del habla (ASR) en japones dena-ai/Haas-ja-v1.0-dialogue, publicada por el usuario mikasa0231. El objetivo es reducir el coste de inferencia en CPU: se sustituyen 50 convoluciones pointwise 1x1 en int8 por multiplicaciones de matrices equivalentes y 217 multiplicaciones de matrices en 4 bits por versiones en int8, sin reentrenamiento. El paquete resultante se distribuye para sherpa-onnx en formato ONNX.

La arquitectura es NeMo TDT (Token-and-Duration Transducer), con encoder, decoder, joiner y fichero de tokens separados. El modelo trabaja exclusivamente con audio en japones a 16 kHz mono y no es de streaming: procesa el audio segmentado de una sola vez. Es relevante porque demuestra una via practica para llevar un ASR de conversacion a CPU de consumo con una perdida de calidad practicamente nula en las pruebas locales del autor.

Segun las mediciones del propio autor sobre un Intel Core i7-13700H con sherpa-onnx 2.0.4 y 2 hilos, el tiempo de proceso por duracion de audio pasa de 0,23 a 0,042, con un CER en FLEURS ja_jp dev (135 enunciados) de 3,36 % frente al 3,32 % del paquete de origen, a cambio de un encoder de 655 MB frente a 453 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo TDT (Token-and-Duration Transducer): encoder, decoder, joiner y tokens separados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo offline no streaming, procesa el audio segmentado completo) |
| Tipos de cuantizacion | int8 (int8 en convoluciones pointwise y en multiplicaciones de matrices; el origen de las int8 son pesos 4 bits) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.tuned.onnx, decoder.onnx, joiner.onnx) mas tokens.txt |

## Arquitectura y entrenamiento

El modelo base es de tipo transducer TDT de NeMo, con arquitectura encoder-decoder-joiner y decodificacion por duracion de token. El paquete de este repositorio incluye `encoder.tuned.onnx`, `decoder.onnx`, `joiner.onnx` y `tokens.txt`. Respecto al paquete de origen mikasa0231/Haas-ja-v1.0-dialogue-onnx-quantized, solo cambia el encoder: 50 convoluciones pointwise 1x1 en int8 se reescriben como multiplicaciones de matrices int8 (misma operacion, mas rapida en ONNX Runtime) y 217 multiplicaciones de matrices en 4 bits pasan a int8. Los pesos int8 se derivan del fichero en 4 bits, no de los pesos en coma flotante originales, por lo que la precision perdida en la cuantizacion a 4 bits no se recupera.

No hubo reentrenamiento ni ajuste fino: es una conversion de formato y precision. La cadena de origen es dena-ai/Haas-ja-v1.0-dialogue, desarrollado por DeNA y Third Intelligence; esta conversion es no oficial y no cuenta con su respaldo. El script empleado para la reescritura es `tune.py`, invocable como `python tune.py encoder.quantized.onnx encoder.tuned.onnx 8`. Una URL terminada en `#tdt` incrustada en el encoder permite a sherpa-onnx identificarlo como TDT; procede del paquete original y podria dejar de aceptarse en versiones futuras.

## Capacidades

- Reconocimiento automatico del habla en japones, offline y por segmentos completos de audio.
- Entrada de audio a 16 kHz mono en punto flotante de 32 bits (por ejemplo, leido con soundfile).
- Decodificacion mediante el decodificador `OfflineRecognizer.from_transducer` de sherpa-onnx con `model_type="nemo_transducer"` y `feature_dim=128`.
- Ejecucion en CPU con hilos configurables (`num_threads`).
- No soporta streaming: requiere entregar el audio ya segmentado.
- No incorpora vision, audio generativo, tool calling ni modo de razonamiento; es un modelo puramente ASR.
- Multilingue: no; unicamente japones.

## Casos de uso

- Transcripcion de reuniones y llamadas en japones en entornos sin GPU: al ser offline sobre segmentos ya cortados, encaja en pipelines de dictado o grabaciones divididas por deteccion de actividad de voz, con un coste de CPU muy inferior al paquete de partida.
- Atencion al cliente automatizada en japones: la transcripcion de llamadas grabadas y su envio posterior a un LLM para extraccion de intencion o cumplimiento de calidad; el modelo aporta el paso ASR y su licencia Apache 2.0 facilita el despliegue comercial.
- Subtitulado y generacion de actas de contenido audiovisual en japones: el procesado por segmentos offline permite transcribir lotes de clips en un servidor de CPU sin dedicar GPU.
- Analisis de conversaciones para investigacion: el CER de ~3,3 % en FLEURS ja_jp dev lo hace util para datasets de habla conversacional en japones, con la ventaja de que el modelo es ejecutable en un portatil.
- Integracion en aplicaciones de escritorio o moviles de bajo consumo: el paquete sherpa-onnx funciona en Windows x64 (verificado con 2.0.4) y permite empaquetar ASR japones dentro de una aplicacion local sin dependencias de la nube.
- Pipelines de transcripcion masiva en CPU: con un tiempo de proceso por duracion de audio de 0,042 en 2 hilos, es apto para reprocesar archivos de audio en batch en infraestructura sin acelerador.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor comparan el repositorio con el paquete de origen. Son comprobaciones locales, no un benchmark formal, y el CER ignora signos de puntuacion.

| Metrica | Paquete de origen | Este repositorio |
|---|---:|---:|
| Tamano del encoder | 453 MB | 655 MB |
| Tiempo por duracion de audio (2 hilos) | 0,23 | 0,042 |
| Tiempo de CPU por duracion de audio (2 hilos) | 0,51 | 0,141 |
| Memoria pico del proceso | 1191 MB | 1260 MB |
| CER, FLEURS ja_jp dev (135 enunciados) | 3,32 % | 3,36 % |

De 135 transcripciones, 121 son identicas al paquete de origen y el 0,40 % de los caracteres difiere. La velocidad y la memoria se midieron con 8 enunciados (115 segundos) en un Intel Core i7-13700H con sherpa-onnx 2.0.4 y configuracion por defecto. No hay resultados de benchmarks estandar (MMLU, HumanEval, etc.) porque el modelo es de ASR.

## Requisitos de hardware

- VRAM: no aplica; es un modelo disenado para CPU y el autor no lo ha probado en GPU.
- Memoria RAM: alrededor de 1,26 GB de pico en el proceso medido por el autor.
- GPU recomendadas: no aplica para esta version; en GPU no hay datos de rendimiento.
- Cabe en CPU de consumo: la medicion se realizo en un Intel Core i7-13700H con 2 hilos; no hay datos de otros procesadores.
- Despliegue: sherpa-onnx 2.0.4 (probado en Windows x64) con `OfflineRecognizer.from_transducer`; requiere `sherpa-onnx`, `soundfile` y `numpy`.
- Latencia y throughput: tiempo de proceso por duracion de audio de 0,042 y tiempo de CPU por duracion de audio de 0,141 en la configuracion indicada.
- Tolerancia a versiones: la marca `#tdt` en el encoder procede del paquete de origen y podria no ser aceptada por versiones futuras de sherpa-onnx.

## Comparativa con modelos similares

| Modelo | Formato | Tamano del encoder | CER FLEURS ja_jp dev | Velocidad (tiempo/audio, 2 hilos) | Licencia |
|---|---|---:|---:|---:|---|
| Este repositorio | ONNX int8, sherpa-onnx | 655 MB | 3,36 % | 0,042 | Apache 2.0 |
| mikasa0231/Haas-ja-v1.0-dialogue-onnx-quantized | ONNX 4 bits, sherpa-onnx | 453 MB | 3,32 % | 0,23 | Apache 2.0 |
| dena-ai/Haas-ja-v1.0-dialogue | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |
| Otros modelos ASR japones | no disponible | no disponible | no disponible | no disponible | no disponible |

El paquete de origen en ONNX con cuantizacion de 4 bits es la alternativa directa: pesa unos 200 MB menos y obtiene un CER marginalmente mejor, pero es mas lento en CPU. El modelo base de DeNA es el origen de la cadena y no se dispone de datos comparativos de sus archivos nativos.

## Limitaciones y advertencias

- Conversion no oficial: no ha sido realizada ni respaldada por DeNA ni por Third Intelligence; conviene revisar `LICENSE` y `NOTICE` del paquete.
- Precision: no es mas preciso que el original; la cuantizacion a 4 bits del origen no se recupera al pasar a int8. El CER puede variar en dominios distintos de FLEURS.
- Sin streaming: el modelo exige audio ya segmentado; no sirve para dictado en tiempo real continuo.
- Un solo idioma: unicamente japones; el uso con audio en otros idiomas no esta soportado.
- Entrada fija: 16 kHz mono; el remuestreo y la mezcla a mono deben hacerse antes de la inferencia.
- Mediciones limitadas: las cifras de velocidad y memoria provienen de un unico CPU (i7-13700H) y 8 enunciados; su extrapolacion a otros equipos no esta verificada.
- Compatibilidad futura: la marca `#tdt` incrustada en el encoder podria romperse con versiones futuras de sherpa-onnx.
- Sin datos de sesgo, alucinacion en transcripcion ni evaluacion en hablantes o acentos fuera de los conjuntos medidos.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos correspondientes; al ser un derivado, deben conservarse los avisos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/mikasa0231/Haas-ja-v1.0-dialogue-sherpa-onnx-int8-fast
- Paquete de origen (ONNX cuantizado): https://huggingface.co/mikasa0231/Haas-ja-v1.0-dialogue-onnx-quantized
- Modelo base: https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue
- Otros enlaces (paper, blog, repositorio, demo): no disponibles en la informacion proporcionada.
