# dronefreak/bdd100k-syscv-retinanet-r50-fpn-rsb-3x

## Resumen

RetinaNet R50-FPN RSB 3x es un detector de objetos de una etapa (one-stage) entrenado sobre el conjunto de datos BDD100K para conduccion autonoma, con 10 clases de trafico (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). El modelo forma parte del zoo de modelos de SysCV (ETH Zurich) y esta publicado en Hugging Face por el usuario dronefreak como espejo (mirror) de los pesos originales, ya que el host oficial `dl.cv.ethz.ch` esta fuera de linea. Los pesos se recuperaron de la Wayback Machine (captura del 19 de febrero de 2025).

Tecnicamente se trata de un RetinaNet con backbone ResNet-50 y cuello FPN, entrenado con el procedimiento ResNet Strikes Back (RSB) en su variante 3x. El checkpoint contiene 36.569.662 parametros y opera sobre imagenes de 1280 x 720 (resolucion nativa de BDD100K, sin reescalado). Es relevante porque ofrece un punto de referencia reproducible y fiel al original para deteccion de objetos en escenas de conduccion, con verificacion bit a bit frente a las predicciones publicadas por SysCV.

El modelo esta pensado para investigacion y evaluacion, no para produccion comercial, dada la licencia BDD100K. Su interes practico esta en la deteccion de trafico en condiciones diurnas y nocturnas y en servir de baseline solido para comparativas dentro del dominio de conduccion autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (one-stage detector) con backbone ResNet-50 y cuello FPN |
| Parametros totales | 36.569.662 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original en `original/`, `config.json` |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa que combina un backbone convolucional con una red piramidal de caracteristicas (FPN) y dos subredes en cabecera para clasificacion y regresion de cajas, con la funcion de perdida focal (focal loss) para mitigar el desbalance entre ejemplos positivos y negativos. En este checkpoint el backbone es un ResNet-50 inicializado con pesos de ImageNet del procedimiento RSB (`resnet50_8xb256-rsb-a1-600e_in1k`), y el cuello FPN agrega caracteristicas multi-escala para detectar objetos de distinto tamano.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW, learning rate 0.0001, weight decay 0.05, decaimiento en las epocas 24 y 33, batch de 32 (8 GPU x 4) y entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). La inferencia usa umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documenta RLHF ni ajuste por preferencias, al no tratarse de un modelo de lenguaje.

Una particularidad tecnica relevante es la seleccion de candidatos previa a NMS: SysCV genero sus predicciones con una version de mmdetection anterior a la 2.18, que seleccionaba los mejores 1.000 anclas por nivel segun el score de clase antes de aplicar NMS. El script `infer.py` restaura esa regla mediante una funcion comentada, de modo que con mmdetection 2.28 estandar un pequeno porcentaje de cajas difiere en imagenes con mucha densidad de objetos. La red y el NMS no cambian.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagenes sueltas, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Exportacion de resultados en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Inferencia en GPU (CUDA 11.8) y en CPU.
- Capacidades multilingues: no aplica.
- Tool calling, agentes, modo thinking, vision multimodal o audio: no aplica (modelo puramente de vision para deteccion).

## Casos de uso

- Baseline de investigacion en deteccion de trafico: sirve como referencia reproducible para comparar nuevos detectores sobre BDD100K, ya que sus predicciones coinciden con las publicadas por SysCV y los pesos tienen MD5 verificado.
- Analisis de escenas diurnas y nocturnas: el modelo fue entrenado con el conjunto BDD100K, que incluye condiciones de iluminacion variadas, y la demo del autor muestra detecciones sobre clips de dia y de noche.
- Etiquetado asistido (pre-anotacion): generar cajas candidatas en formato BDD100K para acelerar el etiquetado manual de nuevos videos de conduccion, filtrando por umbral de score.
- Monitorizacion de trafico en video: procesar grabaciones de camaras fijas o de vehiculo para contar peatones, vehiculos y senales, dado que acepta archivos de video directamente.
- Prototipado de sistemas ADAS: validar pipelines de percepcion en un entorno controlado antes de pasar a modelos mas pesados o a datos propios.
- Educacion y demostraciones: ejecutar el modelo en CPU (1,1 s/imagen con 8 hilos) o en una GPU de consumo para clases y talleres sobre deteccion de objetos.
- Pruebas de robustez y analisis de errores: estudiar fallos por clase (por ejemplo, el AP muy bajo en la clase train) y por tamano de objeto (APs de 13,0 frente a APl de 52,8).

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de SysCV, no verificados de forma independiente en la ficha):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,1 | 56,2 | 29,2 | 13,0 | 36,6 | 52,8 |
| test | 30,5 | 54,1 | 29,4 | 14,1 | 37,0 | 48,1 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 33,5 | 25,3 | 50,2 | 43,7 | 46,9 | 0,2 | 23,9 | 25,0 | 24,5 | 38,1 |

Rendimiento de inferencia declarado: 0,04 s/imagen en una RTX 4070 SUPER y 1,1 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 36,5 millones de parametros y entrada de 1280 x 720, el modelo es ligero y cabe holgadamente en GPUs de consumo (la verificacion se hizo en una RTX 4070 SUPER).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor valida en RTX 4070 SUPER. GPUs de gama alta como A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media con suficiente memoria para el lote y la resolucion de entrada.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, PyTorch 2.0.1 y Python 3.10; el repo incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 0,04 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 1,1 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet R50-FPN RSB 3x (este) | 36,6 M | 1280 x 720 | 31,1 (val) | BDD100K (investigacion) | Hugging Face |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | no disponible | GitHub SysCV |
| Detectores one-stage genericos (p. ej. RetinaNet COCO) | no disponible | no disponible | no evaluado en BDD100K | varía | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos alternativos evaluados sobre BDD100K con la misma metrica, por lo que la comparativa cuantitativa queda limitada a este checkpoint.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; no apta para uso comercial sin autorizacion. La config de SysCV es Apache-2.0, pero los pesos heredan la restriccion del dataset.
- El rendimiento en la clase train es practicamente nulo (AP 0,2), lo que refleja la escasez de ejemplos y hace el modelo inutil para esa clase.
- AP bajo en objetos pequenos (APs 13,0 en validacion): peatones lejanos, senales pequenas o vehiculos a distancia pueden no detectarse.
- Riesgo de falsos positivos y negativos en escenas densas; el autor advierte que la seleccion de candidatos previa a NMS difiere entre versiones de mmdetection y puede cambiar un pequeno porcentaje de cajas en imagenes concurridas.
- Entrenado exclusivamente sobre BDD100K: puede generalizar mal a dominios distintos (otras geografias, camaras, condiciones meteorologicas extremas no representadas).
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento; las etiquetas de clase estan en ingles.
- Para uso en produccion se recomienda validar sobre datos propios y considerar modelos mas recientes o especializados.
- Los resultados de benchmarks son los declarados por SysCV y no han sido verificados de forma independiente en esta ficha (metrica marcada como no verificada).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-rsb-3x
- Repo SysCV BDD100K models (deteccion): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_r50_fpn_rsb_3x_det_bdd100k.py
- Paper ResNet Strikes Back: https://arxiv.org/abs/2110.00476
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-rsb-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
