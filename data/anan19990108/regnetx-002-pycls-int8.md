# anan19990108/regnetx-002-pycls-int8

## Resumen

regnetx-002-pycls-int8 es una version cuantizada a 8 bits del modelo de clasificacion de imagenes timm/regnetx_002.pycls_in1k, publicado por el usuario anan19990108. El modelo original es una RegNetX de 3,2 millones de parametros entrenada sobre ImageNet-1k y distribuida a traves de la libreria timm. Esta version convierte el checkpoint original en tres artefactos de despliegue: ONNX, TFLite y un contexto nativo para el acelerador HTP de Qualcomm.

La relevancia de este modelo no reside en su capacidad de clasificacion (limitada por su tamano, con un Top-1 de en torno al 54% en ImageNetV2 matched-frequency), sino en su enfoque de despliegue en el borde: pesos y activaciones en int8, entrada de bytes RGB sin normalizacion externa y compatibilidad verificada con ONNX Runtime en CPU, LiteRT en CPU y el delegado QNN sobre el SoC QCS8550. Incluye mediciones de latencia y precision comparadas con FP32 y con una referencia reconstruida con la calibracion por defecto de Qualcomm AI Hub.

El modelo clasifica un recorte RGB de 224x224 pixeles en 1.000 clases de ImageNet. Es adecuado para tareas de prototipado rapido, clasificacion de bajo coste en dispositivos embebidos y como referencia de pipeline de cuantizacion para despliegues en hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red neuronal convolucional, familia RegNet) |
| Parametros totales | 3,2 millones (heredados del checkpoint base timm/regnetx_002.pycls_in1k) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | int8 (pesos y activaciones, W8A8) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, contexto QNN nativo (HTP) |

## Arquitectura y entrenamiento

La red base es una RegNetX de 3,2 millones de parametros, una CNN con bloques residuales cuyo diseno de anchura y profundidad se deriva mediante busqueda de espacio de diseno (design space search). El checkpoint original, timm/regnetx_002.pycls_in1k, fue entrenado sobre ImageNet-1k con la receta de referencia de timm y publicado por el equipo de timm. No se dispone de informacion detallada sobre el numero exacto de tokens o composicion del dataset mas alla de ImageNet-1k, ni sobre el uso de tecnicas de ajuste fino adicionales.

La innovacion de esta publicacion es el proceso de cuantizacion y empaquetado. Se generan tres artefactos independientes con pesos y activaciones int8: un modelo ONNX para ONNX Runtime (CPU) y el EP QNN en Linux, un modelo TFLite para LiteRT (CPU) y el delegado QNN en Linux, y un contexto nativo QNN para el HTP del QCS8550 con QAIRT 2.47.0.260601114230. El modelo incorpora la normalizacion en su interior, de modo que la entrada es directamente bytes RGB crudos: NCHW para ONNX y nativo, y NHWC con signo para TFLite. La calibracion se realizo con un conjunto de 400 imagenes segun la referencia de Qualcomm AI Hub, y la comparacion de latencia se hizo frente a una referencia reconstruida desde el mismo checkpoint con W8A8 por defecto y E/S float en los limites, mientras que este modelo usa E/S de bytes.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en CPU mediante ONNX Runtime y LiteRT.
- Inferencia acelerada en el HTP de Qualcomm (QCS8550) mediante contexto QNN nativo y delegados QNN para ONNX y TFLite.
- Entrada de bytes RGB crudos con normalizacion incorporada en el grafo.
- Salida de cinco IDs de clase, etiquetas y probabilidades cuantizadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues ni de vision mas alla de la clasificacion de un unico recorte.

## Casos de uso

- Clasificacion de imagenes en dispositivos embebidos: el contexto QNN nativo permite ejecutar la inferencia en el HTP del QCS8550 con una latencia p95 de 2,129 ms, adecuada para pipelines de vision en tiempo real en hardware movil o IoT.
- Prototipado rapido de pipelines de vision: al incluir la normalizacion en el grafo y aceptar bytes RGB crudos, se elimina el preprocesado externo y se simplifica la integracion en prototipos con ONNX Runtime o LiteRT.
- Referencia de cuantizacion para hardware Qualcomm: sirve como ejemplo reproducible de conversion de un checkpoint timm a ONNX, TFLite y contexto QNN con calibracion W8A8, util para equipos que preparan sus propios despliegues.
- Clasificacion de bajo coste en CPU: con ONNX Runtime en CPU y una latencia p95 de 0,887 ms en el entorno medido, es viable para tareas de etiquetado o filtrado previo en servidores sin GPU.
- Validacion de pipelines de preprocesado: las tablas de precision en ImageNetV2 (mf, disjoint, topimages-confirm) permiten comprobar que el pipeline de recorte bilineal de 224 pixeles y la cuantizacion no degradan mas de un punto porcentual respecto a FP32.
- Demostraciones y docencia: su tamano reducido (3,2 M de parametros) y su licencia MIT facilitan su uso en entornos educativos para ilustrar cuantizacion, exportacion a ONNX/TFLite y despliegue en el borde.

