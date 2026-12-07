# dronefreak/bdd100k-syscv-retinanet-pvt-s-fpn-3x

## Resumen

RetinaNet con backbone Pyramid Vision Transformer (PVT-S) y cuello FPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. El modelo procede del zoo de modelos de SysCV (ETH Zurich) y ha sido replicado por el usuario dronefreak ante la caida del host original `dl.cv.ethz.ch`, recuperando los pesos desde la Wayback Machine (captura del 19 de febrero de 2025). Es un detector de una sola etapa con 32,77 millones de parametros que opera sobre imagenes de 1280 x 720 sin reescalado.

El modelo resuelve la deteccion de 10 clases de trafico (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) en condiciones de dia y noche, con un Box AP de 31,2 en validacion. Su relevancia actual es practica: actua como checkpoint de referencia reproducible para pipelines de conduccion autonoma y como base para experimentos con backbones transformer en deteccion densa, con verificacion bit a bit frente a las predicciones originales de SysCV.

La arquitectura combina el backbone PVT-Small (transformer piramidal sin convoluciones, ICCV 2021) con RetinaNet y FPN, entrenado 36 epocas (3x) con AdamW a learning rate 1e-4 y aumento multi-escala sobre las 70.000 imagenes de entrenamiento de BDD100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (one-stage detector) con backbone Pyramid Vision Transformer Small (PVT-S) y FPN |
| Parametros totales | 32.768.638 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos safetensors en FP32; no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; `config.json` y `original_config.py` incluidos |
| Numero de clases | 10 (pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign) |
| Resolucion de entrada | 1280 x 720 (nativa de BDD100K, sin resize), RGB con media y desviacion tipica de ImageNet |
| Framework | mmdetection 2.28.2, mmcv-full 1.7.2, torch 2.0.1, Python 3.10 |
| Umbral de score en inferencia | 0,3 por defecto (`--score-thr`); 0,05 en evaluacion |
| NMS | IoU 0,5, maximo 100 cajas por imagen |
| Tamano del repositorio | 1,0 GB |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa que usa focal loss para mitigar el desequilibrio entre anclas positivas y negativas. En esta variante el extractor de caracteristicas es PVT-Small, un transformer piramidal que produce mapas de caracteristicas multiescala sin convoluciones, combinado con un Feature Pyramid Network para la prediccion densa. La cabeza de clasificacion y regresion opera sobre las pirámides generadas por el FPN.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW, learning rate 0,0001, weight decay 0,0001, batch de 32 (8 GPU x 2) y decaimiento del learning rate en las epocas 24 y 33. Se aplico aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializo con pesos de ImageNet (`pvt_small.pth` del repositorio oficial de PVT). No se documenta RLHF, DPO ni etapas de ajuste posteriores, al tratarse de un modelo de vision supervisado.

La replicacion incluye verificacion estricta: el MD5 de los pesos (`7db7fcfbd6aab187b55cac996a6d15e1`) coincide con el archivo de SysCV, la carga estricta en la config original funciona y las 1.959 cajas predichas sobre 20 imagenes aleatorias de validacion son identicas a las de SysCV tanto en GPU (RTX 4070 SUPER, TF32 desactivado) como en CPU.

## Capacidades

- Deteccion de objetos en escenas de conduccion para 10 clases: peaton, rider, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante `--json out.json`, lo que facilita la integracion con herramientas de evaluacion del dataset.
- Inferencia en CPU y GPU con el mismo resultado numerico.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Deteccion de trafico en tiempo real embarcado: con 0,07 s/imagen en una RTX 4070 SUPER, el modelo puede procesar video de camara a aproximadamente 14 FPS, adecuado para prototipos de asistencia a la conduccion en vehiculo o en banco de pruebas.
- Analisis forense de grabaciones de dashcam: el script `infer.py` acepta archivos de video y exporta detecciones en JSON con formato BDD100K, lo que permite indexar y buscar eventos (por ejemplo, presencia de peatones o ciclistas) en grandes volumenes de metraje.
- Generacion de pseudo-etiquetas para datasets propios de conduccion: al estar entrenado sobre las 10 clases de BDD100K y operar a resolucion nativa 1280 x 720, sirve como etiquetador automatico previo a un ajuste fino supervisado.
- Investigacion en backbones transformer para deteccion densa: el checkpoint reproducible y verificado permite comparar PVT-S frente a backbones CNN (ResNet) en las mismas condiciones de entrenamiento y datos.
- Monitorizacion de infraestructura viaria: deteccion de vehiculos, semaforos y senales en imagenes fijas de camaras de trafico para estudios de aforo o mantenimiento de senaletica.
- Validacion de pipelines de mmdetection: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y la coincidencia bit a bit con las predicciones de SysCV lo convierten en un caso de prueba de referencia para entornos de integracion continua.
- Prototipado en CPU sin GPU dedicada: con 2,0 s/imagen en 8 hilos de CPU, es viable para procesamiento por lotes no interactivo o entornos sin acelerador.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K declarados por SysCV y recogidos en la model card:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,2 | 56,6 | 29,0 | 13,5 | 36,4 | 53,4 |
| test | 30,7 | 55,0 | 29,3 | 14,1 | 36,8 | 48,1 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 32,8 |
| rider | 24,5 |
| car | 50,5 |
| truck | 44,0 |
| bus | 47,6 |
| train | 0,4 |
| motorcycle | 23,6 |
| bicycle | 25,5 |
| traffic light | 25,0 |
| traffic sign | 38,4 |

