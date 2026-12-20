# dronefreak/brackish-yolov8s

## Resumen

`dronefreak/brackish-yolov8s` es un modelo de deteccion de objetos basado en YOLOv8s (Ultralytics) y ajustado (fine-tuning) sobre el dataset Brackish Underwater, un conjunto de imagenes submarinas de agua salobre capturadas en un fiordo de Dinamarca. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de detectores YOLO entrenados con la misma receta y evaluados sobre el mismo split de test.

El modelo detecta seis clases de fauna marina: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`. Con 11.157.954 parametros (11,2 M) y 28,6 GFLOPs a 640 px, es un detector ligero pensado para inferencia en tiempo real o casi real en entornos con recursos limitados. Su relevancia radica en que ofrece un punto de partida reproducible para vision por computador en monitorizacion marina y acuicultura, con metricas declaradas muy altas sobre el split de test del propio dataset (mAP@50 de 99,3 %).

No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector de objetos puro, por lo que las secciones de idiomas, tool calling o razonamiento no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (familia YOLOv8 de Ultralytics, red neuronal convolucional de deteccion en una etapa) |
| Parametros totales | 11.157.954 (11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser un modelo PyTorch/Ultralytics, es compatible con exportacion a ONNX, TensorRT y FP16/INT8 mediante las herramientas de Ultralytics, pero no esta verificado en la model card) |
| Idiomas soportados | no aplica (deteccion de objetos sobre imagenes) |
| Licencia | AGPL-3.0 (el dataset Brackish es CC BY-SA 4.0) |
| Formato de pesos | safetensors y PyTorch (`best.pt`), segun los tags y el ejemplo de uso |
| Resolucion de entrenamiento | 640 px |
| FLOPs | 28,6 GFLOPs a 640 px |
| Clases | 6: crab, fish, jellyfish, shrimp, small_fish, starfish |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8s, un detector de objetos de una sola etapa con backbone CSPDarknet, cuello PAN-FPN y cabeza de deteccion desacoplada (anchor-free) con asignacion dinamica de etiquetas. YOLOv8s es la variante "small" de la familia, con 11,2 M de parametros, lo que la situa en el punto medio entre las variantes nano (n) y medium (m) en cuanto a coste computacional.

El ajuste se realizo con la receta de DetectionBench: 500 epocas, paciencia de 100, batch de 32, resolucion de 640 px, optimizador automatico de Ultralytics, learning rate de 0,001 y semilla 0. El dataset Brackish Underwater contiene imagenes de una camara fija situada a 9 metros de profundidad en el puente sobre el Limfjord (Dinamarca), con visibilidad variable y aproximadamente un 15 % de imagenes sin objetos anotados (frames solo de fondo, por diseno del dataset). El dataset fue convertido a formato YOLO mediante una exportacion de terceros (Roboflow), no directamente desde la publicacion original de video anotado, y las imagenes estan pre-redimensionadas a 1920x1080. No se documenta en la model card el uso de tecnicas como aumento de datos especifico, RLHF (no aplica) ni decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes submarinas de agua salobre para seis clases de fauna marina: cangrejo, pez, medusa, gamba, pez pequeno y estrella de mar.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`YOLO(...).predict(...)`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza; el umbral de confianza es configurable (el ejemplo usa `conf=0.25`).
- Evaluacion integrada con `model.val()` de Ultralytics (conf 0,001, IoU 0,7 en la evaluacion declarada).
- Exportacion a formatos alternativos mediante Ultralytics (ONNX, TensorRT, OpenVINO, CoreML, TFLite), aunque no esta documentada en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision multimodal generativa ni audio.
- No tiene capacidades multilingues: no procesa texto.

## Casos de uso

- Monitorizacion de fauna marina en acuicultura: el modelo puede procesar fotogramas de camaras subacuaticas fijas para contar y localizar peces, gambas y cangrejos, aprovechando que fue entrenado exactamente en ese tipo de escena (camara fija a 9 m de profundidad).
- Seguimiento de biodiversidad en estuarios y aguas salobres: permite inventariar automaticamente medusas, estrellas de mar y peces pequenos en campanas de muestreo, reduciendo el trabajo manual de anotacion.
- Sistemas de alerta temprana en instalaciones portuarias o de acuicultura: al ser un detector ligero (11,2 M de parametros), puede ejecutarse en dispositivos edge cercanos a la camara para detectar intrusiones de fauna o cambios en la comunidad.
- Analisis retrospectivo de grabaciones: procesamiento por lotes de videos almacenados para generar series temporales de abundancia por clase, usando el umbral de confianza como parametro ajustable.
- Prototipado en investigacion de vision subacuatica: sirve como linea base reproducible (misma receta y split que el resto del zoo de DetectionBench) para comparar nuevos detectores o tecnicas de aumento de datos.
- Integracion en pipelines de robotica marina o ROV: la salida de cajas y clases puede alimentar modulos de navegacion o conteo, aunque con las cautelas de generalizacion indicadas mas abajo.
- Educacion y demostraciones: el ejemplo de la model card (`results[0].show()`) permite visualizar detecciones en pocas lineas de codigo, util para talleres de vision por computador.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset Brackish Underwater, a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7; precision y recall al mejor F1). No estan verificados (`verified: false` en el model-index).

| Metrica | Valor |
|---|---:|
| mAP@50 | 99,3 % |
| mAP@50-95 | 85,65 % |
| Precision | 99,36 % |
| Recall | 98,53 % |

Comparativa dentro del zoo Brackish Underwater del mismo autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| **YOLOv8s (este modelo)** | **99,3** | **85,65** | **99,36** | **98,53** |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 93,93 |
| fish | 99,48 | 89,69 |
| jellyfish | 98,77 | 74,97 |
| shrimp | 99,5 | 79,72 |
| small_fish | 99,08 | 76,31 |
| starfish | 99,5 | 99,29 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del modelo (11,2 M de parametros, unos 45 MB en FP32), la huella de pesos es minima y la mayor parte del consumo vendra de la resolucion de entrada (640 px) y del tamano de lote.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU con soporte CUDA es suficiente; tarjetas de gama media como RTX 3060 o superiores pueden ejecutar inferencia en tiempo real a 640 px.
- Cabe en GPU de consumo: si, con alta probabilidad en cualquier GPU consumer moderna (por ejemplo, RTX 20/30/40), aunque el autor no publica mediciones.
- Opciones de despliegue: Ultralytics (`ultralytics` + `huggingface_hub` para descargar `best.pt`), y exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics (no documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.
- CPU y dispositivos edge: plausible por el bajo numero de parametros, pero sin datos del autor.

## Comparativa con modelos similares

Comparativa con las variantes del mismo zoo Brackish Underwater (misma receta, mismo split) y con el modelo base:

| Modelo | Parametros | Contexto / resolucion | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **brackish-yolov8s** | 11,2 M | 640 px | 85,65 | AGPL-3.0 | Hugging Face (este repo) |
| YOLOv8m (zoo Brackish) | no disponible | 640 px | 86,04 | AGPL-3.0 | mismo zoo |
| YOLO11x (zoo Brackish) | no disponible | 640 px | 86,3 | AGPL-3.0 | mismo zoo |
| YOLOv8n (zoo Brackish) | no disponible | 640 px | 83,01 | AGPL-3.0 | mismo zoo |
| Ultralytics/YOLOv8 (base) | 11,2 M (variante s) | 640 px | no disponible en Brackish | AGPL-3.0 | Ultralytics |

En terminos de mAP@50-95, las variantes mas grandes (YOLOv8m, YOLO11x) obtienen valores ligeramente superiores (86,04 y 86,3 frente a 85,65), a costa de mayor coste computacional. YOLOv8s ofrece el mejor equilibrio entre precision y ligereza dentro de la tabla publicada. No se dispone de comparativas con detectores de otras familias (por ejemplo, Faster R-CNN o DETR) sobre este dataset en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son minoritarias; las metricas por clase de estas ultimas se calculan sobre muy pocos ejemplos y pueden ser poco representativas.
- Aproximadamente el 15 % de las imagenes no contienen objetos anotados (frames solo de fondo, por diseno del dataset). Esto puede afectar a la calibracion de la confianza en escenas vacias.
- Generalizacion no probada: todo el material procede de una unica camara fija a 9 m de profundidad en el Limfjord (Dinamarca). No se ha evaluado en otras camaras, localizaciones ni tipos de agua (salobre frente a marina o dulce).
- Procedencia en dos saltos: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow), no desde la publicacion original de video anotado, y las imagenes estan pre-redimensionadas a 1920x1080.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere analisis legal. El dataset Brackish es CC BY-SA 4.0 (atribucion y share-alike).
- Metricas no verificadas: el model-index marca `verified: false`; los valores son declarados por el autor y no han sido auditados de forma independiente.
- Riesgo de falsos positivos y negativos fuera de dominio: al ser un detector entrenado en un entorno muy concreto, su comportamiento en imagenes con distinta iluminacion, turbidez o especies no representadas no esta caracterizado.
- No apto para tareas fuera de la deteccion de objetos: no genera texto, no razona, no soporta tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8s
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (CVPR Workshops 2019): Pedersen et al., "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility" (referencia bibliografica incluida en la model card; no se proporciona URL directa)
