# dronefreak/bdd100k-syscv-libra-faster-rcnn-r50-fpn-1x

## Resumen

Libra R-CNN R50-FPN 1x sobre BDD100K es un modelo de deteccion de objetos para escenas de conduccion, no un modelo de lenguaje. Se trata de un espejo (mirror) del checkpoint publicado por el grupo SysCV de la ETH Zurich en su zoo de modelos para BDD100K, con pesos recuperados de la Wayback Machine tras la caida del host original `dl.cv.ethz.ch`. El autor del repositorio, dronefreak, lo redistribuye con un entorno fijado y un script de inferencia para facilitar su reproducibilidad.

El modelo detecta diez clases de trafico: peatones, ciclistas, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Emplea la arquitectura Libra R-CNN con backbone ResNet-50 y FPN, entrenada durante 12 epocas (el esquema 1x) sobre las 70.000 imagenes de entrenamiento de BDD100K, a resolucion nativa de 1280x720 sin redimensionado.

Su relevancia es practica: los pesos originales ya no estan disponibles en el servidor de la ETH, y este repositorio verifica que los tensores cargados son identicos a los de SysCV (mismo MD5) y que las predicciones coinciden caja a caja con las de referencia. Es un punto de partida util para investigacion en deteccion en escenas de conduccion, no un modelo de produccion de alta precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libra R-CNN con backbone ResNet-50 y FPN (Faster R-CNN de dos etapas mejorado) |
| Parametros totales | 41.710.594 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Libra R-CNN es un detector de dos etapas que introduce tres componentes de "aprendizaje equilibrado": IoU-balanced sampling en la primera etapa, balanced feature pyramid en el cuello FPN y balanced L1 loss en la cabeza de regresion. Sobre esta base, el checkpoint usa ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`) y una FPN estandar, con entrada a 1280x720 (tamano nativo de BDD100K, sin resize) y normalizacion con media y desviacion tipica de ImageNet en RGB.

El entrenamiento se realizo sobre las 70.000 imagenes de train de BDD100K durante 12 epocas (esquema 1x), con SGD a learning rate 0.04, weight decay 0.0001, decaimiento en las epocas 8 y 11 y batch de 32 (8 GPUs x 4), segun el README de SysCV. En test se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion en diez clases (pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign).
- Inferencia sobre imagenes sueltas, carpetas de imagenes, ficheros de video y webcam mediante `infer.py`.
- Salida en formato BDD100K con `--json out.json` y umbral de score configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- Verificacion de reproducibilidad: mismas 1.068 cajas y scores que las predicciones de referencia de SysCV en 20 imagenes de validacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Reproduccion de resultados academicos: sirve como baseline verificado para comparar nuevos detectores sobre BDD100K val/test, ya que las predicciones coinciden exactamente con las de SysCV.
- Prototipado de sistemas ADAS: permite detectar peatones, vehiculos y senales en clips de conduccion diurna y nocturna para validar pipelines de percepcion antes de invertir en modelos mayores.
- Analisis de trafico offline: procesar grabaciones de camara de trafico con `infer.py` sobre ficheros de video y exportar detecciones en JSON para conteo de vehiculos y peatones.
- Docencia en vision por computador: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) facilita montar practicas reproducibles de deteccion de dos etapas.
- Pruebas de integracion en pipelines mmdetection: el `config.py` hereda sin cambios de la config de SysCV, lo que permite reutilizarlo en flujos de entrenamiento y evaluacion existentes.
- Demos en vivo con webcam: el modo `python infer.py 0 --show` permite visualizar detecciones en tiempo real sobre una camara local.
- Etiquetado asistido de datos de conduccion: usar las detecciones como preanotaciones para acelerar el etiquetado de nuevos clips con las diez clases de BDD100K.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en % sobre BDD100K, segun los ficheros de score de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 30.7 | 55.0 | 29.2 | 14.5 | 35.4 | 50.6 |
| test | 29.5 | 52.2 | 29.1 | 14.9 | 35.9 | 44.8 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 33.4 | 24.4 | 51.1 | 44.0 | 46.0 | 0.0 | 23.6 | 23.5 | 24.2 | 36.7 |

Rendimiento de inferencia declarado: 0.07 s/imagen en una RTX 4070 SUPER y 1.6 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 41,7 M de parametros y entrada 1280x720, un detector de dos etapas de este tamano cabe holgadamente en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0.07 s/imagen); cualquier GPU NVIDIA con CUDA 11.8 y al menos 8 GB es suficiente; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, incluidas RTX 3060/4060 en adelante; el autor no documenta el minimo exacto.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 sobre Python 3.10, mediante el script `infer.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 0.07 s/imagen en RTX 4070 SUPER (unas 14 imagenes/s) y 1.6 s/imagen en CPU de 8 hilos (unas 0,6 imagenes/s), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Libra R-CNN R50-FPN 1x (este) | 41,7 M | 1280x720 | 30.7 | BDD100K (no comercial) | Hugging Face, espejo verificado |
| Otros modelos del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) / BDD100K (datos) | Host original `dl.cv.ethz.ch` caido |
| Detectores genericos COCO (p. ej. Faster R-CNN R50-FPN) | no disponible | variable | no comparable (otro dataset y clases) | variable | amplia |

No se dispone de datos de benchmarks de alternativas equivalentes sobre BDD100K en la informacion proporcionada, por lo que la comparacion cuantitativa con otros detectores queda como no disponible.

## Limitaciones y advertencias

- Precision modesta: 30.7 AP en validacion y 0.0 AP en la clase train, que el modelo practicamente no detecta.
- Bajo rendimiento en objetos pequenos (APs 14.5 en val) y en clases minoritarias como rider, motorcycle y bicycle (en torno a 23-24 AP).
- Entrenado solo con datos de BDD100K; puede generalizar mal a dominios distintos (otras camaras, paises, condiciones meteorologicas no representadas).
- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del fichero `LICENSE.txt`.
- Los pesos originales de SysCV no estan disponibles en su host; este repositorio depende de una captura de la Wayback Machine, aunque la integridad se ha verificado por MD5.
- Entorno antiguo y fijado (mmdetection 2.x, torch 2.0.1, Python 3.10); la compatibilidad con stacks mas recientes no esta garantizada.
- Riesgo de falsos positivos y negativos en escenas nocturnas o con poca luz; el autor solo muestra una demo cualitativa, no metricas por condicion.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso de ese tipo es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-libra-faster-rcnn-r50-fpn-1x
- Repositorio de modelos BDD100K de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/libra_faster_rcnn_r50_fpn_1x_det_bdd100k.py
- Paper de Libra R-CNN (CVPR 2019): https://arxiv.org/abs/1904.02701
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-libra-faster-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
