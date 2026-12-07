# dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-1x

## Resumen

El modelo `dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-1x` es un detector de objetos de dos etapas (Faster R-CNN) con backbone ConvNeXt-Tiny y cuello FPN, entrenado sobre el conjunto de datos BDD100K para 10 clases propias de escenas de conduccion. Lo publica el usuario dronefreak como espejo del zoo de modelos oficial de SysCV (ETH Zurich), cuyo host `dl.cv.ethz.ch` esta fuera de servicio; los pesos proceden de una captura de Wayback Machine del 19 de febrero de 2025 y se han verificado por MD5 contra los originales.

El modelo resuelve la deteccion de peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico en imagenes de 1280 x 720, que es la resolucion nativa de BDD100K. Con 45 millones de parametros y 0,9 GB de repo, es un checkpoint ligero y facil de desplegar en entornos de investigacion sobre conduccion autonoma.

Su relevancia actual es fundamentalmente de reproducibilidad: al ser un espejo verificado de un modelo cuyo alojamiento original ha caido, permite volver a evaluar y comparar resultados publicados en el benchmark BDD100K sin depender de infraestructura desaparecida. No es un modelo de lenguaje ni un modelo fundacional generativo, sino un detector clasico de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ConvNeXt-Tiny y FPN |
| Parametros totales | 45.093.346 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1280 x 720) |
| Tipos de cuantizacion | FP16 (entrenamiento e inferencia); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config en Python de mmdetection |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos y una cabeza de clasificacion y regresion refina cada caja. El backbone es ConvNeXt-Tiny, una modernizacion del ConvNet descrita en "A ConvNet for the 2020s" (CVPR 2022), inicializada con pesos de ImageNet. Sobre el backbone se anade un FPN para combinar caracteristicas multiescala, algo critico en escenas de conduccion donde conviven objetos pequenos (semforos, senales) y grandes (autobuses, camiones).

El entrenamiento usa el split train de BDD100K (70.000 imagenes) durante 12 epocas (protocolo 1x), con AdamW, learning rate 0,0001, weight decay 0,05, decaimiento en las epocas 9 y 11, batch 32 (8 GPUs x 4) y precision FP16. La entrada es de 1280 x 720 sin redimensionado, con normalizacion ImageNet. En test se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagenes sueltas, carpetas de imagenes, ficheros de video y camara web mediante el script `infer.py` incluido.
- Exportacion de resultados en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad fundacional.

## Casos de uso

- Reproduccion de resultados academicos en BDD100K: sirve para reejecutar las predicciones de validacion de SysCV y comparar con el AP publicado (33,3 en val), dado que el host original esta caido.
- Baseline para investigacion en deteccion en conduccion autonoma: punto de partida ligero (45 M de parametros) sobre el que medir mejoras de backbone, aumentos de datos o cambios en la cabeza de deteccion.
- Prototipado de sistemas ADAS en laboratorio: deteccion de peatones, vehiculos y senales en video de dashcam para validar pipelines de percepcion antes de pasar a modelos mayores.
- Etiquetado asistido (pre-labeling): generar cajas candidatas sobre nuevos clips de conduccion y revisarlas manualmente, acelerando la anotacion con el formato BDD100K de salida.
- Analisis offline de grabaciones: procesar ficheros de video completos (0,09 s/imagen en RTX 4070 SUPER) para extraer estadisticas de trafico, presencia de peatones o senales por fotograma.
- Demostraciones y docencia: ejemplo autocontenido de Faster R-CNN en mmdetection con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2) para ensenar deteccion de dos etapas.

## Benchmarks y rendimiento

Resultados de Box AP (%) en BDD100K declarados por SysCV (ficheros de score originales), reproducidos en la model card:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,3 | 59,6 | 31,6 | 16,1 | 37,6 | 55,2 |
| test | 32,0 | 56,8 | 31,0 | 16,3 | 38,2 | 49,2 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,0 |
| rider | 27,7 |
| car | 52,1 |
| truck | 46,6 |
| bus | 49,7 |
| train | 3,5 |
| motorcycle | 25,6 |
| bicycle | 26,8 |
| traffic light | 25,4 |
| traffic sign | 39,8 |

Nota: el valor de mAP 33,32 del model-index figura como no verificado (`verified: false`). La verificacion de la model card reporta que, en 20 imagenes aleatorias de validacion, 796 de las 798 cajas coinciden con las predicciones de SysCV a IoU >= 0,5, con scores dentro de 0,3; la causa de las 2 discrepancias es desconocida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 45 M de parametros en FP16 el peso ocupa aproximadamente 90 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: el autor reporta 0,09 s/imagen en una RTX 4070 SUPER con CUDA 11.8 y TF32 desactivado. Cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente; A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, incluidas RTX 3060, 4070, 4090 y equivalentes.
- CPU: 1,7 s/imagen con 8 hilos, viable para procesamiento offline.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, mmcls 0.25.0, torch 2.0.1 y Python 3.10; el repo incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 0,09 s/imagen en RTX 4070 SUPER (unas 11 imagenes/s); 1,7 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar directamente. Como referencia cualitativa de la misma familia:

| Modelo | Backbone | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN) | ConvNeXt-Tiny + FPN | 45,1 M | 1280 x 720 | bdd100k (no comercial) | Hugging Face (espejo) |
| Faster R-CNN ResNet-50 (SysCV zoo) | ResNet-50 + FPN | no disponible | 1280 x 720 | bdd100k | host original caido |
| Otros detectores del zoo SysCV (p. ej. YOLOX, Deformable DETR) | varios | no disponible | 1280 x 720 | bdd100k | host original caido |

Los datos de los modelos alternativos no estan disponibles en la informacion proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro. El uso comercial esta restringido y requiere atencion juridica; la config de SysCV es Apache-2.0 pero los pesos y el dataset no lo son.
- Entrenado solo en escenas de conduccion de BDD100K; el dominio fuera de ese tipo de imagenes (interiores, drones, imagenes aereas) degradara fuertemente el rendimiento.
- Clases con rendimiento muy bajo: train (AP 3,5) y objetos pequenos (APs 16,1), lo que limita su uso en deteccion de senales y semaforos lejanos.
- Riesgo de falsos negativos y positivos en condiciones nocturnas o de baja visibilidad; la model card incluye demos dia/noche pero no reporta metricas desagregadas por condicion.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es erronea.
- Procede de un espejo de Wayback Machine; aunque el MD5 coincide con el original de SysCV, conviene validar la integridad en cada despliegue.
- Entorno muy fijado (mmdetection 2.x, torch 2.0.1, Python 3.10): la actualizacion a stacks mas recientes puede requerir conversion de configuracion.
- Posibles sesgos del dataset BDD100K (geografia, condiciones meteorologicas, composicion de clases) que se heredan sin mitigacion adicional.
- Riesgo de privacidad: aunque la demo fue revisada fotograma a fotograma para evitar matricula y rostros identificables, el modelo puede detectar personas en imagenes de entrada; el tratamiento de datos personales es responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-1x
- Repo de modelos de SysCV (ETH Zurich): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_convnext-t_fpn_fp16_1x_det_bdd100k.py
- Paper ConvNeXt (A ConvNet for the 2020s, CVPR 2022): https://arxiv.org/abs/2201.03545
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-convnext-t-fpn-fp16-1x/blob/main/LICENSE.txt
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