## Benchmarks y rendimiento

Precision sobre ImageNetV2 (recorte bilineal de 224 pixeles, misma ejecucion en FP32 y en las tres rutas HTP):

| Split | Imagenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 54,18% / 77,00% | 54,13% / 76,89% | 54,13% / 76,89% | 54,13% / 76,89% |
| disjoint | 3.902 | 63,10% / 85,80% | 62,97% / 86,03% | 62,97% / 86,03% | 62,97% / 86,03% |
| topimages-confirm | 3.869 | 74,18% / 92,43% | 74,52% / 92,63% | 74,52% / 92,63% | 74,52% / 92,63% |

Latencia p95 en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; incluye decodificacion JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creacion de contexto; 10 calentamientos y 500 imagenes por ejecucion):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reduccion |
|---|---:|---:|---:|
| onnx | 1,291 | 0,887 | 31,3% |
| tflite | 1,096 | 0,854 | 22,0% |
| nativo | 2,729 | 2,129 | 22,0% |

No se ha medido la validacion completa de ImageNet-1k. El solapamiento con el conjunto de preentrenamiento es desconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo es de 3,2 M de parametros en int8 y puede ejecutarse en CPU o en el HTP de Qualcomm. El contexto QNN esta pensado para el QCS8550.
- GPU recomendadas: no se documenta uso de GPU en la informacion disponible; las rutas verificadas son CPU (ONNX Runtime y LiteRT) y el HTP del QCS8550.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (CPU y EP QNN en Linux), LiteRT (CPU y delegado QNN en Linux), y ejecucion nativa con qnn-net-run sobre el HTP (requiere RUNTIME_DIR con qnn-net-run, lib/libQnnHtp.so y las librerias de runtime/DSP correspondientes, suministradas aparte).
- Latencia y throughput: p95 de 0,887 ms (ONNX), 0,854 ms (TFLite) y 2,129 ms (nativo) en QCS8550 HTP segun la medicion descrita; no se proporciona throughput en imagenes por segundo.
- Entorno de referencia: Python 3.12 en host Linux para los ejemplos de inferencia y decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regnetx-002-pycls-int8 (este modelo) | 3,2 M | 224x224 RGB | Top-1 54,13% en ImageNetV2 mf (int8) | MIT | Hugging Face |
| timm/regnetx_002.pycls_in1k (base) | 3,2 M | 224x224 RGB | Top-1 54,18% en ImageNetV2 mf (FP32) | MIT | Hugging Face |
| Referencia Qualcomm AI Hub W8A8 (reconstruida) | 3,2 M | 224x224 RGB, E/S float | verificada en 500 imagenes de diagnostico, sin tabla publica | no disponible | no publicada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada por el tamano del modelo: un Top-1 de en torno al 54% en ImageNetV2 mf lo hace inadecuado para aplicaciones que requieran alta exactitud.
- No se ha medido la validacion completa de ImageNet-1k; las cifras presentadas corresponden a splits de ImageNetV2 y el solapamiento con el preentrenamiento es desconocido.
- La comparacion de latencia se realiza frente a una referencia reconstruida localmente con la calibracion por defecto de Qualcomm AI Hub, no frente a un modelo publicado por Qualcomm; los artefactos tienen presupuestos de optimizacion distintos, por lo que la comparacion no aisla algoritmos de cuantizacion.
- La ruta nativa requiere el runtime QNN, las librerias DSP y el entorno QAIRT en la version indicada; no es portable a otro hardware sin recompilacion o recalibracion.
- El modelo solo clasifica un unico recorte de 224x224; no realiza deteccion, segmentacion ni descripcion de imagenes.
- No dispone de capacidades linguisticas ni multilingues.
- La licencia MIT permite uso comercial, pero se debe conservar la atribucion indicada en NOTICE y revisar las licencias de ejemplo y etiquetas en THIRD_PARTY_LICENSES.txt.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-002-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_002.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_002.pycls_in1k/resolve/2e9ff4c4c1b7aaf0326ab5903602ecf32d2c06e2/model.safetensors
- README del modelo base (version fijada): https://huggingface.co/timm/regnetx_002.pycls_in1k/blob/2e9ff4c4c1b7aaf0326ab5903602ecf32d2c06e2/README.md
- Licencia MIT del modelo: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/LICENSE
- Atribucion: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/NOTICE
- Licencias de ejemplo y etiquetas: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/THIRD_PARTY_LICENSES.txt
- Sumas de verificacion: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/SHA256SUMS
- Contrato de tensores: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/config.json
- Etiquetas: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/assets/labels.json
- Detalles de evaluacion: https://huggingface.co/anan19990108/regnetx-002-pycls-int8/blob/main/evaluation/results.json
