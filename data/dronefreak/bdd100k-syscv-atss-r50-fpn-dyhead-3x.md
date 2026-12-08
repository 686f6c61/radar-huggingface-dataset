# dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-3x` es un detector de objetos de una sola etapa para escenas de conduccion, entrenado sobre el conjunto de datos BDD100K. Se trata de un espejo (mirror) de los pesos originales publicados por el grupo SysCV de la ETH Zurich en su zoo de modelos para BDD100K, cuyo servidor de descargas (`dl.cv.ethz.ch`) esta fuera de servicio. El autor del repositorio recupera los pesos desde la Wayback Machine (captura del 19 de febrero de 2025) y los empaqueta con un entorno fijado y un script de inferencia reproducible.

La arquitectura combina un backbone ResNet-50 inicializado con pesos de ImageNet, un cuello FPN y la cabeza de deteccion ATSS con el modulo DyHead (Dynamic Head), presentado en el paper CVPR 2021 "Dynamic Head: Unifying Object Detection Heads with Attentions". El detector predice 10 clases propias de BDD100K: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico.

El modelo es relevante porque preserva un checkpoint de referencia del ecosistema SysCV que de otro modo seria inaccesible, con verificacion de integridad (MD5 coincidente con el original) y equivalencia numerica comprobada frente a las predicciones publicadas por SysCV. Su tamano contenido (38,96 millones de parametros) y su licencia restringida lo orientan a investigacion y evaluacion, no a despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de una etapa: ResNet-50 + FPN + ATSS + DyHead (Dynamic Head) |
| Parametros totales | 38.963.447 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BDD100K (`license: other`, `license_name: bdd100k`): uso educativo, de investigacion y sin animo de lucro |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original) y `config.json` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de deteccion de una etapa con asignacion de anclas ATSS (Adaptive Training Sample Selection) sobre un cuello FPN. La innovacion principal es la cabeza DyHead, que unifica atencion sobre escala, espacio y tarea mediante modulos de atencion aplicados secuencialmente a los mapas de caracteristicas del FPN. El backbone es una ResNet-50 inicializada con pesos de ImageNet (`torchvision://resnet50`).

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema "3x"), con SGD de tasa de aprendizaje 0,02, decaimiento de peso 0,0001, reducciones de tasa en las epocas 24 y 33, tamano de lote 32 (8 GPU x 4) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). La entrada es la resolucion nativa de BDD100K, 1280 x 720, sin redimensionado, con normalizacion media y desviacion estandar de ImageNet en RGB. En inferencia se aplica umbral de puntuacion 0,05, NMS con IoU 0,6 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, fichero de video y camara web (mediante `infer.py`).
- Salida en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3 en el script de inferencia).
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Investigacion en deteccion para conduccion autonoma: sirve como linea base reproducible para comparar variantes de ATSS, FPN o DyHead sobre BDD100K, gracias a la equivalencia numerica verificada frente a las predicciones de SysCV.
- Reproduccion de resultados academicos: el checkpoint permite replicar las cifras AP publicadas por SysCV sin depender de su servidor de descargas, actualmente inactivo.
- Analisis de escenas diurnas y nocturnas: el modelo se entreno sobre BDD100K, que incluye condiciones de iluminacion diversas; la demo del repositorio muestra detecciones sobre clips de dia y de noche.
- Etiquetado asistido (auto-labeling): generar cajas candidatas sobre imagenes de conduccion para acelerar la anotacion manual, con umbral de puntuacion ajustable segun la tolerancia a falsos positivos.
- Prototipado de sistemas ADAS: detectar peatones, vehiculos y senales de trafico en video para validar pipelines de percepcion antes de integrar modelos mas pesados.
- Extraccion de estadisticas de trafico: procesar grabaciones de camara para contar vehiculos, peatones o ciclistas por fotograma y agregar series temporales.
- Evaluacion de infraestructura de inferencia: con 0,10 s/imagen en una RTX 4070 SUPER y 5,0 s/imagen en 8 hilos de CPU, resulta util para medir latencia de despliegues mmdetection 2.x.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K declarados por SysCV (ficheros de puntuacion de SysCV, recogidos en la model card):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,6 | 59,5 | 33,6 | 16,3 | 39,8 | 55,8 |
| test | 33,8 | 57,5 | 33,6 | 16,6 | 40,4 | 51,7 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 37,9 | 26,8 | 54,2 | 50,3 | 51,6 | 0,3 | 25,1 | 28,3 | 29,0 | 42,2 |

Nota: el valor de mAP registrado en el model-index (34,56) corresponde al AP de validacion. El resultado de la clase `train` (0,3) es practicamente nulo, coherente con la escasez de instancias de tren en BDD100K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 38,96 millones de parametros en precision FP32 los pesos ocupan aproximadamente 156 MB, por lo que el consumo dominante es el de las activaciones a 1280 x 720, moderado para una GPU de consumo.
- GPU verificada por el autor: RTX 4070 SUPER (0,10 s/imagen, TF32 desactivado, CUDA 11.8).
- CPU: 5,0 s/imagen con 8 hilos.
- Cabe en GPU de consumo: si, el autor valida el funcionamiento en una RTX 4070 SUPER; no se documentan pruebas en GPU de gama inferior.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, PyTorch 2.0.1 y Python 3.10 (pila fijada en `env/requirements-cu118.txt` o `env/requirements-cpu.txt`). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Throughput estimado: aproximadamente 10 imagenes/s en RTX 4070 SUPER y 0,2 imagenes/s en 8 hilos de CPU.

## Comparativa con modelos similares

No se han proporcionado datos de otros detectores sobre BDD100K en la informacion disponible, por lo que la comparacion cuantitativa con alternativas (por ejemplo, otras variantes del zoo SysCV como Faster R-CNN o modelos YOLO entrenados sobre BDD100K) no esta disponible. A continuacion se resumen los atributos conocidos de este checkpoint:

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATSS R50-FPN DyHead 3x (este) | 38,96 M | 1280 x 720 | 34,6 | BDD100K (no comercial) | Hugging Face (espejo) |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) / BDD100K (datos) | Servidor original inactivo |
| Detectores YOLO sobre BDD100K | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- El resultado de la clase `train` es practicamente nulo (AP 0,3), por lo que el modelo no es fiable para detectar trenes.
- Rendimiento modesto en objetos pequenos (APs 16,3 en validacion), lo que limita su uso en escenarios con objetos lejanos o de baja resolucion.
- Entrenado unicamente sobre BDD100K; puede generalizar mal a dominios distintos (otras ciudades, camaras, paises o condiciones meteorologicas no representadas).
- Riesgo de falsos positivos y negativos inherente a la deteccion de una etapa; el umbral de puntuacion debe calibrarse por caso de uso.
- El repositorio es un espejo no oficial: la procedencia de los pesos depende de una captura de la Wayback Machine, aunque el MD5 coincide con el original de SysCV y la equivalencia numerica fue verificada.
- La pila de software esta fijada a mmdetection 2.x y PyTorch 2.0.1; versiones mas recientes pueden requerir adaptaciones.
- No procesa lenguaje ni audio; no dispone de capacidades de agente ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-3x
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/atss_r50_fpn_dyhead_3x_det_bdd100k.py
- Zoo de modelos SysCV (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper DyHead (CVPR 2021): https://arxiv.org/abs/2106.08322
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-dyhead-3x/blob/main/LICENSE.txt
