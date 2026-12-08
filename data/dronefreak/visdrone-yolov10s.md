# dronefreak/visdrone-yolov10s

## Resumen

visdrone-yolov10s es un detector de objetos YOLOv10s afinado por el usuario dronefreak sobre el conjunto de datos VisDrone-DET, un benchmark de deteccion en imagenes aereas captadas por drones. El modelo parte de los pesos oficiales Ultralytics/YOLOv10 y se entrena con la receta estandar del proyecto DetectionBench, un marco que busca reproducir con recetas identicas la comparativa entre detectores modernos sobre varios datasets reales. El resultado es un checkpoint de 8,1 millones de parametros y 25,1 GFLOPs a 640 px, orientado a la deteccion de peatones, vehiculos y otras clases tipicas de escenas urbanas vistas desde el aire.

La relevancia de este checkpoint no reside en una innovacion arquitectonica propia, sino en su papel como pieza de una comparativa reproducible: el autor publica en la model card una tabla con 18 detectores evaluados bajo el mismo pipeline (YOLO26, YOLO11, YOLOv9, YOLOv10, YOLOv8 y RF-DETR), lo que permite situar el rendimiento de cada familia sin las variaciones habituales de recetas de entrenamiento. En el split de test de VisDrone-DET, este modelo alcanza un mAP@50 del 44,51 % y un mAP@50-95 del 26,28 %.

Se distribuye bajo licencia AGPL-3.0, con pesos en formato safetensors y tambien un archivo `best.pt` compatible con la libreria Ultralytics. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que devuelve cajas delimitadoras y etiquetas de clase sobre imagenes. Su ambito de aplicacion es la vision por computador en entornos de teledeteccion y videovigilancia con drones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector CNN de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 8.117.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser un modelo Ultralytics es compatible con exportacion a ONNX, TensorRT y otros formatos, pero no se detalla en la informacion) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch/Ultralytics) |
| Tarea | Deteccion de objetos (object-detection) |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Modelo base | Ultralytics/YOLOv10 (variante s) |
| Resolucion de inferencia | 640 px (FLOPs medidos a esa resolucion) |
| FLOPs | 25,1 GFLOPs a 640 px |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

YOLOv10s es un detector de una sola etapa de la familia YOLO, con backbone y cuello convolucionales y una cabeza de deteccion sin NMS (non-maximum suppression) en la version v10, que introduce el entrenamiento consistente con doble asignacion para eliminar la necesidad de supresion de no maximos en inferencia. La variante "s" (small) es la segunda mas pequena de la familia, con 8,1 millones de parametros y 25,1 GFLOPs a 640 px, lo que la situa en el rango de modelos ligeros aptos para tiempo real.

El entrenamiento se realizo mediante fine-tuning desde los pesos oficiales de Ultralytics/YOLOv10 sobre el dataset VisDrone2019-DET, un conjunto de imagenes aereas de drones con anotaciones de peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, autobuses y motos, entre otras clases. La model card no detalla el numero de epochs, la composicion exacta del dataset, el uso de aumentos de datos ni si hubo etapas de destilacion o poda. La evaluacion se realizo con el pipeline `detectionbench-evaluate` del proyecto DetectionBench sobre el split de test, lo que garantiza que las metricas son comparables con las del resto de modelos del zoo publicado por el autor.

No se documentan innovaciones tecnicas adicionales mas alla de las propias de YOLOv10 (doble asignacion consistente, cabeza sin NMS, diseno eficiente de backbone y cuello). Tampoco se especifica si el fine-tuning congelo capas del backbone o ajusto la totalidad de los pesos.

## Capacidades

- Deteccion de objetos en imagenes aereas captadas por drones, con cajas delimitadoras y etiquetas de clase.
- Deteccion de clases propias de VisDrone-DET: peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, autobuses y motos (la model card solo muestra parcialmente la tabla por clase).
- Inferencia sobre imagenes individuales mediante `model.predict(source=..., conf=...)` con la libreria Ultralytics.
- Compatibilidad con el ecosistema Ultralytics: carga desde Hugging Face con `hf_hub_download` y ejecucion directa con `YOLO(weights)`.
- Capacidad de procesar video y secuencias de imagenes, segun la demo incluida en la model card (dos clips de test de VisDrone-DET).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision multimodal general, audio ni generacion de texto.

## Casos de uso

