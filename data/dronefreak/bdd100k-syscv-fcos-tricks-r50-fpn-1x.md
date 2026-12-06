# dronefreak/bdd100k-syscv-fcos-tricks-r50-fpn-1x

## Resumen

El modelo `dronefreak/bdd100k-syscv-fcos-tricks-r50-fpn-1x` es un detector de objetos de una etapa basado en FCOS (Fully Convolutional One-Stage Object Detection) con backbone ResNet-50 y cuello FPN, entrenado sobre el conjunto de datos BDD100K para 10 clases de escenas de conduccion. Lo publica el usuario dronefreak como espejo (mirror) del modelo original del zoo de modelos de SysCV (ETH Zurich), ya que el host oficial `dl.cv.ethz.ch` esta fuera de servicio y los pesos se recuperaron de la Wayback Machine (captura de 2025-02-19).

El modelo resuelve deteccion de objetos en imagenes de trafico urbano y autopista: peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico. Es relevante para investigadores y desarrolladores que necesitan reproducir los resultados del benchmark BDD100K sin depender de infraestructura caida, con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script `infer.py` listo para imagen, video o webcam.

Tecnicamente es un detector denso ancla-libre de 32,2 millones de parametros, con entrada nativa de 1280x720 (sin reescalado) y un unico checkpoint de 0,4 GB en formato safetensors. No es un modelo de lenguaje: no tiene contexto de tokens ni capacidades generativas; su "contexto" es la resolucion de imagen de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCOS (one-stage, anchor-free) con backbone ResNet-50 y FPN |
| Parametros totales | 32.189.135 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 1280 x 720 (resolucion nativa BDD100K, sin resize) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; no procesa texto) |
| Licencia | bdd100k (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, mismos tensores que el `.pth` original), mas `config.json` y `original_config.py` |
| Libreria / framework | mmdetection (mmcv-full 1.7.2, mmdetection 2.28.2, torch 2.0.1, Python 3.10) |
| Dataset de entrenamiento | BDD100K train (70k imagenes), 10 clases |
| Entrada | RGB, 1280 x 720, normalizacion media/std de ImageNet |
| Post-proceso | umbral de score 0.05, NMS con IoU 0.6, maximo 100 cajas por imagen |
| Tamano del repo | 0,4 GB |
| Descargas | 73 |

## Arquitectura y entrenamiento

FCOS es un detector de una etapa totalmente convolucional que elimina las anclas (anchor-free): predice directamente las distancias a los bordes de la caja para cada localizacion del mapa de caracteristicas, con una rama de centerness que pondera la calidad de las predicciones. El backbone es ResNet-50 inicializado con pesos ImageNet (`open-mmlab://detectron2/resnet50_caffe`) y el cuello es un FPN que combina niveles P3-P7 para detectar objetos de distintos tamanos. La variante "tricks" incorpora las mejoras del entrenamiento 1x de FCOS (GN en las cabezas, centerness con estandarizacion, etc.).

El entrenamiento se realizo sobre las 70k imagenes de BDD100K train durante 12 epochs (protocolo 1x), con SGD de learning rate 0.01, weight decay 0.0001, decaimiento en los epochs 8 y 11, y batch de 32 (8 GPUs x 4, segun el README de SysCV). La entrada se mantiene a la resolucion nativa de 1280x720 sin reescalado, lo que preserva la relacion de aspecto original de las camaras de conduccion. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa; es un modelo puramente supervisado de deteccion.

