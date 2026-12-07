# dronefreak/bdd100k-syscv-sparse-rcnn-r50-fpn-3x

## Resumen

Sparse R-CNN R50-FPN 3x sobre BDD100K es un detector de objetos para escenas de conduccion, distribuido por el usuario dronefreak como espejo del zoo de modelos de SysCV (ETH Zurich). El checkpoint original estaba alojado en `dl.cv.ethz.ch`, un servidor que ya no esta operativo, por lo que los pesos se recuperaron de una captura de Wayback Machine del 19 de febrero de 2025 y se republicaron junto con la configuracion de SysCV y un `infer.py` con entorno fijado.

El modelo implementa Sparse R-CNN, un detector end-to-end que sustituye las propuestas densas tipo RPN por un conjunto fijo de propuestas aprendibles, publicado en CVPR 2021. El backbone es un ResNet-50 inicializado con pesos de ImageNet y la cabeza opera sobre un FPN; el entrenamiento se hizo sobre las 70.000 imagenes del split train de BDD100K durante 36 epochs (el esquema "3x" de mmdetection) con entrada a resolucion nativa de 1280 x 720.

Con 106.236.068 parametros y un peso de repositorio de 1,2 GB, es un modelo compacto orientado a deteccion de 10 clases de trafico (peatones, ciclistas, coches, camiones, autobuses, tren, motos, bicicletas, semaforos y senales). Su relevancia actual es practica: preserva un checkpoint historico de referencia para BDD100K cuya infraestructura de origen ha desaparecido, con verificacion de pesos por MD5 y comparacion de predicciones contra los ficheros de scores de SysCV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse R-CNN con backbone ResNet-50 y FPN (detector end-to-end con propuestas aprendibles) |
| Parametros totales | 106.236.068 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BDD100K (`license_name: bdd100k`): uso educativo, de investigacion y sin animo de lucro; la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente tensor a tensor al `.pth` original; incluye `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Sparse R-CNN elimina el generador de propuestas densas y el post-procesado NMS-dependente del pipeline clasico de dos etapas: parte de N propuestas aprendibles (cajas y features) y las refina iterativamente con cabezas de atencion. En esta implementacion el backbone es ResNet-50 con normalizacion por lotes, inicializado desde `torchvision://resnet50`, conectado a un FPN; la entrada se procesa a 1280 x 720 sin reescalado, en RGB con media y desviacion tipica de ImageNet.

El entrenamiento cubre las 70.000 imagenes del split train de BDD100K durante 36 epochs (esquema 3x), con AdamW a learning rate 2,5e-05, weight decay 0,0001, decaimiento de learning rate en las epochs 27 y 33, batch de 32 (8 GPUs x 4) y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En inferencia se emiten como maximo 100 cajas por imagen. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagen suelta, carpeta de imagenes, fichero de video y webcam mediante `infer.py`.
- Exportacion de detecciones en formato BDD100K con la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- Inferencia en GPU (CUDA 11.8) y en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Deteccion de trafico en video de dashcam: el modelo procesa fotogramas a 1280 x 720 nativos y emite hasta 100 cajas por imagen, adecuado para anotar o analizar grabaciones de conduccion diurna y nocturna (la demo del autor cubre ambos).
- Pre-etiquetado para anotacion de datasets: generar cajas con score >= 0,3 y exportarlas en formato BDD100K con `--json` para acelerar el etiquetado humano de nuevas imagenes de dominio similar.
- Baseline academico en investigacion de deteccion en conduccion autonoma: sirve como referencia reproducible del zoo de SysCV con pesos verificados por MD5 y predicciones comparables contra sus ficheros de scores.
- Analisis de seguridad vial: conteo y localizacion de peatones, ciclistas y vehiculos en secuencias de camara para estudios de exposicion o conflictos de trafico.
- Prototipado en sistemas embebidos o estaciones sin GPU: la inferencia en CPU a 1,1 s por imagen con 8 hilos permite ejecuciones por lotes sin acelerador.
- Validacion de pipelines de deteccion: el `infer.py` con versiones fijadas (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) facilita pruebas de regresion contra el comportamiento del modelo original.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K declarados por SysCV y reproducidos en la model card:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,3 | 57,2 | 29,2 | 15,7 | 35,0 | 51,5 |
| test | 31,2 | 55,6 | 30,2 | 16,5 | 35,9 | 47,2 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 33,9 | 23,9 | 50,4 | 45,0 | 47,4 | 0,0 | 21,7 | 22,5 | 27,8 | 40,5 |

