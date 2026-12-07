# dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-1x

## Resumen

El modelo `bdd100k-syscv-faster-rcnn-hrnetv2p-w32-1x` es un detector de objetos de dos etapas (Faster R-CNN) con backbone HRNetV2p-W32 y cabecera HRFPN, entrenado sobre el conjunto de datos BDD100K para deteccion en escenas de conduccion. Lo publica el usuario `dronefreak` como espejo (mirror) del modelo original del zoo de modelos de SysCV (ETH Zurich), cuyo servidor de descargas `dl.cv.ethz.ch` esta fuera de linea; los pesos se recuperaron de la Wayback Machine (captura del 19 de febrero de 2025) y se verificaron por MD5 contra los originales.

El modelo resuelve la deteccion de 10 clases de objetos relevantes para conduccion autonoma (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico) sobre imagenes de 1280x720, el tamano nativo de BDD100K, sin reescalado. Su relevancia actual es doble: por un lado, proporciona un checkpoint reproducible y verificado de un modelo de referencia ampliamente citado en la literatura de deteccion en conduccion; por otro, demuestra una practica de preservacion de artefactos cientificos (pesos, configuracion, predicciones y entorno fijado) cuando la infraestructura original desaparece.

Tecnicamente es un modelo pequeno y ligero (46,98 millones de parametros, repositorio de 0,6 GB) que se ejecuta a 0,09 s por imagen en una RTX 4070 SUPER y a 2,0 s por imagen en 8 hilos de CPU, lo que lo hace apto para experimentation en hardware de consumo. No es un modelo de lenguaje ni un modelo generativo: es un detector puro de vision por computador, con licencia restringida a uso educativo, de investigacion y sin animo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone HRNetV2p-W32 y cabecera HRFPN |
| Parametros totales | 46.978.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro); la configuracion de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original) |
| Framework | mmdetection 2.28.2, mmcv-full 1.7.2, PyTorch 2.0.1, Python 3.10 |
| Resolucion de entrada | 1280x720 (RGB, media y desviacion estandar de ImageNet) |
| Clases detectadas | 10 (pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light, traffic sign) |
| Umbral de score por defecto | 0.3 (en `infer.py`); 0.05 en evaluacion; NMS IoU 0.5; maximo 100 cajas por imagen |
| Tamano del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

Faster R-CNN es un detector de dos etapas: una red de propuesta de regiones (RPN) genera candidatos y una cabecera de clasificacion y regresion refina cada propuesta. El backbone es HRNetV2p-W32, una red que mantiene representaciones de alta resolucion en paralelo a lo largo de todo el modelo y las fusiona mediante intercambios repetidos entre ramas, lo que preserva detalle espacial fino, critico para objetos pequenos en escenas de trafico. Sobre el backbone se anade una cabecera HRFPN (High-Resolution Feature Pyramid Network) que combina las multiples escalas de HRNet.

El entrenamiento se realizo sobre el split de entrenamiento de BDD100K (70.000 imagenes) durante 12 epocas (esquema 1x), con SGD de learning rate 0.02, weight decay 0.0001, batch de 32 (8 GPUs x 2 segun el README de SysCV) y decaimientos en las epocas 8 y 11. El backbone se inicializo con pesos de ImageNet (`open-mmlab://msra/hrnetv2_w32`). No se menciona RLHF, DPO ni tecnicas de alineacion, pues no aplican a un detector. La innovacion practica del repositorio es la reproducibilidad: entorno fijado, script `infer.py` para imagen, carpeta, video y webcam, salida en formato BDD100K y verificacion estricta de pesos y predicciones contra las de SysCV (698 cajas identicas en GPU, 697 de 698 en CPU).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion para 10 clases (peatones, riders, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico).
- Inferencia sobre imagenes sueltas, carpetas de imagenes, archivos de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K (JSON) con `--json`, ademas de visualizacion y ficheros de resultados.
- Ajuste del umbral de score (`--score-thr`, por defecto 0.3) y aplicacion de NMS con IoU 0.5.
- Ejecucion en GPU (CUDA 11.8) o en CPU (entorno `requirements-cpu.txt`), con resultados practicamente identicos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector puro, no un modelo generativo.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion de cajas.

## Casos de uso

- Deteccion de peatones y vehiculos en imagenes de trafico: el modelo identifica las 10 clases de BDD100K sobre imagenes de 1280x720 sin reescalado, lo que permite analizar escenas urbanas y de autopista con detalle espacial fino gracias al backbone HRNet.
- Analisis de video de dashcam: `infer.py` acepta archivos de video y procesa cada fotograma a 0,09 s en una RTX 4070 SUPER, suficiente para revision offline de grabaciones y extraccion de eventos (por ejemplo, presencia de peatones o semaforos).
- Prototipado de sistemas ADAS en investigacion: sirve como linea base reproducible para comparar nuevas arquitecturas de deteccion en conduccion, con pesos verificados por MD5 y predicciones de referencia de SysCV.
- Evaluacion de objetos pequenos: las metricas APs (15,8 en val) y el diseno de alta resolucion de HRNet lo hacen util para estudiar el rendimiento en peatones y senales de trafico lejanos.
- Demostraciones en vivo con webcam: el modo `infer.py 0 --show` permite visualizar detecciones en tiempo real en hardware de consumo, util para docencia y demostraciones.
- Preservacion y auditoria de artefactos cientificos: el repositorio incluye configuracion original, predicciones de validacion y pesos archivados, lo que permite reproducir resultados de un modelo cuyo host original esta caido.
- Deteccion en escenas nocturnas y diurnas: el banner de demostracion muestra detecciones sobre clips de validacion de dia y de noche, lo que permite estudiar la robustez del detector ante cambios de iluminacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de score de SysCV; metrica no verificada de forma independiente en el model-index):

