# dronefreak/bdd100k-mmdet-retinanet-r50-fpn-1x

## Resumen

RetinaNet R50-FPN 1x sobre BDD100K es un detector de objetos de una etapa pensado para escenas de conduccion. Lo desarrolla el equipo de BDD100K (Yu, Chen, Wang y otros, Universidad de Berkeley) como baseline oficial de deteccion del dataset BDD100K en 2020, y esta ficha corresponde al espejo publicado por el usuario dronefreak en Hugging Face, que documenta el checkpoint original y lo empaqueta con un entorno reproducible y un script de inferencia (`infer.py`).

El modelo resuelve la deteccion de 10 clases de trafico (persona, ciclista, coche, autobus, camion, bicicleta, moto, semaforo, senal de trafico y tren) sobre imagenes de conduccion diurna y nocturna. Emplea una arquitectura RetinaNet con backbone ResNet-50 inicializado con pesos de ImageNet e inicializacion de FPN, y focal loss para el desequilibrio de clases. El checkpoint se entreno sobre las 70.000 imagenes de entrenamiento de BDD100K durante 12 epocas (protocolo 1x) en octubre de 2020.

Su relevancia actual es doble: por un lado sirve como referencia historica y reproducible para comparar detectores modernos sobre BDD100K; por otro, el espejo resuelve un problema practico, ya que los pesos originales estaban alojados en un servidor de Berkeley sin documentacion y con un entorno (PyTorch 1.6.0, mmdetection 2.5.0) incompatible con GPUs actuales. El espejo fija un entorno moderno (PyTorch 2.0.1, mmdetection 2.28.2) y verifica que las predicciones coinciden con las del autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet, backbone ResNet-50 + FPN, focal loss |
| Parametros totales | 36.569.662 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro) |
| Formato de pesos | safetensors (`model.safetensors`), mismo tensor que el `.pth` original |
| Entrada | redimensionado a 1333 x 800 manteniendo proporcion (1280 x 720 pasa a 1333 x 750) |
| Clases | 10 (person, rider, car, bus, truck, bike, motor, traffic light, traffic sign, train) |
| Umbral de score | 0.05 en evaluacion, 0.3 por defecto en `infer.py` |
| NMS | IoU 0.5, maximo 100 cajas por imagen |
| Entrenamiento | BDD100K train (70k imagenes), 12 epocas (1x), SGD lr 0.01, batch 16 (4 GPU x 4), 52.404 iteraciones, 23-10-2020, RTX 2080 Ti |
| Inicializacion del backbone | torchvision ImageNet ResNet-50 |
| SHA-256 de pesos | `29bfc225341c46a33d9c064e3e80a1d2c4feffcc2512494c61d25840e6a7b6dd` |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa con dos subredes acopladas sobre un feature pyramid network (FPN). El backbone ResNet-50 extrae caracteristicas multiescala; la FPN las combina en niveles piramidales; una subred de clasificacion predice la probabilidad de cada una de las 10 clases por ancla, y una subred de regresion predice los offsets de las cajas. La funcion de perdida es focal loss, que reduce el peso de los ejemplos negativos faciles y mitiga el desequilibrio extremo entre anclas positivas y negativas. La configuracion sigue el protocolo 1x de mmdetection: 12 epocas, SGD con learning rate 0.01, decaimiento en las epocas 8 y 11, batch efectivo de 16 imagenes (4 GPUs con 4 imagenes cada una) y 52.404 iteraciones.

El entrenamiento se realizo el 23 de octubre de 2020 sobre las 70.000 imagenes del split de entrenamiento de BDD100K, con backbone inicializado desde ImageNet. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos. La innovacion tecnica del espejo no esta en el modelo sino en la reproducibilidad: el autor restaura en `infer.py` la regla de seleccion de candidatos de mmdetection 2.5 (top 1.000 anclas por nivel segun score de clase, luego umbral 0.05), porque mmdetection 2.18 cambio ese comportamiento y con la version 2.28 estandar alrededor del 3% de las cajas difieren en imagenes con mucha densidad de objetos. La red y el NMS no se modifican.

## Capacidades

- Deteccion de objetos en escenas de conduccion para 10 clases: person, rider, car, bus, truck, bike, motor, traffic light, traffic sign y train.
- Procesamiento de imagenes individuales, carpetas de imagenes, archivos de video y webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Inferencia en GPU (CUDA 11.8) y en CPU (probada con 8 hilos).
- Verificacion de equivalencia con las predicciones del autor original: mismas 1.999 cajas y scores en 20 imagenes de test.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente un modelo de vision.

## Casos de uso

