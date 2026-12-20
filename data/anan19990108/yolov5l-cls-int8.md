# anan19990108/yolov5l-cls-int8

## Resumen

`anan19990108/yolov5l-cls-int8` es un paquete de inferencia cuantizada en INT8 del clasificador de imagenes YOLOv5l, derivado del checkpoint oficial `yolov5l-cls.pt` de Ultralytics (release v7.0). El modelo predice las 1.000 clases de ImageNet a partir de un recorte RGB de 224 x 224 y se distribuye en tres formatos: ONNX, TFLite y un contexto compilado para el backend HTP de Qualcomm (QNN), todos con pesos de 8 bits.

El paquete esta orientado a despliegue en dispositivos con aceleradores Qualcomm (SoC ID 603, QAIRT 2.47.0, Linux AArch64), aunque las variantes ONNX y TFLite pueden ejecutarse tambien en CPU mediante ONNX Runtime y LiteRT. La relevancia practica es la cuantizacion: cada artefacto ocupa alrededor de 25,6-25,8 MiB y, segun las mediciones del autor, la perdida de precision frente al modelo FP32 es inferior a un punto porcentual en Top-1 y Top-5 sobre los subconjuntos evaluados de ImageNetV2.

El repositorio tiene 0,1 GB de tamano total, 107 descargas y ninguna valoracion. La licencia es AGPL-3.0, heredada del proyecto Ultralytics, lo que condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLOv5l en modo clasificacion (no disponible el detalle de capas en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 RGB) |
| Tipos de cuantizacion | INT8 (ONNX, TFLite y contexto QNN compilado) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (25,78 MiB), TFLite (25,82 MiB), contexto QNN `context.bin` (25,61 MiB) |

## Arquitectura y entrenamiento

Se trata de una red convolucional YOLOv5l reutilizada como clasificador de imagen, no como detector. La entrada es un recorte RGB de 224 x 224 y la salida son probabilidades sobre 1.000 clases de ImageNet. El paquete incluye un `config.json` que define etiquetas, preprocesado, layouts de tensores y codificacion de probabilidades. Las variantes ONNX y nativa consumen RGB uint8 en formato NCHW; la variante TFLite consume RGB int8 en formato NHWC. La normalizacion de ImageNet se ejecuta dentro del grafo INT8.

El autor no documenta el proceso de entrenamiento del checkpoint original (numero de tokens o imagenes, composicion del dataset, uso de tecnicas de aumento o regularizacion), ya que el modelo parte del checkpoint oficial de Ultralytics. Lo que si se detalla es el proceso de cuantizacion: se aplican transformaciones de grafo y una receta de calibracion determinista, documentadas en `examples/rebuild/README.md`, y se comparan los resultados con una referencia cuantizada mediante el flujo PTQ `train400` por defecto de Qualcomm. Los hashes de los checkpoints estan en `config.json`.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224 x 224.
- Inferencia en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y contexto QNN nativo sobre HTP.
- Ejecucion en CPU para las variantes ONNX y TFLite (ejemplo `examples/classify.py` imprime las cinco etiquetas con mayor probabilidad).
- Preprocesado integrado: normalizacion ImageNet dentro del grafo INT8 y recorte con Pillow (ligeramente distinto del recorte legacy de OpenCV usado aguas arriba).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.
- No se mencionan modos especiales como thinking, vision multimodal ni audio.

## Casos de uso

- Clasificacion en dispositivos moviles o embebidos con SoC Qualcomm: el paquete incluye un contexto QNN compilado para Linux AArch64 (SoC ID 603) que ejecuta la aritmetica neuronal en el HTP, con latencias p95 de 1,4 a 3,5 ms por imagen segun runtime, adecuado para pipelines de camara en tiempo real.
- Etiquetado automatico de conjuntos de imagenes: con 25,6 MiB por artefacto y precision Top-1 cercana al modelo FP32, sirve para preclasificar grandes volumenes de recortes antes de una revision humana.
- Filtrado previo en sistemas de recuperacion visual: como primera etapa que descarta clases irrelevantes antes de un modelo mas costoso (por ejemplo, un detector o un modelo multimodal).
- Clasificacion en el borde con presupuesto de memoria reducido: la cuantizacion INT8 reduce el peso del modelo a unos 25 MiB, lo que permite cargarlo en dispositivos con RAM limitada.
- Benchmarking de runtimes de cuantizacion: el repositorio incluye scripts de evaluacion y comparativas de latencia entre ONNX QNN EP, TFLite QNN delegate y QNN nativo, utiles para decidir el backend en produccion.
- Prototipado rapido en Python: el ejemplo `examples/classify.py` permite obtener las cinco etiquetas mas probables de una imagen en CPU sin dependencias de acelerador, util para validar el pipeline antes de portarlo a hardware Qualcomm.
- Verificacion de precision tras cuantizacion: las tablas de evaluacion sobre ImageNetV2 (MatchedFrequency, Threshold0.7 y TopImages) permiten comparar la deriva de precision del propio modelo frente a FP32 en un entorno concreto.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 sobre recortes RGB identicos, segun el autor (medido el 2026-12-10):

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 65,76% / 85,77% | 65,68% / 85,42% | 65,60% / 85,46% | 65,68% / 85,42% |
| ImageNetV2 Threshold0.7, subconjunto disjunto | 3902 | 74,63% / 92,36% | 74,88% / 92,26% | 74,63% / 92,41% | 74,88% / 92,26% |
| ImageNetV2 TopImages, confirmacion final disjunta | 3869 | 83,33% / 96,67% | 83,10% / 96,74% | 83,28% / 96,72% | 83,10% / 96,74% |

