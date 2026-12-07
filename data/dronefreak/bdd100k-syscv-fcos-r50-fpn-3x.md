# dronefreak/bdd100k-syscv-fcos-r50-fpn-3x

## Resumen

FCOS R50-FPN 3x sobre BDD100K es un detector de objetos de una sola etapa (single-stage) basado en la arquitectura Fully Convolutional One-Stage Object Detection (FCOS), publicado originalmente en ICCV 2019. Este checkpoint concreto procede del model zoo oficial de SysCV (ETH Zurich) para el dataset de conduccion autonoma BDD100K, con backbone ResNet-50 y cuello Feature Pyramid Network (FPN), entrenado durante 36 epocas (esquema 3x). Detecta 10 clases de escenas de conduccion: peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico.

El modelo es relevante porque el host original de SysCV (`dl.cv.ethz.ch`) esta fuera de linea y este repositorio actua como espejo verificado de los pesos, con un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) e instrucciones de inferencia reproducibles. Incluye una funcion que restaura la seleccion de candidatos previa a NMS del mmdetection anterior a 2.18, necesaria para reproducir exactamente las predicciones publicadas por SysCV.

Con 32,2 millones de parametros y un tamano de repositorio de 0,7 GB, es un modelo ligero orientado a inferencia en tiempo real (0,05 s/imagen en una RTX 4070 SUPER). No es un modelo de lenguaje ni un VLM: es un detector puro de cajas delimitadoras, sin capacidades de generacion de texto, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCOS (anchor-free, single-stage) con backbone ResNet-50 y FPN |
| Parametros totales | 32.187.087 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), `.pth` original en `original/`, `config.json` |

## Arquitectura y entrenamiento

FCOS es un detector fully convolutional y anchor-free: predice directamente la clase y las distancias a los bordes de la caja para cada localizacion del mapa de caracteristicas, eliminando las anchors y las propuestas de region. El backbone es ResNet-50 inicializado con pesos ImageNet (`open-mmlab://detectron/resnet50_caffe`), seguido de un FPN que genera niveles piramidales para objetos de distinto tamano. La entrada es de 1280 x 720, el tamano nativo de BDD100K, sin redimensionado, en RGB con media y desviacion tipica de ImageNet.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD de tasa de aprendizaje 0,01, weight decay 0,0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPUs x 4) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En test se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. La innovacion practica del espejo es la restauracion de la regla de seleccion de candidatos previa a NMS del mmdetection anterior a 2.18 (top 1.000 anchors por nivel segun score de clase, multiplicado por centerness en FCOS, y despues el umbral 0,05), sin la cual un pequeno porcentaje de cajas difiere en imagenes concurridas.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion en 10 clases (peatón, rider, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo, señal de tráfico).
- Inferencia sobre imagen suelta, carpeta de imagenes, archivo de video o webcam (`infer.py 0 --show`).
- Exportacion de resultados en formato BDD100K mediante `--json out.json`, con umbral de score configurable (`--score-thr`, por defecto 0,3).
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- Carga segura de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, function calling, generacion de texto, razonamiento multi-paso, capacidades multilingues ni vision-lenguaje.

## Casos de uso

