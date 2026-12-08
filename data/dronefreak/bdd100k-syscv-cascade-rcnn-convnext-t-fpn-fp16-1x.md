# dronefreak/bdd100k-syscv-cascade-rcnn-convnext-t-fpn-fp16-1x

## Resumen

Cascade R-CNN ConvNeXt-T-FPN es un detector de objetos de dos etapas entrenado sobre el conjunto de datos BDD100K para la deteccion de diez clases de escenas de conduccion (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). El modelo procede del zoo de modelos de SysCV (ETH Zurich) y esta empaquetado por el usuario dronefreak como espejo reproducible, ya que el host original `dl.cv.ethz.ch` esta fuera de servicio y los pesos se recuperaron desde la Wayback Machine (captura del 19 de febrero de 2025).

Tecnicamente se trata de una arquitectura de deteccion clasica de dos etapas: una cabeza Cascade R-CNN sobre un backbone ConvNeXt-Tiny con cuello FPN, entrenada en precision FP16 durante 12 epocas (esquema 1x) sobre las 70.000 imagenes de entrenamiento de BDD100K. El checkpoint contiene 72.878.556 parametros y se distribuye en formato safetensors junto con la configuracion de mmdetection fijada.

Su relevancia actual es doble: por un lado, ofrece un punto de referencia solido y reproducible para deteccion en escenas de conduccion con una licencia academica clara; por otro, el empaquetado incluye un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y un script `infer.py` que permite ejecutar inferencia sobre imagenes, video y webcam sin tener que reconstruir el stack original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN de dos etapas con backbone ConvNeXt-Tiny y cuello FPN |
| Parametros totales | 72.878.556 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 en el checkpoint original; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de deteccion en dos etapas de Cascade R-CNN, con tres cabezas de clasificacion y regresion en cascada con umbrales de IoU crecientes, sobre un backbone ConvNeXt-Tiny inicializado con pesos de ImageNet. El cuello FPN agrega las caracteristicas multiescala del backbone para detectar objetos de tamanos muy distintos, algo critico en escenas de trafico donde conviven coches lejanos y autobuses en primer plano. La entrada es la resolucion nativa de BDD100K, 1280 x 720, sin reescalado, con normalizacion ImageNet.

