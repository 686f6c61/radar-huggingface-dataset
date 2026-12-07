# dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-dconv-3x

## Resumen

Faster R-CNN R101-FPN DCN 3x sobre BDD100K es un detector de objetos de dos etapas especializado en escenas de conduccion, publicado como espejo del zoo de modelos de SysCV (ETH Zurich) en Hugging Face bajo el identificador `dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-dconv-3x`. El checkpoint original de SysCV ya no es accesible porque su host `dl.cv.ethz.ch` esta fuera de linea, y este repositorio recupera los pesos desde una captura de Wayback Machine del 19 de febrero de 2025, junto con la configuracion y los resultados del repositorio GitHub de SysCV.

El modelo emplea una arquitectura Faster R-CNN con backbone ResNet-101, cuello FPN y convoluciones deformables v2 (DCNv2), entrenado sobre las 70.000 imagenes de entrenamiento de BDD100K para 10 clases de trafico. No es un modelo de lenguaje: es un detector puro de vision por computador con 61,8 millones de parametros y una unica tarea, la deteccion de cajas delimitadoras en imagenes de conduccion a resolucion nativa 1280x720.

Su relevancia actual es practica: proporciona un baseline reproducible y verificado del zoo de SysCV para experimentos de deteccion en conduccion autonoma, con un pipeline de inferencia fijado (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y comprobaciones de integridad de pesos y predicciones frente a las originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN de dos etapas con backbone ResNet-101, FPN y convoluciones deformables v2 (DCNv2) |
| Parametros totales | 61.777.950 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 1280x720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje); las etiquetas de clase estan en ingles |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro); la config de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente tensor a tensor al `.pth` original; incluye `config.py` y `config.json` de mmdetection |
| Tarea | object-detection (deteccion de objetos en imagenes) |
| Libreria | mmdetection 2.28.2 |
| Clases | 10 clases de BDD100K (trafico) |
| Resolucion de entrada | 1280x720, tamano nativo de BDD100K, sin redimensionado |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un Faster R-CNN clasico de dos etapas: una red troncal ResNet-101 inicializada con pesos de ImageNet (`torchvision://resnet101`) extrae caracteristicas, un cuello FPN las combina a varias escalas y las convoluciones deformables v2 (DCNv2, CVPR 2019) sustituyen parte de las convoluciones estandar para adaptar los campos receptivos a las deformaciones geometricas de los objetos en escena de conduccion. Sobre esas caracteristicas opera la RPN y, despues, la cabeza de clasificacion y regresion de cajas.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con SGD de tasa de aprendizaje 0,04, weight decay 0,0001, decaimientos en las epocas 24 y 33 y batch de 32 (8 GPUs x 4, segun el README de SysCV). Se aplica entrenamiento multi-escala con 6 escalas entre (1280, 600) y (1280, 720). En inferencia se usa umbral de score 0,05, NMS con IoU 0,5 y un maximo de 100 cajas por imagen. El autor verifica que los pesos cargan estrictamente en la config de SysCV (MD5 `ca8aabd4df7c30a5f9fe824f329354a2`) y que las predicciones coinciden con las de referencia en 20 imagenes de validacion (662 cajas y scores identicos, tanto en GPU como en CPU).

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion: coches, peatones, senales de trafico, semaforos y el resto de las 10 clases de BDD100K.
- Inferencia sobre imagen suelta, carpeta de imagenes, video (`drive.mov`) y webcam (`infer.py 0 --show`), segun el script incluido.
- Exportacion de resultados en formato BDD100K mediante `--json out.json`.
- Umbral de score configurable (`--score-thr`, por defecto 0,3).
- Ejecucion en GPU (CUDA 11.8) y en CPU (entorno `requirements-cpu.txt`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision-lenguaje ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Baseline reproducible para investigacion en deteccion sobre BDD100K: sirve como referencia de comparacion para nuevos detectores, gracias a que las predicciones coinciden exactamente con las del zoo de SysCV y a la configuracion fijada.
- Prototipado de sistemas ADAS: el modelo detecta peatones, vehiculos y senales en imagenes nativas 1280x720, lo que permite construir alertas de colision o de senalizacion en un entorno de laboratorio.
- Analisis offline de video de trafico: `infer.py` acepta un archivo de video y genera detecciones por fotograma, util para auditar grabaciones de flotas o estudiar la densidad de trafico.
- Etiquetado asistido (pre-anotacion): las detecciones con umbral bajo (0,05 en test) pueden servir como propuestas iniciales para anotadores humanos en nuevos datasets de conduccion.
- Demos y validacion de pipelines de mmdetection 2.x: el repositorio incluye un entorno fijado que funciona con configs de mmdetection 2.x, util para verificar instalaciones o migraciones de version.
- Deteccion en tiempo real sobre webcam en pruebas de laboratorio: con 0,08 s/imagen en una RTX 4070 SUPER, el modelo permite experimentar con captura en directo a unos 12 FPS en esa GPU.
- Investigacion sobre convoluciones deformables: al ser un checkpoint DCNv2 entrenado y verificado, permite estudiar el efecto de las deformables frente a variantes estandar con la misma configuracion.

## Benchmarks y rendimiento

Resultados declarados por el autor (Box AP en BDD100K, segun SysCV; no verificados de forma independiente):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 33,1 | no disponible | no disponible | no disponible | no disponible | no disponible |
| test | 32,4 | 56,1 | 32,3 | 16,4 | 38,7 | 50,1 |

Mediciones de inferencia documentadas por el autor: 0,08 s/imagen en una RTX 4070 SUPER y 4,6 s/imagen en CPU con 8 hilos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (61,8 M de parametros) y la resolucion de entrada 1280x720, cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: el autor verifica el funcionamiento en una RTX 4070 SUPER con CUDA 11.8; cualquier GPU NVIDIA con al menos 8 GB de VRAM es un punto de partida razonable, aunque el dato exacto no esta publicado.
- Cabe en GPU de consumo: si, segun la verificacion del autor en RTX 4070 SUPER.
- Opciones de despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2 y PyTorch 2.0.1 (entorno fijado en `env/requirements-cu118.txt` y `env/requirements-cpu.txt`); no se documentan exportaciones a TensorRT, ONNX ni despliegue con vLLM, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: 0,08 s/imagen en RTX 4070 SUPER (aproximadamente 12,5 imagenes/s); 4,6 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Faster R-CNN R101-FPN DCN 3x, BDD100K) | 61,8 M | imagen 1280x720 | AP val 33,1; AP test 32,4 | bdd100k (uso educativo/investigacion) | Hugging Face, espejo verificado |
| Otros detectores del zoo SysCV BDD100K | no disponible en la informacion proporcionada | imagen BDD100K | no disponible | Apache-2.0 (config) | repositorio GitHub de SysCV; pesos originales no accesibles |
| Detectores genericos COCO (p. ej. Faster R-CNN R101-FPN) | no disponible | imagen variable | no comparable directamente (clases y dataset distintos) | variable | ampliamente disponibles |

