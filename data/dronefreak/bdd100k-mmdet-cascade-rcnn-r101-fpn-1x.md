# dronefreak/bdd100k-mmdet-cascade-rcnn-r101-fpn-1x

## Resumen

Cascade R-CNN con backbone ResNet-101 y FPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. Lo publica el usuario dronefreak como espejo de un checkpoint baseline oficial de 2020 que la Universidad de Berkeley distribuyo sin documentacion en su servidor. El modelo resuelve la deteccion de 10 clases de objetos relevantes para conduccion autonoma (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren) en imagenes de camara a bordo.

La relevancia actual es doble: por un lado, es un baseline de referencia historico de la suite de deteccion de BDD100K; por otro, el espejo anade un entorno reproducible y fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) que permite ejecutar el checkpoint en GPUs modernas, algo imposible con el stack original de 2020 (PyTorch 1.6.0, CUDA 10.2, mmcv 1.1.3). El autor verifica la fidelidad de las predicciones contra las salidas originales del autor: 646 de 647 cajas identicas en GPU y CPU.

El modelo tiene 88.276.988 parametros, pesa 1.2 GB en el repositorio y se distribuye en safetensors. Es un detector de dos etapas clasico, no un modelo generativo: no procesa lenguaje ni tiene ventana de contexto en el sentido de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN de 3 etapas con backbone ResNet-101 + FPN |
| Parametros totales | 88.276.988 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (deteccion visual; las clases y etiquetas estan en ingles) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (mismos tensores que el .pth original); config.json; original_config.py |

## Arquitectura y entrenamiento

