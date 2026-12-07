# dronefreak/bdd100k-syscv-faster-rcnn-convnext-s-fpn-fp16-3x

## Resumen

Faster R-CNN ConvNeXt-S-FPN FP16 3x es un detector de objetos de dos etapas entrenado sobre BDD100K para diez clases de escenas de conduccion (peatones, ciclistas, vehiculos, semaforos y senales de trafico). Lo desarrolla el grupo SysCV de la ETH Zurich como parte de su zoo de modelos de referencia para BDD100K, y esta publicacion concreta es un espejo realizado por el usuario dronefreak que recupera los pesos originales desde la Wayback Machine, ya que el host oficial `dl.cv.ethz.ch` esta inactivo. El checkpoint combina un backbone ConvNeXt-S preentrenado en ImageNet con una FPN y la cabeza Faster R-CNN clasica, todo en mmdetection 2.x.

El modelo resuelve la deteccion de objetos en imagenes de trafico con resolucion nativa de 1280 x 720, sin reescalado, lo que preserva objetos pequenos como senales y semaforos lejanos. Con 66,7 millones de parametros y un peso de repositorio de 1,3 GB, es un modelo compacto y desplegable en GPU de consumo. Su relevancia actual radica en que ofrece un baseline reproducible y verificado (MD5 de pesos coincidente con SysCV) para investigacion en conduccion autonoma, en un momento en el que los pesos originales no estan accesibles publicamente.

La ficha describe un modelo de vision por computador, no un modelo de lenguaje: no genera texto ni mantiene conversaciones. Las secciones siguientes se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ConvNeXt-S y FPN |
| Parametros totales | 66.727.906 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | FP16 en el checkpoint publicado; no se documentan otras variantes |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original); config en Python |

## Arquitectura y entrenamiento

La arquitectura es un detector Faster R-CNN de dos etapas. El backbone es ConvNeXt-S, un ConvNet modernizado con kernels 7x7, normalizacion LayerNorm y diseño inspirado en Vision Transformer, inicializado con pesos ImageNet. Sobre el backbone se aplica una FPN que combina caracteristicas multi-escala, y sobre ella la cabeza Faster R-CNN con RPN y clasificador/regresor de cajas. La entrada es de 1280 x 720, el tamano nativo de BDD100K, con normalizacion ImageNet y sin reescalado.

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW, learning rate 0,0001, weight decay 0,05, decaimiento en las epocas 27 y 33, batch de 32 (8 GPU x 4) y precision FP16. Se empleo entrenamiento multi-escala con seis escalas entre (1280, 600) y (1280, 720). En test se usa umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. El espejo fija un entorno reproducible (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, mmcls 0.25.0, Python 3.10) e incluye un script `infer.py` para imagen, carpeta, video o webcam.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para diez clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video o webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3) y NMS con IoU 0,5.
- Procesamiento a resolucion nativa 1280 x 720, adecuado para objetos pequenos y lejanos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision adicional, audio ni generacion de texto.

## Casos de uso

- Investigacion en conduccion autonoma: sirve como baseline reproducible para comparar detectores sobre BDD100K, con pesos verificados por MD5 y configuracion fijada, lo que facilita la replicacion de resultados.
- Deteccion de peatones y ciclistas en sistemas de asistencia a la conduccion: el modelo identifica estas clases con AP especifico (37,6 y 29,6 respectivamente) y puede integrarse en pipelines de percepcion para alertas de colision.
- Analisis de video de trafico: `infer.py` acepta ficheros de video y webcam, lo que permite procesar grabaciones de camaras de vigilancia o vehiculos para extraer detecciones por fotograma.
- Auditoria y etiquetado asistido de datasets: la salida en formato BDD100K (`--json`) permite preanotar imagenes nuevas y revisarlas manualmente, reduciendo el coste de anotacion.
- Deteccion de semaforos y senales de trafico: con AP de 25,5 y 40,6 respectivamente, es util para sistemas de interpretacion de senalizacion en entornos urbanos.
- Prototipado en GPU de consumo: con 66,7 millones de parametros y 0,09 s/imagen en una RTX 4070 SUPER, permite iterar rapidamente en estaciones de trabajo sin hardware de datacenter.
- Educacion y docencia: el entorno fijado y el script de inferencia lo convierten en un ejemplo practico de despliegue de mmdetection 2.x con pesos reales.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K segun SysCV (ficheros de score del autor original):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,8 | 61,0 | 33,8 | 16,9 | 39,5 | 57,6 |
| test | 34,5 | 59,7 | 34,1 | 17,6 | 40,0 | 53,0 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 37,6 |
| rider | 30,4 |
| car | 52,6 |
| truck | 47,6 |
| bus | 51,0 |
| train | 4,5 |
| motorcycle | 28,5 |
| bicycle | 29,6 |
| traffic light | 25,5 |
| traffic sign | 40,6 |

