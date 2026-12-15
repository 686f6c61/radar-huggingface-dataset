# anan19990108/seresnext26d-32x4d-bt-int8

## Resumen

SE-ResNeXt26d-32x4d-bt INT8 es una version cuantizada a 8 bits (pesos y activaciones, W8A8) del modelo de clasificacion de imagenes timm/seresnext26d_32x4d.bt_in1k, una red convolucional SE-ResNeXt con profundidad 26 y factor de expansion 32x4d, preentrenada en ImageNet-1k. El autor, anan19990108, publica el modelo en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm (QCS8550, Linux aarch64). Clasifica un recorte RGB de 224x224 pixeles en 1.000 clases de ImageNet.

El modelo resuelve el problema de desplegar un clasificador de imagenes convolucional con baja latencia y huella reducida en dispositivos edge con aceleracion NPU de Qualcomm. Los tres artefactos ocupan entre 16,48 y 16,77 MiB, frente a un checkpoint FP32 de mayor tamano, y el autor reporta reducciones de latencia p95 del 19,4% al 22,0% respecto a una referencia reconstruida con la configuracion W8A8 por defecto de Qualcomm AI Hub. La perdida de precision Top-1 y Top-5 frente a FP32 se mantiene por debajo de 1 punto porcentual en los tres conjuntos de evaluacion medidos.

Es relevante ahora porque incluye el modelo completo con normalizacion integrada, entrada de bytes RGB crudos y un contrato de tensores documentado, lo que simplifica la integracion en pipelines de inferencia en produccion sobre dispositivos moviles y embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNeXt26d-32x4d (CNN con modulos Squeeze-and-Excitation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clases en ingles via WordNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite y QNN context (binario nativo para HTP) |

## Arquitectura y entrenamiento

La arquitectura base es SE-ResNeXt26d-32x4d, una red neuronal convolucional con bloques residuales y modulos Squeeze-and-Excitation, derivada del modelo timm/seresnext26d_32x4d.bt_in1k. El sufijo "bt" indica entrenamiento con el recipe de timm sobre ImageNet-1k. La variante publicada aplica cuantizacion post-entrenamiento W8A8 con un conjunto de calibracion de 400 imagenes, segun se describe en la model card.

El modelo integra la normalizacion en el propio grafo: la entrada es RGB crudo en bytes, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. El autor indica que la evaluacion compara FP32 con las tres rutas HTP ejecutadas de forma independiente usando el mismo recorte bilineal de 224 pixeles, y que el solapamiento con el conjunto de preentrenamiento es desconocido. No se detalla el numero de tokens ni la composicion del dataset de entrenamiento original.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia cuantizada INT8 en tres runtimes: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y QNN delegate) y QNN nativo sobre HTP de Qualcomm.
- Devuelve las cinco clases mas probables con IDs, etiquetas y probabilidades cuantizadas.
- Normalizacion integrada en el modelo: no requiere preprocesado externo de media y desviacion tipica.
- Entrada de bytes RGB crudos, lo que elimina conversion a float en el pipeline de despliegue.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Clasificacion de imagenes en dispositivos moviles y edge: el modelo ONNX o TFLite de ~16,5 MiB cabe en memoria de un telefono o placa embebida y clasifica recortes 224x224 con latencia p95 de 1,161 ms (TFLite) o 1,389 ms (ONNX) en QCS8550 HTP.
- Aceleracion en NPU de Qualcomm: el contexto QNN nativo se ejecuta sobre el HTP de QCS8550 con QAIRT 2.47.0.260601114230, con latencia p95 de 2,682 ms end-to-end incluyendo decodificacion JPEG, recorte, empaquetado e inferencia.
- Filtrado y moderacion de contenido visual: un clasificador ImageNet rapido permite etiquetar imagenes entrantes en un servicio de subida y derivar reglas de moderacion por categoria de objeto.
- Clasificacion en camaras de seguridad o IoT: el modelo TFLite puede ejecutarse con el delegate QNN en Linux aarch64 sobre imagenes capturadas por sensores, con throughput adecuado para analisis en tiempo real.
- Indexado y busqueda visual: generar etiquetas de clase para catalogos de imagenes en pipelines batch, usando el modelo ONNX en CPU para lotes grandes sin GPU.
- Prototipado de aplicaciones de reconocimiento de objetos: el paquete incluye scripts de inferencia (examples/infer.py) y etiquetas (assets/labels.json) para validar rapidamente un flujo de clasificacion en host Linux con Python 3.12.
- Benchmarking de cuantizacion y despliegue: sirve como referencia reproducible para comparar latencia y precision entre ONNX, TFLite y QNN nativo en hardware Qualcomm.