El entrenamiento se realizo sobre las 70.000 imagenes de train de BDD100K durante 12 epocas (esquema 1x), con optimizador AdamW, learning rate 0.0001, weight decay 0.05, decaimiento en las epocas 9 y 11, batch de 32 (8 GPUs x 4) y precision FP16. La inferencia usa umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen. El autor del espejo verifico la integridad de los pesos mediante MD5 (`ad1b0baadc188b73fa7b20517dd10e24`) y comprobo que las predicciones sobre 20 imagenes de validacion coinciden con las de SysCV (755 de 755 cajas coinciden a IoU >= 0.5, aunque solo 98 son identicas bit a bit, con diferencias de score por debajo de 0.06).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con diez clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Deteccion multiescala gracias al cuello FPN, con rendimiento declarado en objetos pequenos (APs 16.7), medianos (APm 39.7) y grandes (APl 59.5).
- Inferencia sobre imagen suelta, carpeta de imagenes, fichero de video y webcam mediante `infer.py`.
- Exportacion de resultados en formato BDD100K mediante `--json`.
- Ajuste del umbral de score por linea de comandos (`--score-thr`, por defecto 0.3).
- Ejecucion en CPU y en GPU (entornos CUDA 11.8 y CPU separados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Analisis offline de grabaciones de trafico: procesar videos de dashcam con `infer.py drive.mov` para extraer detecciones por fotograma en formato BDD100K y alimentar pipelines de analitica de trafico o auditoria de escenas.
- Etiquetado asistido y preanotacion: usar el modelo como generador de cajas candidatas sobre nuevos conjuntos de imagenes de conduccion, reduciendo el esfuerzo de anotacion manual antes de la revision humana.
- Benchmark de referencia para investigacion en deteccion: al ser un checkpoint del zoo de SysCV con configuracion fijada y resultados reproducibles, sirve como linea base para comparar nuevos detectores sobre BDD100K val y test.
- Prototipado de sistemas ADAS en laboratorio: validar rapidamente la deteccion de peatones, vehiculos y senales en secuencias de video antes de invertir en modelos mas grandes o en datos propios.
- Demostraciones y docencia: el entorno fijado y el script de inferencia permiten montar una demo funcional sobre webcam o video en pocos minutos, util para clases y talleres de vision por computador.
- Monitorizacion de aforo vehicular en grabaciones: contar coches, autobuses y camiones por fotograma en videos de trafico urbano o interurbano para estudios de movilidad.
- Verificacion de pipelines de despliegue: comparar las predicciones del espejo con las de SysCV (como hizo el autor) para validar que una instalacion de mmdetection 2.x reproduce correctamente los resultados de referencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun los ficheros de score de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 35.5 | 60.8 | 34.7 | 16.7 | 39.7 | 59.5 |
| test | 34.0 | 57.4 | 34.2 | 17.1 | 40.4 | 52.8 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 38.4 |
| rider | 29.3 |
| car | 54.1 |
| truck | 49.1 |
| bus | 51.8 |
| train | 7.2 |
| motorcycle | 27.8 |
| bicycle | 28.2 |
| traffic light | 27.0 |
| traffic sign | 42.2 |

Rendimiento de inferencia declarado: 0.08 s/imagen en una RTX 4070 SUPER y 2.6 s/imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1.4 GB en el repositorio (FP16); con el grafo de mmdetection y la entrada a 1280 x 720, la inferencia cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA 11.8; el autor verifico en una RTX 4070 SUPER. Para lotes grandes o entrenamiento, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, 4060, 4070, 4090, etc.).
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y mmcls 0.25.0 sobre Python 3.10 y torch 2.0.1; el repositorio incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`. Tambien es posible cargar los pesos con `torch.load(weights_only=True)` en un stack compatible.
- Latencia y throughput: 0.08 s/imagen en RTX 4070 SUPER (unos 12.5 FPS en inferencia individual); 2.6 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP val BDD100K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN ConvNeXt-T-FPN (este) | 72,9 M | 1280 x 720 | 35.5 | BDD100K (uso no comercial) | Hugging Face (espejo) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | BDD100K / Apache-2.0 segun config | Repositorio GitHub de SysCV |
| Detectores genericos COCO (p. ej. YOLO, Faster R-CNN) | variable | variable | no evaluado en BDD100K | variable | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas concretas en la informacion proporcionada; la comparacion cuantitativa con otros detectores del mismo zoo requeriria consultar los resultados publicados por SysCV, que no se incluyen aqui.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del fichero `LICENSE.txt`.
- El rendimiento en la clase train es muy bajo (AP 7.2), lo que refleja el escaso numero de instancias de esa clase en BDD100K; no es fiable para detectar trenes.
- Las clases de objeto pequeno (traffic light 27.0, motorcycle 27.8, bicycle 28.2) tienen AP limitado; en escenas nocturnas o con oclusion el rendimiento puede degradarse.
- El modelo esta entrenado exclusivamente sobre BDD100K; generaliza peor a dominios distintos (camaras, paises, condiciones meteorologicas no representadas).
- El host original de SysCV (`dl.cv.ethz.ch`) esta fuera de servicio; este espejo depende de una captura de la Wayback Machine, aunque el autor verifico el MD5 frente al fichero original.
- Las predicciones del espejo no son identicas bit a bit a las de SysCV (98 de 755 cajas identicas, diferencias de score menores de 0.06); la causa es desconocida segun el autor.
- No procesa lenguaje ni audio; no dispone de tool calling ni capacidades de agente.
- El stack de dependencias esta fijado a versiones antiguas (mmdetection 2.x, torch 2.0.1), lo que puede complicar la integracion en entornos modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-t-fpn-fp16-1x
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-t-fpn-fp16-1x/blob/main/LICENSE.txt
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_convnext-t_fpn_fp16_1x_det_bdd100k.py
- Repositorio del zoo de modelos SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Paper de ConvNeXt: https://arxiv.org/abs/2201.03545
- Pesos ImageNet de ConvNeXt-Tiny: https://download.openmmlab.com/mmclassification/v0/convnext/downstream/convnext-tiny_3rdparty_32xb128-noema_in1k_20220301-795e9634.pth
