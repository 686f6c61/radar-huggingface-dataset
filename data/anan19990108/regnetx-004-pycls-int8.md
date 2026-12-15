# anan19990108/regnetx-004-pycls-int8

## Resumen

RegNetX-004-pycls INT8 es una version cuantizada a 8 bits del modelo de clasificacion de imagenes timm/regnetx_004.pycls_in1k, publicada por el usuario anan19990108. Clasifica recortes RGB de 224x224 pixeles en 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm. La cuantizacion aplica pesos y activaciones de 8 bits, lo que reduce el tamano de los artefactos a entre 5,24 y 6,04 MiB.

El modelo esta pensado para inferencia en el borde, en particular sobre el SoC Qualcomm QCS8550 con Linux aarch64 y QAIRT 2.47.0.260601114230. La model card reporta perdidas de precision inferiores a 1 punto porcentual frente al modelo FP32 en tres splits de ImageNetV2, y reducciones de latencia p95 de entre el 22,5% y el 32,7% respecto a una referencia reconstruida con la configuracion W8A8 por defecto de Qualcomm AI Hub.

Es relevante porque documenta de forma reproducible el contrato de tensores, la calibracion y las mediciones de latencia de un modelo de vision cuantizado listo para produccion, con licencia MIT y artefactos publicos sin necesidad de autenticacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red neuronal convolucional de la familia RegNet, variante X-004) |
| Parametros totales | no disponible (el modelo base timm/regnetx_004.pycls_in1k es de escala 0,4 GFLOPs; el numero exacto de parametros no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones de 8 bits, W8A8) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (5,24 MiB), TFLite (5,43 MiB), QNN context.bin (6,04 MiB) |

## Arquitectura y entrenamiento

El modelo es una red convolucional RegNetX-004 de la coleccion timm, preentrenada con el esquema pycls sobre ImageNet-1k. La version publicada aqui no reentrena la red: parte del checkpoint original timm/regnetx_004.pycls_in1k y aplica cuantizacion post-entrenamiento a 8 bits sobre pesos y activaciones, generando tres artefactos independientes (ONNX, TFLite y QNN) que se ejecutan y validan por separado.

La model card indica que los tres formatos incluyen la normalizacion dentro del grafo, de modo que la entrada es directamente un recorte RGB en bytes sin procesar: NCHW para ONNX y nativo, y NHWC con signo para TFLite. La calibracion se realizo con un conjunto de 400 imagenes. El preprocesado empleado en la evaluacion (recorte bilineal de 224 pixeles) difiere del usado en los benchmarks del paper original, y el solapamiento con el conjunto de preentrenamiento es desconocido.

## Capacidades

- Clasificacion de imagenes: asigna una de 1.000 clases de ImageNet a un recorte RGB de 224x224.
- Salida con Top-5: los ejemplos devuelven cinco identificadores de clase, etiquetas y probabilidades cuantizadas.
- Inferencia en CPU mediante ONNX Runtime y LiteRT, y en el acelerador HTP de Qualcomm mediante QNN.
- Ejecucion nativa en Linux aarch64 con qnn-net-run y las librerias del runtime QNN.
- Normalizacion integrada en el grafo: acepta pixeles RGB en bytes sin preprocesado adicional.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un clasificador puro.

## Casos de uso

- Clasificacion en dispositivos moviles y de borde: el artefacto TFLite de 5,43 MiB cabe en memoria de un telefono o de un modulo IoT y se ejecuta con LiteRT o con el delegado QNN, sin depender de la nube.
- Vision embebida sobre Qualcomm QCS8550: el contexto QNN de 6,04 MiB esta validado en el HTP de ese SoC con QAIRT 2.47.0, lo que permite integrarlo en pipelines de camara con latencia p95 inferior a 1 ms en ONNX y TFLite y de unos 2 ms en nativo.
- Filtrado previo en pipelines de imagen: clasificar recortes antes de enviarlos a un modelo mayor (deteccion, OCR o un VLM) para descartar categorias irrelevantes y ahorrar computo.
- Moderacion y etiquetado automatico de contenido: asignar categorias ImageNet a lotes de imagenes en servidores CPU con ONNX Runtime, aprovechando que el modelo ocupa apenas 5,24 MiB.
- Prototipado de aplicaciones de reconocimiento visual: servir de linea base rapida en demos y pruebas de concepto con licencia MIT y descarga sin autenticacion.
- Evaluacion de cuantizacion en produccion: usar los tres artefactos y los scripts de reproduccion incluidos para comparar precision y latencia entre ONNX, TFLite y QNN en un mismo hardware.

## Benchmarks y rendimiento

Precision en ImageNetV2 (recorte bilineal de 224 pixeles; Top-1 / Top-5):