## Benchmarks y rendimiento

Precision en ImageNetV2 (mismo recorte bilineal de 224 pixeles para FP32 y las tres rutas HTP):

| Split | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 65,04% / 85,38% | 64,76% / 84,96% | 64,76% / 84,96% | 64,76% / 84,96% |
| disjoint | 3.902 | 73,30% / 92,41% | 72,73% / 91,59% | 72,73% / 91,59% | 72,73% / 91,59% |
| topimages-confirm | 3.869 | 81,70% / 96,82% | 81,52% / 96,41% | 81,52% / 96,41% | 81,52% / 96,41% |

Latencia p95 end-to-end en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (mediana de cuatro valores p95 por brazo, 10 warmups y 500 imagenes por ejecucion):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,781 | 1,389 | 22,0% |
| tflite | 1,447 | 1,161 | 19,8% |
| nativo | 3,327 | 2,682 | 19,4% |

La referencia es una reconstruccion desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. No se midio la validacion completa de ImageNet-1k.

## Requisitos de hardware

- Huella de almacenamiento: 16,48 MiB (ONNX), 16,77 MiB (TFLite) y 16,64 MiB (QNN context); el repo completo ocupa 0,1 GB.
- Inferencia en CPU: ONNX Runtime y LiteRT en CPU de host Linux, sin requisitos de GPU.
- Aceleracion NPU: QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230 para el contexto QNN nativo y los delegates QNN de ONNX/TFLite.
- GPU dedicada: no disponible; el modelo esta orientado a CPU y NPU de Qualcomm, no a GPU de servidor.
- Cabe en cualquier dispositivo con ~17 MiB de memoria libre, incluidos telefonos moviles y placas embebidas.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), LiteRT/TFLite (CPU y QNN delegate), QNN nativo con qnn-net-run y libQnnHtp.so.
- Latencia p95 medida en QCS8550 HTP: 1,161 ms (TFLite), 1,389 ms (ONNX) y 2,682 ms (nativo), incluyendo decodificacion JPEG, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de referencia documentado es el modelo base timm/seresnext26d_32x4d.bt_in1k en FP32, frente al cual esta version INT8 pierde menos de 1 punto porcentual en Top-1 y Top-5 en los tres splits evaluados, y una referencia W8A8 reconstruida con Qualcomm AI Hub frente a la cual mejora la latencia p95 entre un 19,4% y un 22,0%.

## Limitaciones y advertencias

- La evaluacion de precision se realizo sobre tres splits de ImageNetV2, no sobre la validacion completa de ImageNet-1k; el rendimiento en dominios distintos de ImageNet no esta caracterizado.
- El solapamiento entre los datos de preentrenamiento y los conjuntos de evaluacion es desconocido, por lo que las cifras de precision pueden estar optimistas.
- La comparativa de latencia se hace contra una referencia reconstruida localmente con distinto presupuesto de optimizacion y con E/S float en lugar de bytes; no aísla el efecto del algoritmo de cuantizacion.
- El contexto QNN nativo solo esta probado en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras versiones de runtime o hardware pueden requerir recompilacion.
- Las etiquetas de clases provienen de WordNet y tienen su propia licencia (THIRD_PARTY_LICENSES.txt), distinta de la Apache-2.0 del modelo.
- Al ser un clasificador de 1.000 clases de ImageNet, no detecta objetos fuera de ese vocabulario ni proporciona cajas delimitadoras.
- No se documentan sesgos especificos del modelo; al derivar de ImageNet-1k hereda los sesgos de dicho dataset.
- El paquete requiere Python 3.12 en host Linux para los scripts de ejemplo; el despliegue nativo necesita RUNTIME_DIR con qnn-net-run y librerias HTP/DSP suministradas aparte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8
- Modelo base: https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/seresnext26d_32x4d.bt_in1k/resolve/1214c4b9e7470f613b1ffb1f3c0243ce2736b925/model.safetensors
- Repositorio de artefactos ONNX/TFLite/QNN: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8-onnx-tflite-qnn
- Contrato de tensores: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/assets/labels.json
- Detalles de evaluacion: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/evaluation/results.json
- Licencia Apache-2.0: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/LICENSE
- Checksums: https://huggingface.co/anan19990108/seresnext26d-32x4d-bt-int8/blob/main/SHA256SUMS
