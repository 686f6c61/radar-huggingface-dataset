# dronefreak/bdd100k-syscv-retinanet-pvtv2-b2-fpn-3x

## Resumen

RetinaNet con backbone PVTv2-B2 y cuello FPN, entrenado sobre BDD100K para deteccion de objetos en escenas de conduccion. No es un modelo generativo ni un LLM: es un detector de un solo estadio (one-stage) con 33,6 millones de parametros, pensado para localizar y clasificar 10 clases de objetos viales (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) en imagenes de 1280 x 720.

El checkpoint procede del model zoo de SysCV (ETH Zurich) y lo publica el usuario `dronefreak` como espejo, ya que el host original `dl.cv.ethz.ch` esta caido y los pesos se recuperaron de la Wayback Machine (captura del 19 de febrero de 2025). El espejo anade un entorno fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10), un script `infer.py` para imagen, video y webcam, y verificacion de pesos por MD5.

Su relevancia es practica: ofrece una linea base reproducible y ligera para deteccion en escenas de conduccion, con pesos convertidos a safetensors y resultados declarados de 33,0 AP en validacion. Es util como referencia para comparar detectores en BDD100K y como componente en pipelines de vision para automocion, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaNet (one-stage, FPN) con backbone Pyramid Vision Transformer v2 (PVTv2-B2) |
| Parametros totales | 33.647.678 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase estan en ingles) |
| Licencia | BDD100K (uso educativo, de investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), config.json, original_config.py |

## Arquitectura y entrenamiento

RetinaNet es un detector one-stage que combina una red troncal con un Feature Pyramid Network y dos subredes en cabeza (clasificacion y regresion de cajas), utilizando focal loss para mitigar el desbalance entre anclas positivas y negativas. En este caso el backbone es PVTv2-B2, un transformer piramidal con atencion lineal y convoluciones depthwise que reduce el coste computacional frente a ViT clasicos manteniendo representaciones multiescala.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (el esquema "3x" de mmdetection), con AdamW, learning rate 0,0001, weight decay 0,0001, decaimiento en las epocas 24 y 33, batch de 32 (8 GPUs x 2) y aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializa con pesos de ImageNet (`pvt_v2_b2.pth`). En inferencia se aplica umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes RGB de escenas de conduccion, con 10 clases del dataset BDD100K.
- Localizacion mediante cajas delimitadoras con scores de confianza por clase.
- Procesamiento de imagen suelta, carpetas de imagenes, archivos de video y flujo de webcam a traves de `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un modelo de vision.
- No tiene capacidades multilingues ni de generacion de lenguaje.

## Casos de uso

- Deteccion de peatones y ciclistas en imagenes de trafico: el modelo localiza y clasifica estas clases con AP especifico (36,0 y 27,4 respectivamente), util para analisis de seguridad vial o sistemas de asistencia.
- Analisis de video de dashcam: `infer.py` acepta archivos de video y genera detecciones por fotograma, lo que permite auditar grabaciones de trayectos y contar objetos por clase.
- Etiquetado asistido y preanotacion de datasets: al ser un detector entrenado en BDD100K, sirve para generar cajas candidatas que un humano revisa, acelerando la creacion de nuevos conjuntos con dominio similar.
- Linea base de investigacion en deteccion: con 33,0 AP en validacion y pesos verificados por MD5, es una referencia reproducible para comparar nuevas arquitecturas sobre BDD100K.
- Prototipado en sistemas embebidos o de bajo coste: con 33,6 M de parametros y 0,07 s/imagen en una RTX 4070 SUPER, cabe en GPUs de consumo y permite iterar rapidamente.
- Monitorizacion de trafico en tiempo casi real: la inferencia a 0,07 s/imagen en GPU (unos 14 FPS) posibilita procesar flujos de camaras con requisitos moderados.
- Deteccion de senales y semaforos: las clases traffic sign (40,1 AP) y traffic light (25,4 AP) permiten construir modulos de interpretacion de senalizacion en entornos controlados.

## Benchmarks y rendimiento

Resultados declarados por SysCV y reproducidos en el espejo (Box AP en BDD100K, en porcentaje):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,0 | 58,9 | 31,3 | 15,0 | 38,4 | 55,4 |
| test | 32,6 | 56,9 | 31,8 | 15,7 | 38,3 | 50,8 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,0 |
| rider | 26,9 |
| car | 51,6 |
| truck | 45,7 |
| bus | 49,4 |
| train | 0,7 |
| motorcycle | 26,5 |
| bicycle | 27,4 |
| traffic light | 25,4 |
| traffic sign | 40,1 |

Rendimiento de inferencia medido en el espejo: 0,07 s/imagen en una RTX 4070 SUPER y 2,2 s/imagen en 8 hilos de CPU. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) por tratarse de un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision FP32 dado el tamano del modelo (33,6 M de parametros); el repo ocupa 1,0 GB.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8 compatible con el entorno fijado; probado en RTX 4070 SUPER. Funciona tambien en CPU.
- Cabe en GPUs de consumo: si, en tarjetas con al menos 2-4 GB de VRAM (GTX 1050 Ti o superiores en la practica).
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entornos `requirements-cu118.txt` y `requirements-cpu.txt`); no se publican variantes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,07 s/imagen en RTX 4070 SUPER (aproximadamente 14 FPS); 2,2 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RetinaNet PVTv2-B2-FPN 3x (este) | 33,6 M | 1280 x 720 | 33,0 AP val | BDD100K (uso no comercial) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) | Repo SysCV (host original caido) |
| Detectores basados en ResNet del zoo mmdetection | no disponible | no disponible | no disponible | Apache-2.0 | mmdetection model zoo |

No se dispone de datos comparativos verificados de otros detectores sobre BDD100K en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo detecta 10 clases de BDD100K; cualquier objeto fuera de ese conjunto no se reconoce.
- Rendimiento muy bajo en la clase train (0,7 AP), practicamente inutilizable para esa categoria.
- AP bajo en objetos pequenos (APs 15,0), lo que limita la deteccion de elementos lejanos o de tamano reducido.
- Entrenado exclusivamente con datos de BDD100K; puede degradarse en dominios distintos (otras geografias, condiciones meteorologicas extremas, camaras diferentes).
- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset.
- Riesgo de falsos positivos y negativos segun el umbral de score; el valor por defecto en `infer.py` (0,3) difiere del usado en evaluacion (0,05).
- El host original de SysCV esta caido; la procedencia de los pesos depende de una captura de Wayback Machine, aunque se verifica por MD5.
- No procesa texto ni mantiene conversaciones; no es adecuado para tareas de lenguaje, razonamiento o agentes.
- La config original hereda de un fichero ausente en el repo de SysCV, por lo que el espejo usa una variante equivalente; conviene validar la configuracion antes de reentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b2-fpn-3x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-pvtv2-b2-fpn-3x/blob/main/LICENSE.txt
- Repo SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_pvtv2-b2_fpn_3x_det_bdd100k.py
- Paper PVTv2: https://arxiv.org/abs/2106.13797
- Pesos ImageNet del backbone PVTv2-B2: https://github.com/whai362/PVT/releases/download/v2/pvt_v2_b2.pth
- Dataset BDD100K (referencia): https://bdd-data.berkeley.edu/
