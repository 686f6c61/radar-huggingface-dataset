# anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn

## Resumen
ResNet26t-ra2 INT8 — ONNX / TFLite / QNN es una version cuantizada a 8 bits del modelo de clasificacion de imagenes timm/resnet26t.ra2_in1k, publicado por el usuario anan19990108. El modelo clasifica una imagen RGB de 224x224 pixeles en una de las 1.000 clases de ImageNet. Se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el DSP HTP de Qualcomm, con pesos y activaciones en INT8.

La relevancia de esta publicacion es practica: ofrece artefactos listos para ejecucion en CPU con ONNX Runtime o LiteRT, y en hardware Qualcomm (QCS8550) mediante el backend QNN. El autor reporta perdidas de precision inferiores a 1 punto porcentual respecto al modelo FP32 original en tres conjuntos de validacion de ImageNetV2, y reducciones de latencia p95 de entre el 18,9% y el 22,9% frente a una referencia reconstruida con el flujo por defecto de Qualcomm AI Hub.

El modelo base es una ResNet con atencion de cuello de botella (ResNet-T) y entrenamiento con receta RA2 de timm, de aproximadamente 16 millones de parametros en FP32. La version cuantizada ocupa unos 15,5 MiB por formato. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-T (resnet26t) con atencion de cuello de botella, variante ra2_in1k de timm |
| Parametros totales | No disponible en la informacion proporcionada (el checkpoint base resnet26t tiene del orden de 16 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8: pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (15,53 MiB), TFLite (15,70 MiB), QNN context.bin (15,51 MiB) |

## Arquitectura y entrenamiento
El modelo es una red convolucional ResNet-T, una variante de ResNet que incorpora un modulo de atencion de cuello de botella en el bloque final. El checkpoint base timm/resnet26t.ra2_in1k se entreno con la receta RA2 de timm sobre ImageNet-1k, con aumentos de datos y regularizacion propios de esa receta. La ficha no detalla el numero de tokens ni la composicion del dataset, ya que no se trata de un modelo de lenguaje.

La cuantizacion a INT8 se aplico de forma independiente para cada formato de despliegue. El modelo incorpora la normalizacion en su interior: la entrada son pixeles RGB en bruto, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. El autor indica que la referencia de comparacion se reconstruyo con el flujo W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibracion de 400 imagenes, manteniendo E/S en coma flotante, mientras que este modelo usa E/S en bytes.

## Capacidades
- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite).
- Inferencia acelerada en DSP HTP de Qualcomm (QCS8550) mediante el backend QNN y QAIRT 2.47.0.260601114230.
- Normalizacion integrada en el grafo: acepta pixeles RGB en bruto sin preprocesado externo de media y desviacion.
- Salida con cinco IDs de clase, etiquetas y probabilidades cuantizadas.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso
- Clasificacion de imagenes en el borde (edge): el modelo cabe en 15,5 MiB y se ejecuta en CPU o en el HTP de un SoC Qualcomm, lo que permite clasificar fotos en dispositivos con recursos limitados sin conexion a la nube.
- Filtrado y moderacion de contenido visual: clasificar rapidamente imagenes subidas por usuarios en una de las 1.000 categorias de ImageNet para enrutar o bloquear contenido antes de un analisis mas costoso.
- Etiquetado automatico de bibliotecas de imagenes: procesar lotes de fotos en un servidor Linux con ONNX Runtime y asignar etiquetas de ImageNet para organizar o indexar colecciones.
- Pipeline de vision en movil con LiteRT: integrar el modelo TFLite en una aplicacion Android o Linux embebido para clasificacion en tiempo real con latencias p95 en torno a 1 ms en el HTP de QCS8550 (segun el autor, excluyendo E/S de fichero y creacion de contexto).
- Prototipado de modelos cuantizados: servir como referencia reproducible de cuantizacion W8A8 con E/S en bytes para comparar con otras tecnicas de cuantizacion o con el modelo FP32.
- Clasificacion en robots o camaras industriales: usar el contexto QNN nativo en un SoC Qualcomm para clasificar objetos en un flujo de video con baja latencia y sin GPU dedicada.
- Evaluacion de despliegue en Qualcomm AI Hub: el modelo y sus scripts de inferencia sirven para validar el flujo de compilacion QNN y medir latencias en hardware real.