Latencia en Linux (JPEG a top-5, p95, medido el 2026-12-03; misma placa, entrada 224 x 224, afinidad de CPU fijada, orden ABBABAAB, diez calentamientos y 500 imagenes por ejecucion):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 2,229 ms | 2,278 ms | 2,13% |
| TFLite QNN delegate | 1,420 ms | 1,624 ms | 12,54% |
| QNN nativo | 3,516 ms | 3,905 ms | 9,98% |

Los tiempos incluyen decodificacion JPEG en memoria, redimensionado y recorte, empaquetado, inferencia en HTP y ranking; excluyen lectura de ficheros e inicializacion. La aritmetica neuronal se ejecuta en el HTP y el preprocesado JPEG y el ranking en el host. El autor indica que el solapamiento con el conjunto de entrenamiento es desconocido y que estas mediciones no sustituyen el benchmark oficial de validacion de ImageNet. No se midieron consumo, temperatura ni memoria.

## Requisitos de hardware

- Huella de almacenamiento: alrededor de 25,6-25,8 MiB por artefacto (ONNX, TFLite o contexto QNN); el repositorio completo ocupa 0,1 GB.
- VRAM/RAM de inferencia: no disponible de forma explicita; por el tamano de los pesos INT8, el modelo cabe en cualquier dispositivo con decenas de MiB libres.
- GPU recomendadas: no se documentan GPU de escritorio. El paquete esta orientado a aceleradores Qualcomm HTP (SoC ID 603) sobre Linux AArch64 con QAIRT 2.47.0.
- Compatibilidad con GPU de consumo: no disponible; las variantes ONNX y TFLite pueden ejecutarse en CPU, pero no se aportan datos de rendimiento en GPU de consumo.
- Opciones de despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, runtime QNN nativo (`examples/run-native.sh`), y ejecucion en CPU mediante los ejemplos en Python 3.12.
- Latencia: 1,420 ms (TFLite QNN), 2,229 ms (ONNX QNN EP) y 3,516 ms (QNN nativo) en p95 para el pipeline completo de JPEG a top-5 en el hardware de referencia. Throughput no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros clasificadores cuantizados de la misma categoria (por ejemplo, otras variantes de YOLOv5-cls, ResNet o EfficientNet en INT8). El unico punto de comparacion documentado es la referencia interna del propio autor: el mismo checkpoint cuantizado con el flujo PTQ `train400` por defecto de Qualcomm, frente al cual este paquete reduce la latencia p95 entre un 2,13% y un 12,54% segun runtime.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en productos o servicios comerciales puede obligar a liberar el codigo fuente correspondiente; revisar las condiciones de licencia de Ultralytics antes de integrarlo.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas: el modelo asigna siempre una de las 1.000 clases de ImageNet, incluso ante imagenes fuera de dominio.
- Precision limitada por el espacio de etiquetas: no cubre clases fuera de ImageNet ni tareas de deteccion o segmentacion, pese al nombre YOLOv5.
- El solapamiento entre los subconjuntos de evaluacion y el conjunto de entrenamiento es desconocido, por lo que las cifras de ImageNetV2 no equivalen al benchmark oficial de validacion de ImageNet.
- El recorte con Pillow difiere ligeramente del recorte legacy de OpenCV usado aguas arriba, lo que puede introducir pequenas diferencias respecto a pipelines originales.
- El contexto QNN compilado es especifico de Linux AArch64, SoC ID 603 y QAIRT 2.47.0; no es portable a otras plataformas sin recompilacion.
- No se han medido consumo energetico, temperatura ni uso de memoria, datos relevantes para despliegues en dispositivos con restricciones termicas.
- El repositorio tiene un uso muy bajo (107 descargas, 0 likes) y no cuenta con validacion de la comunidad; conviene verificar los artefactos y hashes antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolov5l-cls-int8
- Paquete completo (referenciado en la model card): https://huggingface.co/anan19990108/yolov5l-cls-int8-onnx-tflite-qnn
- Checkpoint original YOLOv5l-cls (Ultralytics v7.0): https://github.com/ultralytics/yolov5/releases/download/v7.0/yolov5l-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
- Detalles de evaluacion (referenciado en la model card): `evaluation/results.json`
- Receta de reconstruccion y calibracion (referenciado en la model card): `examples/rebuild/README.md`
