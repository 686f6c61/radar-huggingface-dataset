# dronefreak/rdd2022-rfdetr-small

## Resumen

rdd2022-rfdetr-small es un modelo de deteccion de objetos especializado en daños en la carretera, obtenido mediante fine-tuning de Roboflow/rf-detr-small sobre el conjunto de datos RDD2022 (Road Damage Dataset). Lo publica el usuario dronefreak en Hugging Face y esta pensado para detectar cuatro tipos de deterioro del pavimento: grietas longitudinales, grietas transversales, grietas en piel de cocodrilo y baches.

El modelo parte de la arquitectura RF-DETR (Real-Time Detection Transformer) de Roboflow, un detector basado en transformer con backbone DINOv2 que prescinde de NMS, con 32,1 millones de parametros. Sobre el split de test propio del autor alcanza 64,71 de mAP@50 y 35,73 de mAP@50-95, con una latencia de 1,64 ms (611 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia practica reside en que ofrece un detector ligero, en tiempo real y con licencia Apache 2.0 para tareas de inspeccion de infraestructura viaria, donde los modelos YOLO suelen ser la referencia y RF-DETR Small supera a YOLOv8m en mAP@50 en la comparativa publicada por el autor. El repositorio ocupa 0,3 GB y el modelo registra 106 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), detector basado en transformer con backbone DINOv2 |
| Parametros totales | 32,1 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 512 px en la evaluacion) |
| Tipos de cuantizacion | no disponible (la evaluacion de latencia se hizo en TensorRT bf16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint_best_total.pth (PyTorch); libreria rfdetr |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR de Roboflow, un detector de objetos en tiempo real basado en transformer que utiliza DINOv2 como backbone y no requiere supresion de no maximos (NMS) en inferencia. La variante Small tiene 32,1 millones de parametros y se evalua a 512 px de resolucion de entrada. El modelo base es Roboflow/rf-detr-small, y el fine-tuning se realizo con la receta de DetectionBench, la herramienta del propio autor.

El entrenamiento consistio en 50 epocas con parada temprana en la epoca 31 (paciencia 10), batch de 6, imagenes a 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto RDD2022 se dividio en 70/15/15 (entrenamiento/validacion/test) sobre las imagenes con etiquetas publicas, fusionando datos de seis paises. Se descarto la quinta categoria "other" del conjunto original (grietas en bloque, reparaciones y codigos especificos de pais, unos 6500 cuadros) para ajustarse a las cuatro clases que puntua el reto CRDDC2022.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: longitudinal_crack, transverse_crack, alligator_crack y pothole.
- Inferencia en tiempo real sin NMS: 1,64 ms por imagen (611 FPS) en TensorRT bf16 con batch 1 sobre RTX 4070 SUPER.
- Integracion directa con la libreria `rfdetr` de Roboflow mediante `rfdetr.RFDETRSmall(pretrain_weights=...)` y el metodo `predict` con umbral de confianza configurable.
- Pesos distribuidos en Hugging Face Hub (`checkpoint_best_total.pth`) descargables con `hf_hub_download`.
- Capacidad de procesar imagenes de distintos tamaños de captura (smartphone, camara de salpicadero, dron), aunque el rendimiento varia por pais y configuracion de captura.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Inspeccion automatizada de carreteras con vehiculos equipados con camara: el modelo puede procesar fotogramas de video a 611 FPS en una RTX 4070 SUPER, lo que permite analizar flotas de vehiculos de mantenimiento en tiempo real mientras circulan por la via.
- Inventario de baches para ayuntamientos: las detecciones de la clase pothole (la de mejor rendimiento, con 74,86 de mAP@50) permiten generar mapas geoespaciales de deterioro y priorizar reparaciones por gravedad y densidad.
- Monitorizacion de pavimento con drones: el modelo base esta entrenado con imagenes de distintas configuraciones de captura, incluidos drones, por lo que es adecuado para vuelos de reconocimiento sobre tramos de carretera y autopistas.
- Sistemas de alerta para conduccion autonoma: la deteccion de grietas y baches a baja latencia (1,64 ms) puede integrarse en pipelines de percepcion vehicular para avisar de peligros en la calzada.
- Planificacion de mantenimiento preventivo en concesionarias de autopistas: el modelo permite clasificar el estado del pavimento en tramos y comparar la evolucion de las grietas longitudinales y transversales entre inspecciones periodicas.
- Analisis de imagenes historicas de inventario vial: con 0,3 GB de repositorio y pesos en PyTorch, se puede desplegar en servidores modestos para reprocesar archivos fotograficos de carreteras y generar informes de deterioro por clase y region.
- Deteccion de grietas en piel de cocodrilo como indicador de fallo estructural: con 66,66 de mAP@50 en esa clase, el modelo puede alimentar sistemas de alerta temprana que identifiquen tramos con fatiga del pavimento antes de que aparezcan baches.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, medidos en el split de test propio de DetectionBench a 512 px):