El model-index declara un Box AP de 34,79 en validacion, marcado como no verificado. La model card documenta una verificacion de reproducibilidad: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) sobre 20 imagenes de validacion, 664 de las 665 cajas coinciden con las predicciones de SysCV a IoU >= 0,5 y las puntuaciones difieren en menos de 0,06; en CPU, 664 de 665 coinciden tambien. La causa de la discrepancia en una caja no se conoce.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 66,7 millones de parametros en FP16 y entrada 1280 x 720, el peso de los pesos ronda los 133 MB, por lo que la VRAM necesaria es moderada y dominada por las activaciones.
- GPU recomendadas: el autor reporta 0,09 s/imagen en una RTX 4070 SUPER; cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia.
- Cabe en GPU de consumo: si, se ha verificado en una RTX 4070 SUPER; tambien funciona en CPU (2,0 s/imagen con 8 hilos).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y mmcls 0.25.0; el repositorio incluye entornos `requirements-cu118.txt` y `requirements-cpu.txt` y el script `infer.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,09 s/imagen en RTX 4070 SUPER (aproximadamente 11 imagenes/s); 2,0 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar de forma rigurosa. La comparativa se limita a caracteristicas estructurales conocidas del propio modelo y de alternativas genericas de la misma categoria:

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Faster R-CNN ConvNeXt-S-FPN (este) | 66,7 M | 1280 x 720 | bdd100k (no comercial) | Hugging Face (espejo) |
| Faster R-CNN ResNet-50-FPN (mmdetection) | no disponible | variable | Apache-2.0 | openmmlab |
| YOLOv8 (Ultralytics) | no disponible | variable | AGPL-3.0 / comercial | Ultralytics |
| DETR (ResNet-50) | no disponible | variable | Apache-2.0 | Hugging Face |

No se han publicado en la informacion disponible resultados comparativos de estos modelos sobre BDD100K, por lo que no se ofrece una comparacion de rendimiento.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere atencion a los terminos del dataset y del modelo.
- El modelo solo detecta diez clases de BDD100K; cualquier objeto fuera de esas categorias no sera reconocido.
- Rendimiento muy bajo en la clase train (AP 4,5), probablemente por escasez de ejemplos; no es fiable para esa categoria.
- AP bajo en objetos pequenos (APs 16,9 en validacion), lo que limita la deteccion de senales y semaforos muy lejanos.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminacion, lluvia o desenfoque, no cuantificado en la informacion disponible.
- El checkpoint es un espejo no oficial recuperado de la Wayback Machine; aunque el MD5 coincide con el original, la disponibilidad futura del host original no esta garantizada.
- La discrepancia de una caja frente a las predicciones de SysCV no esta explicada y debe tenerse en cuenta en comparaciones estrictas.
- Entorno fijado a versiones antiguas (mmdetection 2.x, torch 2.0.1); la integracion con stacks modernos puede requerir adaptaciones.
- No procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-s-fpn-fp16-3x
- Repositorio SysCV bdd100k-models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_convnext-s_fpn_fp16_3x_det_bdd100k.py
- Paper ConvNeXt (arXiv 2201.03545): https://arxiv.org/abs/2201.03545
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-s-fpn-fp16-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Pesos ImageNet del backbone: https://download.openmmlab.com/mmclassification/v0/convnext/downstream/convnext-small_3rdparty_32xb128-noema_in1k_20220301-303e75e3.pth
