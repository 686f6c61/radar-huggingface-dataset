# dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-3x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-3x` es un detector de objetos Faster R-CNN con backbone ResNet-50 y cuello FPN, entrenado sobre el conjunto de datos BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo de lenguaje: es un checkpoint de vision por computador publicado en Hugging Face por el usuario dronefreak, que actua como espejo (mirror) del modelo original del zoo de modelos SysCV del grupo de investigacion de ETH Zurich. El modelo original de SysCV estaba alojado en `dl.cv.ethz.ch`, un servidor que ya no esta operativo, por lo que este repositorio recupera los pesos desde una captura de Wayback Machine del 19 de febrero de 2025 y los republica con un entorno fijado y un script de inferencia.

El modelo resuelve la tarea de deteccion de objetos en 10 clases propias de BDD100K (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) sobre imagenes de 1280x720, el tamano nativo del dataset. Su relevancia actual es fundamentalmente practica: permite reproducir exactamente los resultados publicados por SysCV (32,3 AP en validacion) sin depender de un servidor caido, con verificacion de MD5 de los pesos y comparacion box a box contra las predicciones archivadas.

Arquitectonicamente es un detector de dos etapas clasico (RPN + cabecera RoI) con 41.447.426 parametros, licencia BDD100K restringida a uso educativo, de investigacion y sin animo de lucro. No dispone de capacidades generativas, multimodales ni de razonamiento: su unico cometido es la deteccion de cajas delimitadoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 y FPN (detector de dos etapas) |
| Parametros totales | 41.447.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (`license: other`, `license_name: bdd100k`), uso educativo, de investigacion y sin animo de lucro |
| Formato de pesos | safetensors (`model.safetensors`), equivalente a los tensores del `.pth` original; config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una Red de Propuesta de Regiones (RPN) genera candidatos de caja sobre los mapas de caracteristicas, y una cabecera RoI refina y clasifica cada propuesta. El backbone es ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`), y el cuello FPN agrega caracteristicas multiescala para detectar objetos de distinto tamano. La entrada es de 1280x720 (tamano nativo de BDD100K, sin redimensionado), en RGB con media y desviacion tipica de ImageNet. En test se aplica umbral de puntuacion 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen.

El entrenamiento se realizo sobre las 70.000 imagenes de entrenamiento de BDD100K durante 36 epocas (esquema 3x), con SGD de tasa de aprendizaje 0,04, weight decay 0,0001, decaimiento de la tasa en las epocas 24 y 33, batch de 32 (8 GPU x 4) y aumento de datos multiescala con 6 escalas entre (1280, 600) y (1280, 720). No se documenta RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje. La innovacion tecnica del repositorio es la verificacion de integridad: el MD5 de los pesos (`d2a866749432b7bd8436f0001c1625d7`) coincide con el archivo MD5 de SysCV, y la carga estricta en la configuracion original reproduce las mismas 730 cajas y puntuaciones que las predicciones de validacion archivadas, tanto en GPU (RTX 4070 SUPER) como en CPU.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagenes sueltas, carpetas de imagenes, archivos de video y webcam (via `infer.py`).
- Exportacion de resultados en formato BDD100K mediante `--json out.json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0,3).
- Ejecucion en GPU (CUDA 11.8) y en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad generativa.

## Casos de uso

