# dronefreak/rdd2022-yolov8m

## Resumen

`dronefreak/rdd2022-yolov8m` es un modelo de deteccion de objetos basado en YOLOv8m (Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos RDD2022 de danos en la carretera. Su tarea es localizar y clasificar cuatro tipos de deterioro del pavimento: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache. Con 25,9 millones de parametros y 78,9 GFLOPs a 640 px, es un detector de tamano medio pensado para inspeccion de infraestructura viaria y vision embebida.

El modelo se entrena con la receta de DetectionBench y se evalua sobre una particion de test reservada del 15 % de las imagenes etiquetadas publicamente, fusionando varios paises. Alcanza un mAP@50 del 62,03 % y un mAP@50-95 del 34,08 %, con precision del 65,61 % y recall del 57,42 %. Es relevante porque ofrece un punto de partida reproducible y ligero para proyectos de mantenimiento predictivo de carreteras, con pesos en formato `best.pt` (Ultralytics) y safetensors en el repositorio.

La ficha se centra en el uso practico del modelo como detector de imagenes, no como modelo de lenguaje: no procesa texto ni tiene ventana de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de objetos de una etapa, familia CNN de Ultralytics) |
| Parametros totales | 25.891.756 (~25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en `best.pt` y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (Ultralytics/PyTorch) y safetensors |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Coste computacional | 78,9 GFLOPs a 640 px |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/RDD2022 (RDD2022, CC BY-SA 4.0) |

## Arquitectura y entrenamiento

YOLOv8m es un detector de una etapa con backbone y cuello tipo CSP y cabeza de deteccion sin anchors, con asignacion dinamica de etiquetas. La variante "m" (medium) escala el ancho y la profundidad respecto a las variantes n y s, lo que explica sus 25,9 M de parametros y 78,9 GFLOPs a 640 px. El modelo se afinó sobre RDD2022 con la receta de DetectionBench: 50 epocas, paciencia de early stopping de 10, batch 16, resolucion de 640 px, optimizador Adam con lr 0,001 y semilla 0.

El conjunto RDD2022 contiene imagenes de seis paises y varios dispositivos de captura (smartphone, camara de salpicadero, dron). El autor documenta que se descarto la quinta categoria "other" (~6,5k cajas) para quedarse con las cuatro clases que puntua el reto CRDDC2022. La particion empleada es 70/15/15 sobre las imagenes con etiquetas publicas, por lo que los resultados no son comparables con el leaderboard oficial del reto (cuyo test no tiene etiquetas publicas).

## Capacidades

- Deteccion de objetos en imagenes con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia por imagen a 640 px con la API de Ultralytics (`YOLO(...).predict`).
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza; umbral de confianza configurable (por ejemplo `conf=0.25`).
- Evaluacion integrada con `val` de Ultralytics (conf 0,001, IoU 0,7) y generacion de matriz de confusion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Inspeccion automatica de carreteras con camara de salpicadero: procesar fotogramas de video a 640 px para marcar grietas y baches y priorizar tramos de mantenimiento; el modelo es lo bastante ligero (25,9 M de parametros) para ejecutarse en tiempo real en GPU de gama media.
- Inventario de deterioro con drones: detectar grietas y baches en imagenes aereas de alta resolucion tras redimensionar a 640 px, aunque el autor advierte de perdida de estructuras finas al reducir imagenes de mas de 4000 px.
- Sistemas de alerta temprana en flotas: integrar el detector en un pipeline que agregue detecciones por coordenadas GPS y genere mapas de severidad del pavimento.
- Conduccion autonoma y ADAS: usar las detecciones como senal auxiliar de riesgo de superficie (baches, grietas de cocodrilo) en sistemas de planificacion de trayectoria.
- Mantenimiento predictivo municipal: clasificar imagenes de inspeccion periodica para estimar el coste de reparacion por tipo de dano, aprovechando las metricas por clase (el bache es la clase mejor detectada, con mAP@50 del 74,15 %).
- Prototipado e investigacion en vision por computador: servir como linea base reproducible con la receta de DetectionBench para comparar detectores (YOLOv8, YOLO26, RF-DETR) sobre el mismo split.
- Control de calidad en obra: detectar fisuras en superficies recien asfaltadas mediante captura movil y umbral de confianza ajustable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de RDD2022 a 640 px, evaluacion con `val` de Ultralytics (conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 62,03 % |
| mAP@50-95 | 34,08 % |
| Precision | 65,61 % |
| Recall | 57,42 % |
| Parametros | 25,9 M |
| FLOPs | 78,9 B @ 640 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 55,97 | 30,69 |
| transverse_crack | 55,52 | 26,60 |
| alligator_crack | 62,50 | 32,91 |
| pothole | 74,15 | 46,12 |

Comparativa dentro del zoo del autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| **YOLOv8m** | **62,03** | **34,08** | **65,61** | **57,42** |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano (25,9 M de parametros en FP32, ~104 MB de pesos) cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre.
- GPU recomendadas: no hay recomendacion oficial; por su coste de 78,9 GFLOPs a 640 px es adecuado para NVIDIA RTX 3060/4060 en adelante, y tambien para A100/H100 en despliegues por lotes.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo actual y en muchas integradas; tambien es viable en CPU para inferencia por lotes no critica en latencia.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante `model.export()` de Ultralytics; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo (misma receta DetectionBench y mismo split):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8m (este) | 25,9 M | 62,03 | 34,08 | AGPL-3.0 | Hugging Face (dronefreak/rdd2022-yolov8m) |
| YOLOv8s | no disponible | 61,45 | 33,53 | AGPL-3.0 (Ultralytics) | zoo del autor |
| YOLOv8n | no disponible | 58,80 | 32,05 | AGPL-3.0 (Ultralytics) | zoo del autor |
| RF-DETR Medium | no disponible | 65,08 | 36,02 | no disponible | zoo del autor |
| RF-DETR Small | no disponible | 64,71 | 35,73 | no disponible | zoo del autor |

Frente a YOLOv8s y YOLOv8n, YOLOv8m mejora ligeramente el mAP a cambio de mas parametros y FLOPs. Frente a RF-DETR Small y Medium, YOLOv8m queda 2-3 puntos por debajo en mAP@50, aunque con mayor recall que RF-DETR Medium (57,42 frente a 55,98).

## Limitaciones y advertencias

- Sesgos por desequilibrio de clases: `longitudinal_crack` representa el 44,0 % de las cajas, mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las clases mas raras; el rendimiento por clase varia de forma notable (mAP@50-95 de 26,60 en grieta transversal frente a 46,12 en bache).
- Taxonomia limitada a cuatro clases: se descarto la categoria "other" (~6,5k cajas), por lo que no detecta grietas en bloque, reparaciones ni codigos especificos de pais.
- Objetivos finos y dispersos: alrededor de un tercio de las imagenes no contiene dano dentro de la taxonomia y el promedio es de 1,5 cajas por imagen; las grietas son estructuras finas que se pierden al reducir imagenes de mas de 4000 px a 640 px.
- Mezcla desigual de paises y dispositivos de captura: las imagenes provienen de seis paises y varios sistemas (smartphone, camara de salpicadero, dron) en proporciones muy distintas; la generalizacion a regiones o convenciones de dano no vistas no esta probada.
- Resultados no comparables con el leaderboard oficial de CRDDC2022: el test del reto no tiene etiquetas publicas y aqui se usa un 15 % reservado de las imagenes etiquetadas publicamente.
- Metricas no verificadas: los valores del model-index figuran con `verified: false`.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red para uso comercial; conviene revisar el cumplimiento antes de integrarlo en productos propietarios.
- Datos con licencia CC BY-SA 4.0: el uso del dataset RDD2022 exige atribucion y compartir igual.
- Riesgo de falsos positivos y negativos: precision del 65,61 % y recall del 57,42 % implican errores apreciables; para produccion conviene calibrar el umbral de confianza y validar con datos locales.
- No es un modelo de lenguaje: no procesa texto, no tiene ventana de contexto ni capacidades multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8m
- Dataset RDD2022 (dronefreak): https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