## Benchmarks y rendimiento
El autor reporta precision Top-1 / Top-5 en tres conjuntos de ImageNetV2, comparando FP32 con los tres formatos cuantizados:

| Conjunto ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 64,24% / 84,59% | 64,00% / 84,48% | 64,00% / 84,48% | 64,00% / 84,48% |
| disjoint | 3.902 | 72,40% / 91,88% | 72,32% / 91,44% | 72,32% / 91,44% | 72,32% / 91,44% |
| topimages-confirm | 3.869 | 81,99% / 96,15% | 82,14% / 96,28% | 82,14% / 96,28% | 82,14% / 96,28% |

La perdida relativa es inferior a 1 punto porcentual en todos los casos. El autor advierte de que el preprocesado difiere de los benchmarks del publicador y del paper, que el solapamiento con el preentrenamiento es desconocido y que no se midio la validacion completa de ImageNet-1k.

Latencias p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,511 | 1,165 | 22,9% |
| tflite | 1,304 | 1,058 | 18,9% |
| nativo | 2,977 | 2,343 | 21,3% |

La referencia se reconstruyo con el flujo W8A8 por defecto de Qualcomm AI Hub y un conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. El autor indica que la comparacion mide artefactos desplegables con distintos presupuestos de optimizacion, no algoritmos de cuantizacion aislados.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: unos 15,5 MiB de pesos en INT8 por formato; el consumo total de memoria depende del runtime y del buffer de activaciones, no disponible en la ficha.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para CPU (ONNX Runtime, LiteRT) y para el DSP HTP de Qualcomm (QCS8550).
- Cabe en cualquier GPU de consumo, aunque no es su objetivo; tambien cabe en CPU y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT (CPU y delegado QNN en Linux), QNN nativo con qnn-net-run y libQnnHtp.so en Linux aarch64.
- Latencia y throughput: p95 de 1,058 ms (TFLite), 1,165 ms (ONNX) y 2,343 ms (nativo) en QCS8550 HTP, segun el autor, con 10 calentamientos y 500 imagenes por ejecucion en orden ABBABAAB.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; para inferencia nativa, RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y bibliotecas de runtime/DSP del objetivo, suministradas aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet26t-ra2 INT8 (este) | No disponible (base resnet26t) | 224x224 RGB | INT8 W8A8 en ONNX, TFLite, QNN | Apache-2.0 | Hugging Face, 72 descargas |
| timm/resnet26t.ra2_in1k | No disponible (base resnet26t) | 224x224 RGB | FP32 | Apache-2.0 | Hugging Face (modelo base) |
| Otras ResNet cuantizadas INT8 | No disponible | No disponible | INT8 | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se incluye comparacion numerica de rendimiento.

## Limitaciones y advertencias
- Modelo de clasificacion de imagenes: no genera texto, no razona, no soporta tool calling ni agentes.
- Solo clasifica en las 1.000 clases de ImageNet; no detecta objetos ni segmenta, y las clases fuera de ese conjunto se asignaran a la mas cercana.
- Preprocesado distinto al de los benchmarks del publicador y del paper; el solapamiento con el preentrenamiento es desconocido, por lo que las cifras de precision no son directamente comparables con las publicadas para el modelo base.
- No se midio la validacion completa de ImageNet-1k; las cifras proceden de subconjuntos de ImageNetV2.
- La comparacion de latencia se hace contra una referencia reconstruida por el autor, no contra un modelo oficial de Qualcomm, y con presupuestos de optimizacion distintos.
- El contexto QNN nativo esta probado solo en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras plataformas no estan verificadas.
- La inferencia nativa requiere bibliotecas de runtime y DSP suministradas aparte por el usuario.
- Licencia Apache-2.0 para el modelo, pero las etiquetas de WordNet tienen su propia licencia (THIRD_PARTY_LICENSES.txt), que debe revisarse para uso comercial.
- El repositorio figura con 0,0 GB de tamano y 72 descargas; la disponibilidad y el mantenimiento a largo plazo no estan garantizados.

## Enlaces
- Hugging Face: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet26t.ra2_in1k
- Checkpoint original: https://huggingface.co/timm/resnet26t.ra2_in1k/resolve/3dbfc891fe1d40740d8d5586227bd64c3664383c/model.safetensors
- ONNX: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- QNN context: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Licencia: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros (etiquetas WordNet): https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluacion: https://huggingface.co/anan19990108/resnet26t-ra2-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