Rendimiento de inferencia: 0,07 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 2,0 s/imagen en 8 hilos de CPU. No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 32,77 millones de parametros en FP32 el peso ocupa aproximadamente 131 MB, por lo que la memoria necesaria la dominan las activaciones a 1280 x 720. Una GPU consumer de 8 GB o superior es suficiente en la practica (verificado en RTX 4070 SUPER de 12 GB).
- GPU recomendadas: RTX 4070 SUPER (verificada por el autor), cualquier GPU NVIDIA con CUDA 11.8 y al menos 8 GB de VRAM; A100 o H100 no son necesarias para inferencia.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1; el repositorio incluye `infer.py` para imagen, carpeta, video y webcam. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,07 s/imagen (aproximadamente 14 FPS) en RTX 4070 SUPER; 2,0 s/imagen en 8 hilos de CPU.
- Entorno: Python 3.10, `env/requirements-cu118.txt` para GPU o `env/requirements-cpu.txt` para CPU; instalacion mediante `uv`.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de comparacion con otros detectores sobre BDD100K. Como referencia estructural, la tabla siguiente recoge lo que se conoce del modelo y las alternativas genericas de la misma familia, marcando como no disponible lo que no se ha verificado:

| Modelo | Backbone | Parametros | Entrada | AP BDD100K val | Licencia |
|---|---|---|---|---|---|
| RetinaNet PVT-S-FPN 3x (este) | PVT-Small | 32,77 M | 1280 x 720 | 31,2 | BDD100K (no comercial) |
| RetinaNet con backbone CNN (variantes de mmdetection) | ResNet-50 / ResNet-101 | no disponible | configurable | no disponible | Apache-2.0 (mmdetection) |
| Otros detectores del zoo SysCV (Faster R-CNN, etc.) | variable | no disponible | variable | no disponible | BDD100K |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro. El uso comercial requiere autorizacion expresa; la config de SysCV es Apache-2.0, pero los pesos derivados del dataset heredan la restriccion.
- Rendimiento muy bajo en la clase tren (AP 0,4), practicamente inutilizable para esa categoria.
- AP bajo en objetos pequenos (APs 13,5 en validacion), lo que limita la deteccion de senales y semaforos lejanos.
- Entrenado exclusivamente sobre BDD100K: puede degradarse en dominios distintos (clima extremo, camaras no representativas, otras geografias) por sesgo de dataset.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja iluminacion, aunque el modelo fue evaluado en clips diurnos y nocturnos.
- No es un modelo de lenguaje: no admite instrucciones en texto, tool calling ni razonamiento; cualquier expectativa de ese tipo es erronea.
- El repositorio depende de un host original caido (`dl.cv.ethz.ch`); la procedencia de los pesos es la Wayback Machine, aunque la verificacion MD5 confirma integridad.
- La config original de SysCV hereda de un archivo ausente en su repositorio; la replicacion usa un archivo alternativo equivalente, documentado en la model card.
- Requiere un stack antiguo (mmdetection 2.x, mmcv-full 1.7.2) que puede entrar en conflicto con entornos modernos; conviene aislar en un entorno virtual dedicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-s-fpn-3x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-s-fpn-3x/blob/main/LICENSE.txt
- Repositorio SysCV BDD100K models (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvt-s_fpn_3x_det_bdd100k.py
- Paper de PVT (ICCV 2021): https://arxiv.org/abs/2102.12122
- Pesos de inicializacion PVT-Small en ImageNet: https://github.com/whai362/PVT/releases/download/v2/pvt_small.pth
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo (video de detecciones dia/noche): https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvt-s-fpn-3x/resolve/main/assets/demo_banner.mp4
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
