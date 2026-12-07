# dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-1x

## Resumen

Faster R-CNN con backbone HRNetV2p-W18 y cuello HRFPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo de lenguaje: es un detector de objetos de dos etapas (region proposal + clasificacion/regresion de cajas) con 10 clases de trafico. Lo publica el usuario dronefreak como espejo del zoo de modelos de SysCV (ETH Zurich), cuyos pesos originales estaban alojados en `dl.cv.ethz.ch`, un host actualmente fuera de linea; los pesos se recuperaron de una captura de Wayback Machine de febrero de 2025.

El checkpoint tiene 27.157.862 parametros y un repo de 0,2 GB. Se distribuye en formato safetensors (mismos tensores que el `.pth` original) y configuracion compatible con mmdetection 2.x. Su interes practico es ser una referencia reproducible y verificable (MD5 coincidente con el original de SysCV) para tareas de deteccion en conduccion autonoma dentro de la familia BDD100K.

La relevancia es acotada: se trata de un mirror de investigacion, no de un modelo de produccion moderno. Sirve para reproducir resultados del benchmark BDD100K, para comparar arquitecturas de deteccion y como base para fine-tuning en dominios de trafico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas, backbone HRNetV2p-W18, cuello HRFPN |
| Parametros totales | 27.157.862 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en safetensors) |
| Idiomas soportados | no aplica (vision; sin capacidades linguisticas) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (equivalente al `.pth` original), configuracion Python de mmdetection |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuestas de region (RPN) genera candidatos y una cabeza por region los clasifica y refina. El backbone es HRNetV2p-W18, que mantiene representaciones de alta resolucion en paralelo a lo largo de toda la red en lugar de recuperarlas tras un cuello de botella, lo que favorece la localizacion fina de objetos pequenos. El cuello HRFPN fusiona las distintas ramas de resolucion antes de alimentar la cabeza de deteccion.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes), 12 epocas (esquema 1x), SGD con learning rate 0,02, weight decay 0,0001 y decaimientos en las epocas 8 y 11, con batch de 32 (8 GPU x 2, segun el README de SysCV). El backbone se inicializa con pesos ImageNet `open-mmlab://msra/hrnetv2_w18`. La entrada es 1280 x 720, el tamano nativo de BDD100K sin redimensionado, en RGB con media y desviacion tipica de ImageNet. En inferencia se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion.
- 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagen suelta, carpeta de imagenes, fichero de video y webcam mediante el script `infer.py` incluido.
- Salida en formato BDD100K con la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues ni de generacion de texto.
- Sin modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Reproduccion de benchmarks BDD100K: ejecutar el modelo sobre el split de validacion para replicar el Box AP de 31,7 reportado por SysCV y validar pipelines de evaluacion propios.
- Baseline para fine-tuning en dominios de trafico: partir de estos pesos y reentrenar sobre un dataset propio de camara de trafico o flota, aprovechando la inicializacion ImageNet del backbone.
- Deteccion en video de dashcam: el `infer.py` acepta ficheros de video y permite extraer detecciones frame a frame para analisis de escenas diurnas y nocturnas.
- Anotacion asistida: usar las detecciones con umbral bajo (0,05 en la configuracion original) como preanotaciones para acelerar el etiquetado humano de nuevas imagenes de conduccion.
- Investigacion comparativa de arquitecturas: contrastar HRNetV2p-W18 frente a otros backbones (ResNet, Swin) en la misma tarea y dataset para estudiar el equilibrio precision/rendimiento.
- Prototipado en CPU: el repo incluye `requirements-cpu.txt` y el banner de demo se genero en CPU, lo que permite validar el pipeline sin GPU antes de escalar.
- Educacion y docencia: ejemplo completo y reproducible de un detector de dos etapas en mmdetection con configuracion fijada y pesos verificados por MD5.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV; la metrica figura como no verificada en el model-index):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,7 | 56,6 | 30,4 | 15,5 | 36,6 | 51,6 |
| test | 30,6 | 54,1 | 29,8 | 15,7 | 37,3 | 46,0 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 35,5 |
| rider | 26,3 |
| car | 52,0 |
| truck | 45,5 |
| bus | 46,7 |
| train | 0,0 |
| motorcycle | 22,9 |
| bicycle | 24,0 |
| traffic light | 25,4 |
| traffic sign | 39,2 |

No se han publicado datos de latencia ni throughput en la informacion disponible; el propio README indica que la velocidad no se midio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 27,2 M de parametros en FP32 los pesos ocupan aproximadamente 109 MB, por lo que el consumo dominante es el de activaciones a 1280 x 720.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el entorno fija `requirements-cu118.txt`. Para entrenamiento, SysCV uso 8 GPU con batch 2 por GPU.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 8 GB o superiores; tambien hay ruta CPU documentada.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, torch 2.0.1 y Python 3.10; el script `infer.py` cubre imagen, carpeta, video y webcam.
- Latencia y throughput: no disponibles (no medidos por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN + HRNetV2p-W18) | 27,2 M | 1280 x 720 | 31,7 | bdd100k (no comercial) | Hugging Face (mirror) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | bdd100k / Apache-2.0 segun config | GitHub SysCV (host original caido) |
| Detectores genericos COCO (p. ej. Faster R-CNN ResNet-50 de torchvision) | no disponible en esta ficha | variable | no evaluado en BDD100K | permisiva | amplia |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; el zoo de SysCV contiene otros detectores, pero sus cifras no se detallan aqui.

## Limitaciones y advertencias

- La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del modelo.
- El modelo solo detecta 10 clases de trafico; no cubre objetos fuera de esa taxonomia.
- La clase train obtiene AP 0,0 en validacion, lo que refleja su escasez en el dataset; no es fiable para esa categoria.
- El rendimiento en objetos pequenos es bajo (APs 15,5 en validacion), lo que limita su uso en escenas con objetos lejanos.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion adversa, clima o dominios distintos al de BDD100K; no se documentan evaluaciones de robustez fuera de ese dataset.
- Las predicciones de SysCV para este modelo no se archivaron, por lo que la verificacion se limita al MD5 de los pesos y a la carga estricta en la configuracion original; la metrica figura como no verificada.
- El entorno esta fijado a versiones antiguas (mmdetection 2.x, torch 2.0.1), lo que puede complicar la integracion en stacks modernos.
- No se han medido latencia ni throughput, por lo que no hay garantias de rendimiento en produccion.
- El host original de los pesos esta caido; la procedencia depende de un mirror de Wayback Machine, lo que anade un riesgo de cadena de suministro que conviene mitigar verificando el MD5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w18-1x/blob/main/LICENSE.txt
- Repo de modelos SysCV BDD100K: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_hrnetv2p_w18_1x_det_bdd100k.py
- Paper de HRNet: https://arxiv.org/abs/1908.07919
- Dataset BDD100K: https://huggingface.co/datasets/dronefreak/BDD100K