| Metrica | Valor (val) | Valor (test) |
|---|---|---|
| Box AP | 32,8 | 31,8 |
| AP50 | 58,2 | 55,3 |
| AP75 | 31,3 | 31,4 |
| APs (objetos pequenos) | 15,8 | 16,6 |
| APm (objetos medianos) | 37,5 | 38,3 |
| APl (objetos grandes) | 53,8 | 49,1 |

AP por clase en validacion:

| Clase | AP |
|---|---|
| pedestrian | 36,2 |
| rider | 26,9 |
| car | 52,6 |
| truck | 47,0 |
| bus | 48,6 |
| train | 0,0 |
| motorcycle | 25,1 |
| bicycle | 25,8 |
| traffic light | 26,0 |
| traffic sign | 40,1 |

Rendimiento de inferencia medido por el autor: 0,09 s por imagen en una RTX 4070 SUPER (TF32 desactivado) y 2,0 s por imagen en 8 hilos de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 46,98 millones de parametros y pesos en FP32 el checkpoint ocupa aproximadamente 0,19 GB, por lo que la VRAM necesaria para inferencia es modesta (del orden de 1-2 GB incluyendo activaciones a 1280x720).
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 y al menos 4 GB de VRAM deberia ser suficiente. No se han publicado pruebas en A100 o H100.
- Cabe en GPU de consumo: si, incluidas gamas medias y bajas con suficiente VRAM; tambien funciona en CPU (2,0 s por imagen en 8 hilos).
- Opciones de despliegue: el repositorio esta disenado para mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1, mediante el script `infer.py` (imagen, carpeta, video, webcam). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: 0,09 s por imagen en RTX 4070 SUPER (aproximadamente 11 imagenes por segundo) y 2,0 s por imagen en CPU con 8 hilos.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros detectores sobre BDD100K con los que comparar de forma rigurosa. Como referencia cualitativa, el propio zoo de SysCV incluye otros detectores (por ejemplo, variantes de Faster R-CNN con distintos backbones y configuraciones) entrenados sobre el mismo conjunto, pero no se aportan sus metricas en esta ficha.

| Modelo | Parametros | Contexto/entrada | Box AP (val BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN HRNetV2p-W32 1x) | 46,98 M | 1280x720 | 32,8 | bdd100k (uso educativo/investigacion) | Hugging Face (espejo verificado) |
| Otros detectores del zoo SysCV | no disponible | no disponible | no disponible | Apache-2.0 (config) | host original caido; no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro; no se permite el uso comercial sin autorizacion adicional.
- El modelo detecta exclusivamente las 10 clases de BDD100K; no reconoce otras categorias de objetos ni tareas como segmentacion o estimacion de profundidad.
- El rendimiento en la clase `train` es 0,0 de AP en validacion, lo que indica que el modelo practicamente no detecta trenes; no debe usarse para esa clase en produccion.
- APs de 15,8 en validacion refleja un rendimiento limitado en objetos pequenos, relevante para peatones o senales lejanos.
- El umbral de score por defecto (0,3) y el maximo de 100 cajas por imagen pueden omitir detecciones en escenas muy densas.
- El modelo esta entrenado sobre BDD100K (escenas de conduccion en entornos predominantemente estadounidenses); su generalizacion a otras geografias, condiciones meteorologicas extremas o camaras no esta documentada.
- No se han publicado evaluaciones de sesgo demografico ni de robustez ante condiciones adversas en la informacion disponible.
- La verificacion de pesos y predicciones la realiza el propio autor del espejo; el model-index marca la metrica como no verificada de forma independiente.
- El repositorio depende de versiones antiguas de mmdetection (2.x) y PyTorch 2.0.1, lo que puede complicar su integracion en entornos modernos.
- El host original de SysCV (`dl.cv.ethz.ch`) esta fuera de linea; la disponibilidad a largo plazo depende del espejo en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-1x
- Repositorio de modelos de SysCV (BDD100K): https://github.com/SysCV/bdd100k-models/tree/main/det
- Configuracion original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_hrnetv2p_w32_1x_det_bdd100k.py
- Paper de HRNet (Deep High-Resolution Representation Learning for Visual Recognition): https://arxiv.org/abs/1908.07919
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-hrnetv2p-w32-1x/blob/main/LICENSE.txt