El valor de mAP declarado en el model-index es 31,31 en validacion. La verificacion del espejo reporta que, sobre 20 imagenes aleatorias de validacion, 1.789 de las 2.000 cajas coinciden de forma identica con las predicciones de SysCV en GPU y 1.717 en CPU, con coincidencia total a IoU >= 0,5 en ambos casos y diferencias de score por debajo de 0,0002.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 106 millones de parametros en precision original el peso ronda los 0,4 GB y la activacion a 1280 x 720 es el factor dominante, por lo que una GPU consumer de 8 GB o mas es suficiente en la practica.
- GPU recomendadas: el autor valida con una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 y soporte para mmcv-full 1.7.2 deberia funcionar (A100, H100, RTX 4090, RTX 3090, etc.).
- GPU consumer: si, cabe en tarjetas de gama media-alta; el checkpoint se ha ejecutado en una RTX 4070 SUPER.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1, mediante el `infer.py` incluido o integracion directa en pipelines mmdet. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia: 0,04 s por imagen en RTX 4070 SUPER (TF32 desactivado) y 1,1 s por imagen en CPU con 8 hilos. El throughput no se documenta de forma explicita.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de otros detectores sobre BDD100K que permitan una comparativa cuantitativa fiable. Como referencia estructural, este modelo se situa en la misma categoria que otros detectores de la familia Sparse R-CNN con backbone ResNet-50 y FPN, pero no se dispone de sus resultados en BDD100K para contrastar AP, contexto, licencia o disponibilidad.

| Modelo | Parametros | Contexto | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparse R-CNN R50-FPN 3x (este) | 106.236.068 | no aplica (imagen 1280 x 720) | 31,3 (val) | BDD100K (no comercial) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- El modelo detecta solo 10 clases de trafico; cualquier objeto fuera de esa taxonomia no se reconoce.
- El rendimiento en la clase train es 0,0 AP en validacion, lo que indica que el modelo no detecta esa clase de forma util.
- AP bajo en clases minoritarias (motorcycle 21,7, bicycle 22,5, rider 23,9) y en objetos pequenos (APs 15,7), lo que limita su uso en escenas con objetos lejanos o de pequeno tamano.
- Riesgo de falsos negativos y positivos en condiciones de iluminacion adversas, oclusiones o dominios distintos de BDD100K; no se documentan evaluaciones fuera de ese dataset.
- El checkpoint procede de una captura de Wayback Machine, no del servidor original; aunque el MD5 coincide con el de SysCV, la trazabilidad de la fuente primaria ya no es verificable en linea.
- Diferencias menores no explicadas entre las predicciones del espejo y las de SysCV (211 cajas no identicas de 2.000 en GPU) cuyo origen se desconoce segun el autor.
- Entorno de ejecucion anticuado (mmdetection 2.x, torch 2.0.1, Python 3.10); la integracion con stacks modernos puede requerir adaptaciones.
- No incluye capacidades de lenguaje, razonamiento ni tool calling; no debe presentarse como modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-sparse-rcnn-r50-fpn-3x
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-syscv-sparse-rcnn-r50-fpn-3x/blob/main/LICENSE.txt
- Repositorio de modelos de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config de SysCV usada: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/sparse_rcnn_r50_fpn_3x_det_bdd100k.py
- Paper de Sparse R-CNN: https://arxiv.org/abs/2011.12450
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
