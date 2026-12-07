# dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-3x

## Resumen

Faster R-CNN R101-FPN 3x sobre BDD100K es un detector de objetos de dos etapas para escenas de conduccion, publicado originalmente en el model zoo del grupo SysCV (ETH Zurich) y espejado en Hugging Face por el usuario dronefreak. El checkpoint corresponde al entrenamiento oficial de SysCV sobre las 70.000 imagenes de entrenamiento de BDD100K con 10 clases de trafico (peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico), y se distribuye como espejo porque el host original `dl.cv.ethz.ch` ya no esta operativo: los pesos se recuperaron de una captura de Wayback Machine del 19 de febrero de 2025.

La arquitectura es Faster R-CNN con backbone ResNet-101 inicializado con pesos ImageNet y cuello FPN, entrenado durante 36 epocas (el schedule "3x" de mmdetection) con entrada nativa de 1280x720 sin redimensionado. El modelo tiene 60,49 millones de parametros y se ejecuta a 0,08 s/imagen en una RTX 4070 SUPER y 1,9 s/imagen en 8 hilos de CPU, lo que lo hace util como linea base realista para deteccion en escenas de conduccion.

Su relevancia actual es doble: por un lado, proporciona un punto de referencia reproducible (el espejo verifica que las 666 cajas y puntuaciones de 20 imagenes de validacion coinciden exactamente con las predicciones originales de SysCV, y que el MD5 de los pesos coincide); por otro, al estar empaquetado con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script `infer.py`, resuelve el problema practico de reproducir configuraciones de mmdetection 2.x, cuyo stack ya no es trivial de instalar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ResNet-101 + FPN (mmdetection) |
| Parametros totales | 60.491.778 (60,49 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1280x720) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en fp32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro; config de SysCV bajo Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original), mas `config.json` y `original_config.py` |
| Tarea | object-detection (deteccion de objetos en escenas de conduccion) |
| Clases | 10: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign |
| Resolucion de entrada | 1280 x 720 (nativa BDD100K, sin resize), RGB con media y desviacion estandar de ImageNet |
| Umbral de inferencia | score threshold 0.05, NMS IoU 0.5, maximo 100 cajas por imagen |
| Libreria | mmdetection 2.28.2 (entorno fijado: torch 2.0.1, mmcv-full 1.7.2, Python 3.10) |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos y una cabeza de clasificacion y regresion refina cada propuesta. En esta implementacion el extractor de caracteristicas es ResNet-101 con Feature Pyramid Network, que combina mapas de caracteristicas de varias profundidades para detectar objetos de distinto tamano; el backbone se inicializa con pesos ImageNet (`torchvision://resnet101`). La entrada es la resolucion nativa de BDD100K, 1280x720, sin redimensionado, lo que preserva la relacion de aspecto y el detalle de objetos pequenos como semaforos y senales.

El entrenamiento usa las 70.000 imagenes del split de entrenamiento de BDD100K durante 36 epocas (schedule 3x), con SGD de momento, learning rate 0.04, weight decay 0.0001, decaimiento del learning rate en las epocas 24 y 33, batch de 32 (8 GPUs x 4) y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). No se documenta RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo puramente discriminativo de vision. La innovacion practica del espejo no esta en el modelo sino en la ingenieria de reproduccion: entorno fijado, verificacion estricta de carga de pesos (`torch.load(weights_only=True)`) y comprobacion de equivalencia numerica contra las predicciones archivadas de SysCV.

## Capacidades

- Deteccion de objetos en imagenes individuales y en carpetas de imagenes, con salida en formato BDD100K mediante `--json out.json`.
- Deteccion sobre video: el script `infer.py` acepta ficheros de video (por ejemplo `drive.mov`) y procesa los fotogramas de forma secuencial.
- Captura en directo desde webcam (`python infer.py 0 --show`), util para pruebas en tiempo real.
- Deteccion de 10 clases de trafico: peaton, rider, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0.3) y salida con cajas, etiquetas y puntuaciones.
- Ejecucion en GPU (CUDA 11.8) y en CPU, con resultados identicos verificados en ambas rutas.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingues: es un detector puro sin componente generativo.

## Casos de uso

