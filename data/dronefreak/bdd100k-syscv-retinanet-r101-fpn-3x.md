# dronefreak/bdd100k-syscv-retinanet-r101-fpn-3x

## Resumen

RetinaNet R101-FPN 3x sobre BDD100K es un detector de objetos de una etapa (single-stage) para escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich). El modelo original fue entrenado por SysCV con mmdetection sobre el split de entrenamiento de BDD100K (70.000 imagenes) y detecta 10 clases de trafico: peaton, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico. Este repositorio replica los pesos exactos (MD5 verificado) ante la caida del host original `dl.cv.ethz.ch`, recuperados via Wayback Machine, y anade un entorno fijado e `infer.py` reproducible.

La arquitectura es el RetinaNet clasico de Lin et al. (ICCV 2017) con backbone ResNet-101 inicializado con pesos ImageNet, cuello FPN y cabeza densa con Focal Loss. Cuenta con 55.614.014 parametros y procesa entradas a la resolucion nativa de BDD100K (1280x720) sin reescalado. El checkpoint es relevante ahora porque permite reproducir exactamente las predicciones de referencia de SysCV, que ya no estan disponibles publicamente, con un stack moderno (PyTorch 2.0.1, mmdetection 2.28.2, mmcv-full 1.7.2) que carga los pesos con `torch.load(weights_only=True)`.

No es un modelo de lenguaje ni un modelo fundacional: es un detector denso especializado, de licencia restrictiva (BDD100K, solo uso educativo, de investigacion y sin animo de lucro), pensado para evaluacion y comparacion en deteccion de escenas de conduccion, no para despliegue comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (ResNet-101 + FPN, cabeza densa con Focal Loss) |
| Parametros totales | 55.614.014 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | BDD100K (educational, research and not-for-profit use); config de SysCV bajo Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente a `.pth` original; configuracion en `config.py` / `config.json` |
| Framework | mmdetection 2.28.2, mmcv-full 1.7.2, PyTorch 2.0.1, Python 3.10 |
| Resolucion de entrada | 1280x720 (nativa BDD100K, sin resize), RGB, media y desviacion estandar de ImageNet |
| Clases | 10 (pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign) |
| Umbral de score por defecto | 0.05 en test; `--score-thr` por defecto 0.3 en `infer.py` |
| NMS IoU | 0.5, maximo 100 cajas por imagen |
| Tamano del repositorio | 1.0 GB |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa que resuelve el desbalance extremo entre anclas positivas y negativas mediante Focal Loss, una funcion que modula la perdida de ejemplos bien clasificados. El backbone es ResNet-101 inicializado con pesos ImageNet (`torchvision://resnet101`), seguido de un Feature Pyramid Network que produce cinco niveles de caracteristicas; sobre ellos se aplican dos subredes (clasificacion y regresion de cajas) que predicen densamente sobre anclas.

El entrenamiento se realizo sobre el split de train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD a learning rate 0.02, weight decay 0.0001, decaimiento en las epocas 24 y 33, batch 32 (8 GPUs x 4) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). No se documenta RLHF, DPO ni tecnicas de alineacion (no aplican a un detector). La innovacion tecnica del espejo es la restauracion de la seleccion de candidatos previa a NMS de mmdetection anterior a 2.18 (top 1.000 anclas por nivel por score de clase, multiplicado por centerness en FCOS, con umbral 0.05), implementada en una funcion comentada de `infer.py`; con mmdetection 2.28 estandar difiere un pequeno porcentaje de cajas en imagenes concurridas. La red y el NMS no cambian.

## Capacidades

- Deteccion de objetos en imagenes y video de escenas de conduccion, con 10 clases de trafico.
- Procesamiento a resolucion nativa 1280x720 sin reescalado, lo que preserva detalles de objetos pequenos (peatonos, senales, semaforos).
- Inferencia sobre imagen individual, carpeta de imagenes, archivo de video o webcam (`infer.py 0 --show`).
- Exportacion de resultados en formato BDD100K mediante `--json out.json`.
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- Reproduccion determinista de las predicciones de referencia de SysCV (mismas 1.979 cajas y scores en 20 imagenes de validacion).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Evaluacion comparativa de detectores en BDD100K: sirve como linea base reproducible de SysCV para contrastar nuevos detectores con las mismas 10 clases y el mismo protocolo de evaluacion (AP, AP50, AP75, APs, APm, APl).
- Reproduccion de resultados academicos: al restaurar la seleccion de candidatos pre-2.18, permite replicar exactamente las cifras publicadas por SysCV, algo necesario para comparaciones justas en articulos.
- Analisis de escenas nocturnas y diurnas: el modelo esta entrenado con la diversidad de BDD100K (dia, noche, diferentes condiciones meteorologicas) y el demo muestra detecciones en clips de val diurnos y nocturnos.
- Prototipado de sistemas ADAS en investigacion: deteccion de peatonos, vehiculos y senales a 1280x720 para estudiar umbrales de confianza y comportamiento en imagenes concurridas.
- Generacion de pseudoetiquetas para datasets de conduccion: con umbral de score bajo (0.05) y NMS IoU 0.5, util para preanotar grandes volumenes de video antes de revision humana.
- Docencia y formacion en vision por computador: el entorno fijado y `infer.py` con soporte de imagen, video y webcam facilitan practicas reproducibles sobre deteccion densa y Focal Loss.
- Verificacion de pipelines de despliegue: comparar la salida en GPU (RTX 4070 SUPER) y CPU (8 hilos) para validar portabilidad de un stack mmdetection 2.x.

