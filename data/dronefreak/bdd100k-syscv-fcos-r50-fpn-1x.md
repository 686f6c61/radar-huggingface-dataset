# dronefreak/bdd100k-syscv-fcos-r50-fpn-1x

## Resumen

FCOS R50-FPN 1x sobre BDD100K es un detector de objetos de una etapa (one-stage) basado en la arquitectura FCOS (Fully Convolutional One-Stage Object Detection, ICCV 2019), con backbone ResNet-50 y cuello FPN. Lo desarrolla SysCV (ETH Zurich) como parte de su model zoo de BDD100K, y esta ficha corresponde a un espejo publicado por el usuario dronefreak ante la caida del host original `dl.cv.ethz.ch`. El modelo resuelve deteccion de objetos en escenas de conduccion autonoma sobre las 10 clases de BDD100K (peatón, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico).

Tecnicamente es un detector denso sin anchors: FCOS predice directamente cajas por pixel sobre el mapa de caracteristicas, usando centerness para ponderar la calidad de las predicciones. Con 32.187.087 parametros y una entrada nativa de 1280x720, esta pensado para inferencia en tiempo real en hardware de consumo, no para ser un modelo de proposito general.

Su relevancia actual es de tipo practico y reproducibilidad: el checkpoint original ya no esta disponible en el host de SysCV, y este espejo incluye pesos verificados por MD5, la configuracion original, predicciones de validacion archivadas y un `infer.py` que restaura la seleccion de candidatos previa a mmdetection 2.18. Es un artefacto de referencia para investigacion en deteccion sobre BDD100K, no un modelo listo para produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCOS (one-stage, anchor-free) con backbone ResNet-50 y cuello FPN |
| Parametros totales | 32.187.087 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente tensor a tensor al `.pth` original; config en `config.py` / `config.json` |

## Arquitectura y entrenamiento

FCOS es un detector totalmente convolucional que elimina los anchors: cada localizacion del mapa de caracteristicas predice directamente las distancias a los cuatro lados de la caja y una puntuacion de centerness que penaliza las predicciones descentradas durante el entrenamiento y el ranking. El backbone es ResNet-50 inicializado con pesos ImageNet (`open-mmlab://detectron/resnet50_caffe`) y el cuello es un FPN estandar. La entrada es la resolucion nativa de BDD100K, 1280x720, sin redimensionado, con normalizacion ImageNet (media y desviacion tipica) en RGB.

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 12 epocas (protocolo 1x), SGD con learning rate 0.01, weight decay 0.0001, decaimiento en las epocas 8 y 11, y batch de 32 (8 GPUs x 4, segun el README de SysCV). En inferencia aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. Una innovacion relevante de este espejo es la restauracion de la regla de seleccion de candidatos anterior a mmdetection 2.18 (top 1.000 anchors por nivel segun score de clase, multiplicado por centerness en FCOS, y despues el umbral 0.05); con mmdetection 2.28 estandar difiere un pequeno porcentaje de cajas en imagenes concurridas. La red y el NMS no cambian.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion, con 10 clases de BDD100K.
- Prediccion de cajas delimitadoras con score de confianza por instancia.
- Procesamiento de imagenes sueltas, carpetas de imagenes, ficheros de video y flujo de webcam mediante `infer.py`.
- Exportacion de resultados en formato BDD100K JSON (`--json out.json`).
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Inferencia en GPU (CUDA 11.8) y en CPU (probada con 8 hilos).
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Investigacion en deteccion sobre BDD100K: sirve como baseline reproducible para comparar nuevas arquitecturas o tecnicas de aumento de datos contra un resultado publicado (AP val 27.7).
- Reproduccion de resultados de SysCV: el espejo incluye predicciones de validacion y scores archivados, lo que permite verificar pipelines propios contra una referencia fija.
- Prototipado de perception stacks para conduccion autonoma: permite generar detecciones rapidas (0.05 s/imagen en RTX 4070 SUPER) para validar heuristicas de seguimiento o planificacion antes de invertir en modelos mayores.
- Analisis de video de trafico: `infer.py` acepta ficheros de video y produce detecciones por frame, util para conteo de vehiculos, peatones o bicicletas en estudios urbanos.
- Demos y docencia: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) reduce la friccion de instalacion para clases o talleres.
- Evaluacion de robustez dia/noche: el modelo se ha probado sobre clips de validacion diurnos y nocturnos, lo que facilita experimentos sobre degradacion de rendimiento con poca luz.
- Generacion de pseudo-etiquetas: con umbral de score bajo (0.05 en la configuracion original) puede usarse para pre-anotar grandes volumenes de imagenes de conduccion antes de una revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en BDD100K, segun los ficheros de score de SysCV; no verificados de forma independiente):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 27.7 | 51.6 | 25.3 | 11.0 | 32.7 | 47.7 |
| test | 26.2 | 48.1 | 24.3 | 11.0 | 32.3 | 43.1 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 29.7 |
| rider | 17.4 |
| car | 48.2 |
| truck | 41.3 |
| bus | 43.2 |
| train | 0.0 |
| motorcycle | 17.3 |
| bicycle | 19.3 |
| traffic light | 24.2 |
| traffic sign | 36.3 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 32,2 M de parametros; en FP32 los pesos ocupan aproximadamente 129 MB, mas activaciones de la entrada 1280x720 y del FPN. No se publica una cifra exacta de VRAM pico; con un lote de una imagen cabe holgadamente en GPUs de 8 GB.
- GPU recomendadas: el autor verifica el resultado en una RTX 4070 SUPER (CUDA 11.8, TF32 desactivado). Cualquier GPU NVIDIA con soporte CUDA 11.8 y al menos 8 GB es suficiente; A100 o H100 solo aportan ventaja en throughput por lotes.
- Cabe en GPU de consumo: si, incluidas RTX 3060, 4060, 4070 y superiores.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); el script `infer.py` cubre imagen, carpeta, video y webcam. No se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0.05 s/imagen en RTX 4070 SUPER y 1.1 s/imagen en CPU con 8 hilos, segun el autor.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FCOS R50-FPN 1x (este) | one-stage anchor-free | 32,2 M | 1280x720 | 27.7 | bdd100k (no comercial) | espejo en HF |
| Faster R-CNN R50-FPN (SysCV) | two-stage | no disponible en la informacion | 1280x720 | no disponible en la informacion | bdd100k / Apache-2.0 (config) | model zoo SysCV |
| YOLOv8 / YOLO11 (Ultralytics) | one-stage anchor-free | varia (n/s/m/l/x) | configurable | no disponible en la informacion | AGPL-3.0 o comercial | paquete oficial |

