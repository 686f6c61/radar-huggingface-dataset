# dronefreak/bdd100k-detectron2-retinanet-r50-fpn-1x

## Resumen

Este repositorio es un espejo verificado del baseline oficial de deteccion de objetos RetinaNet R50-FPN 1x entrenado sobre BDD100K, publicado originalmente en 2020 en el servidor de Berkeley sin documentacion asociada. El autor del espejo, dronefreak, ha reconstruido la configuracion a partir del model zoo de detectron2, la ha validado contra los pesos y ha empaquetado el checkpoint con un entorno fijado y un script de inferencia (`infer.py`). No es un modelo de lenguaje: es un detector de objetos convolucional de una sola etapa para escenas de conduccion.

El modelo resuelve la deteccion de 10 clases de objetos relevantes para conduccion autonoma (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) sobre imagenes de dashcam. Su relevancia actual es fundamentalmente practica: sirve como referencia reproducible y como punto de partida para experimentos de deteccion en BDD100K con detectron2, y su espejo elimina la friccion de recuperar un checkpoint de 2020 desde un servidor que ya no esta documentado.

La arquitectura es RetinaNet con backbone ResNet-50 y FPN, con focal loss, y un total de 36.569.848 parametros segun los safetensors. El checkpoint ocupa 0,9 GB en el repositorio y esta pensado para inferencia sobre imagen, video o webcam.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet, ResNet-50 + FPN, focal loss |
| Parametros totales | 36.569.848 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (tambien `.pth` en `original/`) |

## Arquitectura y entrenamiento

RetinaNet es un detector de una sola etapa que combina un backbone ResNet-50 con una Feature Pyramid Network (FPN) y cabezas de clasificacion y regresion ancladas, entrenado con focal loss para mitigar el desbalance entre anclas positivas y negativas. La configuracion corresponde a `COCO-Detection/retinanet_R_50_FPN_1x.yaml` del model zoo de detectron2, adaptada a 10 clases. La entrada se redimensiona con lado corto a 800 y lado largo maximo 1333 (una imagen 1280x720 pasa a 1333x750), en orden de canales BGR con media [103.53, 116.28, 123.675] y desviacion [1.0, 1.0, 1.0].

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 52.500 iteraciones con SGD, learning rate 0.01, momentum 0.9, weight decay 0.0001, pasos de decaimiento en 36.000 y 48.000 iteraciones y 1.000 de warm-up, datos recuperados del estado del optimizador y del scheduler del checkpoint. El batch size no esta almacenado, pero se estima en 12 epocas con el valor por defecto de detectron2 (16). La inicializacion del backbone no esta registrada, aunque las estadisticas de pixeles almacenadas coinciden con los pesos MSRA ImageNet ResNet-50 de detectron2 (estilo Caffe). En test se aplica umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