| Split | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 58,04% / 80,14% | 57,77% / 79,78% | 57,77% / 79,78% | 57,77% / 79,78% |
| disjoint | 3.902 | 67,35% / 88,65% | 67,12% / 88,49% | 67,12% / 88,49% | 67,12% / 88,49% |
| topimages-confirm | 3.869 | 78,08% / 94,49% | 77,93% / 94,24% | 77,93% / 94,24% | 77,93% / 94,24% |

La perdida relativa de cada formato INT8 frente a FP32 es inferior a 1 punto porcentual. No se midio la validacion completa de ImageNet-1k.

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; tiempo extremo a extremo con decodificacion JPEG, recorte, empaquetado, inferencia y Top-5 en memoria; 10 calentamientos y 500 imagenes por ejecucion):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,247 | 0,839 | 32,7% |
| tflite | 1,032 | 0,781 | 24,3% |
| nativo | 2,669 | 2,068 | 22,5% |

La referencia se reconstruyo desde el mismo checkpoint con la configuracion W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibracion de 400 imagenes; no es un modelo publicado por Qualcomm. La comparacion enfrenta artefactos con distinto presupuesto de optimizacion local, no algoritmos de cuantizacion aislados.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita; los artefactos pesan entre 5,24 y 6,04 MiB, por lo que la huella de memoria es minima y cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU (ONNX Runtime, LiteRT) y al acelerador HTP de Qualcomm QCS8550.
- Cabe en GPU consumer: si, con margen amplio, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP en Linux), LiteRT/TFLite (CPU y delegado QNN), y ejecucion nativa con qnn-net-run y libQnnHtp.so en Linux aarch64.
- Latencia y throughput estimados: p95 de 0,839 ms (ONNX), 0,781 ms (TFLite) y 2,068 ms (nativo) en QCS8550 HTP, segun la tabla anterior.
- Entorno de ejecucion de los ejemplos: Python 3.12 sobre host Linux; para inferencia nativa se requieren qnn-net-run, libQnnHtp.so y las librerias de runtime y DSP del target, suministradas aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetX-004-pycls INT8 (este) | no disponible | no aplica (224x224) | 57,77% Top-1 en ImageNetV2 mf (INT8) | MIT | ONNX, TFLite, QNN |
| timm/regnetx_004.pycls_in1k (FP32) | no disponible | no aplica (224x224) | 58,04% Top-1 en ImageNetV2 mf | MIT | safetensors |
| Referencia W8A8 Qualcomm AI Hub | no disponible | no aplica (224x224) | no disponible (verificada en 500 imagenes de diagnostico) | no disponible | reconstruida localmente |

No se dispone de datos comparativos frente a otras familias de clasificadores cuantizados (por ejemplo, MobileNet o EfficientNet en INT8) en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion completa de ImageNet-1k no se midio; las cifras de precision proceden de tres splits de ImageNetV2.
- El preprocesado de evaluacion (recorte bilineal de 224 pixeles) difiere del usado en los benchmarks del paper original.
- El solapamiento entre los datos de preentrenamiento y los conjuntos de evaluacion es desconocido.
- La comparacion de latencia se hace contra una referencia reconstruida localmente, no contra un modelo publicado por Qualcomm.
- El contexto QNN solo esta validado para QCS8550 HTP, Linux aarch64 y QAIRT 2.47.0.260601114230; otras combinaciones de hardware o runtime no estan verificadas.
- La inferencia nativa requiere librerias de runtime y DSP suministradas por separado.
- Al ser un clasificador de 1.000 clases de ImageNet, no cubre categorias fuera de ese vocabulario ni tareas de deteccion, segmentacion o generacion.
- No se documentan sesgos concretos ni riesgos de alucinacion; al ser un modelo discriminativo, el riesgo principal es la clasificacion erronea en clases visualmente proximas.
- La licencia MIT permite uso comercial, pero se recomienda revisar NOTICE y THIRD_PARTY_LICENSES.txt para las atribuciones y licencias de ejemplos y etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-004-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_004.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_004.pycls_in1k/resolve/96def0eae670bf27b9c6ae63b829357dd0f4a726/model.safetensors
- README del modelo base (version fijada): https://huggingface.co/timm/regnetx_004.pycls_in1k/blob/96def0eae670bf27b9c6ae63b829357dd0f4a726/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/regnetx-004-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Contrato de tensores: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/assets/labels.json
- Resultados de evaluacion: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/evaluation/results.json
- Reproduccion: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/evaluation/reproduction.md
- Estudio de despliegue: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/evaluation/engineering-study.md
- Licencia MIT: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/NOTICE
- Licencias de terceros: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnetx-004-pycls-int8/blob/main/SHA256SUMS
