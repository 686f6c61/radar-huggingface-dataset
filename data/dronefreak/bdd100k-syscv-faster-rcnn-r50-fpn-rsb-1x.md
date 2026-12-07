# dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-1x

## Resumen

Faster R-CNN R50-FPN RSB 1x sobre BDD100K es un detector de objetos de dos etapas entrenado para escenas de conduccion autonoma, publicado como espejo del zoo de modelos SysCV (ETH Zurich) por el usuario dronefreak. No se trata de un modelo de lenguaje, sino de un checkpoint de vision por computador construido sobre MMDetection 2.x, con backbone ResNet-50 inicializado con pesos ImageNet entrenados bajo el procedimiento ResNet Strikes Back (RSB) y cuello FPN.

El modelo resuelve la deteccion de 10 clases de trafico (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) sobre imagenes de 1280 x 720, la resolucion nativa de BDD100K, sin reescalado. Su relevancia actual es practica: el host original de SysCV (dl.cv.ethz.ch) esta fuera de linea, y este repositorio recupera los pesos desde la Wayback Machine (captura del 19 de febrero de 2025) con un entorno fijado y verificacion bit a bit contra las predicciones originales.

Con 41,4 millones de parametros y un peso de repositorio de 0,5 GB, es un modelo ligero y desplegable en GPU de consumo, pensado como linea base reproducible para investigacion en percepcion para conduccion autonoma. La licencia es la de BDD100K, restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ResNet-50 y cuello FPN (RSB 1x) |
| Parametros totales | 41.447.426 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de vision; clases y etiquetas en ingles) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y `.pth` original en `original/`; `config.json` |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos y una cabeza de clasificacion y regresion refina las cajas. El backbone es ResNet-50 con FPN para fusion multi-escala, inicializado con pesos ImageNet del checkpoint `resnet50_8xb256-rsb-a1-600e_in1k` de OpenMMLab, entrenado con el procedimiento ResNet Strikes Back (paper arXiv:2110.00476, NeurIPS 2021 Workshop).

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), optimizador AdamW con learning rate 0.0002, weight decay 0.05, decaimiento en las epocas 8 y 11, y batch de 32 (8 GPUs x 4, segun el README de SysCV). La entrada es RGB a 1280 x 720 sin resize, normalizada con media y desviacion estandar de ImageNet. En inferencia se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. La verificacion del espejo confirma que los pesos cargan en modo estricto sobre la config de SysCV y que el MD5 (`fa367e9bb4928d8d9cb137f998bb38f6`) coincide con el original.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion en las 10 clases de BDD100K: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, fichero de video o webcam mediante `infer.py`.
- Salida en formato BDD100K JSON con `--json`, con umbral de score configurable (`--score-thr`, por defecto 0.3).
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Linea base de investigacion en deteccion para conduccion autonoma: sirve como referencia reproducible (mAP 31,4 en val) para comparar nuevos detectores sobre BDD100K sin depender del host original de SysCV, que esta caido.
- Preetiquetado de datasets de trafico: ejecutar el modelo sobre un lote de imagenes o videos para generar cajas candidatas en formato BDD100K JSON y acelerar el etiquetado humano posterior.
- Prototipado de sistemas ADAS en laboratorio: deteccion de peatones, vehiculos y senales en clips de dia y noche para validar pipelines de percepcion antes de pasar a modelos mayores.
- Analisis de video de trafico: procesar grabaciones con `infer.py drive.mov` para extraer detecciones por fotograma y estudiar flujos de vehiculos o presencia de peatones.
- Demostraciones en tiempo real con webcam: el modo `infer.py 0 --show` permite visualizar detecciones en directo con una latencia de 0,07 s/imagen en RTX 4070 SUPER.
- Evaluacion de robustez en condiciones nocturnas: el checkpoint incluye un banner de demostracion con clips diurnos y nocturnos, util para analizar el comportamiento del detector con poca luz.
- Docencia en vision por computador: el repositorio incluye entorno fijado, config y script de inferencia, lo que facilita reproducir el entrenamiento e inferencia en cursos y practicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun los ficheros de score de SysCV; metrica no verificada de forma independiente):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31,4 | 56,9 | 29,4 | 14,9 | 36,7 | 52,2 |
| test | 30,3 | 54,5 | 28,9 | 15,0 | 36,4 | 47,2 |

