# dronefreak/bdd100k-syscv-atss-r50-fpn-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-atss-r50-fpn-3x` es un detector de objetos para escenas de conduccion autonoma, entrenado sobre el dataset BDD100K con la arquitectura ATSS (Adaptive Training Sample Selection) y backbone ResNet-50 con FPN. No es un modelo de lenguaje: es un checkpoint de vision por computador del zoo de modelos de SysCV (ETH Zurich), publicado originalmente por el grupo de investigacion y reempaquetado por el usuario dronefreak ante la caida del host `dl.cv.ethz.ch`, del que se recuperaron los pesos via Wayback Machine (captura de 2025-02-19).

El modelo resuelve deteccion de objetos en 10 clases propias de escenas de trafico: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico. Con 32,2 millones de parametros y una entrada nativa de 1280x720 px (resolucion original de BDD100K, sin reescalado), esta pensado para evaluacion e investigacion en percepcion para conduccion, no para produccion directa.

Su relevancia actual es doble: por un lado, ofrece una referencia reproducible del rendimiento de ATSS en BDD100K (34,2 AP en validacion) con verificacion bit a bit frente a las predicciones originales de SysCV; por otro, documenta el proceso de espejado de pesos academicos cuando la infraestructura original desaparece, un problema recurrente en la reproducibilidad de la investigacion en vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ATSS (anchor-based, adaptive training sample selection) con backbone ResNet-50 + FPN |
| Parametros totales | 32.187.087 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 1280x720 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

