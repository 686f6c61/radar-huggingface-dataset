# dronefreak/brackish-yolov8s

## Resumen

`dronefreak/brackish-yolov8s` es un modelo de deteccion de objetos basado en YOLOv8s (Ultralytics) y ajustado mediante fine-tuning sobre el dataset Brackish Underwater, un conjunto de imagenes subacuaticas captadas en agua salobre. Lo publica el usuario de Hugging Face `dronefreak` como parte de un zoo de modelos entrenados con una receta comun (DetectionBench) y evaluados sobre el mismo split de test, lo que permite comparar familias YOLO de forma homogenea.

El modelo resuelve la deteccion de fauna marina en imagenes subacuaticas: seis clases (`crab`, `fish`, `jellyfish`, `shrimp`, `small_fish`, `starfish`). Con 11,16 millones de parametros, 28,6 GFLOPs a 640 px y una latencia de red de 0,79 ms en TensorRT bf16 sobre una RTX 4070 SUPER, esta pensado para inferencia en tiempo real o casi real en hardware de gama media.

Es relevante ahora porque los modelos de vision de proposito general rinden de forma irregular en dominios con baja visibilidad y turbidez como el agua salobre; un detector especializado y ligero como este ofrece una alternativa compacta y desplegable en edge para proyectos de biologia marina, monitorizacion ambiental o investigacion con drones y camaras fijas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | 11.157.954 (~11,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 640 px en entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se menciona evaluacion con TensorRT bf16) |
| Idiomas soportados | No aplica (modelo de vision; sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors y PyTorch (`best.pt`), libreria `ultralytics` |

## Arquitectura y entrenamiento

YOLOv8s es un detector de objetos de una sola etapa con backbone y cabeza convolucionales, sin anclas, y con asignacion dinamica de etiquetas. El modelo parte de los pesos preentrenados `Ultralytics/YOLOv8` y se ajusta sobre el dataset `dronefreak/Brackish` mediante la receta de DetectionBench.

El entrenamiento se realizo durante 500 epocas con paciencia de 100, batch 32, resolucion de 640 px, learning rate de 0,001, optimizador en modo auto y semilla 0. La evaluacion se hizo con la utilidad `val` de Ultralytics sobre el split de test a 640 px con confianza 0,001 e IoU 0,7; las metricas de precision y recall corresponden a la confianza de mejor F1.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas en seis clases: `crab`, `fish`, `jellyfish`, `shrimp`, `small_fish` y `starfish`.
- Inferencia rapida en una sola etapa, adecuada para video en tiempo real (0,79 ms de red en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS).
- Salida de cajas delimitadoras con clase y puntuacion de confianza, compatible con el pipeline `object-detection` de Hugging Face.
- Integracion directa con la libreria `ultralytics` y descarga desde el Hub mediante `hf_hub_download`.
- Sin capacidades de lenguaje, tool calling, agentes, vision multimodal generativa ni audio: es exclusivamente un detector de imagenes.

## Casos de uso

- Monitorizacion de fauna marina en camaras fijas subacuaticas: el modelo detecta y cuenta peces, cangrejos, estrellas de mar, gambas y medusas en flujo de video continuo, con latencia sub-milisegundo en GPU y sin necesidad de infraestructura pesada.
- Investigacion en biologia marina: permite automatizar el conteo y la clasificacion de organismos en grabaciones de campo, reduciendo el etiquetado manual de horas de video en estudios de biodiversidad.
- Vigilancia de acuicultura y viveros: deteccion temprana de presencia de depredadores o de especies de interes en tanques y zonas costeras con agua salobre, enviando alertas cuando aparece una clase concreta.
- Sistemas embarcados en drones o ROV submarinos: con 11,2 M de parametros el modelo cabe en GPUs de bajo consumo y puede ejecutarse a bordo para tareas de seguimiento o cartografia de fauna.
- Control de calidad de datos en investigacion: usar el detector para prefiltrar frames con objetos de interes en grandes archivos de video antes de un etiquetado manual fino.
- Educacion y demostraciones de vision por computador: el modelo sirve como ejemplo reproducible de fine-tuning de YOLOv8 sobre un dataset especifico, con receta, metricas y confusion matrix publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset Brackish (640 px, `val` de Ultralytics, conf 0,001, IoU 0,7; no verificados por un tercero):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,3 |
| mAP@50-95 | 85,65 |
| Precision (mejor F1) | 99,36 |
| Recall (mejor F1) | 98,53 |
| Parametros | 11,2 M |
| FLOPs | 28,6 G @ 640 px |
| Latencia de red (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 0,79 ms (1260 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 93,93 |
| fish | 99,48 | 89,69 |
| jellyfish | 98,77 | 74,97 |
| shrimp | 99,5 | 79,72 |
| small_fish | 99,08 | 76,31 |
| starfish | 99,5 | 99,29 |

Comparativa dentro del zoo Brackish publicado por el autor (mismas condiciones):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLOv8s** | **99,3** | **85,65** | **99,36** | **98,53** | **0,79** |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| YOLO26s | 99,1 | 85,77 | 99,45 | 97,83 | 0,86 |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (11,2 M de parametros) se espera una huella muy pequena en FP16/bf16, apta para GPUs de gama baja, pero el dato no se declara.
- GPU de referencia en la medicion del autor: RTX 4070 SUPER (TensorRT bf16, batch 1, 0,79 ms de red).
- Cabe previsiblemente en GPUs de consumo (RTX 3060, 4070, 4090, e incluso GPUs integradas o de portatil de gama media), aunque no se publican mediciones para esos modelos.
- Opciones de despliegue: `ultralytics` (PyTorch) y exportacion a TensorRT; no se documentan en la ficha formatos como ONNX, OpenVINO, CoreML ni ejecucion con llama.cpp/Ollama (no aplica a un detector YOLO).
- Latencia y throughput declarados: 0,79 ms y 1260 FPS en RTX 4070 SUPER, batch 1, TensorRT bf16, excluyendo NMS. La precision de estos numeros se midio en PyTorch y no sobre el motor bf16.

## Comparativa con modelos similares

Comparativa con las alternativas del propio zoo Brackish del autor (mismas condiciones de entrenamiento y evaluacion):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este modelo) | 11,2 M | 99,3 | 85,65 | 0,79 | AGPL-3.0 | Hugging Face (dronefreak/brackish-yolov8s) |
| YOLOv8m | No disponible en la ficha | 99,19 | 86,04 | 1,93 | AGPL-3.0 (heredada de Ultralytics) | Zoo Brackish del autor |
| YOLO11x | No disponible en la ficha | 98,89 | 86,3 | 4,32 | AGPL-3.0 | Zoo Brackish del autor |
| YOLO11n | No disponible en la ficha | 98,87 | 83,27 | 0,47 | AGPL-3.0 | Zoo Brackish del autor |

En la practica, YOLOv8s acierta mas en mAP@50 que cualquiera de los otros modelos del zoo y pierde solo marginalmente en mAP@50-95 frente a YOLOv8m y YOLO11x, a cambio de una latencia mucho menor.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `crab` (34,6 %) y `small_fish` (30,4 %) concentran cerca de dos tercios de las cajas anotadas, mientras que `shrimp` (1,46 %) y `jellyfish` (1,82 %) son clases raras; el rendimiento en clases minoritarias se mide sobre pocos ejemplos y puede ser menos fiable.
- Alrededor del 15 % de las imagenes no contienen objetos anotados (frames de solo fondo, parte del diseno del dataset).
- Generalizacion no probada: todo el material proviene de una unica ubicacion y camara fija (puente sobre el Limfjord, Dinamarca, 9 m bajo la superficie) y no se ha probado en otras camaras, localizaciones ni tipos de agua (salobre frente a marina o dulce).
- Procedencia indirecta: el dataset se convirtio a formato YOLO mediante una exportacion de terceros (Roboflow) y las imagenes se redimensionaron a 1920x1080, lo que puede introducir artefactos respecto al material original.
- Riesgo de falsos positivos y falsos negativos en condiciones de visibilidad muy baja o turbidez extrema, no cuantificado.
- Licencia AGPL-3.0: uso comercial permitido solo si se cumplen las obligaciones de copyleft, relevantes si el modelo se integra en un servicio de red; el dataset Brackish usa CC BY-SA 4.0 (atribucion y share-alike), a revisar en la tarjeta del dataset.
- La latencia medida excluye NMS y no se ha contrastado la precision sobre el motor TensorRT bf16, solo sobre PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolov8s
- Dataset Brackish: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset Brackish (CVPR Workshops 2019): https://openaccess.thecvf.com/content_CVPRW_2019/html/CV4GC/Pedersen_Detection_of_Marine_Animals_in_a_New_Underwater_Dataset_with_CVPRW_2019_paper.html
