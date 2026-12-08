# dronefreak/bdd100k-syscv-cascade-rcnn-convnext-t-fpn-fp16-3x

## Resumen

Cascade R-CNN ConvNeXt-T-FPN FP16 3x es un detector de objetos de dos etapas entrenado sobre BDD100K para reconocer diez clases de escenas de conduccion (peatones, ciclistas, coches, camiones, autobuses, trenes, motocicletas, bicicletas, semaforos y senales de trafico). El checkpoint proviene del zoo de modelos de SysCV (ETH Zurich) y ha sido espejado por el usuario dronefreak ante la caida del host original `dl.cv.ethz.ch`, recuperando los pesos desde la Wayback Machine y validando su integridad mediante MD5.

Tecnicamente combina un backbone ConvNeXt-Tiny (paper "A ConvNet for the 2020s", CVPR 2022) con un cuello FPN y una cabeza Cascade R-CNN, todo empaquetado en mmdetection 2.x con pesos en FP16. El modelo tiene 72.878.556 parametros y procesa imagenes a su resolucion nativa de BDD100K (1280 x 720) sin redimensionado, lo que lo hace especialmente adecuado para pipelines de vision en conduccion autonoma.

Su relevancia actual es doble: por un lado ofrece un baseline reproducible y verificado de un modelo que ya no estaba disponible publicamente; por otro, sirve como referencia para comparar detectores en el benchmark BDD100K con una licencia estrictamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascade R-CNN con backbone ConvNeXt-Tiny y cuello FPN |
| Parametros totales | 72.878.556 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | FP16 (entrenamiento e inferencia); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | BDD100K (uso educativo, investigacion y sin animo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (equivalente al `.pth` original), config en Python para mmdetection |

## Arquitectura y entrenamiento

El modelo sigue el paradigma clasico de deteccion en dos etapas: un backbone ConvNeXt-Tiny extrae caracteristicas, un FPN las combina a multiples escalas y una cabeza Cascade R-CNN refina las propuestas en tres etapas con umbrales de IoU crecientes. La entrada se mantiene a 1280 x 720 (resolucion nativa de BDD100K) con normalizacion ImageNet, sin redimensionado, lo que preserva la relacion de aspecto original de las imagenes de conduccion.

El entrenamiento se realizo sobre el split train de BDD100K (70.000 imagenes) durante 36 epocas (esquema 3x), con AdamW (lr 1e-4, weight decay 0.05), decaimiento en las epocas 27 y 33, batch 32 (8 GPUs x 4) y multi-escala con 6 escalas entre (1280, 600) y (1280, 720). El backbone se inicializa con pesos ImageNet de OpenMMLab. La inferencia usa umbral de score 0.05, NMS con IoU 0.5 y un maximo de 100 cajas por imagen.

## Capacidades

- Deteccion de objetos en imagenes de escenas de conduccion con diez clases: pedestrian, rider, car, truck, bus, train, motorcycle, bicycle, traffic light y traffic sign.
- Procesamiento de imagenes individuales, carpetas de imagenes, ficheros de video y flujo de webcam mediante `infer.py`.
- Salida en formato BDD100K mediante la opcion `--json`.
- Umbral de score configurable (`--score-thr`, por defecto 0.3) y limite de 100 detecciones por imagen.
- Inferencia en CPU y GPU; el entorno fija torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2 y mmcls 0.25.0 sobre Python 3.10.
- Carga de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector puro de vision por computador.

## Casos de uso

- Percepcion en prototipos de conduccion autonoma: el modelo detecta peatones, vehiculos y senales a resolucion nativa 1280 x 720, lo que permite integrarlo en pipelines de investigacion que necesiten un baseline reproducible sobre BDD100K.
- Analisis de video de trafico: `infer.py` acepta ficheros de video y produce detecciones por fotograma, util para estudios de aforo, conteo de vehiculos o analisis de escenas diurnas y nocturnas.
- Etiquetado asistido (pre-anotacion): las detecciones con `--json` en formato BDD100K pueden servir como propuestas iniciales para anotadores humanos, reduciendo el coste de construir nuevos datasets de conduccion.
- Monitorizacion de infraestructura viaria: deteccion de semaforos y senales de trafico en grabaciones de camaras fijas para auditorias de mantenimiento o inventario.
- Investigacion academica en deteccion de objetos: el checkpoint verificado (MD5 coincidente con SysCV) sirve como referencia para comparar nuevas arquitecturas sobre BDD100K val/test.
- Sistemas de alerta en tiempo casi real: con 0,10 s/imagen en una RTX 4070 SUPER, es viable procesar flujos a decenas de FPS en GPU consumer para demos de asistencia al conductor.
- Analisis forense o de accidentes: deteccion de actores viales en grabaciones para reconstruccion de escenas, siempre dentro de los limites de la licencia no comercial.

## Benchmarks y rendimiento

Resultados declarados por SysCV (Box AP en BDD100K, ficheros de score de SysCV):

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 35,8 | 61,0 | 35,3 | 17,5 | 41,0 | 58,4 |
| test | 35,4 | 59,2 | 35,8 | 18,4 | 41,8 | 53,9 |

AP por clase en val:

| Clase | AP |
|---|---|
| pedestrian | 39,5 |
| rider | 30,6 |
| car | 54,1 |
| truck | 48,4 |
| bus | 52,0 |
| train | 5,9 |
| motorcycle | 29,1 |
| bicycle | 29,8 |
| traffic light | 27,0 |
| traffic sign | 42,1 |

El autor del espejo reporta una verificacion de reproducibilidad: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 off) sobre 20 imagenes aleatorias de val, 95 de las 671 cajas de SysCV son identicas y 670 coinciden con IoU >= 0,5 (673 en la reproduccion), con scores dentro de 0,2. En CPU, 94 identicas y 670 con IoU >= 0,5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 72,9 M de parametros en FP16 y entrada 1280 x 720, el checkpoint ocupa aproximadamente 1,3 GB en disco y la inferencia cabe holgadamente en GPUs consumer de 8 GB o mas.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,10 s/imagen); cualquier GPU con CUDA 11.8 y al menos 8 GB de VRAM deberia ser suficiente.
- CPU: 2,6 s/imagen con 8 hilos, viable para procesamiento por lotes no interactivo.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores.
- Despliegue: mmdetection 2.28.2 con mmcv-full 1.7.2, mmcls 0.25.0, torch 2.0.1 y Python 3.10; el repo incluye `env/requirements-cu118.txt` y `env/requirements-cpu.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia: 0,10 s/imagen en RTX 4070 SUPER; 2,6 s/imagen en CPU de 8 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade R-CNN ConvNeXt-T-FPN FP16 3x (este) | 72,9 M | 1280 x 720 | AP val 35,8 en BDD100K | BDD100K (no comercial) | Hugging Face (espejo verificado) |
| Otros detectores del zoo SysCV BDD100K | no disponible | no disponible | no disponible | Apache-2.0 (config) / BDD100K (pesos) | Host original `dl.cv.ethz.ch` caido |
| Detectores genericos COCO (p. ej. Faster R-CNN, YOLO) | variable | variable | no comparable directamente (clases distintas) | variable | amplia |

No se dispone en la informacion proporcionada de resultados de benchmarks de modelos alternativos sobre BDD100K para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigacion y sin animo de lucro; el uso comercial esta restringido y requiere revisar `LICENSE.txt`.
- El modelo solo detecta diez clases de BDD100K; no reconoce otras categorias de objetos.
- Rendimiento muy bajo en la clase train (AP 5,9), probablemente por desequilibrio de clases en el dataset.
- APs de 17,5 en val: los objetos pequenos son un punto debil claro del detector.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion adversas, oclusiones o dominios distintos al de BDD100K; no se documentan evaluaciones fuera de dominio.
- No es un modelo linguistico: no genera texto, no razona y no soporta tool calling ni agentes.
- El host original de SysCV esta offline; la procedencia de los pesos depende de una captura de Wayback Machine (2025-02-19), aunque el MD5 coincide con el original.
- La reproducibilidad exacta no es perfecta: solo 95 de 671 cajas coinciden de forma identica con las predicciones de SysCV; la causa es desconocida segun el autor.
- El entorno esta fijado a versiones antiguas (mmdetection 2.x, torch 2.0.1); la integracion con stacks modernos puede requerir adaptaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-t-fpn-fp16-3x
- Repo de SysCV BDD100K models: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/cascade_rcnn_convnext-t_fpn_fp16_3x_det_bdd100k.py
- Paper ConvNeXt (CVPR 2022): https://arxiv.org/abs/2201.03545
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-cascade-rcnn-convnext-t-fpn-fp16-3x/blob/main/LICENSE.txt
- Pesos ImageNet del backbone: https://download.openmmlab.com/mmclassification/v0/convnext/downstream/convnext-tiny_3rdparty_32xb128-noema_in1k_20220301-795e9634.pth
