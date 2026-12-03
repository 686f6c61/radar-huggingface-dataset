# dronefreak/bdd100k-mmdet-faster-rcnn-r101-fpn-1x

## Resumen

Este repositorio aloja un checkpoint de deteccion de objetos basado en Faster R-CNN con backbone ResNet-101 y FPN, entrenado sobre el conjunto de datos BDD100K para 10 clases de escenas de conduccion. No es un modelo de lenguaje, sino un detector de vision por computador clasico de la familia MMDetection, publicado originalmente en 2020 como baseline oficial del benchmark BDD100K y ahora replicado por el autor `dronefreak` con un entorno moderno reproducible.

El modelo resuelve la tarea de localizar y clasificar objetos relevantes en imagenes de trafico (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren). Su relevancia actual es fundamentalmente practica: el checkpoint original del servidor de Berkeley estaba sin documentar y con un entorno de 2020 (PyTorch 1.6, CUDA 10.2, mmdetection 2.4.0) que ya no compila en GPUs actuales. Este espejo aporta un `infer.py` funcional, pesos en `safetensors` y una verificacion numerica contra las predicciones originales.

Con 60,49 millones de parametros y un tamano de repositorio de 0,9 GB, es un modelo compacto y ligero comparado con los detectores modernos basados en transformers. Su interes para desarrolladores e investigadores radica en servir como referencia estable, reproducible y bien documentada para experimentos de deteccion en conduccion autonoma, sin depender de infraestructura obsoleta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-101 + FPN, RoIAlign, cabecera de caja con 2 capas FC compartidas |
| Parametros totales | 60.491.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; configuracion en `config.json` y `original_config.py` |
| Libreria | mmdetection 2.28.2 (entorno fijado), PyTorch 2.0.1, mmcv-full 1.7.2, Python 3.10 |
| Clases | 10: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign, train |
| Umbral por defecto | score 0.3 en `infer.py`; en evaluacion 0.05 con NMS IoU 0.5 y maximo 100 cajas por imagen |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas. La primera etapa, una Region Proposal Network (RPN) sobre el mapa de caracteristicas del FPN, genera propuestas de regiones. La segunda etapa aplica RoIAlign para extraer caracteristicas por region y una cabecera con dos capas fully-connected compartidas que produce la clasificacion y el refinamiento de las cajas. El backbone ResNet-101 se inicializa desde pesos ImageNet de torchvision y el FPN aporta piramides multiescala para detectar objetos de tamanos muy distintos, algo critico en escenas de trafico con peatones lejanos y vehiculos cercanos.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epochs (el schedule "1x"), con SGD a learning rate 0.02, reducciones en los pasos 8 y 11, batch de 8 (4 GPUs x 2 imagenes) y 104.796 iteraciones, finalizado el 15 de octubre de 2020 en GPUs TITAN Xp. No se documenta RLHF, DPO ni tecnicas de alineacion, por tratarse de un modelo discriminativo de vision. La innovacion destacable del espejo no esta en la arquitectura sino en la ingenieria de reproducibilidad: el autor verifica que las predicciones coinciden exactamente (625 cajas y scores identicos en 20 imagenes de test) con las del autor original, tanto en GPU como en CPU, y aporta el hash SHA-256 de los pesos.

## Capacidades

- Deteccion de objetos en imagenes individuales y carpetas de imagenes.
- Deteccion sobre video (archivos `.mov` y otros formatos) frame a frame.
- Inferencia en tiempo real desde webcam (`python infer.py 0 --show`).
- Salida en formato BDD100K mediante `--json out.json`.
- Clasificacion y localizacion de 10 clases de escenas de conduccion.
- Umbral de confianza configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU CUDA 11.8 y en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingues: es un detector puramente visual.

## Casos de uso

