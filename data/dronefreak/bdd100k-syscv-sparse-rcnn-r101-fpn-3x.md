# dronefreak/bdd100k-syscv-sparse-rcnn-r101-fpn-3x

## Resumen

Sparse R-CNN R101-FPN 3x sobre BDD100K es un checkpoint de deteccion de objetos para escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich). El modelo original fue entrenado por SysCV sobre el split de entrenamiento de BDD100K (70.000 imagenes) y este repositorio lo redistribuye con un entorno fijado, un script de inferencia (`infer.py`) y los pesos convertidos a `safetensors`, ante la caida del host original `dl.cv.ethz.ch`.

Tecnicamente implementa Sparse R-CNN, un detector end-to-end con propuestas aprendibles (learnable proposals) presentado en CVPR 2021, con backbone ResNet-101, FPN y un schedule de entrenamiento 3x (36 epocas). Detecta 10 clases del benchmark: peatones, ciclistas, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. El checkpoint tiene 125.280.420 parametros y un tamano de repositorio de 1,3 GB.

Su relevancia actual es practica: es una referencia reproducible para tareas de deteccion en escenas de trafico con condiciones dia/noche, y sirve como linea base para comparar detectores modernos sobre BDD100K. No es un modelo de lenguaje ni un modelo generativo: es un detector puro de vision por computador, por lo que las secciones de contexto, idiomas o tool calling no aplican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse R-CNN con backbone ResNet-101 y FPN (detector end-to-end con propuestas aprendibles) |
| Parametros totales | 125.280.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | bdd100k (educational, research and not-for-profit use); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente a los tensores del `.pth` original; config en `config.py` / `original_config.py` |
| Libreria | mmdetection 2.28.2 (mmcv-full 1.7.2, torch 2.0.1, Python 3.10) |
| Tarea | object-detection (10 clases de BDD100K) |
| Resolucion de entrada | 1280 x 720 nativa, sin redimensionado; RGB con media y desviacion tipica de ImageNet |
| Salida | hasta 100 cajas por imagen; umbral de score por defecto 0,3 en `infer.py` |

## Arquitectura y entrenamiento

Sparse R-CNN sustituye el generador de propuestas denso (RPN) y el post-procesado NMS clasico por un conjunto fijo de propuestas aprendibles, procesadas iterativamente por cabezas de refinamiento. El backbone es ResNet-101 inicializado con pesos de ImageNet (`torchvision://resnet101`), seguido de FPN. El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 36 epocas (schedule 3x), con AdamW, learning rate 2,5e-05, weight decay 0,0001, batch de 32 (8 GPUs x 4), decaimiento en las epocas 27 y 33, y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). No se documenta RLHF ni DPO (no aplica a un detector).

El repositorio anade una capa de verificacion poco habitual: el autor compara las predicciones de este checkpoint con las predicciones oficiales de SysCV sobre 20 imagenes de validacion. En GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) 1.841 de 2.000 cajas coinciden de forma exacta y las 2.000 coinciden a IoU >= 0,5, con diferencias de score inferiores a 0,0004; en CPU, 1.770 exactas y 1.999 a IoU >= 0,5. El MD5 de los pesos (`1dcc09a4a87e538532929d4216606964`) coincide con el archivo de SysCV y la carga estricta en su config funciona.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen suelta, carpeta de imagenes, archivo de video o webcam 0 mediante `infer.py`.
- Exportacion de resultados en formato BDD100K con `--json out.json`.
- Ajuste del umbral de confianza con `--score-thr` (por defecto 0,3).
- Hasta 100 cajas por imagen.
- Verificacion numerica contra las predicciones oficiales de SysCV (documentada en la model card).
- No soporta tool calling, agentes, texto, audio ni modo thinking: es exclusivamente un detector de vision.

## Casos de uso

