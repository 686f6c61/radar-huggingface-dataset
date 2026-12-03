# dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-3x

## Resumen

Faster R-CNN ConvNeXt-T-FPN FP16 3x sobre BDD100K es un detector de objetos de dos etapas para escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich) por el usuario dronefreak. El checkpoint original vivia en el host `dl.cv.ethz.ch`, actualmente fuera de servicio, y se ha recuperado desde una captura de la Wayback Machine del 19 de febrero de 2025. El repositorio anade un entorno fijado con versiones concretas de PyTorch, mmcv y mmdetection, ademas de un script `infer.py` para imagen, carpeta, video o webcam.

El modelo combina un backbone ConvNeXt-Tiny (paper "A ConvNet for the 2020s", CVPR 2022) con un cuello FPN y la cabeza clasica de Faster R-CNN. Detecta diez clases del dataset BDD100K: peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Con 45.093.346 parametros y un peso de repositorio de 0,7 GB, es un modelo compacto pensado para validacion e investigacion en percepcion autonoma, no para despliegue comercial.

Su interes actual es doble: por un lado, preserva un baseline de referencia del zoo de SysCV que ya no es accesible desde la fuente original; por otro, ofrece una receta de inferencia reproducible con pesos verificados por MD5 y cargados en modo estricto sobre la configuracion oficial. El rendimiento declarado es de 34,08 de Box AP en validacion, con un AP50 de 60,1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ConvNeXt-Tiny y cuello FPN |
| Parametros totales | 45.093.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de 1280 x 720) |
| Tipos de cuantizacion | FP16 en el checkpoint publicado; no se documentan otras variantes |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config en Python (mmdetection) |

## Arquitectura y entrenamiento

