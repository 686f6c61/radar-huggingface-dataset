# anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetY-004-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/regnety_004.pycls_in1k`, publicada por el usuario anan19990108. Se distribuye en tres formatos de despliegue (ONNX, TFLite y contexto nativo QNN para el HTP de Qualcomm) y clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet. La cuantización es W8A8 (pesos y activaciones en 8 bits) y el modelo incorpora la normalización en su interior, de modo que la entrada es directamente un byte RGB sin preprocesado externo.

El interés de esta ficha radica en que empaqueta un modelo pequeño de la familia RegNet (diseñada por Facebook AI Research mediante búsqueda de arquitecturas) en formatos listos para inferencia en el borde, incluyendo el acelerador HTP de los SoC Qualcomm QCS8550. El autor publica métricas de precisión y latencia frente a FP32 y frente a una referencia cuantizada con la configuración por defecto de Qualcomm AI Hub, lo que permite evaluar la pérdida introducida por la cuantización.

El repo ocupa 0,0 GB según Hugging Face y los artefactos individuales pesan entre 4,50 MiB (ONNX) y 5,93 MiB (contexto QNN). Es un modelo de clasificación, no un modelo generativo: no tiene ventana de contexto, ni capacidades de texto, ni soporte multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetY-004 (red convolucional de la familia RegNet con bloques residuales y Squeeze-and-Excitation), base `timm/regnety_004.pycls_in1k` |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base RegNetY-004 de timm ronda los 2,7 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224x224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones en 8 bits), con E/S en bytes; el modelo incluye la normalizacion internamente |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (4,50 MiB), TFLite (4,69 MiB), contexto QNN nativo para QCS8550 HTP (5,93 MiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es RegNetY-004, una red convolucional de la familia RegNet (Design Space Design) con bloques residuales y modulos Squeeze-and-Excitation, entrenada originalmente en ImageNet-1k por el proyecto `timm`. La variante publicada aqui es una cuantizacion post-entrenamiento a INT8 con pesos y activaciones de 8 bits, que mantiene la normalizacion de entrada dentro del grafo para aceptar bytes RGB crudos: NCHW en ONNX y nativo, y NHWC con signo en TFLite.

No se detalla en la informacion disponible el proceso de calibracion ni el conjunto de datos usado para cuantizar, aunque el autor menciona que la referencia comparativa se reconstruyo con el conjunto de calibracion de 400 imagenes de Qualcomm AI Hub. Tampoco se especifica el numero de tokens ni datos de entrenamiento, por tratarse de un modelo de vision preentrenado en ImageNet-1k cuyo checkpoint original se enlaza en la model card. La innovacion tecnica destacable es el empaquetado triple (ONNX, TFLite, QNN) con I/O en bytes y la inclusion de la normalizacion en el grafo, orientado a minimizar el coste de preprocesado en dispositivos embebidos.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT (TFLite), y en acelerador HTP de Qualcomm mediante el contexto QNN nativo.
- Entrada en bytes RGB crudos con normalizacion integrada, sin pipeline de preprocesado externo.
- Salida de probabilidades cuantizadas de clase y Top-5 con etiquetas incluidas en el paquete (`assets/labels.json`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion en el borde en dispositivos Qualcomm: el contexto QNN nativo esta probado en el HTP del QCS8550 con QAIRT 2.47.0, lo que permite ejecutar la inferencia en el acelerador DSP sin salir del SoC, con p95 de 2,576 ms segun el autor.
- Aplicaciones moviles con LiteRT: el artefacto TFLite de 4,69 MiB se integra en apps Android o Linux con el delegado QNN, adecuado para clasificacion de fotos o filtrado rapido en camara.
- Servicios de servidor ligeros con ONNX Runtime: el modelo ONNX de 4,50 MiB se ejecuta en CPU con p95 de 1,280 ms medido en Linux aarch64, util para microservicios de etiquetado de imagenes con baja latencia.
- Preetiquetado en pipelines de datos: al clasificar en 1.000 clases con Top-5 y probabilidades cuantizadas, sirve para etiquetar grandes volumenes de imagenes antes de un entrenamiento o revision humana.
- Moderacion o filtrado de contenido por categoria: clasificacion rapida de recortes en categorias de ImageNet para descartar o enrutar imagenes en un sistema de moderacion.
- Prototipado de vision en entornos con recursos limitados: el tamano reducido (menos de 6 MiB por artefacto) y la licencia MIT facilitan su inclusion en demos, pruebas de concepto y productos con restricciones de memoria.
- Comparacion de backends de inferencia: al ofrecer ONNX, TFLite y QNN con el mismo checkpoint, permite medir latencia y precision entre runtimes en un mismo dispositivo.

## Benchmarks y rendimiento

El autor publica precision Top-1/Top-5 en tres divisiones de ImageNetV2, comparando FP32 con los tres caminos INT8 ejecutados de forma independiente en HTP de Linux:

| Division ImageNetV2 | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 60,45% / 82,34% | 60,10% / 81,62% | 60,10% / 81,62% | 60,10% / 81,62% |
| disjoint | 3.902 | 68,61% / 89,98% | 67,94% / 89,62% | 67,94% / 89,62% | 67,94% / 89,62% |
| topimages-confirm | 3.869 | 79,81% / 95,37% | 79,48% / 95,22% | 79,48% / 95,22% | 79,48% / 95,22% |

La perdida relativa de cada formato INT8 frente a FP32 es inferior a 1 punto porcentual. El autor advierte que el preprocesado difiere de los benchmarks del publicador y del paper, que el solapamiento con el preentrenamiento es desconocido y que no se midio la validacion completa de ImageNet-1k.

Latencia medida en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230), extremo a extremo incluyendo decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de fichero, carga y creacion de contexto; 10 calentamientos y 500 imagenes por ejecucion, orden ABBABAAB, mediana de cuatro p95 por brazo:

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,694 | 1,280 | 24,4% |
| tflite | 1,450 | 1,209 | 16,6% |
| nativo | 3,215 | 2,576 | 19,9% |

La referencia se reconstruyo desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La referencia conserva E/S en coma flotante, mientras que este modelo usa E/S en bytes. El autor indica que la comparacion mide artefactos desplegables con presupuestos de optimizacion distintos, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa menos de 6 MiB por artefacto y cabe en memoria de dispositivos embebidos.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU (ONNX Runtime, LiteRT) y al HTP de Qualcomm QCS8550.
- Cabe en GPU de consumo: si, por tamano, aunque no es su escenario objetivo; cualquier GPU consumer puede ejecutar el ONNX en CPU o con runtime compatible.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux), y ejecucion nativa con `qnn-net-run` y `libQnnHtp.so` en Linux aarch64 con QAIRT 2.47.0.260601114230.
- Latencia y throughput: p95 de 1,280 ms (ONNX), 1,209 ms (TFLite) y 2,576 ms (nativo) en QCS8550 HTP segun el autor; el throughput no se reporta explicitamente.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; el paquete nativo requiere mantener la estructura de directorios y disponer aparte del runtime QNN y las librerias DSP.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de la misma categoria. Como referencia interna, el propio autor compara contra una version cuantizada reconstruida con W8A8 por defecto de Qualcomm AI Hub a partir del mismo checkpoint, con los resultados de latencia de la seccion anterior. El modelo base sin cuantizar es `timm/regnety_004.pycls_in1k` (FP32), cuyos resultados en ImageNetV2 se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- Preprocesado distinto al de los benchmarks del publicador y del paper; el solapamiento con el preentrenamiento es desconocido.
- No se midio la validacion completa de ImageNet-1k, solo tres divisiones de ImageNetV2.
- La cuantizacion INT8 introduce una perdida de hasta aproximadamente 1 punto porcentual en Top-1 y Top-5 frente a FP32.
- La comparacion de latencia frente a la referencia no aisla algoritmos de cuantizacion, sino artefactos con distinto presupuesto de optimizacion local.
- El camino nativo QNN esta probado solo en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras plataformas no estan verificadas.
- El modelo nativo requiere runtime QNN y librerias DSP suministradas aparte, lo que anade complejidad de despliegue.
- Modelo de clasificacion de imagenes: no sirve para tareas de texto, razonamiento, codigo ni agentes.
- Licencia MIT, permisiva para uso comercial, con atribucion y licencias de terceros incluidas en el paquete.
- Riesgo de sesgo y alucinacion no aplica en el sentido generativo, pero si el sesgo propio de las clases y datos de ImageNet-1k.
- El repo figura con 0,0 GB y 45 descargas en el momento de la consulta; conviene verificar integridad con `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnety_004.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnety_004.pycls_in1k/resolve/9a992e3b1048eea5a20877cca4722720733c3dcc/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/regnety_004.pycls_in1k/blob/9a992e3b1048eea5a20877cca4722720733c3dcc/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/assets/labels.json
- Resultados de evaluacion: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Licencia: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de ejemplos y etiquetas: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnety-004-pycls-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