AP por clase en val:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 34,2 | 26,7 | 50,1 | 43,7 | 46,4 | 1,6 | 23,3 | 24,9 | 24,7 | 38,3 |

Rendimiento de inferencia: 0,07 s/imagen en RTX 4070 SUPER y 1,6 s/imagen con 8 hilos de CPU (umbral de score 0.05, NMS IoU 0.5, maximo 100 cajas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 41,4 M de parametros en precision completa el peso ronda los 166 MB, por lo que la VRAM necesaria es modesta (tipicamente menos de 2 GB para inferencia por imagen a 1280 x 720).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifica en RTX 4070 SUPER. A100 o H100 no son necesarias para este tamano, aunque funcionarian.
- Cabe en GPU de consumo: si, en tarjetas con al menos 2-4 GB de VRAM (GTX 1650 en adelante, RTX 3060/4070, etc.).
- Opciones de despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 sobre Python 3.10 (entorno fijado en `env/requirements-cu118.txt` o `env/requirements-cpu.txt`); script `infer.py` incluido. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (TF32 desactivado); 1,6 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar de forma rigurosa. Como referencia cualitativa de la misma familia:

| Modelo | Backbone | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN RSB 1x) | ResNet-50 + FPN | 41,4 M | 1280 x 720 | BDD100K (no comercial) | Hugging Face (espejo) |
| Faster R-CNN R50-FPN estandar (MMDetection) | ResNet-50 + FPN | ~41 M | variable | Apache-2.0 | OpenMMLab |
| Otros detectores del zoo SysCV BDD100K | diversos | no disponible | no disponible | BDD100K / Apache-2.0 | GitHub SysCV (host de pesos caido) |

La comparacion cuantitativa de mAP con alternativas no esta disponible en la informacion facilitada.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del modelo.
- Rendimiento muy desigual por clase: `train` obtiene AP 1,6 y las clases minoritarias (motorcycle, bicycle, traffic light) rondan AP 23-25, lo que limita su uso en produccion sin ajuste fino.
- AP global moderado (31,4 en val) y AP para objetos pequenos de solo 14,9: los objetos lejanos o de pequeno tamano se detectan con dificultad.
- Entrenado solo con datos de BDD100K (escenas de conduccion en EE. UU. y otros paises del dataset); puede generalizar mal a otras camaras, paises, condiciones meteorologicas o dominios aereos.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja visibilidad, aunque el autor incluye demostraciones en ambos escenarios.
- Dependencia de un stack antiguo (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10): no es compatible sin adaptacion con versiones modernas de MMDetection 3.x.
- El resultado de mAP esta marcado como no verificado de forma independiente; procede de los ficheros de score de SysCV.
- El espejo recupera pesos de la Wayback Machine porque el host original esta caido; conviene conservar el MD5 (`fa367e9bb4928d8d9cb137f998bb38f6`) para verificar integridad.
- No incluye capacidades de texto, razonamiento ni multilingues; no debe evaluarse como modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-1x
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r50-fpn-rsb-1x/blob/main/LICENSE.txt
- Zoo de modelos SysCV BDD100K (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r50_fpn_rsb_1x_det_bdd100k.py
- Paper del metodo (ResNet Strikes Back): https://arxiv.org/abs/2110.00476
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Pesos ImageNet del backbone (OpenMMLab): https://download.openmmlab.com/mmclassification/v0/resnet/resnet50_8xb256-rsb-a1-600e_in1k_20211228-20e21305.pth