- Linea base para investigacion en deteccion sobre BDD100K: permite reproducir el AP reportado por SysCV (32,2 en val) y comparar nuevos detectores contra un checkpoint verificado y con pesos archivados.
- Analisis de escenas dia/noche: el modelo esta entrenado con las condiciones heterogeneas de BDD100K y el autor demuestra detecciones sobre clips diurnos y nocturnos; util para estudiar robustez ante cambios de iluminacion.
- Prototipado de sistemas ADAS: deteccion de peatones, vehiculos y senalizacion en video a 0,06 s/imagen en una RTX 4070 SUPER, suficiente para pruebas en tiempo casi real sobre hardware de gama media.
- Auditoria de datasets: ejecutar el detector sobre lotes de imagenes para localizar clases poco representadas (el AP de train es 2,2, lo que evidencia el desbalance) y guiar reetiquetado o aumento de datos.
- Extraccion de estadisticas de trafico: contar vehiculos por clase y fotograma en grabaciones, exportando JSON en formato BDD100K para su post-procesado.
- Docencia y reproduccion de entornos: el repositorio fija torch 2.0.1, mmcv-full 1.7.2 y mmdetection 2.28.2, lo que facilita montar practicas reproducibles de deteccion con mmdetection 2.x.
- Validacion de pipelines de vision: al estar verificado contra las predicciones de SysCV, sirve como referencia para comprobar que una instalacion de mmdetection produce resultados correctos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,2 | 58,0 | 30,3 | 16,0 | 36,6 | 53,4 |
| test | 31,4 | no disponible | no disponible | no disponible | no disponible | no disponible |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 34,7 | 24,9 | 50,6 | 45,6 | 48,3 | 2,2 | 23,8 | 23,4 | 27,7 | 40,7 |

Rendimiento de inferencia declarado: 0,06 s/imagen en una RTX 4070 SUPER y 1,7 s/imagen en 8 hilos de CPU, con un maximo de 100 cajas por imagen.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 125 millones de parametros y entrada de 1280 x 720, el checkpoint cabe holgadamente en GPUs de consumo, aunque el autor no publica una cifra de memoria.
- GPU recomendadas: el autor valida sobre una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 y suficiente memoria para mmdetection 2.28.2 deberia servir.
- GPU de consumo: si, segun la verificacion del autor en una RTX 4070 SUPER.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1; el repositorio incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`, ademas de `infer.py` para imagen, video y webcam.
- Latencia y throughput: 0,06 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 1,7 s/imagen en CPU con 8 hilos.
- Carga de pesos: `torch.load(weights_only=True)` sobre `model.safetensors`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de otros detectores sobre BDD100K con los que comparar de forma fiable. La model card solo referencia el propio zoo de SysCV (ETH Zurich) como origen del checkpoint. Cualquier comparacion con alternativas como Faster R-CNN, DETR o YOLO sobre BDD100K requeriria datos que no se proporcionan aqui, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido por la licencia del dataset.
- El AP de la clase train es 2,2 y el de clases minoritarias como motorcycle (23,8) y bicycle (23,4) es bajo; el modelo no es fiable para esas categorias.
- AP global de 32,2 en val, lejos de los detectores modernos; no debe tomarse como solucion de produccion sin evaluacion adicional.
- El autor detecta discrepancias menores no explicadas entre sus predicciones y las de SysCV (159 cajas no identicas en GPU), aunque todas coinciden a IoU >= 0,5.
- El checkpoint original procede de una captura de Wayback Machine (2025-02-19) porque el host de SysCV esta caido; la trazabilidad depende de ese espejo.
- Entrenado exclusivamente con datos de BDD100K (escenas de conduccion), por lo que no generaliza a otros dominios visuales.
- No procesa texto ni lenguaje natural; las etiquetas de clase estan en ingles.
- Riesgo de sesgo derivado de la composicion geografica y de condiciones del dataset BDD100K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-sparse-rcnn-r101-fpn-3x
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-sparse-rcnn-r101-fpn-3x/blob/main/LICENSE.txt
- Config de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/sparse_rcnn_r101_fpn_3x_det_bdd100k.py
- Zoo de modelos de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper de Sparse R-CNN: https://arxiv.org/abs/2011.12450
- Dataset BDD100K: https://huggingface.co/datasets/dronefreak/BDD100K
