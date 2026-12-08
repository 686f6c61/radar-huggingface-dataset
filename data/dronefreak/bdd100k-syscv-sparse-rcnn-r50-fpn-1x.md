# dronefreak/bdd100k-syscv-sparse-rcnn-r50-fpn-1x

## Resumen

Sparse R-CNN R50-FPN 1x sobre BDD100K es un detector de objetos de dos etapas basado en propuestas aprendidas (Sparse R-CNN) con backbone ResNet-50 y cuello FPN, entrenado para la deteccion de 10 clases de escenas de conduccion del dataset BDD100K (peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico). El checkpoint procede del model zoo de SysCV (ETH Zurich) y ha sido espejado por el usuario dronefreak ante la caida del host original `dl.cv.ethz.ch`, recuperando los pesos desde la Wayback Machine y fijando un entorno reproducible con mmdetection 2.28.2.

El modelo resuelve la deteccion de objetos en imagenes de trafico real a resolucion nativa 1280x720 y constituye una referencia para benchmarking en conduccion autonoma. Su relevancia actual reside en que es un espejo verificado (MD5 coincidente con la fuente original, coincidencia de cajas a IoU >= 0.5 en el 100% de las predicciones de validacion) de un checkpoint que ya no esta disponible en su ubicacion original.

Con 106,2 millones de parametros, licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro, y un Box AP de 26,7 en validacion, es una pieza util para investigacion en deteccion de escenas de conduccion, no para despliegue comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse R-CNN (detector de dos etapas con propuestas aprendidas), backbone ResNet-50, cuello FPN |
| Parametros totales | 106.236.068 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de imagen 1280 x 720 |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`); original `.pth` archivado en `original/` |
| Clases detectadas | 10 (pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign) |
| Resolucion de entrada | 1280 x 720 (tamano nativo de BDD100K, sin redimensionado) |
| Libreria | mmdetection 2.28.2, mmcv-full 1.7.2, torch 2.0.1, Python 3.10 |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

Sparse R-CNN es un detector end-to-end que sustituye el generador de propuestas denso (RPN) por un conjunto fijo de propuestas aprendidas (N propuestas, tipicamente 100), cada una representada por un embedding de objeto y una caja inicial. Cada propuesta se refina iterativamente mediante cabezas dinamicas que predicen la caja y la clase final; el modelo elimina la necesidad de NMS y de anclas. El backbone es ResNet-50 inicializado con pesos ImageNet (`torchvision://resnet50`) y el cuello es FPN. La configuracion de inferencia limita a un maximo de 100 cajas por imagen.

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con optimizador AdamW, learning rate 2,5e-05, weight decay 1e-04, decaimiento en las epocas 8 y 11, y batch de 32 (8 GPUs x 4) segun el README de SysCV. La entrada se procesa a 1280x720 con normalizacion ImageNet (media y desviacion estandar). No se documenta RLHF ni DPO (no aplica a un detector). La innovacion tecnica destacable es el uso de propuestas aprendidas y cabezas dinamicas, que simplifica el pipeline al eliminar anclas y NMS.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases de BDD100K.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y camara web mediante `infer.py`.
- Salida en formato BDD100K JSON con umbral de score configurable (por defecto 0,3).
- Inferencia en GPU (CUDA 11.8) y en CPU (multiples hilos).
- Deteccion en condiciones diurnas y nocturnas (la demo incluye clips de dia y de noche).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta capacidades multilingues, vision-lenguaje, audio ni modo thinking.
- No se documentan capacidades de segmentacion, tracking ni prediccion de trayectorias.

## Casos de uso

