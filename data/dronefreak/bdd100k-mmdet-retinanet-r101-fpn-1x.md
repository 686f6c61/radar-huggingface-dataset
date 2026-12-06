# dronefreak/bdd100k-mmdet-retinanet-r101-fpn-1x

## Resumen

RetinaNet R101-FPN 1x sobre BDD100K es un detector de objetos de una etapa entrenado para la deteccion de 10 clases de trafico en escenas de conduccion. Lo publica el usuario de Hugging Face `dronefreak` como espejo de un checkpoint baseline oficial de 2020 del servidor de Berkeley, que se distribuia sin documentacion. El modelo resuelve la deteccion de personas, ciclistas, coches, autobuses, camiones, bicicletas, motos, semaforos, senales de trafico y trenes en imagenes de camara a bordo de vehiculo.

Tecnicamente es un detector denso de una sola etapa con backbone ResNet-101 y cuello FPN, entrenado con focal loss durante 12 epocas (esquema 1x) sobre las 70.000 imagenes de entrenamiento de BDD100K. El repositorio incluye un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script `infer.py` que reproduce las predicciones originales, ademas de los pesos en `safetensors`.

Su relevancia actual es doble: por un lado sirve como referencia historica reproducible para comparar detectores modernos sobre BDD100K; por otro, la model card documenta con detalle la verificacion de equivalencia numerica frente a las predicciones del autor original, algo poco habitual en espejos de checkpoints antiguos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (one-stage, dense anchor-based), ResNet-101 + FPN, focal loss |
| Parametros totales | 55.614.014 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen redimensionada a 1333 x 800 manteniendo proporcion) |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

RetinaNet es un detector de una sola etapa que aplica una cabeza densa de clasificacion y regresion sobre las caracteristicas de un FPN con cinco niveles. El backbone es una ResNet-101 inicializada con pesos ImageNet de torchvision. La innovacion central del paper original es la focal loss, que reequilibra la enorme proporcion de anclas negativas frente a las positivas y permite competir con detectores de dos etapas en precision sin perder velocidad.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con SGD a learning rate 0.01, decaimiento en las epocas 8 y 11, batch de 16 (4 GPUs x 4 imagenes) y 52.404 iteraciones totales. Se ejecuto el 23 de octubre de 2020 en GPUs GeForce RTX 2080 Ti. La entrada se ajusta a 1333 x 800 manteniendo la relacion de aspecto (una imagen de 1280 x 720 pasa a 1333 x 750). En test se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

Un detalle tecnico destacable del espejo: mmdetection 2.18 cambio el criterio de seleccion de candidatos antes de la NMS en las cabezas de una etapa; con la version 2.28 stock alrededor del 3% de las cajas difieren en imagenes concurridas. El `infer.py` incluido restaura la regla de la version 2.5 (top 1.000 anclas por nivel segun score de clase, luego umbral 0.05) en una funcion corta y comentada, sin tocar la red ni la NMS.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video o webcam mediante `infer.py`.
- Exportacion de resultados en formato BDD100K con la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Ejecucion tanto en GPU (CUDA 11.8) como en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Linea base de investigacion en deteccion para conduccion autonoma: sirve como referencia reproducible para medir la mejora de detectores mas modernos (DETR, YOLO recientes, modelos de segmentacion) sobre el mismo split de validacion de BDD100K.
- Auditoria de pipelines de anotacion: el modelo puede pre-etiquetar imagenes de trafico y el equipo humano corregir, reduciendo el coste de anotacion de nuevas bases de datos de escenas viales.
- Analisis de video de trafico urbano: procesando fotogramas de camaras fijas o de vehiculo se obtienen conteos de coches, autobuses, camiones y personas, utiles para estudios de movilidad.
- Deteccion de senalizacion y semaforos: las clases traffic light y traffic sign permiten construir modulos auxiliares de reconocimiento de entorno para prototipos de asistencia a la conduccion.
- Verificacion de entornos de inferencia: al estar validado contra las predicciones originales del autor, es util para comprobar que una instalacion de mmdetection reproduce resultados numericos esperados.
- Demostraciones y docencia: el script `infer.py` y los requisitos fijados permiten montar una demo funcional en pocos minutos, incluso sobre CPU, para explicar deteccion de objetos en clase o en talleres.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split de validacion de BDD100K (Box AP, %):

| Metrica | Valor |
|---|---|
| mAP@50:95 | 28.3 |
| mAP@50 | 52.6 |
| mAP@75 | 25.8 |
| AP small | 10.5 |
| AP medium | 34.7 |
| AP large | 49.6 |

AP por clase (%):

| Clase | AP |
|---|---|
| person | 29.6 |
| rider | 20.9 |
| car | 46.3 |
| bus | 45.3 |
| truck | 42.5 |
| bike | 22.3 |
| motor | 19.1 |
| traffic light | 21.9 |
| traffic sign | 34.8 |
| train | 0.0 |

Rendimiento de inferencia medido en el espejo: 0.08 s/imagen en una RTX 4070 SUPER y 1.8 s/imagen en CPU con 8 hilos. Los valores de mAP no estan verificados de forma independiente (`verified: false` en el model-index), aunque el espejo confirma que las cajas y scores coinciden con las predicciones originales del autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 55,6 M de parametros en fp32 ocupa aproximadamente 0,22 GB de pesos, por lo que la mayor parte del consumo proviene de las activaciones del FPN a 1333 x 800.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor reporta 0,08 s/imagen en una RTX 4070 SUPER. GPUs de datacenter como A100 o H100 no aportan ventaja significativa para este modelo.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja con suficiente memoria para las activaciones.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno CUDA 11.8 o CPU) segun los ficheros `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (unos 12,5 FPS) y 1,8 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50:95 en BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RetinaNet R101-FPN 1x) | 55,6 M | 1333 x 800 | 28,3 | bdd100k (solo investigacion) | Hugging Face |
| Otros baselines BDD100K de 2020 | no disponible | no disponible | no disponible | bdd100k | Servidor de Berkeley (deprecado) |
| Detectores modernos sobre BDD100K | no disponible | no disponible | no disponible | variable | variable |

No se dispone en la informacion proporcionada de resultados de modelos alternativos sobre el mismo split, por lo que la comparacion cuantitativa con alternativas concretas no esta disponible.

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos y probablemente no esta permitido.
- El checkpoint original se publico sin documentacion; esta ficha se basa en la model card del espejo y en las metricas declaradas por el autor, no verificadas de forma independiente.
- La clase train obtiene AP 0.0, lo que refleja su escasa presencia en el conjunto de validacion y la dificultad del modelo para detectarla.
- Rendimiento bajo en objetos pequenos (AP small 10.5) y en clases minoritarias como motor (19.1) y rider (20.9).
- Riesgo de falsos negativos y positivos en condiciones de noche, lluvia o escenas concurridas; el propio autor documenta diferencias de hasta un 3% en cajas con versiones recientes de mmdetection si no se restaura la regla de seleccion de 2020.
- Compatibilidad de entorno delicada: el stack original (mmdetection 2.5.0, CUDA 10.2) no funciona en GPUs actuales y hay que usar el entorno fijado del repositorio.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural; cualquier uso fuera de deteccion visual es inadecuado.
- Las imagenes de demostracion se revisaron para evitar matriculas legibles y caras identificables, pero el uso sobre datos reales exige cumplimiento de normativa de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-retinanet-r101-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmdet-retinanet-r101-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Servidor original de Berkeley (checkpoints deprecados): http://128.32.162.150/bdd100k/models/deprecated/detection/
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Paper RetinaNet (focal loss): https://arxiv.org/abs/1708.02002
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