No se dispone de datos de benchmarks de alternativas concretas en la informacion proporcionada, por lo que la comparacion cuantitativa con modelos similares no esta disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto, no razona y no soporta tool calling ni agentes; cualquier uso conversacional es inaplicable.
- Entrenado solo en BDD100K (escenas de conduccion, 10 clases): el rendimiento fuera de ese dominio (interiores, imagenes aereas, otras categorias) no esta caracterizado y probablemente sea pobre.
- Riesgo de falsos positivos y negativos en condiciones dificiles (noche, lluvia, objetos pequenos): el AP para objetos pequenos en test es 16,4, notablemente inferior al de objetos grandes (50,1).
- La licencia BDD100K restringe el uso a fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere revisar los terminos del dataset y del checkpoint.
- Los resultados de benchmark son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El checkpoint es un espejo recuperado de Wayback Machine: aunque el autor verifica MD5 y coincidencia de predicciones, no procede del host original de SysCV.
- El entorno esta fijado a versiones antiguas (PyTorch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2, Python 3.10); la integracion con stacks modernos puede requerir adaptaciones.
- El modelo no incluye segmentacion, seguimiento temporal ni estimacion de profundidad; solo cajas delimitadoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-dconv-3x
- Repositorio de modelos de SysCV (BDD100K): https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/faster_rcnn_r101_fpn_dconv_3x_det_bdd100k.py
- Paper de Deformable ConvNets v2 (CVPR 2019): https://arxiv.org/abs/1811.11168
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-dconv-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Demo en video: https://huggingface.co/dronefreak/bdd100k-syscv-faster-rcnn-r101-fpn-dconv-3x/resolve/main/assets/demo_banner.mp4