La arquitectura es un detector Faster R-CNN clasico de dos etapas: un backbone ConvNeXt-Tiny inicializado con pesos de ImageNet extrae caracteristicas, un FPN las combina a varias escalas y una cabeza RPN mas una cabeza RoI producen las cajas y las clases. La entrada es de 1280 x 720, el tamano nativo de BDD100K, sin redimensionado, con normalizacion ImageNet (media y desviacion tipicas). En test se aplica un umbral de puntuacion de 0,05 y NMS con IoU de 0,5, con un maximo de 100 cajas por imagen.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 36 epocas (receta 3x), con AdamW, learning rate de 0,0001, weight decay de 0,05 y decaimiento en las epocas 27 y 33. El batch es de 32 (8 GPUs x 4), con entrenamiento multi-escala sobre 6 escalas entre (1280, 600) y (1280, 720) y precision FP16. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con diez clases de BDD100K.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video y webcam mediante `infer.py`.
- Salida en formato BDD100K con `--json out.json`, lo que facilita la evaluacion con las herramientas oficiales del dataset.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3) y limite de 100 cajas por imagen.
- Carga de pesos con `torch.load(weights_only=True)`, lo que reduce la superficie de riesgo al cargar checkpoints de terceros.
- Entorno reproducible con versiones fijadas: Python 3.10, torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, mmcls 0.25.0.
- Soporte de ejecucion en CPU y en GPU (requisitos separados `requirements-cpu.txt` y `requirements-cu118.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Reproduccion de baselines academicos: sirve para comparar nuevas propuestas de deteccion contra el resultado de referencia de SysCV en BDD100K (34,1 AP en val), gracias a que los pesos y la configuracion son identicos a los originales.
- Evaluacion de robustez en condiciones nocturnas y diurnas: el propio autor incluye un video de demostracion con clips de dia y de noche, lo que permite analizar la caida de detecciones en iluminacion adversa sin entrenar nada.
- Prototipado de sistemas ADAS: con 45 millones de parametros y entrada a 1280 x 720, el modelo cabe en GPUs de gama media y sirve para validar pipelines de percepcion antes de invertir en modelos mayores.
- Anotacion asistida: generar preanotaciones en formato BDD100K (`--json`) sobre nuevos videos de conduccion y revisarlas manualmente, reduciendo el coste de etiquetado en proyectos de investigacion.
- Analisis de trafico offline: procesar grabaciones de camara con `infer.py drive.mov` para extraer conteos de vehiculos, peatones y senales por fotograma en estudios de movilidad.
- Docencia y formacion: el entorno fijado y el script de inferencia permiten montar practicas reproducibles sobre deteccion de objetos con mmdetection sin resolver conflictos de dependencias.
- Verificacion de integridad de checkpoints: el repositorio incluye el MD5 original de SysCV y las predicciones de validacion archivadas, util como caso de estudio de preservacion de artefactos cientificos.

## Benchmarks y rendimiento

Resultados declarados por SysCV y reproducidos en la model card (Box AP en porcentaje sobre BDD100K):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 34,1 | 60,1 | 32,9 | 16,5 | 39,1 | 55,9 |
| test | 33,6 | 58,7 | 32,9 | 17,3 | 39,9 | 51,3 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 37,5 |
| rider | 29,2 |
| car | 52,5 |
| truck | 47,9 |
| bus | 50,9 |
| train | 2,0 |
| motorcycle | 26,7 |
| bicycle | 28,4 |
| traffic light | 25,5 |
| traffic sign | 40,3 |

El valor de mAP de 34,08 registrado en el model-index corresponde al Box AP de validacion. La model card advierte que las predicciones de SysCV para este modelo no se archivaron, por lo que no se ha verificado caja por caja; los pesos si se validaron mediante MD5 (`73721b9647b314eaa7f2be90f8eeaab5`) y carga estricta en la configuracion original. No se han publicado medidas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 45 millones de parametros en FP16 el peso ocupa aproximadamente 90 MB, por lo que la mayor parte del consumo proviene de las activaciones a 1280 x 720 y del grafo de mmdetection.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el entorno fijado apunta a `requirements-cu118.txt`. Una RTX 3090 o RTX 4090 es holgada para inferencia a una imagen por paso.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 8 GB o mas, aunque el autor no publica una cifra minima verificada.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 sobre PyTorch 2.0.1; el repositorio no incluye exportacion a ONNX, TensorRT ni integracion con vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput: la model card indica explicitamente "speed not measured"; no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN ConvNeXt-T-FPN) | 45,1 M | 1280 x 720 | 34,1 | BDD100K (no comercial) | Espejo en Hugging Face |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | BDD100K / Apache-2.0 | Host original `dl.cv.ethz.ch` caido |
| Detectores YOLO genericos | no disponible | variable | no comparable (otro protocolo y dataset) | variable | Amplia |

No se dispone en la informacion proporcionada de resultados de otros detectores evaluados con el mismo protocolo de SysCV sobre BDD100K, por lo que la comparacion cuantitativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere revisar los terminos del dataset y del checkpoint; la config de SysCV es Apache-2.0, pero los pesos derivan de datos BDD100K.
- Rendimiento muy desigual por clase: la clase train obtiene un AP de 2,0 y las clases minoritarias (motorcycle, traffic light, bicycle) rondan 25-28, frente a 52,5 de car. No es adecuado para deteccion fiable de trenes.
- Objetos pequenos: APs de 16,5 en validacion, lo que limita su uso en escenas con objetos lejanos o de baja resolucion.
- Verificacion parcial: las predicciones de SysCV no se archivaron y no se ha comprobado la calidad caja por caja; el unico control de integridad es el MD5 de los pesos.
- Sin medicion de velocidad: no hay datos de latencia ni throughput, imprescindibles para cualquier evaluacion en tiempo real.
- Dependencias antiguas: mmdetection 2.x con mmcv-full 1.7.2 y PyTorch 2.0.1 estan fuera del ciclo de soporte actual; migrar a mmdetection 3.x requiere reescribir la configuracion.
- Riesgo de alucinacion en sentido estricto no aplica, pero si hay falsos positivos y detecciones espurias, especialmente con umbrales de puntuacion bajos (0,05 en evaluacion).
- Sesgos del dataset: BDD100K esta capturado en entornos urbanos y de carretera de determinadas regiones; el rendimiento puede degradarse en otros paises, condiciones meteorologicas extremas o camaras con distinta calibracion.
- Privacidad: el autor indica que los clips de demostracion se revisaron fotograma a fotograma para evitar matriculas legibles y rostros identificables; conviene aplicar el mismo control en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-3x
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_convnext-t_fpn_fp16_3x_det_bdd100k.py
- Paper ConvNeXt (A ConvNet for the 2020s, CVPR 2022): https://arxiv.org/abs/2201.03545
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-3x/blob/main/LICENSE.txt
- Pesos ImageNet de ConvNeXt-Tiny usados como inicializacion: https://download.openmmlab.com/mmclassification/v0/convnext/downstream/convnext-tiny_3rdparty_32xb128-noema_in1k_20220301-795e9634.pth
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