- Investigacion en conduccion autonoma: sirve como baseline reproducible del model zoo de SysCV para comparar detectores FCOS con otras arquitecturas sobre BDD100K, gracias a la verificacion exacta de predicciones contra los ficheros originales.
- Percepcion en prototipos de vehiculos: deteccion de coches, peatones y senales a 1280x720 nativo, adecuada para validar pipelines de percepcion antes de invertir en modelos mayores.
- Analisis de video de trafico: `infer.py drive.mov` procesa video completo y exporta detecciones en formato BDD100K, util para anotacion asistida y mineria de escenas.
- Anotacion semiautomatica de datasets: con umbral bajo (0,05-0,3) se generan preanotaciones que un revisor humano corrige, acelerando el etiquetado de nuevas imagenes de conduccion.
- Monitorizacion de seguridad vial: deteccion de peatones y ciclistas en imagenes de camaras fijas o moviles para estudios de accesibilidad y riesgo.
- Despliegue en hardware modesto: con 32,2 M de parametros y 0,05 s/imagen en una RTX 4070 SUPER (1,0 s/imagen en 8 hilos de CPU), cabe en estaciones de trabajo consumer y en entornos sin GPU dedicada.
- Docencia en vision por computador: ejemplo completo de detector anchor-free con entorno fijado y script de inferencia, ideal para practicas de deteccion de objetos.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K reportados por SysCV (ficheros de scores de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 30,6 | 55,3 | 28,6 | 13,4 | 35,6 | 51,0 |
| test | 29,0 | 51,9 | 27,7 | 13,4 | 35,3 | 45,6 |

AP por clase en val:

| Clase | AP |
|---|---|
| pedestrian | 33,2 |
| rider | 21,1 |
| car | 50,4 |
| truck | 45,4 |
| bus | 47,5 |
| train | 0,0 |
| motorcycle | 21,3 |
| bicycle | 21,9 |
| traffic light | 26,2 |
| traffic sign | 39,0 |

Verificacion: en GPU (CUDA 11.8, RTX 4070 SUPER, TF32 desactivado) sobre 20 imagenes aleatorias de val se obtienen las mismas 1.993 cajas y scores que las predicciones de val de SysCV; en CPU, el mismo resultado. El MD5 de los pesos (`00748bea1d2df8ea486b9af066d5659a`) coincide con el fichero MD5 de SysCV y la carga estricta en su config funciona.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 32,2 M de parametros en FP32 el peso ronda los 129 MB, por lo que la inferencia a 1280x720 cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: RTX 4070 SUPER (0,05 s/imagen medido), cualquier GPU NVIDIA con CUDA 11.8; tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4-8 GB de VRAM.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` o `env/requirements-cpu.txt`), script `infer.py` para imagen, carpeta, video y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 0,05 s/imagen en RTX 4070 SUPER; 1,0 s/imagen en 8 hilos de CPU. Throughput no publicado de forma explicita.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de otros detectores comparables sobre BDD100K con los que contrastar directamente. Como referencia estructural, FCOS R50-FPN 3x se situa en la categoria de detectores single-stage anchor-free con backbone ResNet-50; alternativas habituales de la misma familia (Faster R-CNN, RetinaNet, YOLO) no disponen aqui de resultados verificables sobre BDD100K, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | AP BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCOS R50-FPN 3x (este) | 32,2 M | no aplica | 30,6 | bdd100k | Hugging Face (espejo verificado) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del checkpoint.
- El modelo detecta solo 10 clases de BDD100K; no reconoce otras categorias de objetos.
- AP de 0,0 en la clase train: el modelo no detecta trenes de forma fiable en validacion.
- Rendimiento bajo en objetos pequenos (APs 13,4) y en clases minoritarias (rider 21,1, motorcycle 21,3, bicycle 21,9).
- Riesgo de falsos positivos y negativos en escenas concurridas o con condiciones adversas; el umbral de score debe ajustarse al caso de uso.
- La reproduccion exacta de las predicciones de SysCV requiere restaurar la regla de seleccion de candidatos previa a NMS; con mmdetection 2.28 estandar difiere un pequeno porcentaje de cajas en imagenes concurridas.
- El host original de pesos de SysCV esta fuera de linea; la procedencia depende del archivo de la Wayback Machine (captura de 2025-02-19).
- No procesa texto ni ofrece razonamiento, tool calling ni capacidades multilingues; no debe presentarse como modelo generativo.
- El demo del repositorio fue revisado fotograma a fotograma para evitar matricula legibles y rostros identificables; en produccion deben aplicarse medidas equivalentes de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r50-fpn-3x
- Repositorio del model zoo de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/fcos_r50_fpn_3x_det_bdd100k.py
- Paper de FCOS (ICCV 2019): https://arxiv.org/abs/1904.01355
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r50-fpn-3x/blob/main/LICENSE.txt