Cascade R-CNN es un detector de dos etapas que encadena tres cabezas de clasificacion y regresion con umbrales de IoU crecientes, de modo que cada etapa refina las propuestas de la anterior. El backbone es ResNet-101 inicializado con pesos ImageNet de torchvision, aumentado con una Feature Pyramid Network (FPN) para detectar objetos a multiples escalas. La entrada se redimensiona manteniendo la relacion de aspecto hasta 1333 x 800 (una imagen 1280 x 720 pasa a 1333 x 750).

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 12 epocas (schedule 1x), con SGD y learning rate 0.02, decaimiento en las iteraciones 8 y 11, batch de 8 (4 GPUs x 2 imagenes) y 104.796 iteraciones totales, el 2020-10-09 sobre GPUs TITAN Xp. En test se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa, propias de modelos generativos y no aplicables aqui.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Procesamiento de imagen suelta, carpeta de imagenes, fichero de video y webcam (via `infer.py`).
- Salida en formato BDD100K mediante `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Deteccion de objetos pequenos, medianos y grandes (APs 13.9, APm 36.8, APl 54.0), lo que refleja el uso de FPN.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No tiene modo thinking, vision generativa, audio ni ninguna capacidad de lenguaje.

## Casos de uso

- Deteccion offline de objetos en datasets de conduccion: util para generar pseudo-etiquetas o preanotaciones sobre imagenes de camara a bordo y acelerar el etiquetado humano, gracias a su salida en formato BDD100K.
- Baseline de investigacion en deteccion para conduccion autonoma: sirve como punto de comparacion reproducible frente a detectores mas modernos (YOLO, DETR, RT-DETR) sobre el mismo split de validacion.
- Analisis de escenas diurnas y nocturnas: el checkpoint se ha probado en clips de dia y de noche de validacion, por lo que es adecuado para estudiar el impacto de la iluminacion en la deteccion.
- Prototipado de sistemas ADAS en laboratorio: integrable en pipelines de vision clasicos (mmdetection) para experimentar con NMS, umbrales y post-procesado antes de pasar a modelos de produccion.
- Extraccion de estadisticas de trafico: conteo de coches, autobuses, camiones, motos y bicicletas en grabaciones para analisis de aforo, con la advertencia de que la licencia restringe el uso a fines no comerciales.
- Docencia y reproduccion de resultados: el entorno fijado y el `infer.py` permiten reproducir las predicciones del autor original (646 de 647 cajas identicas), lo que lo hace util para cursos de vision por computador.
- Verificacion de pipelines de conversion de pesos: al incluir `original_config.py` y `config.py` equivalentes, sirve para validar flujos de migracion entre versiones de mmdetection.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split de validacion de BDD100K (no verificados de forma independiente por el espejo; el espejo solo verifica la coincidencia de cajas con las predicciones originales):

| Metrica | Valor |
|---|---|
| mAP@50:95 (val) | 31.3 |
| mAP@50 (val) | 55.4 |
| mAP@75 (val) | 30.0 |

Desglose por clase (AP, %):

| Clase | AP |
|---|---|
| person | 34.5 |
| rider | 24.4 |
| car | 49.5 |
| bus | 48.4 |
| truck | 47.1 |
| bike | 25.0 |
| motor | 22.1 |
| traffic light | 24.0 |
| traffic sign | 38.1 |
| train | 0.0 |

Desglose por tamano de objeto (AP, %): APs 13.9, APm 36.8, APl 54.0.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta 0.09 s/imagen en una RTX 4070 SUPER (16 GB) con el entorno CUDA 11.8, por lo que cabe holgadamente en GPUs consumer de gama media-alta.
- GPU recomendadas: RTX 4070 SUPER o superior para inferencia rapida; A100, H100 o L4 para despliegues de mayor throughput. Cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para una imagen a 1333 x 800 en precision completa.
- Cabe en GPU consumer: si, segun la verificacion del autor en RTX 4070 SUPER.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (Python 3.10), via el `infer.py` incluido. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de este tipo.
- Latencia y throughput: 0.09 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 3.0 s/imagen en 8 hilos de CPU. El throughput exacto en otras GPUs no esta disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Dataset | mAP@50:95 (val) | Licencia |
|---|---|---|---|---|---|
| Este modelo | Cascade R-CNN R101-FPN 1x | 88,3 M | BDD100K | 31.3 | BDD100K (no comercial) |
| Faster R-CNN R50-FPN 1x (baseline BDD100K) | Faster R-CNN | no disponible | BDD100K | no disponible en la informacion | BDD100K |
| YOLOv8 / YOLO11 | Detector de una etapa | variable (3-60 M) | COCO / otros | no comparable directamente en BDD100K | AGPL-3.0 / otras |
| DETR / Deformable DETR | Transformer end-to-end | variable | COCO | no comparable directamente en BDD100K | Apache-2.0 |

No se dispone en la informacion proporcionada de resultados de otros detectores sobre el mismo split de BDD100K, por lo que la comparacion cuantitativa con alternativas no esta disponible. La comparacion cualitativa indica que Cascade R-CNN de dos etapas suele superar a detectores de una etapa en objetos pequenos y medianos, a costa de mayor latencia (0.09 s/imagen frente a los pocos milisegundos tipicos de YOLO en la misma GPU).

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro. El uso comercial esta restringido; es imprescindible revisar `LICENSE.txt` antes de cualquier despliegue en produccion.
- Clase `train` con AP 0.0: el modelo no detecta trenes en el split de validacion, probablemente por escasez de ejemplos; no debe usarse para esa clase.
- Rendimiento modesto en objetos pequenos (APs 13.9) y en clases minoritarias (motor 22.1, traffic light 24.0, bike 25.0), lo que limita su uso en escenas con objetos lejanos o poco frecuentes.
- Riesgo de falsos positivos y negativos con umbrales de score bajos; el umbral por defecto de 0.3 en `infer.py` es una eleccion practica que conviene calibrar por caso de uso.
- Sesgos del dataset BDD100K: predominancia de escenas de determinadas ciudades y condiciones meteorologicas; el rendimiento puede degradarse en entornos no representados (lluvia intensa, nieve, conduccion nocturna extrema).
- El checkpoint original data de 2020 y su stack de entrenamiento ya no es ejecutable en GPUs actuales; el espejo lo adapta, pero no se garantiza compatibilidad con versiones futuras de mmdetection.
- Una de las 647 cajas de las predicciones originales no coincide en la verificacion del espejo; la causa es desconocida y el autor lo documenta explicitamente.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso debe plantearse como modulo de vision dentro de un pipeline mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-cascade-rcnn-r101-fpn-1x
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-mmdet-cascade-rcnn-r101-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- Paper de Cascade R-CNN: https://arxiv.org/abs/1712.00726
- Paper de FPN: https://arxiv.org/abs/1612.03144
- Servidor original de checkpoints de BDD100K (referenciado en la model card): http://128.32.162.150/bdd100k/models/deprecated/detection/