- Reproduccion de resultados academicos: investigadores que necesiten replicar el 32,3 AP de SysCV en BDD100K val pueden cargar este checkpoint con el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y obtener exactamente las mismas detecciones verificadas por MD5 y comparacion box a box.
- Baseline para deteccion en conduccion autonoma: sirve como punto de partida para experimentos de deteccion de peatones, vehiculos y senalizacion en escenas diurnas y nocturnas, con la ventaja de que la entrada ya esta en la resolucion nativa del dataset.
- Prototipado de pipelines de vision en mmdetection: al estar integrado en mmdetection 2.x con una configuracion heredable, se puede usar como referencia para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre el mismo split.
- Analisis de video de trafico: `infer.py` acepta archivos de video y webcam, lo que permite procesar clips de trafico y extraer detecciones por fotograma para analisis de ocupacion o conteo de vehiculos (con las limitaciones de precision que se detallan abajo).
- Docencia y formacion: la licencia BDD100K permite uso educativo, y el repositorio incluye un banner de demostracion con detecciones sobre dos clips de validacion (dia y noche), util para ilustrar el funcionamiento de detectores de dos etapas.
- Evaluacion de robustez dia/noche: el modelo se entreno con aumento multiescala sobre BDD100K, que incluye escenas nocturnas, por lo que puede emplearse para estudiar la degradacion de deteccion en condiciones de baja iluminacion.
- Archivado y preservacion: al recuperar pesos de un servidor caido, el repositorio cumple una funcion de conservacion para la comunidad que necesite el checkpoint a largo plazo.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun los ficheros de puntuacion de SysCV; metrica no verificada de forma independiente en el model-index):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,3 | 57,5 | 30,8 | 15,7 | 37,5 | 52,8 |
| test | 31,4 | 55,1 | 30,9 | 16,3 | 38,1 | 47,5 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 35,4 | 26,7 | 51,9 | 46,8 | 48,0 | 0,0 | 24,7 | 25,8 | 24,6 | 39,1 |

Rendimiento de inferencia medido por el autor: 0,07 s/imagen en una RTX 4070 SUPER y 1,6 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 41,4 M de parametros en precision completa, el peso de los pesos ronda los 165 MB, por lo que la VRAM necesaria para inferencia es modesta (el cuello de botella es la activacion a 1280x720, no los parametros).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifico en una RTX 4070 SUPER (0,07 s/imagen). GPU de gama alta como A100 o H100 no aportan ventaja significativa para este tamano de modelo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con suficiente VRAM para las activaciones a 1280x720; tambien funciona en CPU (1,6 s/imagen con 8 hilos).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y Python 3.10 (entorno fijado en `env/requirements-cu118.txt` o `env/requirements-cpu.txt`); el repositorio incluye `infer.py` para imagen, carpeta, video y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (aproximadamente 14 imagenes/s); 1,6 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R50-FPN 3x, BDD100K) | 41,4 M | 1280x720 | 32,3 AP val / 31,4 AP test | BDD100K (solo investigacion/educacion) | Hugging Face (espejo verificado) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) / BDD100K (pesos) | Servidor original caido; espejos no disponibles en la informacion |
| Detectores genericos COCO (p. ej. Faster R-CNN R50-FPN en COCO) | no disponible | no disponible | no comparable directamente (clases y dataset distintos) | variable | amplia disponibilidad |

No se dispone en la informacion proporcionada de resultados de modelos alternativos sobre BDD100K para una comparacion cuantitativa directa; los datos de la tercera fila son orientativos y no deben interpretarse como una comparacion de rendimiento valida.

## Limitaciones y advertencias

- Licencia restrictiva: BDD100K permite uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- Clase `train` con AP 0,0 en validacion: el modelo practicamente no detecta trenes, probablemente por escasez de ejemplos en el dataset.
- Rendimiento modesto en clases pequenas o poco frecuentes: APs de 15,7 y AP de 24,6-26,7 en motorcycle, bicycle, traffic light y rider, lo que limita su uso en produccion para esas categorias.
- Riesgo de falsos negativos y positivos en condiciones adversas (noche, lluvia, oclusiones), no cuantificado en la informacion disponible.
- Dependencia de un entorno antiguo: mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1 y Python 3.10; la integracion con stacks modernos puede requerir trabajo adicional.
- El model-index marca la metrica como `verified: false`; los resultados provienen de los ficheros de puntuacion de SysCV y no de una evaluacion independiente.
- Es un espejo de un modelo de terceros: la responsabilidad de mantenimiento y soporte recae en el autor del repositorio, no en SysCV ni en ETH Zurich.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento, tool calling ni capacidades multimodales.
- La recuperacion de pesos desde Wayback Machine introduce un riesgo de procedencia que el autor mitiga con verificacion MD5, pero que conviene tener en cuenta en entornos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-3x
- Repositorio SysCV BDD100K models (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Configuracion original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r50_fpn_3x_det_bdd100k.py
- Paper de Faster R-CNN (NeurIPS 2015): https://arxiv.org/abs/1506.01497
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-3x/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
