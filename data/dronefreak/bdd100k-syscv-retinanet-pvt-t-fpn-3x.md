# dronefreak/bdd100k-syscv-retinanet-pvt-t-fpn-3x

## Resumen

RetinaNet PVT-T-FPN 3x es un detector de objetos de una etapa (single-stage) entrenado sobre el conjunto de datos BDD100K para deteccion en escenas de conduccion. Lo desarrolla originalmente SysCV (grupo de investigacion de ETH Zurich) como parte de su zoo de modelos para BDD100K, y esta ficha corresponde a un espejo (mirror) publicado por el usuario dronefreak en Hugging Face, ya que el host original `dl.cv.ethz.ch` de SysCV esta fuera de linea. El modelo combina el backbone Pyramid Vision Transformer Tiny (PVT-T) con un cuello Feature Pyramid Network (FPN) y una cabeza de deteccion RetinaNet.

Resuelve el problema de deteccion de objetos en 10 clases relevantes para conduccion autonoma (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) sobre imagenes de dashcam a resolucion nativa 1280x720. Es relevante porque ofrece un checkpoint verificado byte a byte contra las predicciones originales de SysCV, con un entorno reproducible y un script de inferencia que funciona en imagen, video y webcam.

Con 21,5 millones de parametros, es un modelo compacto y ligero pensado para inferencia rapida (0,05 s/imagen en una RTX 4070 SUPER), lo que lo hace adecuado para prototipado y despliegue en entornos con recursos limitados. No es un modelo de lenguaje ni un modelo generativo: es un detector de objetos puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (one-stage detector) con backbone Pyramid Vision Transformer Tiny (PVT-T) y cuello FPN |
| Parametros totales | 21.512.062 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (modelo visual, sin procesamiento de lenguaje) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y .pth original; config.json y original_config.py |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RetinaNet: un detector de una etapa con cabeza de clasificacion y regresion de cajas ancladas, funcion de perdida focal para el desbalanceo de clases y supresion de no maximos (NMS) en post-procesado. El backbone es PVT-T (Pyramid Vision Transformer Tiny), un transformer con atencion global por etapas espaciales que produce mapas de caracteristicas piramidales sin convoluciones, descrito en el paper "Pyramid Vision Transformer: A Versatile Backbone for Dense Prediction without Convolutions" (ICCV 2021, arXiv:2102.12122). Sobre el backbone se aplica un FPN para fusionar caracteristicas multi-escala.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con optimizador AdamW, learning rate 0,0001, weight decay 0,0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPUs x 2) y aumento de datos multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializo con pesos de ImageNet (`pvt_tiny.pth`). La entrada se mantiene a la resolucion nativa de BDD100K (1280x720, sin redimensionado), con normalizacion media y desviacion estandar de ImageNet. En test se aplica umbral de puntuacion 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, archivo de video y webcam (via `infer.py`).
- Salida en formato BDD100K mediante `--json`, con umbral de puntuacion configurable (`--score-thr`, por defecto 0,3).
- Procesamiento a resolucion nativa 1280x720 sin redimensionado, lo que preserva objetos pequenos.
- Verificacion de reproducibilidad: mismos 1.997 boxes y puntuaciones que las predicciones de validacion de SysCV en 20 imagenes aleatorias, tanto en GPU como en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion sobre imagen.

## Casos de uso

- Prototipado de percepcion para conduccion autonoma: el modelo detecta las 10 clases de BDD100K a resolucion nativa 1280x720, lo que permite construir rapidamente un pipeline de percepcion base y comparar con detectores mas pesados.
- Analisis de video de dashcam: `infer.py` acepta archivos de video y procesa fotograma a fotograma (0,05 s/imagen en RTX 4070 SUPER), util para etiquetado asistido o auditoria de grabaciones.
- Etiquetado asistido y pre-anotacion: la salida en formato BDD100K (`--json`) permite generar pre-anotaciones que luego se revisan manualmente, reduciendo el coste de crear nuevos datasets de conduccion.
- Demostraciones en tiempo real con webcam: el modo `infer.py 0 --show` permite visualizar detecciones en directo, adecuado para demos y validacion cualitativa del modelo.
- Investigacion en detectores de una etapa: al ser un checkpoint verificado contra las predicciones de SysCV, sirve como linea base reproducible para experimentos con RetinaNet, PVT o FPN en BDD100K.
- Despliegue en entornos con recursos limitados: con 21,5 M de parametros y 0,05 s/imagen en GPU, cabe en estaciones de trabajo modestas e incluso en CPU (1,4 s/imagen con 8 hilos) para procesamiento por lotes no critico.
- Analisis de escenas nocturnas y diurnas: el banner de demostracion incluye clips de dia y de noche, lo que permite evaluar el comportamiento del detector en condiciones de iluminacion variables.