La comparacion cuantitativa con alternativas no puede completarse porque la informacion proporcionada solo incluye resultados de este checkpoint. SysCV publica otros detectores en su model zoo, pero sus cifras no se han facilitado aqui.

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere licencia aparte del dataset; no es un modelo apto para produccion comercial sin tramite adicional.
- La clase `train` obtiene AP 0.0 en validacion, lo que indica que el modelo practicamente no detecta trenes; no debe usarse para esa categoria.
- Rendimiento bajo en clases minoritarias y objetos pequenos: APs 11.0 y AP de rider, motorcycle y bicycle por debajo de 20.
- El checkpoint procede de la Wayback Machine (captura de 2025-02-19) porque el host original esta caido; aunque el MD5 coincide con el de SysCV, la cadena de custodia depende de ese archivo archivado.
- La regla de seleccion de candidatos previa a mmdetection 2.18 se restaura en `infer.py`; usar la configuracion con mmdetection 2.28 sin ese ajuste produce diferencias en un pequeno porcentaje de cajas en imagenes concurridas.
- Riesgo de falsos positivos y negativos en condiciones adversas (noche, lluvia, oclusiones), no cuantificado en la informacion disponible.
- No es un modelo multimodal: no procesa lenguaje, no soporta tool calling ni agentes.
- El espejo tiene muy poca traccion (66 descargas, 0 likes) y no se ha validado de forma independiente fuera de la verificacion del autor.
- El rendimiento en CPU (1,1 s/imagen) es demasiado lento para aplicaciones en tiempo real sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r50-fpn-1x
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/fcos_r50_fpn_1x_det_bdd100k.py
- Paper FCOS (ICCV 2019): https://arxiv.org/abs/1904.01355
- Paper BDD100K (CVPR 2020, arXiv 1904.01355 enlazado en la model card): https://arxiv.org/abs/1904.01355
- Dataset espejo en HF: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-r50-fpn-1x/blob/main/LICENSE.txt