| Metrica | Valor |
|---|---:|
| mAP@50 (test split) | 64,71 |
| mAP@50-95 (test split) | 35,73 |
| Precision (test split) | 65,69 |
| Recall (test split) | 59,41 |
| Parametros | 32,1 M |
| FLOPs | no disponible |
| Latencia | 1,64 ms (611 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER |

Precision y recall se midieron en el umbral de confianza que maximiza F1 (IoU 0,5). La latencia es solo de red, sin NMS, y la precision se midio en PyTorch, no sobre el motor bf16.

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 58,38 | 30,83 |
| transverse_crack | 58,96 | 29,61 |
| alligator_crack | 66,66 | 35,23 |
| pothole | 74,86 | 47,24 |

Comparativa del zoo RDD2022 publicado por el autor (misma receta DetectionBench, split de test, latencia TensorRT bf16 en RTX 4070 SUPER; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px, NMS de YOLO no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| **RF-DETR Small** | **64,71** | **35,73** | **65,69** | **59,41** | **1,64** |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | 1,21 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | 0,44 |

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 32,1 M de parametros y pesos en bf16 el modelo es muy ligero (el repositorio completo ocupa 0,3 GB), pero no se ha publicado una medicion de VRAM.
- GPU de referencia: RTX 4070 SUPER para la latencia declarada (1,64 ms en TensorRT bf16, batch 1, sin NMS).
- Cabe en GPU de consumo: si, por el tamaño del modelo (32,1 M de parametros) y las metricas de latencia obtenidas en una GPU de gama alta de consumo; no se documentan pruebas en tarjetas inferiores (RTX 4090, laptops o integradas).
- Opciones de despliegue: la libreria `rfdetr` de Roboflow sobre PyTorch, y TensorRT bf16 (empleado para medir la latencia). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 1,64 ms por imagen y 611 FPS en TensorRT bf16, batch 1 sobre RTX 4070 SUPER, solo red y sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (RDD2022) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rdd2022-rfdetr-small | 32,1 M | no aplica | 64,71 | Apache 2.0 | Hugging Face (rfdetr) |
| RF-DETR Medium (RDD2022) | no disponible | no aplica | 65,08 | no disponible | zoo del autor |
| RF-DETR Nano (RDD2022) | no disponible | no aplica | 60,85 | no disponible | zoo del autor |
| YOLOv8m (RDD2022) | no disponible | no aplica | 62,03 | no disponible | zoo del autor |
| YOLOv8s (RDD2022) | no disponible | no aplica | 61,45 | no disponible | zoo del autor |

El modelo se posiciona como la mejor relacion precision-latencia del zoo publicado: supera en mAP@50 a YOLOv8m (62,03) y YOLOv8s (61,45) con 1,64 ms frente a 1,93 y 0,79 ms respectivamente, y queda solo 0,37 puntos por debajo de RF-DETR Medium con un 26 % menos de latencia.

## Limitaciones y advertencias

- No es comparable con el leaderboard oficial de CRDDC2022: el split de test es una particion retenida del 15 % de las imagenes con etiquetas publicas, fusionando paises; las puntuaciones solo son comparables con los modelos del zoo de la model card.
- Desequilibrio de clases: longitudinal_crack representa el 44,0 % de las cajas, mientras que pothole (18,1 %) y alligator_crack (17,9 %) son las clases mas raras; la precision por clase difiere de forma notable.
- Taxonomia de cuatro clases: se descarto la categoria "other" del conjunto original (grietas en bloque, reparaciones y codigos por pais, unos 6500 cuadros), por lo que esos daños no se detectan.
- Objetivos escasos y finos: cerca de un tercio de las imagenes no contiene daño dentro de la taxonomia (carreteras limpias), hay 1,5 cajas por imagen de media y las grietas son estructuras delgadas que se pierden al reducir fotogramas de mas de 4000 px al tamaño de entrada del modelo.
- Mezcla desigual de paises y configuraciones de captura: las imagenes provienen de seis paises con proporciones muy distintas de smartphone, camara de salpicadero y dron; el rendimiento varia de forma sustancial por pais y la generalizacion a regiones o convenciones de daño no vistas no esta probada.
- Datos con licencia share-alike: las imagenes de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y comparticion derivadas; debe revisarse la dataset card para los terminos completos antes de uso comercial.
- Precision y recall se midieron en PyTorch y no sobre el motor TensorRT bf16, por lo que puede haber diferencias con el despliegue en produccion.
- Riesgo de alucinacion: como detector de objetos, el riesgo se manifiesta como falsos positivos en texturas de asfalto o sombras, especialmente en clases poco representadas; no se documentan metricas de falsos positivos por clase.
- FLOPs y VRAM no estan publicados, lo que limita el dimensionamiento de recursos sin medicion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-small
- Dataset RDD2022 en Hugging Face: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
