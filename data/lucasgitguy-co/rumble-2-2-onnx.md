# Lucasgitguy-co/Rumble-2.2-ONNX

## Resumen

Rumble-2.2-ONNX es la exportación a grafos ONNX del modelo de reconocimiento automático del habla Rumble-2.2, publicada por el usuario Lucasgitguy-co. El modelo sigue el diseño Qwen3-ASR y está empaquetado para su uso con la librería sherpa-onnx, lo que permite desplegar transcripción de audio en entornos ligeros sin depender de PyTorch. El repositorio incluye un frontend convolucional, un encoder y un decoder separados, además del tokenizador, con variantes en FP32 e INT8.

La relevancia de esta ficha es doble. Por un lado, ofrece una vía práctica para ejecutar un modelo ASR en producción mediante ONNX Runtime. Por otro, la propia model card es inusualmente honesta: el autor indica explícitamente que la «gate» de calidad ha fallado, y que Rumble-2.2 solo es la mejor opción medida para galés y para suajili en Common Voice. Para el resto de idiomas, el modelo original Rumble-2-Flash es igual o mejor.

El paquete ocupa 3,0 GB en total. El decoder tiene una caché KV fija de 512 posiciones compartida entre el prompt, los tokens de audio y la salida, lo que limita el audio de entrada a unos 25 segundos por utterance. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder estilo Qwen3-ASR, exportado a grafos ONNX (frontend convolucional + encoder + decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Cache KV fija de 512 posiciones, compartida entre prompt, tokens de audio y salida; audio de hasta ~25 segundos por utterance |
| Tipos de cuantizacion | FP32 (encoder.onnx 669 MB, decoder.onnx 1,6 GB) e INT8 dinamica (encoder.int8.onnx 169 MB, decoder.int8.onnx 407 MB) |
| Idiomas soportados | No se declara una lista cerrada; la model card evalua gales, suajili, neerlandes, aleman, japones e ingles. El idioma se pasa como opcion en tiempo de inferencia |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.onnx, decoder.onnx y variantes int8), mas carpeta tokenizer/ |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-ASR, un modelo de reconocimiento del habla con un frontend convolucional que procesa la forma de onda, un encoder que genera representaciones acusticas y un decoder autorregresivo que produce texto condicionado por un prompt de idioma. La exportacion a ONNX se realizo desde los safetensors fusionados en BF16 con el script `scripts/qwen3-asr/export_onnx.py` del repositorio sherpa-onnx (commit a6c85a24), usando los parametros `--max-total-len 512 --verify`. El paso de verificacion comparo la salida con PyTorch y obtuvo una diferencia maxima de logits en el decoder de 0,0004, lo que indica una fidelidad numerica muy alta de la exportacion.

La cuantizacion INT8 corresponde a la cuantizacion dinamica de pesos que aplica el propio script de exportacion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo base es Rumble-2.2, a su vez derivado de Reson8/Rumble-2-Flash, y la model card remite a la tarjeta principal para los resultados completos.

## Capacidades

- Transcripcion de voz a texto en multiples idiomas, con el idioma indicado explicitamente mediante la opcion `language` del stream.
- Procesamiento de audio mono a 16 kHz, cargado tipicamente con librosa.
- Ejecucion en dos precisiones: FP32 para maxima fidelidad e INT8 para reducir huella de memoria y disco.
- Integracion con sherpa-onnx (probado con la version 2.0.3) mediante `OfflineRecognizer.from_qwen3_asr`.
- Ejecucion alternativa de los mismos grafos con onnxruntime a traves de `ov_transcribe.py --engine onnx` del repositorio OpenVINO.
- Decodificacion greedy con un limite configurable de tokens nuevos (`max_new_tokens`, 400 en el ejemplo).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de notas de voz cortas: el limite de unos 25 segundos por utterance encaja con mensajes de mensajeria o dictado rapido; se usaria el decoder INT8 para reducir memoria en servidores modestos.
- Subtitulado de clips breves en gales: es el escenario donde el autor reporta la mejor ventaja relativa frente a alternativas, con una tasa de error del 37,90 % en FLEURS con Transformers y 41,33 % con ONNX INT8.
- Procesamiento por lotes en CPU sin GPU: al ser grafos ONNX con variante INT8, se puede desplegar con onnxruntime en maquinas sin acelerador, troceando el audio en segmentos de menos de 25 segundos.
- Pipeline de investigacion en reconocimiento del habla para suajili en Common Voice: la model card indica que Rumble-2.2 es la mejor opcion medida en ese corpus concreto.
- Evaluacion comparativa de frontends ASR: el repositorio permite reproducir la comparacion entre sherpa-onnx y el procesador de Transformers, util para estudiar como el frontend de audio afecta a la tasa de error.
- Integracion en aplicaciones de escritorio o embebidas: el tamaño del encoder INT8 (169 MB) y del decoder INT8 (407 MB) permite empaquetar el modelo en distribuciones ligeras con sherpa-onnx.
- Prototipado rapido de transcripcion multilingue en Python: el ejemplo de la model card se ejecuta con pocas lineas y sirve para validar un caso de uso antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre las mismas 20 muestras de test de FLEURS por idioma (semilla 2101), decodificacion greedy y idioma indicado. El autor advierte que 20 clips es una muestra pequena y que diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y ficheros | Gales | Suajili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37,90 | 26,86 | 4,63 | 4,10 | 6,23 | 3,55 |
| ONNX FP32 (sherpa-onnx) | 43,75 | 27,82 | 5,63 | 4,10 | 5,90 | 3,55 |
| ONNX INT8 (sherpa-onnx) | 41,33 | 28,06 | 5,63 | 4,30 | 7,12 | 3,55 |
| OpenVINO FP16 (ov_transcribe.py) | 38,91 | 26,86 | 4,63 | 4,10 | 6,67 | 3,55 |