- Linea base para investigacion en deteccion en conduccion autonoma: sirve como referencia reproducible con AP conocido (32,7 en validacion) para comparar nuevos detectores sobre BDD100K, gracias a que el espejo garantiza que los pesos y las predicciones coinciden con el original de SysCV.
- Preetiquetado de datasets de trafico: el modelo puede generar cajas y etiquetas sobre imagenes nuevas de camaras de coche para su revision y correccion manual, acelerando el etiquetado de corpus propios con las 10 clases de BDD100K.
- Analisis de grabaciones de flota o dashcam: procesando ficheros de video con `infer.py`, se pueden extraer conteos de vehiculos, peatones y senales por fotograma para estudios de trafico o auditorias de seguridad vial.
- Prototipado de sistemas ADAS en laboratorio: con 0,08 s/imagen en una RTX 4070 SUPER, el modelo permite validar pipelines de percepcion (deteccion, seguimiento posterior, reglas de decision) antes de invertir en detectores mas modernos.
- Deteccion de semaforos y senales de trafico en imagenes de alta resolucion: al procesar a 1280x720 nativo sin resize, conserva el detalle necesario para objetos pequenos, aunque su AP para estas clases es limitado (24,8 y 39,1 respectivamente).
- Educacion y docencia en vision por computador: el repositorio incluye entorno fijado, configuracion original y script de inferencia, lo que lo convierte en un ejemplo completo y ejecutable de un detector de dos etapas con mmdetection 2.x.
- Pruebas de robustez dia/noche: el banner de demostracion usa clips de validacion diurnos y nocturnos, de modo que el modelo puede emplearse para evaluar el degradado de rendimiento en condiciones de baja iluminacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en BDD100K, segun los ficheros de puntuaciones de SysCV; el valor de validacion figura como no verificado en el model-index):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,7 | 58,0 | 31,4 | 15,8 | 37,7 | 53,7 |
| test | 32,0 | 55,5 | 31,7 | 16,2 | 38,6 | 48,6 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 35,6 | 27,2 | 52,0 | 47,2 | 48,9 | 0,0 | 25,2 | 27,2 | 24,8 | 39,1 |

Rendimiento de inferencia medido por el autor: 0,08 s/imagen en una RTX 4070 SUPER (TF32 desactivado) y 1,9 s/imagen en 8 hilos de CPU, con umbral 0.05, NMS IoU 0.5 y maximo 100 cajas por imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada por el autor; con 60,49 M de parametros en fp32 (unos 242 MB de pesos) y entrada de 1280x720, el consumo es moderado y cabe holgadamente en GPUs de consumo, aunque no se proporciona una cifra exacta.
- GPU verificada por el autor: RTX 4070 SUPER con CUDA 11.8 (0,08 s/imagen). No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- CPU: funciona con 8 hilos a 1,9 s/imagen, por lo que es viable sin GPU para lotes pequenos o pruebas.
- Cabe en GPU de consumo: si, segun la verificacion en RTX 4070 SUPER; el tamano de pesos (unos 242 MB en fp32) no supone una restriccion relevante.
- Opciones de despliegue: mmdetection 2.28.2 con el entorno fijado del repositorio (`env/requirements-cu118.txt` para GPU o `env/requirements-cpu.txt` para CPU), instalado con `uv` sobre Python 3.10. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision de este tipo.
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (equivalente a unos 12,5 imagenes/s en esa GPU) y 1,9 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores de BDD100K (por ejemplo, variantes de YOLO, RetinaNet o modelos del propio zoo de SysCV). Los unicos datos comparables son los del propio modelo en distintos splits (val frente a test), ya recogidos en la seccion de benchmarks. Cualquier comparacion con alternativas requeriria datos externos no incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro. El uso comercial no esta permitido por la licencia del dataset; la configuracion de SysCV es Apache-2.0, pero los pesos derivan del entrenamiento sobre BDD100K.
- El modelo no detecta la clase train en la practica: AP de 0,0 en validacion, probablemente por la escasez de instancias en el dataset.
- Rendimiento bajo en objetos pequenos (APs de 15,8) y en clases como semaforo (24,8) y motocicleta (25,2), lo que limita su uso en percepcion de alta precision sin postprocesado o modelos auxiliares.
- Es un detector de una unica tarea: no genera texto, no razona y no soporta instrucciones; no debe presentarse como modelo de lenguaje ni usarse para tareas de comprension semantica.
- El espejo depende de una unica fuente (Wayback Machine) para los pesos originales; aunque la verificacion por MD5 y la equivalencia de predicciones estan documentadas, la procedencia no es el host oficial de SysCV.
- El stack esta congelado en versiones antiguas (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10); migrar a versiones actuales de mmdetection puede requerir adaptar la configuracion.
- Posibles sesgos del dataset BDD100K (geografia, condiciones meteorologicas, horarios y composicion de escenas) que se trasladan al modelo; no se documenta una evaluacion de sesgos por parte del autor del espejo.
- Riesgo de falsos positivos y negativos con el umbral por defecto de 0.3; el autor recomienda 0.05 para evaluacion, lo que produce muchas mas cajas y requiere NMS y filtrado posterior.
- No se proporcionan datos sobre cuantizacion, por lo que no hay una ruta oficial para reducir precision y acelerar la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-3x
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-3x/blob/main/LICENSE.txt
- Model zoo de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Configuracion original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r101_fpn_3x_det_bdd100k.py
- Paper de Faster R-CNN (NeurIPS 2015): https://arxiv.org/abs/1506.01497
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de BDD100K (CVPR 2020): no disponible como enlace directo en la informacion proporcionada; la referencia bibliografica figura en la model card.
