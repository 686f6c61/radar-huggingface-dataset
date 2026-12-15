# anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetX-002-pycls INT8 es un paquete de artefactos cuantizados a 8 bits del modelo de clasificación de imágenes `timm/regnetx_002.pycls_in1k`, publicado por el usuario anan19990108. Incluye tres formatos listos para despliegue: ONNX (2,76 MiB), TFLite (2,87 MiB) y un contexto nativo QNN para el HTP de Qualcomm (3,75 MiB). El modelo clasifica un recorte RGB de 224x224 píxeles en 1.000 clases de ImageNet.

La relevancia de esta publicación no está en la arquitectura base (una RegNetX-002 de 2019, muy pequeña) sino en el empaquetado: pesos y activaciones en int8, entrada en bytes crudos RGB con la normalización integrada en el grafo, y artefactos verificados en tres rutas de ejecución sobre Linux aarch64 (ONNX Runtime, LiteRT y el HTP de un QCS8550). Es un ejemplo práctico de cuantización W8A8 con pérdida de precisión inferior a un punto porcentual respecto a FP32.

El modelo base es una red neuronal convolucional de la familia RegNet, con 3,2 millones de parámetros aproximadamente y licencia MIT. La model card documenta precisión en tres particiones de ImageNetV2 y latencias p95 en el HTP, pero no mide la validación completa de ImageNet-1k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN RegNetX (modelo base `timm/regnetx_002.pycls_in1k`) |
| Parametros totales | No disponible en la informacion proporcionada (RegNetX-002 tiene del orden de 3,2 M en el checkpoint original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (W8A8: pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (2,76 MiB), TFLite (2,87 MiB), contexto QNN binario (3,75 MiB) |
| Entrada | Bytes RGB crudos; NCHW para ONNX/nativo, NHWC con signo para TFLite; normalizacion incluida en el grafo |
| Salida | 1.000 clases ImageNet con probabilidades cuantizadas |
| Tamano del repo | 0,0 GB (artefactos pequenos) |
| Descargas / likes | 49 descargas, 0 likes |

## Arquitectura y entrenamiento

La red es una RegNetX-002, una CNN disenada mediante busqueda de espacio de diseno (RegNet) con bloques residuales y convoluciones de grupo. El checkpoint original proviene de `timm/regnetx_002.pycls_in1k`, entrenado sobre ImageNet-1k con augmentacion estandar de timm. No se detalla en la informacion proporcionada el numero de tokens ni la composicion del dataset de entrenamiento (no aplica en sentido estricto, al ser vision), ni si hubo tecnicas de regularizacion especificas mas alla del pipeline de timm.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion y empaquetado: conversion a W8A8 con una calibracion de 400 imagenes, integracion de la normalizacion dentro del grafo para aceptar bytes crudos, y generacion de tres artefactos independientes (ONNX, TFLite y contexto QNN para el HTP de Qualcomm). La model card indica que la referencia de comparacion se reconstruyo con el calibrador por defecto de Qualcomm AI Hub sobre el mismo checkpoint, no es un modelo publicado por Qualcomm, y que la comparativa de latencia mide artefactos con presupuestos de optimizacion local distintos, no algoritmos de cuantizacion aislados.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU con ONNX Runtime y LiteRT, y en acelerador HTP de Qualcomm (QCS8550) mediante QNN.
- Entrada en bytes crudos RGB con normalizacion integrada, lo que simplifica el pipeline de preprocesado en produccion.
- Salida con etiquetas y probabilidades cuantizadas (Top-5 en los ejemplos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo de pensamiento ni de capacidades de audio o video.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el artefacto TFLite de 2,87 MiB cabe en dispositivos moviles y microcontroladores con delegado LiteRT, y permite etiquetar fotos en local sin conexion.
- Aceleracion en SoC Qualcomm: el contexto QNN de 3,75 MiB se ejecuta en el HTP de un QCS8550 con latencias p95 inferiores a 1 ms (0,854 ms en TFLite, 0,887 ms en ONNX, 2,129 ms en nativo), adecuado para pipelines de camara en tiempo real.
- Filtrado previo en pipelines de vision: usar el clasificador como primera etapa para descartar o etiquetar imagenes antes de pasar a modelos mayores, reduciendo coste computacional.
- Moderacion de contenido basica: clasificar imagenes subidas por usuarios en categorias ImageNet como paso preliminar de revision.
- Prototipado rapido de aplicaciones de vision: el paquete incluye scripts de inferencia (`examples/infer.py`) y etiquetas (`assets/labels.json`) que permiten validar el modelo en minutos.
- Benchmarking de cuantizacion: sirve como referencia reproducible para comparar perdidas de precision y latencia entre ONNX, TFLite y QNN en hardware Qualcomm.
- Clasificacion en dispositivos Linux aarch64 sin GPU: la ruta ONNX Runtime en CPU ofrece 0,887 ms p95, suficiente para aplicaciones de baja latencia en embebidos.

## Benchmarks y rendimiento

Precision en ImageNetV2 (recorte bilineal de 224 px, mismo preprocesado para FP32 y las tres rutas cuantizadas):

| Particion ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 54,18% / 77,00% | 54,13% / 76,89% | 54,13% / 76,89% | 54,13% / 76,89% |
| disjoint | 3.902 | 63,10% / 85,80% | 62,97% / 86,03% | 62,97% / 86,03% | 62,97% / 86,03% |
| topimages-confirm | 3.869 | 74,18% / 92,43% | 74,52% / 92,63% | 74,52% / 92,63% | 74,52% / 92,63% |

La perdida relativa es inferior a 1 punto porcentual en todas las particiones. No se midio la validacion completa de ImageNet-1k y se desconoce el solapamiento con el pretraining.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; 10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB, mediana de cuatro p95 por brazo; incluye decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluye E/S de fichero, carga y creacion de contexto):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,291 | 0,887 | 31,3% |
| tflite | 1,096 | 0,854 | 22,0% |
| nativo | 2,729 | 2,129 | 22,0% |

La referencia se reconstruyo con el calibrador W8A8 por defecto de Qualcomm AI Hub y el mismo conjunto de calibracion de 400 imagenes; conserva E/S en float, mientras que este modelo usa E/S en bytes. La precision de la referencia se comprobo en 500 imagenes de diagnostico.

## Requisitos de hardware

- VRAM/RAM: al tratarse de un modelo de ~3 M de parametros en int8, los artefactos ocupan entre 2,76 y 3,75 MiB; la inferencia cabe en cualquier dispositivo con unos pocos MiB de memoria disponible.
- GPU recomendadas: no requiere GPU. En CPU funciona con ONNX Runtime y LiteRT; en acelerador funciona en el HTP de Qualcomm QCS8550 (Linux aarch64, QAIRT 2.47.0.260601114230).
- Cabe en GPU de consumo: si, aunque no es su caso de uso; tambien cabe en dispositivos moviles y embebidos.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecucion nativa con `qnn-net-run` y `libQnnHtp.so` (runtime y librerias DSP suministradas aparte).
- Latencia estimada: p95 de 0,887 ms (ONNX), 0,854 ms (TFLite) y 2,129 ms (nativo) en QCS8550 HTP, segun la model card.
- Entorno de los ejemplos: Python 3.12 en host Linux; para inferencia nativa se requiere mantener la estructura del paquete en el objetivo Linux aarch64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precision ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RegNetX-002 INT8) | ~3,2 M (no confirmado en la ficha) | 224x224 RGB | 54,13% Top-1 en ImageNetV2 mf | MIT | ONNX, TFLite, QNN |
| `timm/regnetx_002.pycls_in1k` (FP32) | ~3,2 M | 224x224 RGB | 54,18% Top-1 en ImageNetV2 mf | MIT | safetensors en Hugging Face |
| Referencia W8A8 de Qualcomm AI Hub | ~3,2 M | 224x224 RGB | No disponible (comprobada en 500 imagenes de diagnostico) | No disponible | Artefacto reconstruido, no publicado |
| Otras CNN pequenas de timm (p. ej. MobileNetV3-Small) | ~2,5 M | 224x224 RGB | No disponible en la informacion proporcionada | MIT/Apache-2.0 segun variante | safetensors, ONNX, TFLite |

La comparativa con modelos de la misma categoria (clasificadores ImageNet de pocos millones de parametros) no esta documentada en la informacion proporcionada; los datos de MobileNetV3-Small u otras alternativas no se han verificado aqui.

## Limitaciones y advertencias

- El preprocesado difiere de los benchmarks del publicador y del paper original; los numeros de precision no son directamente comparables con los publicados para el checkpoint FP32.
- No se ha medido la validacion completa de ImageNet-1k; las cifras proceden de tres particiones de ImageNetV2 y el solapamiento con el pretraining es desconocido.
- La comparativa de latencia frente a la referencia de Qualcomm AI Hub mide artefactos con presupuestos de optimizacion local distintos y E/S diferentes (float frente a bytes), no algoritmos de cuantizacion aislados.
- La ruta nativa QNN requiere runtime y librerias DSP suministrados por separado (`qnn-net-run`, `libQnnHtp.so`) y un entorno Linux aarch64 con QAIRT 2.47.0.260601114230; no es un artefacto autocontenido.
- La cuantizacion int8 introduce una perdida de precision pequena pero no nula (hasta ~0,2 puntos en Top-1 en las particiones medidas).
- Es un clasificador de 1.000 clases ImageNet; no cubre categorias fuera de ese vocabulario ni tareas de deteccion, segmentacion o generacion.
- No dispone de informacion sobre sesgos; al ser un modelo entrenado en ImageNet, hereda los sesgos de ese dataset.
- Licencia MIT: permite uso comercial, pero se deben respetar las licencias de terceros incluidas en el paquete (`THIRD_PARTY_LICENSES.txt`, `NOTICE`).
- El repo figura con tamano 0,0 GB, lo que sugiere que los artefactos se descargan individualmente; conviene verificar los checksums (`SHA256SUMS`) tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnetx_002.pycls_in1k
- Checkpoint original (safetensors): https://huggingface.co/timm/regnetx_002.pycls_in1k/resolve/2e9ff4c4c1b7aaf0326ab5903602ecf32d2c06e2/model.safetensors
- README del modelo base fijado: https://huggingface.co/timm/regnetx_002.pycls_in1k/blob/2e9ff4c4c1b7aaf0326ab5903602ecf32d2c06e2/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluacion: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia MIT: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