El autor senala que sherpa-onnx queda entre 3 y 6 puntos por detras de Transformers en gales, y atribuye la diferencia al frontend de audio y a la construccion del prompt de sherpa-onnx, no a los pesos exportados, ya que la ruta OpenVINO con los mismos grafos iguala a Transformers. La ruta `ov_transcribe.py --engine onnx` no fue puntuada en esta tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; en INT8 el conjunto encoder mas decoder suma unos 576 MB de pesos, y en FP32 unos 2,27 GB, a lo que hay que anadir activaciones y cache KV.
- GPU recomendadas: no se especifican; el ejemplo de la model card usa CPU con `num_threads=4`. La referencia a MPS fp16 en la tabla corresponde a la ejecucion con Transformers, no a los grafos ONNX.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos INT8, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: sherpa-onnx 2.0.3 (probado), onnxruntime mediante `ov_transcribe.py --engine onnx`, y OpenVINO FP16 a traves del repositorio OpenVINO del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.2-ONNX | no disponible | Cache KV 512, ~25 s por utterance | Ver tabla de benchmarks (gales 41,33 % INT8; ingles 3,55 %) | Apache 2.0 | ONNX en Hugging Face |
| Rumble-2.2 (safetensors) | no disponible | no disponible | Mejor en gales y suajili en Common Voice segun el autor | Apache 2.0 | Hugging Face |
| Rumble-2.1 | no disponible | no disponible | Recomendado por el autor para suajili en FLEURS | no disponible | Hugging Face |
| Rumble-2-Flash | no disponible | no disponible | Igual o mejor que 2.2 en el resto de idiomas segun el autor | Apache 2.0 (segun la model card) | Hugging Face |

No se dispone de datos de parametros ni de contexto de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara explicitamente que la gate de calidad ha fallado: el modelo solo es la mejor opcion medida para gales y para suajili en Common Voice; para suajili en FLEURS se recomienda Rumble-2.1 y para el resto de idiomas Rumble-2-Flash es igual o mejor.
- El decoder tiene una cache KV fija de 512 posiciones compartida entre prompt, audio y salida, lo que limita el audio a unos 25 segundos; audios mas largos requieren troceado manual.
- La evaluacion se basa en 20 clips por idioma, una muestra muy pequena; las diferencias de uno o dos puntos porcentuales no son significativas.
- La ruta sherpa-onnx pierde entre 3 y 6 puntos en gales frente a Transformers por el frontend de audio y el prompt; para maxima fidelidad en Python conviene usar `ov_transcribe.py --engine onnx`.
- El repositorio no registra descargas ni likes y el autor es un usuario individual, no un laboratorio consolidado; conviene tratar la calidad y el mantenimiento como inciertos.
- No se documentan sesgos, tasas de alucinacion ni cobertura completa de idiomas; la lista de idiomas soportados no esta disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base y los datos de entrenamiento originales mantengan esa compatibilidad.
- El rendimiento en ingles, neerlandes y aleman es razonable (3,55 % a 5,63 % de WER), pero el gales queda en torno al 40 %, lo que limita su uso en produccion para ese idioma sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Repositorio OpenVINO del mismo autor: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
