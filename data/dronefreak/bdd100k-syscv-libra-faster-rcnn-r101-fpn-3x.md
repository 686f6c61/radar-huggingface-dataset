# dronefreak/bdd100k-syscv-libra-faster-rcnn-r101-fpn-3x

## Resumen

Libra R-CNN con backbone ResNet-101 y FPN entrenado para deteccion de objetos en escenas de conduccion sobre el dataset BDD100K. No es un modelo de lenguaje: es un detector de objetos de dos etapas (Faster R-CNN con las mejoras de Libra R-CNN) que localiza y clasifica 10 clases de trafico (peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de trafico) en imagenes de 1280 x 720.

El checkpoint procede del model zoo de SysCV (ETH Zurich) para BDD100K. Como el host original `dl.cv.ethz.ch` esta fuera de servicio, el autor de la ficha (dronefreak) recupero los pesos desde la Wayback Machine (captura del 19 de febrero de 2025) y los publica como espejo verificado, con un entorno fijado y un script `infer.py` para imagen, video y webcam. La verificacion incluye coincidencia MD5 con el fichero original y reproduccion exacta de las 905 cajas de las predicciones de validacion de SysCV.

Con 60,75 millones de parametros y un peso de repo de 0,7 GB, es un modelo compacto y ligero en comparacion con los detectores basados en transformers, pensado para investigacion en percepcion autonoma y para servir como referencia reproducible del estado del arte clasico en BDD100K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libra R-CNN (Faster R-CNN de dos etapas) con backbone ResNet-101 y FPN |
| Parametros totales | 60.754.946 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision; clases en ingles: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.py` y `original_config.py` |

## Arquitectura y entrenamiento

Libra R-CNN es una variante de Faster R-CNN que aborda el desequilibrio en el entrenamiento de detectores mediante tres componentes: muestreo equilibrado por IoU, extraccion de caracteristicas equilibrada (integracion piramidal) y refinamiento equilibrado de la perdida. El backbone es ResNet-101 inicializado con pesos de ImageNet (`torchvision://resnet101`) y una FPN que agrega caracteristicas multiescala. La cabeza de deteccion produce cajas y puntuaciones para las 10 clases de BDD100K.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD, learning rate 0.04, weight decay 0.0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPUs x 4) y entrenamiento multiescala con 6 escalas entre (1280, 600) y (1280, 720). La entrada es de 1280 x 720, el tamano nativo de BDD100K, sin redimensionado, en RGB con media y desviacion tipica de ImageNet. En test se aplica umbral de puntuacion 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: peatón, rider, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de trafico.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Procesamiento de imagen individual, carpetas de imagenes, ficheros de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de puntuacion configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU (CUDA 11.8) y en CPU; resultados identicos verificados en ambos.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni generacion de texto: es exclusivamente un detector de vision.

## Casos de uso

- Investigacion en percepcion para conduccion autonoma: sirve como baseline reproducible de Libra R-CNN en BDD100K, con pesos verificados por MD5 y predicciones de validacion comparables contra las de SysCV.
- Reproduccion de resultados academicos: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) permite replicar las cifras publicadas sin ambiguedades de versiones.
- Prototipado de sistemas ADAS: deteccion de peatones, vehiculos y senalizacion en video a 1280 x 720, con 0,07 s por imagen en una RTX 4070 SUPER, adecuado para pruebas en tiempo casi real en hardware de gama media.
- Analisis de video de trafico: procesamiento por lotes de grabaciones de camara para extraer cajas y clases en formato BDD100K y alimentar pipelines de analitica de movilidad.
- Docencia en vision por computador: ejemplo practico de detector de dos etapas con FPN, configuracion de mmdetection y evaluacion con metricas COCO (AP, AP50, AP75, APs, APm, APl).
- Despliegue en entornos sin GPU: inferencia en CPU a 2,0 s por imagen con 8 hilos, viable para analisis offline o servidores sin acelerador.
- Comparacion de detectores clasicos frente a alternativas basadas en transformers en condiciones nocturnas y de dia, usando los clips de demostracion incluidos.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K declarados por SysCV (ficheros de puntuaciones de SysCV; el valor de validacion figura como no verificado en el model-index):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 32,2 | 56,1 | 31,4 | 15,2 | 37,4 | 53,0 |
| test | 31,5 | 54,2 | 31,6 | 15,7 | 38,2 | 47,8 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 34,7 |
| rider | 27,8 |
| car | 52,0 |
| truck | 46,9 |
| bus | 49,1 |
| train | 0,0 |
| motorcycle | 25,1 |
| bicycle | 26,0 |
| traffic light | 24,1 |
| traffic sign | 36,7 |

Rendimiento de inferencia medido por el autor: 0,07 s por imagen en una RTX 4070 SUPER y 2,0 s por imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 60,75 millones de parametros en precision completa el peso ronda los 0,24 GB, por lo que la VRAM necesaria para inferencia es moderada y dominada por las activaciones a 1280 x 720.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifico con una RTX 4070 SUPER. Por tamano, cabe tambien en A100, H100, RTX 4090 y GPUs consumer de gama media.
- Cabe en GPU consumer: si, incluidas RTX 4070 SUPER y similares; el entorno tambien ofrece `requirements-cpu.txt` para ejecucion sin GPU.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entorno fijado en `env/requirements-cu118.txt`); script `infer.py` para imagen, carpeta, video y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 0,07 s por imagen en RTX 4070 SUPER (aproximadamente 14 imagenes por segundo) y 2,0 s por imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros detectores sobre BDD100K (por ejemplo, variantes de Faster R-CNN o RetinaNet del mismo model zoo). Los unicos datos comparativos disponibles son los resultados por split y por clase del propio modelo, recogidos en la seccion de benchmarks.

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia |
|---|---|---|---|---|
| Libra R-CNN R101-FPN 3x (este) | 60,75 M | 1280 x 720 | 32,2 | bdd100k |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido por la licencia del dataset.
- La clase `train` obtiene AP 0,0 en validacion, por lo que el modelo no detecta trenes de forma fiable.
- Rendimiento bajo en objetos pequenos (APs 15,2 en validacion) y en clases poco frecuentes como bicicleta (26,0), motocicleta (25,1) y semaforo (24,1).
- Entrenado unicamente con datos de BDD100K; puede generalizar mal a dominios distintos (otras camaras, paises, condiciones meteorologicas o de iluminacion no representadas).
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural; cualquier uso fuera de deteccion de objetos queda fuera de su alcance.
- El valor de AP de validacion figura como no verificado en el model-index, aunque el autor declara coincidencia exacta con las predicciones de SysCV.
- Dependencia de un stack antiguo (mmdetection 2.x, torch 2.0.1, mmcv-full 1.7.2, Python 3.10); la compatibilidad con versiones mas recientes no esta garantizada.
- Los pesos se recuperaron desde la Wayback Machine al estar caido el host original; la integridad se respalda con MD5, pero la disponibilidad futura del espejo depende del autor de la ficha.
- Riesgo de falsos positivos y negativos con el umbral por defecto de 0,3; conviene ajustar `--score-thr` segun la aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-libra-faster-rcnn-r101-fpn-3x
- Model zoo de SysCV para BDD100K: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/libra_faster_rcnn_r101_fpn_3x_det_bdd100k.py
- Paper de Libra R-CNN: https://arxiv.org/abs/1904.02701
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-libra-faster-rcnn-r101-fpn-3x/blob/main/LICENSE.txt