- Vigilancia de trafico urbano con drones: el modelo detecta coches, autobuses, camiones y motos en imagenes aereas, adecuado para conteo de vehiculos y analisis de flujo en camaras montadas en UAV.
- Monitorizacion de concentraciones de personas: la deteccion de peatones y personas permite estimar densidad en plazas, eventos o estaciones, con la ventaja de un modelo de 8,1 M de parametros que puede ejecutarse en hardware embebido.
- Seguridad en infraestructuras criticas: patrullaje aereo de poligonos industriales, puertos o plantas solares para detectar intrusiones o presencia de vehiculos no autorizados.
- Analisis post-evento de grabaciones de drones: procesamiento por lotes de videos para extraer detecciones y reconstruir trayectorias de peatones y vehiculos en estudios de movilidad.
- Agricultura y gestion de espacios abiertos: deteccion de personas y vehiculos en parcelas o caminos rurales para control de accesos y seguridad laboral.
- Prototipado rapido en investigacion: al estar integrado en DetectionBench, sirve como linea base reproducible para comparar nuevos detectores sobre VisDrone-DET con la misma receta de entrenamiento y evaluacion.
- Sistemas de alerta en tiempo real a bordo de UAV: con 25,1 GFLOPs a 640 px, es viable en GPUs de consumo o en modulos embebidos con aceleracion, permitiendo inferencia en vuelo sin enviar el video a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de VisDrone-DET con el pipeline de DetectionBench (no verificados de forma independiente, `verified: false` en el model-index):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 44,51 |
| mAP@50-95 | 26,28 |
| Precision | 55,97 |
| Recall | 45,61 |
| F1 | 50,26 |
| Parametros | 8,1 M |
| FLOPs | 25,1 B (a 640 px) |

Comparativa dentro del zoo de VisDrone-DET publicado por el autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 |
| **YOLOv10s (este modelo)** | **44,51** | **26,28** | **55,97** | **45,61** |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 |

La model card incluye ademas una tabla de rendimiento por clase, truncada en la informacion disponible; solo se muestran las filas de pedestrian (mAP@50 45,08; mAP@50-95 19,12) y people (28,09; 10,43). El resto de clases no esta disponible en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Por el tamano del modelo (8,1 M de parametros, aproximadamente 32 MB en FP32 y 16 MB en FP16), la huella de pesos es minima; el consumo real dependera sobre todo de la resolucion de entrada y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el modelo a 640 px con lotes pequenos; para lotes grandes o video en tiempo real se recomiendan GPUs de gama media o superior (RTX 3060 en adelante, A100/H100 para procesamiento por lotes a gran escala).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.), dado el reducido numero de parametros.
- Opciones de despliegue: libreria Ultralytics (PyTorch), exportacion a ONNX y TensorRT (habitual en la familia YOLO, aunque no documentada explicitamente en la model card), y ejecucion en CPU para prototipos. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, 25,1 GFLOPs a 640 px es un coste computacional bajo para GPUs modernas, compatible con inferencia en tiempo real en video.

## Comparativa con modelos similares

Comparativa con alternativas de la misma categoria (detectores ligeros sobre VisDrone-DET, datos del zoo del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10s (este modelo) | 8,1 M | 44,51 | 26,28 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11s | no disponible en la informacion | 43,64 | 25,88 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLOv9s | no disponible en la informacion | 45,38 | 26,95 | GPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLOv8s | no disponible en la informacion | 43,47 | 25,77 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| RF-DETR Small | no disponible en la informacion | 39,13 | 21,68 | no disponible | Roboflow / Hugging Face |

Frente a YOLO11s y YOLOv8s, este checkpoint obtiene entre 0,5 y 1 punto mas de mAP@50 en VisDrone-DET, mientras que YOLOv9s le supera ligeramente (45,38 frente a 44,51). Los modelos de la familia m (YOLOv10m, YOLO11m, YOLO26m) superan claramente en precision, a costa de mayor tamano y coste computacional. Los RF-DETR, pese a su mayor precision y recall, obtienen mAP@50 mas bajos en esta comparativa concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre VisDrone-DET: el dominio esta limitado a imagenes aereas de drones en entornos urbanos; el rendimiento fuera de ese dominio (camaras fijas, imagenes terrestres, satelite) no esta documentado y probablemente sea inferior.
- Clases restringidas al conjunto VisDrone: no detecta clases fuera de las diez categorias del dataset (peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, autobuses y motos).
- Metricas no verificadas: el model-index marca los resultados como `verified: false`; proceden del propio autor y no de una evaluacion independiente.
- Riesgo de falsos negativos en objetos pequenos: la deteccion aerea de peatones y vehiculos de pocos pixeles es inherentemente dificil; el mAP@50-95 de 26,28 % y el recall de 45,61 % indican margen de mejora en localizacion fina.
- Sesgos potenciales: la composicion del dataset VisDrone condiciona el comportamiento del modelo segun geografia, iluminacion, clima y tipo de escena; no se documenta ningun analisis de sesgo.
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el codigo fuente derivado bajo la misma licencia; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Sin garantias de produccion: la model card no documenta pruebas de robustez, calibracion de confianza ni rendimiento en condiciones adversas (lluvia, noche, oclusiones).
- Alucinacion en sentido estricto no aplica (no es un modelo generativo de texto), pero si puede producir detecciones espurias en texturas o patrones que se asemejen a las clases entrenadas.
- No se documentan cuantizaciones oficiales ni versiones optimizadas para edge; cualquier despliegue en embebido requiere exportacion y validacion propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET en Hugging Face: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper de VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper de YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Repositorio oficial de Ultralytics: https://github.com/ultralytics/ultralytics
- Demo (video): https://huggingface.co/dronefreak/visdrone-yolov10s/resolve/main/assets/demo_banner.mp4