ATSS es un detector anchor-based que propone una seleccion adaptativa de muestras positivas y negativas durante el entrenamiento, cerrando la brecha entre detectores basados en anchors y anchor-free (paper CVPR 2020, arXiv:1912.02424). El backbone es un ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`), seguido de una FPN y cabezas de clasificacion y regresion de cajas. La entrada es la resolucion nativa de BDD100K, 1280x720 px en RGB con media y desviacion tipica de ImageNet, sin reescalado.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD de learning rate 0.02, weight decay 0.0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPU x 4) y multi-escala con 6 escalas entre (1280, 600) y (1280, 720), siguiendo la receta del README de SysCV. En test se aplica umbral de score 0.05, NMS con IoU 0.6 y un maximo de 100 cajas por imagen. La verificacion del espejo es estricta: el MD5 de los pesos (`37cb382d0de2766b1a25326b80d5cc42`) coincide con el de SysCV, la carga en su config es estricta y las predicciones sobre 20 imagenes aleatorias de validacion reproducen las mismas 1.987 cajas y scores que las predicciones originales (con la correccion de 1 px en `x2`, `y2` que aplica la exportacion de SysCV).

## Capacidades

- Deteccion de objetos en 10 clases de escenas de conduccion: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video y webcam (via `infer.py`).
- Salida en formato BDD100K mediante `--json`, con umbral de score configurable (`--score-thr`, por defecto 0.3).
- Procesamiento a resolucion nativa 1280x720 sin reescalado, lo que preserva objetos pequenos y senales.
- Ejecucion en GPU (CUDA 11.8) y en CPU (8 hilos), con resultados identicos verificados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje, audio ni capacidades multilingues: es exclusivamente un detector de cajas.

## Casos de uso

- Evaluacion de referencia de detectores en BDD100K: sirve como baseline reproducible (AP 34,2 en val) para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre el mismo split y resolucion.
- Investigacion en percepcion para conduccion autonoma: analisis de deteccion en condiciones dia/noche, como muestran los clips de demostracion sobre `b98eabcc-573dccd2` (dia) y `c4cc2bbd-a4913bdf` (noche).
- Prototipado de pipelines de video: `infer.py` acepta ficheros de video y webcam, lo que permite validar rapidamente el comportamiento del detector sobre grabaciones propias antes de invertir en modelos mayores.
- Docencia y cursos de vision por computador: el entorno fijado (Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y la verificacion bit a bit lo convierten en un ejemplo solido de reproducibilidad.
- Auditoria de datasets de conduccion: al detectar clases como semaforos y senales con AP especifico (28,3 y 41,4), puede usarse para medir cobertura y calidad de anotaciones en subconjuntos de BDD100K.
- Generacion de pseudo-etiquetas: con umbral de score bajo (0.05 en test) y NMS a 0.6, puede pre-anotar imagenes de trafico para revision humana en flujos de etiquetado.
- Comparacion de robustez dia/noche: las clases con peor AP (train 5,7; motorcycle 24,3) identifican donde el modelo falla y orientan experimentos de dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV), Box AP en BDD100K:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,2 | 59,2 | 33,3 | 15,4 | 40,9 | 55,7 |
| test | 32,4 | 55,7 | 32,0 | 15,6 | 39,2 | 49,8 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 36,2 | 26,1 | 53,3 | 49,2 | 50,2 | 5,7 | 24,3 | 26,9 | 28,3 | 41,4 |

Rendimiento de inferencia declarado: 0,06 s/imagen en una RTX 4070 SUPER y 1,2 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 32,2 M de parametros y entrada 1280x720, el checkpoint en precision FP32 ocupa aproximadamente 129 MB y la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,06 s/imagen); cualquier GPU NVIDIA con CUDA 11.8 compatible con mmcv-full 1.7.2. A100/H100 no documentadas para este checkpoint.
- GPU consumer: si, cabe en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060 y superiores; el cuello de botella es el backbone y la FPN a resolucion nativa, no la memoria.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de este tipo).
- Latencia y throughput: 0,06 s/imagen en RTX 4070 SUPER (aproximadamente 16 img/s) y 1,2 s/imagen en CPU de 8 hilos; sin datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ATSS R50-FPN 3x (este) | 32,2 M | imagen 1280x720 | 34,2 | BDD100K (no comercial) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV (Faster R-CNN, FCOS, etc.) | no disponible en la informacion | imagen BDD100K | no disponible en la informacion | BDD100K / Apache-2.0 segun config | GitHub SysCV, host original caido |
| Detectores genericos COCO (YOLO, DETR) | no disponible en la informacion | variable | no evaluados en BDD100K en esta ficha | variable | amplia |

La informacion proporcionada no incluye resultados de otros detectores del zoo SysCV ni comparaciones con modelos genericos en BDD100K, por lo que no se pueden dar cifras comparativas fiables.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del checkpoint.
- Entrenado solo en BDD100K (escenas de conduccion, 10 clases); no generaliza a otras taxonomias ni a dominios ajenos al trafico sin reentrenamiento.
- Clases con rendimiento muy bajo: train (AP 5,7) y motorcycle (24,3), lo que limita su uso en aplicaciones que dependan de esas categorias.
- Objetos pequenos con APs de 15,4 en val: senales y peatones lejanos son propensos a falsos negativos.
- Riesgo de falsos positivos y de calibracion de score fuera de BDD100K; el umbral por defecto de 0,3 en `infer.py` esta pensado para demostracion, no para produccion.
- El host original de SysCV (`dl.cv.ethz.ch`) esta caido; la procedencia de los pesos depende de una captura de Wayback Machine de 2025-02-19, aunque el MD5 y las predicciones estan verificados.
- Entorno antiguo y fijado (mmdetection 2.x, torch 2.0.1): no es compatible con stacks modernos sin adaptacion.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier ficha que lo trate como tal seria incorrecta.
- La model card incluye un video de demostracion con clips de validacion verificados frame a frame para evitar matriculas legibles y rostros identificables; conviene mantener esa cautela en despliegues reales por privacidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-3x
- Repositorio de modelos SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/atss_r50_fpn_3x_det_bdd100k.py
- Paper ATSS (CVPR 2020): https://arxiv.org/abs/1912.02424
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-atss-r50-fpn-3x/blob/main/LICENSE.txt
