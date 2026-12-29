# dronefreak/rdd2022-rfdetr-medium

## Resumen
rdd2022-rfdetr-medium es un modelo de deteccion de objetos especializado en danos en la carretera (grietas longitudinales, transversales, grietas en piel de cocodrilo y baches), obtenido por ajuste fino del detector en tiempo real RF-DETR Medium de Roboflow sobre el conjunto de datos RDD2022. Lo publica el usuario dronefreak bajo licencia Apache 2.0 y se distribuye con los pesos en formato de punto de control PyTorch para la libreria rfdetr.

El modelo resuelve una tarea concreta de mantenimiento de infraestructuras: localizar y clasificar desperfectos del pavimento a partir de fotografias captadas por camaras de movil, salpicadero o dron. Al estar construido sobre una arquitectura DETR de alta velocidad libre de NMS, alcanza 65,08 de mAP@50 y 36,02 de mAP@50-95 en su particion de test, con una latencia de 2,22 ms (aproximadamente 450 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Es relevante ahora porque RF-DETR combina el backbone auto-supervisado DINOv2 con un transformer de deteccion en tiempo real, publicado en ICLR 2026, y este ajuste fino ofrece un punto de partida listo para usar en inspeccion vial sin tener que entrenar desde cero. El modelo cuenta con 33,7 millones de parametros y trabaja con entradas de 576 px.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion (RF-DETR, DETR en tiempo real con backbone DINOv2) |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (resolucion de entrada de 576 px en inferencia; no es un modelo de lenguaje) |
| Tipos de cuantizacion | bf16 (medido con engine TensorRT); otras precisiones no disponibles |
| Idiomas soportados | no disponible (modelo de vision, sin cadena de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pth, checkpoint_best_total.pth); safetensors en los tags del repositorio |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura RF-DETR (Real-Time Detection Transformer), un transformer de deteccion propuesto en ICLR 2026 que emplea un backbone DINOv2 preentrenado de forma auto-supervisada. A diferencia de los detectores YOLO, RF-DETR no necesita supresion no maxima (NMS), lo que simplifica el despliegue y reduce la latencia en produccion. El modelo base es Roboflow/rf-detr-medium y este ajuste fino se realizo con el recetario de DetectionBench.

El ajuste fino sobre RDD2022 se ejecuto durante 50 epochs con parada temprana a los 25 (paciencia 10), con batch 5, resolucion de 576 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. La taxonomia final cubre cuatro clases: grieta longitudinal, grieta transversal, grieta en piel de cocodrilo y bache. El quinto cubo de la fuente original ("otros", con aproximadamente 6.500 cajas) se descarto. No se menciona el uso de RLHF/DPO, ya que no es una tarea de lenguaje.

## Capacidades
- Deteccion de objetos en imagenes de carretera con cuatro clases: longitudinal_crack, transverse_crack, alligator_crack y pothole.
- Inferencia en tiempo real libre de NMS, con latencia de milisegundos por imagen.
- Prediccion con umbral de confianza configurable (por ejemplo, threshold=0.25).
- Flujo de trabajo directo con la libreria rfdetr de PyTorch y descarga de pesos mediante huggingface_hub.
- No tiene capacidades de generacion de texto, razonamiento simbolico, codigo ni vision generativa; es un detector puro.
- No soporta tool calling, agentes ni multi-step reasoning.
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso
- Inspeccion automatica de firmes con vehiculo de camara: procesar fotogramas a 450 FPS permite analizar flujos de video a bordo de un vehiculo y catalogar grietas y baches en tiempo real.
- Inventario de carreteras con drones: el modelo detecta danos en imagenes aereas captadas por drones, una de las fuentes previstas en RDD2022, para planificar reparaciones por tramos.
- Priorizacion de mantenimiento municipal: clasificar y localizar desperfectos permite generar mapas de calor de deterioro por tipo (la clase pothole alcanza 74,68 de mAP@50, la mejor detectada).
- Sistemas de asistencia a la conduccion: la baja latencia (2,22 ms) lo hace apto para avisos de baches en tiempo real en vehiculos con GPU empotrada.
- Auditoria de calidad de carreteras a partir de fotos de movil: su facilidad de despliegue en PyTorch permite procesar lotes de imagenes recogidas por ciudadanos o inspectores.
- Deteccion de grietas finas para analisis de pavimento: aunque las grietas son estructuras delgadas que se pierden al reescalar imagenes grandes (mas de 4000 px), el modelo sirve como base para pipelines que segmenten ventanas de imagen.
- Linea base para ajuste fino adicional: al ser un checkpoint de RF-DETR Medium, puede reentrenarse para regiones o convenciones de dana distintas a las de RDD2022.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (test split de RDD2022, 576 px, metricas de Supervision; precision y recall al umbral que maximiza F1 con IoU 0,5). No verificados:

| Metrica | Valor |
|---|---:|
| mAP@50 | 65,08 |
| mAP@50-95 | 36,02 |
| Precision | 71,18 |
| Recall | 55,98 |
| Parametros | 33,7 M |
| FLOPs | no disponible |
| Latencia | 2,22 ms (450 FPS, TensorRT bf16, RTX 4070 SUPER, sin NMS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 59,57 | 31,99 |
| transverse_crack | 59,86 | 30,22 |
| alligator_crack | 66,22 | 35,37 |
| pothole | 74,68 | 46,48 |

Comparativa interna del zoo RDD2022 del mismo autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px. La latencia de YOLOv8 y YOLO26 no incluye NMS. La precision se midio en PyTorch, no sobre el engine bf16.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 0,3 GB y el modelo tiene 33,7 M de parametros, por lo que cabe en cualquier GPU consumer con varios GB de memoria libre.
- GPU recomendadas por el autor para la medicion: RTX 4070 SUPER (2,22 ms con TensorRT bf16). A100, H100 y RTX 4090 no tienen cifras publicadas.
- Cabe en GPU consumer: si, incluso en GPU de gama media-baja, dado el tamano del modelo y la resolucion de entrada de 576 px.
- Opciones de despliegue: libreria rfdetr sobre PyTorch; engine TensorRT bf16 (usado para la latencia reportada). No se documentan despliegues con vLLM (no aplica a deteccion), llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 2,22 ms por imagen, alrededor de 450 FPS en RTX 4070 SUPER con TensorRT bf16; el modelo no requiere NMS.

## Comparativa con modelos similares
| Modelo | Parametros | mAP@50 (RDD2022) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Medium (este modelo) | 33,7 M | 65,08 | 36,02 | 2,22 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | 64,71 | 35,73 | 1,64 | no disponible | mismo zoo del autor |
| YOLOv8m | no disponible | 62,03 | 34,08 | 1,93 | no disponible | mismo zoo del autor |
| YOLOv8s | no disponible | 61,45 | 33,53 | 0,79 | no disponible | mismo zoo del autor |

Todos los valores de la tabla proceden de la evaluacion homogenea del autor sobre el mismo test split; la latencia de los YOLO no incluye NMS. No hay datos comparativos oficiales fuera del zoo de RDD2022.

## Limitaciones y advertencias
- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el split de test es una particion retenida del 15 % (70/15/15) de las imagenes con etiquetas publicas, y las puntuaciones solo son comparables entre los modelos del zoo de la model card.
- Desequilibrio de clases: longitudinal_crack es la clase mas frecuente (44,0 %), mientras que pothole (18,1 %) y alligator_crack (17,9 %) son las minoritarias, lo que provoca diferencias notables de precision por clase.
- Taxonomia de solo cuatro clases: el quinto cubo original ("otros", con aproximadamente 6.500 cajas de grietas en bloque, reparaciones y codigos por pais) se excluyo y no se detecta.
- Objetivos dispersos y finos: alrededor de un tercio de las imagenes no contienen dano dentro de la taxonomia, con 1,5 cajas por imagen de media; las grietas se pierden al reducir imagenes grandes (algunas de mas de 4000 px) a la resolucion de entrada.
- Reparto desigual por pais y dispositivo de captura (movil, camara de salpicadero, dron); la generalizacion a regiones o convenciones de dano no vistas no se ha probado.
- Los datos RDD2022 tienen licencia CC BY-SA 4.0 (share-alike): cualquier uso debe cumplir la atribucion y las condiciones del dataset.
- El modelo es un detector puro sin capacidades de lenguaje; no debe usarse para tareas fuera de deteccion de danos viales.
- No se han documentado sesgos especificos mas alla del desequilibrio de clases y paises; el riesgo de falsos positivos/negativos depende del umbral de confianza elegido.

## Enlaces
- Pagina del modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-medium
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Recetario DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RDD2022: https://arxiv.org/abs/2209.08538
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
