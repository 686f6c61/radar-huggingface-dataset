# dronefreak/rdd2022-rfdetr-small

## Resumen

`dronefreak/rdd2022-rfdetr-small` es un modelo de deteccion de objetos especializado en danos en la carretera (grietas longitudinales, grietas transversales, grietas en piel de cocodrilo y baches), obtenido mediante ajuste fino de `Roboflow/rf-detr-small` sobre el dataset RDD2022. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, una receta comun de entrenamiento y evaluacion para comparar familias de detectores sobre el mismo conjunto de datos.

El modelo emplea la arquitectura RF-DETR (Real-Time Detection Transformer), un detector basado en transformer con backbone DINOv2 que combina precision de detectores tipo DETR con latencias propias de modelos en tiempo real. Cuenta con 32,1 millones de parametros y trabaja con imagenes de entrada de 512 px. Su relevancia practica radica en que ofrece una alternativa abierta (licencia Apache 2.0) para inspeccion automatizada de infraestructura viaria, con resultados declarados de 64,71 mAP@50 y 35,73 mAP@50-95 sobre el split de test.

El modelo se distribuye como checkpoint de PyTorch (`checkpoint_best_total.pth`) y se carga mediante la libreria `rfdetr`. La taxonomia cubierta es de cuatro clases, alineada con la que puntua el reto CRDDC2022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 32,1 M (dato declarado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 512 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch `.pth`; el repo incluye tambien safetensors segun los tags |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer (familia DETR) que utiliza un backbone preentrenado DINOv2 para extraer caracteristicas visuales y un decoder de transformer para predecir cajas y clases. El modelo base es `Roboflow/rf-detr-small`, y este checkpoint es un ajuste fino sobre el dataset RDD2022 de danos en carretera.

El entrenamiento se realizo con la receta de DetectionBench: 50 epocas configuradas con parada temprana en la epoca 30 (paciencia 10), batch de 6, imagenes de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. La evaluacion se hace sobre un split de test retenido del 15 % (particion 70/15/15) de las imagenes con etiquetas publicas, fusionando imagenes de varios paises. No se especifica el numero total de tokens ni si hubo etapas de RLHF o DPO, algo que no aplica a un detector.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia sobre imagenes individuales mediante `model.predict("image.jpg", threshold=0.25)`.
- Salida con cajas delimitadoras y puntuaciones de confianza por clase.
- Modelo puramente visual: no tiene capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Inspeccion automatizada de carreteras: procesar lotes de imagenes capturadas por vehiculos de inspeccion o drones para localizar y clasificar danos superficiales, priorizando tramos que requieren reparacion.
- Mantenimiento predictivo de infraestructura: integrar el detector en un pipeline que analice imagenes periodicas de la misma via y compare la evolucion de grietas y baches en el tiempo.
- Sistemas de conduccion autonoma o asistida: usar las detecciones como senal auxiliar para identificar baches y grietas en el carril y ajustar la planificacion de trayectoria o la velocidad.
- Inventario de activos viarios: generar automaticamente un registro georreferenciado de danos a partir de imagenes con metadatos de posicion, para alimentar sistemas de gestion de pavimentos.
- Control de calidad en obra publica: verificar tras una reparacion si quedan grietas o baches residuales en la zona tratada mediante inferencia sobre imagenes de reconocimiento.
- Investigacion comparativa de detectores: servir como referencia de la familia RF-DETR en estudios que comparen RF-DETR, YOLOv8 y YOLO26 sobre RDD2022 usando la misma receta de DetectionBench.
- Prototipado en aplicaciones moviles o embebidas: al ser un modelo de 32,1 M de parametros con entrada de 512 px, puede desplegarse en equipos con recursos limitados para deteccion en tiempo real.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 (512 px, metrica de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). No estan verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 64,71 |
| mAP@50-95 | 35,73 |
| Precision | 65,69 |
| Recall | 59,41 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| `longitudinal_crack` | 58,38 | 30,83 |
| `transverse_crack` | 58,96 | 29,61 |
| `alligator_crack` | 66,66 | 35,23 |
| `pothole` | 74,86 | 47,24 |

Comparativa del zoo de modelos RDD2022 publicado en la model card (misma receta y mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| **RF-DETR Small** | **64,71** | **35,73** | **65,69** | **59,41** |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 32,1 M de parametros y entrada de 512 px, el modelo es ligero, pero no se publican cifras concretas de memoria.
- GPU recomendadas: no disponible. Al ser un modelo pequeno de deteccion en tiempo real, es razonable esperar que funcione en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no confirmado en la documentacion; el tamano de pesos (repo de 0,3 GB) sugiere que si, pero no se aporta medicion.
- Opciones de despliegue: libreria `rfdetr` de Python (carga directa del checkpoint con `RFDETRSmall`) y descarga de pesos mediante `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (RDD2022) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 512 px | 64,71 | Apache 2.0 | Hugging Face (`dronefreak/rdd2022-rfdetr-small`) |
| RF-DETR Medium | no disponible | 512 px | 65,08 | Apache 2.0 (modelo base Roboflow) | Zoo de la model card |
| RF-DETR Nano | no disponible | 512 px | 60,85 | Apache 2.0 (modelo base Roboflow) | Zoo de la model card |
| YOLOv8s | no disponible | 512 px | 61,45 | AGPL-3.0 / licencia comercial Ultralytics | Zoo de la model card |
| YOLOv8m | no disponible | 512 px | 62,03 | AGPL-3.0 / licencia comercial Ultralytics | Zoo de la model card |

RF-DETR Small queda por encima de YOLOv8s, YOLOv8m, YOLO26s y YOLO26m en mAP@50 sobre este split, y solo por debajo de RF-DETR Medium (65,08 frente a 64,71), con un recall superior al de Medium (59,41 frente a 55,98).

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el split de test del reto no tiene etiquetas publicas, por lo que el `test` usado es un 15 % retenido de las imagenes etiquetadas publicamente. Las puntuaciones solo son comparables entre los modelos del zoo de la model card.
- Desequilibrio de clases: `longitudinal_crack` representa el 44,0 % de las cajas, mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las mas raras; el rendimiento por clase difiere de forma notable.
- Taxonomia de solo cuatro clases: se descarto la quinta categoria "other" del dataset original (grietas en bloque, reparaciones y codigos especificos de pais, unas 6,5k cajas), por lo que esos tipos de dano no se detectan.
- Objetivos dispersos y finos: aproximadamente un tercio de las imagenes no contiene dano dentro de la taxonomia (imagenes de carretera limpia), con 1,5 cajas por imagen de media; las grietas son estructuras finas que se pierden facilmente al reducir fotogramas grandes (algunos de mas de 4000 px de ancho) a la resolucion de entrada.
- Mezcla desigual de paises y condiciones de captura: las imagenes provienen de seis paises y varios tipos de camara (smartphone, camara de salpicadero, dron) en proporciones muy distintas; el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones o convenciones de dano no vistas no se ha probado.
- Datos con share-alike: las imagenes de RDD2022 son CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion sobre el dataset; la licencia del modelo es Apache 2.0, pero conviene revisar las condiciones del dataset si se redistribuyen datos derivados.
- Riesgo de alucinacion y sesgos: no hay evaluacion de sesgos ni de falsos positivos en condiciones de iluminacion o clima adversos; no se han publicado metricas de calibracion de confianza.
- Precision y recall declarados por el autor sin verificacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-small
- Dataset RDD2022 en Hugging Face: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