- Investigacion en conduccion autonoma: sirve como baseline reproducible para comparar nuevos detectores sobre BDD100K, ya que las metricas y predicciones originales estan incluidas y verificadas.
- Preetiquetado de datasets de trafico: el modelo puede generar cajas candidatas sobre imagenes nuevas de dashcam para acelerar el etiquetado manual, filtrando por score.
- Deteccion de peatones y ciclistas en sistemas de asistencia a la conduccion: las clases person, rider y bike permiten construir alertas basicas de proximidad en prototipos academicos.
- Analisis de video de trafico urbano: procesando clips con `infer.py` se obtienen conteos y trayectorias de vehiculos por fotograma para estudios de movilidad.
- Monitorizacion de senalizacion vial: las clases traffic light y traffic sign permiten auditar el estado o la presencia de senales en grabaciones de flota.
- Demostraciones y docencia: el entorno fijado y el script de inferencia lo convierten en un ejemplo practico de pipeline MMDetection para cursos de vision por computador.
- Validacion de infraestructura de inferencia: con 0,07 s/imagen en una RTX 4070 SUPER y 2,1 s/imagen en 8 hilos de CPU, es util para medir latencia de despliegues ligeros.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre BDD100K val (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 30,2 |
| AP50 | 55,6 |
| AP75 | 28,1 |
| APs (objetos pequenos) | 13,8 |
| APm (objetos medianos) | 35,5 |
| APl (objetos grandes) | 51,2 |

Rendimiento por clase (AP):

| Clase | AP |
|---|---|
| person | 32,9 |
| rider | 23,9 |
| car | 47,9 |
| bus | 46,5 |
| truck | 45,0 |
| bike | 24,6 |
| motor | 22,4 |
| traffic light | 22,8 |
| traffic sign | 36,2 |
| train | 0,0 |

Latencia documentada: 0,07 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 2,1 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 60,5 M de parametros en FP32 los pesos ocupan unos 242 MB, por lo que la inferencia cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor valida en RTX 4070 SUPER. GPUs de gama alta (A100, H100) no aportan ventaja significativa dado el tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con al menos 4 GB de VRAM.
- Despliegue: entorno fijado con PyTorch 2.0.1, mmcv-full 1.7.2 y mmdetection 2.28.2; scripts `env/requirements-cu118.txt` (GPU) y `env/requirements-cpu.txt` (CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 0,07 s/imagen en GPU, 2,1 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R101-FPN 1x) | 60,5 M | 1333 x 800 | 30,2 | BDD100K (investigacion) | Hugging Face |
| Otros baselines BDD100K de MMDetection (p. ej. RetinaNet, FCOS) | no disponible en la informacion | no disponible | no disponible | BDD100K | Servidor original de Berkeley (sin documentar) |
| Detectores modernos tipo DETR/YOLO | no disponible en la informacion | no disponible | no disponible | variable | no disponible |

No se dispone de datos comparativos verificados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset original.
- La clase train obtiene AP 0,0, lo que indica que el modelo no detecta trenes de forma util en la practica.
- Rendimiento bajo en objetos pequenos (APs 13,8) y en clases minoritarias como motor (22,4) y traffic light (22,8), lo que limita su uso en escenarios con objetos lejanos o poco frecuentes.
- Riesgo de falsos positivos y negativos inherente a un detector de 2020; no debe usarse como unico sistema de seguridad en vehiculos reales.
- Sesgos potenciales derivados de la distribucion del dataset BDD100K (escenas urbanas y de autopista, principalmente en Estados Unidos), con posible peor rendimiento en otras geografias, condiciones meteorologicas extremas o iluminacion nocturna no representada.
- El entorno original de 2020 ya no es compatible con GPUs actuales; es necesario usar el entorno fijado del espejo.
- No procesa texto ni mantiene contexto conversacional; no es adecuado para tareas de lenguaje.
- El autor declara que las metricas no estan verificadas de forma independiente (`verified: false`), aunque la verificacion de predicciones si se documento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r101-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-mmdet-faster-rcnn-r101-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Sitio oficial de BDD100K: https://bdd-data.berkeley.edu/
- Repositorio MMDetection: https://github.com/open-mmlab/mmdetection
- Paper Faster R-CNN: https://arxiv.org/abs/1506.01497
- Paper FPN: https://arxiv.org/abs/1612.03144