El espejo anade una verificacion tecnica notable: comparando con las predicciones de test de los autores, 1.932 de 1.988 cajas coinciden a IoU >= 0.5 (1.989 en la reproduccion), con scores dentro de 0.4; la discrepancia se atribuye a que la exportacion original resta 1 px a `x2` e `y2` y usa nombres de clase de mmdetection en orden incorrecto (senales de trafico como "train", camiones como "bus"). El SHA-256 de los pesos es `303595e5444cb76adac1debffc26f768ae96892e5fdf1c547ba66946c85513c5`.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con 10 clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Inferencia sobre imagen individual, carpeta de imagenes, archivo de video y webcam (modo `--show`).
- Exportacion de resultados en formato BDD100K mediante `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3).
- Salida de cajas con clase, score y coordenadas, apta para pipelines de post-procesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- Rendimiento medido: 0,04 s/imagen en una RTX 4070 SUPER y 1,3 s/imagen en CPU con 8 hilos.

## Casos de uso

- Reproduccion de baselines academicos: sirve como referencia exacta para comparar nuevos detectores entrenados sobre BDD100K, ya que incluye las predicciones y metricas originales de los autores en `original/` y un entorno fijado que evita desviaciones por versiones.
- Prototipado de sistemas ADAS: permite detectar peatones, vehiculos y senales en video de dashcam con un script listo para usar, adecuado para validar la viabilidad de un pipeline antes de invertir en un modelo mas grande.
- Etiquetado asistido (pre-anotacion): las detecciones con umbral bajo (0.05 en test) pueden volcarse a JSON en formato BDD100K y revisarse manualmente, acelerando la creacion de nuevos conjuntos de datos de conduccion.
- Analisis de escenas urbanas y de trafico: conteo de vehiculos, peatones y senales por fotograma para estudios de movilidad o auditorias de infraestructura viaria a partir de video.
- Educacion y docencia en vision por computador: el repositorio incluye configuracion, pesos en safetensors e `infer.py`, lo que facilita explicar RetinaNet, FPN y focal loss con un caso real y verificable.
- Integracion en sistemas embebidos o de bajo coste: con 36,5 M de parametros y 0,04 s/imagen en GPU consumer, es viable en estaciones de trabajo con RTX 40 o en CPU para procesamiento por lotes no critico en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por los autores sobre el split de validacion de BDD100K (Box AP, %):

| Metrica | Valor |
|---|---|
| AP (mAP@50:95) | 28,5 |
| AP50 | 52,7 |
| AP75 | 26,4 |
| APs (objetos pequenos) | 10,9 |
| APm (objetos medianos) | 35,0 |
| APl (objetos grandes) | 50,6 |

AP por clase (%):

| Clase | AP |
|---|---|
| person | 29,5 |
| rider | 21,7 |
| car | 47,8 |
| bus | 44,6 |
| truck | 42,6 |
| bike | 22,6 |
| motor | 20,3 |
| traffic light | 21,3 |
| traffic sign | 34,9 |
| train | 0,0 |

Los resultados estan marcados como no verificados en el model-index (`verified: false`); proceden del fichero `original/bdd100k-detectron2-retinanet_r50_fpn-1x-eval.json` del autor original.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,9 GB y el modelo tiene 36,5 M de parametros; en FP32 la inferencia cabe holgadamente en 2-4 GB de VRAM, aunque no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA 11.3, incluidas RTX 30 y RTX 40 (el autor confirma que la build de CUDA 11.3 funciona hasta RTX 40). Una RTX 4070 SUPER procesa 0,04 s/imagen.
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA moderna; tambien hay entorno CPU (`env/requirements-cpu.txt`) con 1,3 s/imagen en 8 hilos.
- Opciones de despliegue: detectron2 0.6 con torch 1.10 y Python 3.9 (stack fijado por el autor); `infer.py` para imagen, video y webcam. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,04 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 1,3 s/imagen en CPU con 8 hilos, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | AP (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RetinaNet R50-FPN 1x) | 36,5 M | BDD100K | 28,5 | BDD100K (solo investigacion) | Hugging Face (espejo) |
| RetinaNet R50-FPN 1x COCO (detectron2) | ~36 M | COCO | no disponible en esta ficha | Apache 2.0 (detectron2) | model zoo de detectron2 |
| Otros baselines BDD100K de 2020 | no disponible | BDD100K | no disponible | BDD100K | servidor de Berkeley (sin documentar) |

No se dispone de datos verificados de otros detectores comparables sobre BDD100K en la informacion proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del checkpoint.
- El checkpoint original no incluia configuracion, nombres de clase ni versiones; la config se reconstruyo y valido, pero pequenas discrepancias con las predicciones originales persisten (1.932 de 1.988 cajas coinciden a IoU >= 0.5, no el 100 %).
- La clase `train` obtiene AP 0.0 en validacion, por lo que el modelo no es fiable para esa categoria.
- Rendimiento bajo en objetos pequenos (APs 10,9), lo que limita su uso en escenas con objetos lejanos o de baja resolucion.
- Entrenado exclusivamente con datos de BDD100K (escenas de conduccion en entornos predominantemente estadounidenses); puede generalizar mal a otras geografias, condiciones de iluminacion extremas o dominios visuales distintos.
- Riesgo de falsos positivos y negativos en condiciones nocturnas o de baja visibilidad, aunque el autor incluye una demo con clips de dia y de noche.
- El stack de dependencias esta fijado a versiones antiguas (Python 3.9, torch 1.10, detectron2 0.6, CUDA 11.3); versiones mas recientes de Pillow o numpy rompen la compatibilidad.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional o agentico queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-detectron2-retinanet-r50-fpn-1x
- Licencia: https://huggingface.co/dronefreak/bdd100k-detectron2-retinanet-r50-fpn-1x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper BDD100K (Yu et al.): no disponible en la informacion proporcionada
- Model zoo de detectron2 (configuracion de referencia): no disponible en la informacion proporcionada
- Servidor original de Berkeley (checkpoint de 2020): http://128.32.162.150/bdd100k/models/deprecated/detection/