La verificacion del espejo es solida: el MD5 de los pesos (`e189011dbee8695c57b0ddf213ade348`) coincide con el fichero MD5 de SysCV y la carga estricta en la config de SysCV funciona. Sin embargo, las predicciones de SysCV para este modelo no se archivaron, por lo que no se pudo verificar caja por caja.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, fichero de video y webcam (via `infer.py`).
- Salida en formato BDD100K (JSON) ademas de visualizacion con cajas y scores.
- Deteccion a distintas escalas gracias al FPN (objetos pequenos, medianos y grandes).
- Funcionamiento en CPU y en GPU NVIDIA (entornos `requirements-cpu.txt` y `requirements-cu118.txt`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking; no es un modelo multimodal generativo.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como referencia exacta del resultado de FCOS R50-FPN en BDD100K val (26,6 AP) para comparar nuevos detectores bajo el mismo protocolo de evaluacion y la misma config.
- Baseline para investigacion en conduccion autonoma: punto de partida para fine-tuning sobre subconjuntos de BDD100K (por ejemplo, solo peatones y vehiculos) o para ablaciones de backbone y cuello.
- Deteccion de peatones y ciclistas en video de trafico: el modelo procesa directamente ficheros de video con `infer.py drive.mov`, util para analisis de seguridad vial en grabaciones de camara de salpicadero.
- Etiquetado asistido (pre-labeling): generar cajas candidatas en formato BDD100K JSON sobre imagenes nuevas y revisarlas manualmente, reduciendo el coste de anotacion en proyectos de vision para automocion.
- Prototipado de sistemas ADAS en CPU: con solo 32M de parametros y 0,4 GB de pesos, se puede ejecutar en un portatil sin GPU para validar pipelines de deteccion antes de escalar a modelos mayores.
- Analisis de escenas nocturnas y diurnas: el espejo incluye una demo con dos clips de validacion (dia y noche) que permite evaluar el comportamiento del detector en condiciones de iluminacion distintas.
- Docencia y cursos de vision por computador: ejemplo completo de un detector one-stage con mmdetection, entorno reproducible y pesos verificados por MD5.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV; no verificados caja por caja):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 26,6 | 49,0 | 24,9 | 11,5 | 31,9 | 44,8 |
| test | 24,8 | 45,1 | 23,2 | 11,4 | 31,3 | 39,2 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 30,0 |
| rider | 17,8 |
| car | 49,4 |
| truck | 38,6 |
| bus | 36,3 |
| train | 0,0 |
| motorcycle | 15,0 |
| bicycle | 17,0 |
| traffic light | 25,2 |
| traffic sign | 36,7 |

El valor de mAP declarado en el model-index es 26,59 (Box AP en validacion). No se han publicado resultados de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 32,2M de parametros en fp32 los pesos ocupan aproximadamente 129 MB, por lo que la VRAM necesaria es modesta (del orden de 1-2 GB incluyendo activaciones a 1280x720, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA 11.8; el modelo es ligero y no requiere A100 ni H100. Una RTX 4090 o RTX 3090 lo ejecuta con holgura.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 2060 o superiores; tambien funciona en CPU con `requirements-cpu.txt`.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (unico stack documentado); el script `infer.py` cubre imagen, video y webcam. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no medidos por el autor ("speed not measured").

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | AP BDD100K val | Licencia |
|---|---|---|---|---|---|
| FCOS R50-FPN tricks 1x (este) | FCOS anchor-free + FPN | 32,2M | 1280x720 | 26,6 | bdd100k |
| Otros detectores del zoo SysCV (Faster R-CNN, RetinaNet, etc.) | two-stage / one-stage con anclas | no disponible | no disponible | no disponible | Apache-2.0 (config) / bdd100k |
| Detectores genericos COCO (p. ej. FCOS R50 COCO) | FCOS | ~32M | 1333x800 | no evaluado en BDD100K | Apache-2.0 |

No se dispone en la informacion proporcionada de resultados numericos de otros detectores sobre BDD100K val para una comparacion directa; los demas modelos del zoo de SysCV existen pero sus cifras no se incluyen en esta ficha.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro. El uso comercial requiere revisar los terminos del dataset y del modelo; la config de SysCV es Apache-2.0 pero los pesos derivan de datos BDD100K.
- Clase `train` con AP 0,0 en validacion: el modelo practicamente no detecta trenes, probablemente por su baja frecuencia en el dataset.
- Rendimiento bajo en clases minoritarias: rider (17,8), motorcycle (15,0) y bicycle (17,0) quedan muy por debajo de car (49,4), lo que limita su uso en aplicaciones centradas en usuarios vulnerables de la via.
- Objetos pequenos: APs de 11,5 en validacion, bajo en comparacion con APm (31,9) y APl (44,8).
- Riesgo de falsos negativos y positivos en condiciones adversas (noche, lluvia, deslumbramiento); la demo solo cubre dos clips y no constituye una evaluacion sistematica.
- Pesos recuperados de la Wayback Machine: aunque el MD5 coincide con el de SysCV, las predicciones originales no se archivaron y no se verificaron caja por caja.
- Entorno fijado y antiguo (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10): dificil de integrar en stacks modernos y sin soporte para mmdetection 3.x.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades generativas ni de razonamiento, y no admite tool calling ni agentes.
- Sin datos de latencia ni throughput publicados, lo que impide garantizar requisitos de tiempo real en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-tricks-r50-fpn-1x
- Repositorio SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/fcos_tricks_r50_fpn_1x_det_bdd100k.py
- Paper FCOS (ICCV 2019): https://arxiv.org/abs/1904.01355
- Paper BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Dataset BDD100K (espejo en HF): https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-fcos-tricks-r50-fpn-1x/blob/main/LICENSE.txt