## Benchmarks y rendimiento

Resultados declarados por SysCV (Box AP en BDD100K, split de validacion; AP de test de la tabla del zoo de SysCV):

| Metrica | Valor |
|---|---|
| AP (val) | 30,4 |
| AP50 (val) | 55,7 |
| AP75 (val) | 28,2 |
| APs (val) | 12,9 |
| APm (val) | 35,7 |
| APl (val) | 51,8 |
| AP (test) | 29,9 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 31,9 |
| rider | 23,6 |
| car | 49,8 |
| truck | 43,3 |
| bus | 46,8 |
| train | 0,0 |
| motorcycle | 23,0 |
| bicycle | 24,2 |
| traffic light | 24,3 |
| traffic sign | 37,7 |

Rendimiento de inferencia declarado: 0,05 s/imagen en una RTX 4070 SUPER y 1,4 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 21,5 M de parametros y entrada 1280x720, la huella es muy reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER (0,05 s/imagen); cualquier GPU con CUDA 11.8 compatible deberia funcionar. Tambien es viable en CPU (1,4 s/imagen con 8 hilos).
- Cabe en GPU de consumo: si, incluidas RTX 4070 SUPER y modelos de gama similar o inferior.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (Python 3.10), segun el entorno fijado en el repositorio. No se documentan variantes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER (TF32 desactivado); 1,4 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

No se dispone de datos de otros detectores comparables en la informacion proporcionada (no se incluyen resultados de alternativas como Faster R-CNN, YOLO u otros backbones sobre BDD100K). Por tanto, la comparativa se limita a lo siguiente:

| Modelo | Parametros | Contexto/entrada | AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet PVT-T-FPN 3x (este) | 21,5 M | 1280x720 | 30,4 | bdd100k (uso educativo/investigacion) | Hugging Face (espejo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del archivo `LICENSE.txt`.
- Clase "train" con AP 0,0 en validacion: el modelo no detecta trenes de forma fiable, probablemente por escasez de ejemplos en el dataset.
- Rendimiento modesto en objetos pequenos (APs 12,9) y en clases minoritarias como rider, motorcycle y bicycle (AP entre 23 y 24), lo que limita su uso en escenarios con muchos objetos pequenos o poco frecuentes.
- Sesgos del dataset: BDD100K esta sesgado hacia escenas de conduccion en determinadas regiones y condiciones; el rendimiento puede degradarse en entornos no representados.
- Riesgo de falsos positivos y negativos: al ser un detector de una etapa con umbral bajo (0,05 en test), la salida cruda contiene muchas cajas; en produccion conviene ajustar el umbral y aplicar NMS adecuadamente.
- Dependencia de un stack antiguo: requiere mmdetection 2.28.2, mmcv-full 1.7.2 y torch 2.0.1, lo que puede complicar la integracion en entornos modernos.
- Es un espejo no oficial: el host original de SysCV esta fuera de linea; la procedencia de los pesos se verifica por MD5 y predicciones, pero el mantenimiento depende del autor del espejo.
- No procesa lenguaje ni texto: no es adecuado para tareas de NLP, razonamiento o generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-t-fpn-3x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-t-fpn-3x/blob/main/LICENSE.txt
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvt-t_fpn_3x_det_bdd100k.py
- Paper PVT (arXiv:2102.12122): https://arxiv.org/abs/2102.12122
- Pesos ImageNet del backbone PVT: https://github.com/whai362/PVT/releases/download/v2/pvt_tiny.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