- Deteccion de trafico en video de camara: `infer.py` acepta archivos `.mov` y procesa fotograma a fotograma, lo que permite analizar secuencias de conduccion diurna y nocturna con las 10 clases de BDD100K.
- Generacion de anotaciones previas para etiquetado: el modelo puede predecir cajas sobre nuevas imagenes y exportarlas en formato BDD100K (`--json`), reduciendo el trabajo manual en pipelines de anotacion.
- Referencia de comparacion (baseline) en investigacion: sirve como punto de partida reproducible para medir mejoras de detectores mas modernos sobre BDD100K val, con metricas AP documentadas.
- Analisis de escenas nocturnas: el modelo se entreno sobre BDD100K, que incluye condiciones nocturnas, y el espejo incluye una demo con clips de dia y de noche.
- Prototipado en CPU: con 1,4 s por imagen en 8 hilos de CPU, es viable para pruebas de concepto y entornos sin GPU.
- Integracion en sistemas de asistencia a la conduccion a nivel de investigacion: deteccion de peatones, vehiculos y senalizacion en imagenes de 1280 x 720 con un coste de 0,08 s por imagen en una RTX 4070 SUPER.
- Docencia y reproduccion de experimentos: el espejo fija un entorno completo (`env/requirements-cu118.txt` y `requirements-cpu.txt`) que permite reproducir el baseline sin depender de un servidor caido.

## Benchmarks y rendimiento

Resultados declarados por los autores sobre BDD100K val (no verificados de forma independiente, `verified: false` en el model-index):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 27,2 |
| AP50 | 51,1 |
| AP75 | 24,7 |
| APs (objetos pequenos) | 10,1 |
| APm (objetos medianos) | 33,5 |
| APl (objetos grandes) | 47,9 |

AP por clase:

| Clase | AP |
|---|---|
| person | 28,6 |
| rider | 19,4 |
| car | 46,3 |
| bus | 42,9 |
| truck | 41,0 |
| bike | 21,1 |
| motor | 17,3 |
| traffic light | 21,4 |
| traffic sign | 34,5 |
| train | 0,0 |

Rendimiento de inferencia medido en el espejo: 0,08 s por imagen en una RTX 4070 SUPER y 1,4 s por imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 36,5 M de parametros en fp32 el modelo ocupa aproximadamente 150 MB de pesos, por lo que la VRAM necesaria es modesta (del orden de 1-2 GB incluyendo activaciones a 1333 x 800).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el espejo se verifico en una RTX 4070 SUPER. El entrenamiento original uso RTX 2080 Ti.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU NVIDIA moderna; tambien funciona en CPU.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, PyTorch 2.0.1 y Python 3.10; el repositorio incluye `infer.py` y ficheros de requisitos para CUDA 11.8 y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 0,08 s por imagen en RTX 4070 SUPER (aproximadamente 12,5 imagenes por segundo en esa GPU) y 1,4 s por imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia interna, el propio autor documenta que el cambio de regla de seleccion de candidatos en mmdetection 2.18 provoca diferencias de alrededor del 3% de cajas en imagenes densas respecto al comportamiento original de 2.5, pero no se ofrecen resultados de otros detectores sobre BDD100K en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion adicional.
- Rendimiento bajo en clases poco frecuentes o dificiles: train obtiene AP 0,0, motor 17,3 y rider 19,4, lo que limita su uso en escenarios donde estas clases sean criticas.
- Objetos pequenos: APs de 10,1, muy inferior al resto de escalas; las detecciones de objetos lejanos o de pequeno tamano son poco fiables.
- Riesgo de falsos positivos y negativos: el umbral por defecto de 0,3 en `infer.py` es una eleccion del espejo, no del autor; conviene ajustarlo segun la aplicacion.
- Sesgos del dataset: BDD100K refleja condiciones de conduccion de determinadas regiones y condiciones meteorologicas; el modelo puede degradarse en escenas no representadas.
- Dependencia de versiones: el comportamiento de seleccion de candidatos cambio en mmdetection 2.18; sin la restauracion de `infer.py` las predicciones difieren en imagenes densas.
- Modelo de vision sin capacidades linguisticas ni de razonamiento; no admite prompts de texto ni tool calling.
- Los resultados de benchmarks son declarados por los autores y no estan verificados de forma independiente (`verified: false`).
- El checkpoint original estaba alojado en un servidor de Berkeley sin documentacion; la trazabilidad depende del espejo y del hash SHA-256 documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-retinanet-r50-fpn-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmdet-retinanet-r50-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Web oficial de BDD100K: https://bdd-data.berkeley.edu/
- Repositorio mmdetection: https://github.com/open-mmlab/mmdetection
- Paper RetinaNet (Focal Loss for Dense Object Detection): https://arxiv.org/abs/1708.02002