## Benchmarks y rendimiento

Resultados declarados por SysCV (ficheros de score de SysCV), Box AP (%) en BDD100K:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 31.3 | 56.0 | 29.6 | 12.9 | 37.3 | 53.4 |
| test | 30.6 | 53.9 | 29.7 | 13.4 | 38.0 | 47.5 |

AP por clase en validacion:

| pedestrian | rider | car | truck | bus | train | motorcycle | bicycle | traffic light | traffic sign |
|---|---|---|---|---|---|---|---|---|---|
| 33.0 | 25.0 | 50.3 | 45.9 | 48.2 | 0.0 | 23.3 | 25.2 | 24.0 | 37.9 |

Rendimiento de inferencia documentado: 0,06 s/imagen en una RTX 4070 SUPER y 1,4 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 55,6 M de parametros en FP32 el peso de los pesos ronda los 222 MB, por lo que el consumo dominante es el de activaciones a 1280x720 y el de las subredes densas de RetinaNet.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el autor verifica en una RTX 4070 SUPER (12 GB).
- Cabe en GPU de consumo: si, el checkpoint se ha validado en una RTX 4070 SUPER; por el tamano del modelo es previsible que quepa en GPUs consumer con 8 GB o mas, aunque no se documenta el pico exacto de memoria.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno `env/requirements-cu118.txt` o `env/requirements-cpu.txt`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: 0,06 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 1,4 s/imagen en CPU con 8 hilos, medidos con umbral de score 0.05, NMS IoU 0.5 y maximo 100 cajas por imagen.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con el mismo protocolo de SysCV. Como referencia cualitativa de la misma familia:

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet R101-FPN 3x (este) | 55,6 M | 1280x720 | 31,3 | BDD100K (no comercial) | Hugging Face (espejo) |
| RetinaNet R50-FPN (referencia generica) | no disponible | no disponible | no disponible | Apache-2.0 (mmdetection) | mmdetection model zoo |
| FCOS R101-FPN (referencia generica) | no disponible | no disponible | no disponible | Apache-2.0 (mmdetection) | mmdetection model zoo |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial no esta permitido sin autorizacion. La config de SysCV es Apache-2.0, pero los pesos derivan del dataset BDD100K.
- Clase `train` con AP 0.0 en validacion: el modelo no detecta trenes de forma utilizable, probablemente por escasez de ejemplos; no debe usarse para esa clase en produccion.
- Rendimiento bajo en objetos pequenos (APs 12,9 en val) y en clases minoritarias como motorcycle (23,3), bicycle (25,2) y traffic light (24,0): riesgo alto de falsos negativos en esas categorias.
- Diferencia de cajas respecto a mmdetection 2.28 estandar: sin la funcion de seleccion de candidatos restaurada, un pequeno porcentaje de cajas difiere en imagenes concurridas; para reproducir exactamente hay que usar `infer.py` tal cual.
- Es un detector de una etapa sin modulo de seguimiento temporal: en video aplica deteccion independiente por fotograma, sin consistencia entre frames.
- Sesgos del dataset: BDD100K esta sesgado hacia escenas de conduccion urbanas y de autopista en geografias concretas; el rendimiento puede degradarse en condiciones no representadas (clima extremo, iluminacion atipica, otras regiones).
- Riesgo de alucinacion en sentido estricto no aplica, pero si de falsos positivos con score bajo; el umbral por defecto de 0.05 en test es permisivo y puede generar cajas espurias si no se filtra.
- El host original de SysCV (`dl.cv.ethz.ch`) esta caido: la procedencia de los pesos depende de la captura de Wayback Machine del 2025-02-19, aunque el MD5 (`5741f0c321ef64cbc1cfd110a2239d3e`) coincide con el fichero MD5 de SysCV.
- No hay resultados de benchmarks verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r101-fpn-3x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r101-fpn-3x/blob/main/LICENSE.txt
- Config de SysCV (GitHub): https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_r101_fpn_3x_det_bdd100k.py
- Zoo de modelos SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper de RetinaNet (Focal Loss for Dense Object Detection): https://arxiv.org/abs/1708.02002
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo (poster y video): https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r101-fpn-3x/resolve/main/assets/demo_banner.mp4
