# dronefreak/bdd100k-syscv-retinanet-pvtv2-b0-fpn-1x

## Resumen

RetinaNet PVTv2-B0-FPN 1x sobre BDD100K es un detector de objetos de una etapa para escenas de conduccion, publicado originalmente en el zoo de modelos de SysCV (ETH Zurich) y espejado en Hugging Face por el usuario dronefreak. El modelo combina el backbone Pyramid Vision Transformer v2 (PVTv2-B0) con una cabeza RetinaNet sobre una FPN, y esta entrenado sobre las 70.000 imagenes de entrenamiento de BDD100K para detectar 10 clases de trafico: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico.

El checkpoint es relevante porque el host original de SysCV (`dl.cv.ethz.ch`) esta fuera de linea y los pesos se han recuperado desde la Wayback Machine (captura de 2025-02-19), verificando el MD5 contra el fichero publicado por SysCV y reproduciendo sus predicciones de validacion. Es un modelo pequeno (11,5 millones de parametros) y ligero, pensado como linea base reproducible para deteccion en escenas de conduccion, no como un modelo de proposito general.

La entrada es la resolucion nativa de BDD100K (1280 x 720) sin redimensionado, y el modelo se distribuye en formato safetensors con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10) y un script `infer.py` para imagenes, video y webcam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (one-stage detector) con backbone Pyramid Vision Transformer v2 (PVTv2-B0) y FPN |
| Parametros totales | 11.494.878 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; el autor no declara idiomas) |
| Licencia | bdd100k (educational, research and not-for-profit use); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa con perdida focal (focal loss) para mitigar el desbalance entre clases positivas y negativas, y una FPN para deteccion multi-escala. El backbone es PVTv2-B0, un transformer piramidal con atencion lineal y convoluciones depthwise, segun el paper "PVTv2: Improved Baselines with Pyramid Vision Transformer" (CVMJ 2022). El backbone se inicializa con pesos de ImageNet (`pvt_v2_b0.pth` del repositorio de whai362).

El entrenamiento usa las 70.000 imagenes de entrenamiento de BDD100K durante 12 epocas (esquema 1x), con AdamW, learning rate 0.0001, weight decay 0.0001, decaimiento en las epocas 8 y 11, y batch 32 (8 GPUs x 2, segun el README de SysCV). La entrada es de 1280 x 720 sin redimensionado, en RGB con media y desviacion estandar de ImageNet. En inferencia se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. No se documentan fases de RLHF ni DPO (no aplican a un detector).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion.
- Deteccion de 10 clases de trafico: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagenes sueltas, carpetas de imagenes, ficheros de video y webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Linea base reproducible para investigacion en deteccion de escenas de conduccion: sirve como referencia con AP val conocido (30,3) para comparar nuevos detectores sobre BDD100K.
- Analisis offline de video de trafico: `infer.py` acepta ficheros de video y produce detecciones por fotograma, util para estudiar la composicion de escenas (dia y noche) en conjuntos de datos.
- Prototipado rapido en CPU: con 1,1 s por imagen en 8 hilos de CPU, permite validar pipelines de deteccion sin GPU.
- Preetiquetado asistido de imagenes de conduccion para anotacion posterior, aprovechando las 10 clases nativas de BDD100K.
- Deteccion de peatones y ciclistas en estudios de seguridad vial, con AP especifico por clase (32,0 para pedestrian, 23,7 para bicycle).
- Deteccion de semaforos y senales de trafico en imagenes de alta resolucion (1280 x 720 nativa), util como componente de sistemas de asistencia a la conduccion en fase de experimentacion.
- Evaluacion comparativa de backbones transformer frente a CNN en tareas de conduccion, dado que el modelo aisla el efecto de PVTv2-B0 sobre RetinaNet.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (Box AP en BDD100K, segun SysCV; `verified: false` en el model-index):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 30,3 | 55,6 | 28,3 | 12,4 | 36,1 | 51,6 |
| test | 29,5 | no disponible | no disponible | no disponible | no disponible | no disponible |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 32,0 |
| rider | 23,6 |
| car | 49,5 |
| truck | 43,5 |
| bus | 46,1 |
| train | 0,0 |
| motorcycle | 23,6 |
| bicycle | 23,7 |
| traffic light | 24,0 |
| traffic sign | 37,6 |

Rendimiento de inferencia declarado: 0,05 s/imagen en una RTX 4070 SUPER y 1,1 s/imagen en 8 hilos de CPU. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11,5 millones de parametros y entrada 1280 x 720, el modelo es muy ligero y cabe en cualquier GPU consumer moderna.
- GPU recomendadas: el autor verifica resultados en una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 deberia funcionar con el entorno fijado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer con soporte CUDA (el checkpoint ocupa 0,7 GB en el repositorio).
- Opciones de despliegue: entorno mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (requirements-cu118.txt o requirements-cpu.txt); script `infer.py` incluido para imagen, video y webcam.
- Latencia y throughput estimados: 0,05 s/imagen en RTX 4070 SUPER (TF32 off) y 1,1 s/imagen en 8 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet PVTv2-B0-FPN 1x (este modelo) | 11,5 M | 1280 x 720 | 30,3 | bdd100k (uso educativo/investigacion) | Hugging Face (espejo verificado) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | no disponible | host original fuera de linea |
| Detectores genericos COCO (p. ej. RetinaNet ResNet-50) | no disponible en esta ficha | no disponible | no evaluado en BDD100K | no disponible | no disponible |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; no apta para uso comercial sin autorizacion.
- El modelo solo detecta las 10 clases de BDD100K; no cubre otras categorias de objetos.
- AP muy bajo en la clase train (0,0) y bajo en clases pequenas (APs 12,4), lo que limita su uso en objetos de tamano reducido.
- Riesgo de falsos positivos y negativos inherente a un detector de una etapa con AP moderado (30,3); no debe usarse como unico componente en sistemas de seguridad critica.
- Entrenado exclusivamente con imagenes de BDD100K, por lo que puede generalizar mal a otras camaras, paises o condiciones no representadas.
- Requiere un entorno fijado y antiguo (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10); no es compatible con stacks modernos de mmdetection 3.x sin adaptacion.
- Los pesos provienen de la Wayback Machine; aunque el MD5 coincide con el de SysCV, conviene verificar la integridad en cada despliegue.
- No dispone de cuantizaciones documentadas ni soporte para runtimes ligeros como ONNX o TensorRT en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b0-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b0-fpn-1x/blob/main/LICENSE.txt
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvtv2-b0_fpn_1x_det_bdd100k.py
- Paper PVTv2: https://arxiv.org/abs/2106.13797
- Pesos ImageNet del backbone PVTv2-B0: https://github.com/whai362/PVT/releases/download/v2/pvt_v2_b0.pth
- Dataset BDD100K (referencia del autor): https://huggingface.co/dronefreak/BDD100K