- Investigacion en deteccion de escenas de conduccion: sirve como baseline reproducible para comparar nuevos detectores sobre BDD100K, ya que el checkpoint original de SysCV ya no esta disponible y este espejo garantiza pesos identicos (MD5 coincidente) y resultados verificados.
- Validacion de pipelines de mmdetection: el repositorio incluye un entorno fijado (`env/requirements-cu118.txt`, `env/requirements-cpu.txt`) y `infer.py`, lo que permite reproducir inferencias en CPU o GPU sin resolver dependencias manualmente.
- Analisis offline de video de trafico: `infer.py drive.mov --out runs/` procesa un archivo de video completo y exporta detecciones en formato BDD100K para su posterior analisis estadistico (conteo de vehiculos, peatones, etc.).
- Prototipado de sistemas ADAS: el modelo detecta peatones, ciclistas y vehiculos a resolucion nativa 1280x720, adecuado para experimentos academicos de asistencia a la conduccion.
- Benchmarking de hardware: con 0,05 s/imagen en una RTX 4070 SUPER y 1,3 s/imagen en 8 hilos de CPU, es util para medir latencia de referencia en distintas plataformas.
- Demos interactivas con camara web: `infer.py 0 --show` permite visualizar detecciones en tiempo real desde una webcam, util para demostraciones docentes.
- Auditoria de modelos publicados: la seccion de verificacion del repositorio (comparacion caja a caja contra las predicciones de SysCV) sirve como ejemplo de metodologia para validar espejos de checkpoints.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV) sobre BDD100K, metrica Box AP (%):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 26,7 | 49,4 | 24,7 | 12,4 | 29,9 | 45,6 |
| test | 25,5 | 46,7 | 24,2 | 12,3 | 29,9 | 41,5 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 27,6 |
| rider | 17,3 |
| car | 47,5 |
| truck | 38,6 |
| bus | 42,2 |
| train | 0,0 |
| motorcycle | 16,8 |
| bicycle | 17,4 |
| traffic light | 24,0 |
| traffic sign | 35,7 |

Nota: el modelo-index declara el valor 26,71 como `verified: false`. El autor documenta la verificacion de las predicciones (1.912 de 2.000 cajas identicas en GPU, 2.000 coincidentes a IoU >= 0,5; 1.888 de 2.000 en CPU) y la coincidencia de MD5 de los pesos con la fuente original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion; con 106,2 millones de parametros y entrada 1280x720, el checkpoint cabe holgadamente en GPUs de consumo (el autor lo ejecuta en una RTX 4070 SUPER de 12 GB).
- GPU recomendadas: RTX 4070 SUPER (referencia del autor, 0,05 s/imagen); cualquier GPU con CUDA 11.8 y al menos 8 GB de VRAM es suficiente para inferencia.
- Cabe en GPU de consumo: si; el autor lo ejecuta en una RTX 4070 SUPER.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entornos CUDA 11.8 y CPU incluidos en el repo); script `infer.py` para imagen, carpeta, video o webcam.
- Latencia: 0,05 s/imagen en RTX 4070 SUPER; 1,3 s/imagen en 8 hilos de CPU.
- Throughput: no disponible de forma explicita (derivable de la latencia: ~20 imgs/s en RTX 4070 SUPER, ~0,77 imgs/s en 8 hilos de CPU).
- No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).

## Comparativa con modelos similares

No se dispone de datos de otros detectores sobre BDD100K en la informacion proporcionada (ni resultados de Faster R-CNN, YOLO, DETR ni otros del model zoo de SysCV). La comparativa cuantitativa con alternativas no esta disponible.

| Modelo | Parametros | Contexto/entrada | AP BDD100K val | Licencia |
|---|---|---|---|---|
| Sparse R-CNN R50-FPN 1x (este) | 106,2 M | 1280x720 | 26,7 | BDD100K (no comercial) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; no apta para uso comercial directo.
- La clase `train` obtiene AP 0,0 en validacion; el modelo no detecta trenes de forma fiable.
- Rendimiento bajo en clases minoritarias: rider (17,3), motorcycle (16,8) y bicycle (17,4) frente a car (47,5).
- AP global moderado (26,7 en val); no es un detector de ultima generacion y puede no ser adecuado para produccion.
- El valor de mAP del model-index esta marcado como `verified: false`; los resultados provienen de los ficheros de score de SysCV, no de una reevaluacion independiente.
- El autor documenta una discrepancia menor en GPU: 1.912 de 2.000 cajas identicas a las de SysCV (causa desconocida); en CPU, 1.888 de 2.000.
- Entorno fijado a versiones antiguas (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10); no compatible con mmdetection 3.x sin adaptacion.
- No se documentan sesgos especificos mas alla de los del dataset BDD100K; al ser un detector, el riesgo de alucinacion no aplica en el sentido de los LLM, pero si el de falsos positivos y negativos.
- El repositorio depende del dataset `dronefreak/BDD100K` para evaluacion; no se incluyen las imagenes de validacion en el propio repo.
- La fuente original (`dl.cv.ethz.ch`) esta offline; la trazabilidad depende del espejo y de la captura de Wayback Machine del 2025-02-19.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-sparse-rcnn-r50-fpn-1x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-syscv-sparse-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Model zoo de SysCV (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/sparse_rcnn_r50_fpn_1x_det_bdd100k.py
- Paper de Sparse R-CNN (CVPR 2021): https://arxiv.org/abs/2011.12450
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
