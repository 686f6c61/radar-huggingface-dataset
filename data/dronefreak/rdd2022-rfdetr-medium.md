# dronefreak/rdd2022-rfdetr-medium

## Resumen

`dronefreak/rdd2022-rfdetr-medium` es un modelo de deteccion de objetos especializado en danos en la carretera (grietas longitudinales, transversales, grietas en piel de cocodrilo y baches), obtenido mediante ajuste fino de `Roboflow/rf-detr-medium` sobre el conjunto de datos RDD2022. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de detectores entrenados con una receta y evaluacion comunes para permitir comparaciones homogeneas.

El modelo emplea la arquitectura RF-DETR (Real-Time Detection Transformer), un detector basado en transformer con backbone DINOv2, con 33,7 millones de parametros y entrenamiento a 576 px. La relevancia practica reside en que ofrece un detector ligero y de licencia Apache 2.0 para inspeccion de infraestructura viaria, con resultados declarados de 65,08 % mAP@50 y 36,02 % mAP@50-95 en su split de test, por encima de las variantes YOLOv8 y YOLO26 incluidas en la misma comparativa.

El modelo se distribuye como checkpoint PyTorch (`checkpoint_best_total.pth`) para la libreria `rfdetr`, con un repositorio de 0,3 GB. No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que devuelve cajas delimitadoras y clases sobre imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada de entrenamiento y evaluacion: 576 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (`.pth`); el repositorio declara tambien `safetensors` en sus etiquetas |
| Tarea | object-detection |
| Libreria | rfdetr |
| FLOPs | no disponible |
| Modelo base | Roboflow/rf-detr-medium |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer que combina un backbone preentrenado DINOv2 con un decoder de deteccion de tipo DETR. El modelo base `Roboflow/rf-detr-medium` aporta los pesos preentrenados, y este checkpoint es un ajuste fino sobre el conjunto RDD2022 de danos en carretera. El articulo de referencia de la arquitectura es Robinson et al., ICLR 2026 (arXiv:2511.09554), y el backbone procede de DINOv2 (Oquab et al., 2023, arXiv:2304.07193).

El ajuste fino se realizo durante 50 epocas configuradas, con parada temprana en la epoca 24 y paciencia 10, batch de 5, resolucion de 576 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. La evaluacion se hizo con la metrica mAP de la libreria Supervision sobre un split de test reservado del 15 % (particion 70/15/15) de las imagenes etiquetadas publicamente y mezcladas entre paises. La taxonomia se redujo a cuatro clases, descartando la quinta categoria "other" del conjunto original (unos 6.500 cuadros de bloqueo de grietas, reparaciones y codigos especificos de pais).

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia sobre imagenes individuales mediante `model.predict("image.jpg", threshold=0.25)`.
- Umbral de confianza configurable en la llamada de prediccion.
- Salida de cajas delimitadoras con clase y puntuacion de confianza (formato estandar de deteccion).
- Funcionamiento a resolucion de 576 px, adecuado para imagenes de camara de salpicadero, movil o dron reescaladas.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Inspeccion automatizada de firmes con vehiculos equipados con camara: el modelo procesa fotogramas de camara de salpicadero o movil a 576 px y devuelve cajas de grietas y baches, lo que permite inventariar el estado del pavimento sin revision manual.
- Mantenimiento predictivo de carreteras: integrado en un pipeline que agrega detecciones por tramo kilometrico, se pueden priorizar reparaciones segun densidad de baches (`pothole` obtiene el mejor mAP@50, 74,68) y grietas en piel de cocodrilo.
- Procesamiento por lotes de inventarios de imagenes existentes: con 33,7 M de parametros y un checkpoint de 0,3 GB, el modelo es lo bastante ligero para ejecutar inferencia masiva sobre archivos historicos de inspeccion en una GPU de gama media.
- Analisis con imagenes de dron: el conjunto RDD2022 incluye capturas con dron, por lo que el modelo es aplicable a levantamientos aereos de baja altitud, siempre que las imagenes se reescalen a la resolucion de entrada.
- Sistemas de alerta en vehiculos o flotas: las detecciones de baches y grietas pueden alimentar un sistema de aviso o de registro de incidencias en tiempo real si la latencia del despliegue lo permite.
- Investigacion comparativa en deteccion de danos viarios: al compartir receta y evaluacion con el resto de la familia del zoo de DetectionBench (RF-DETR Nano/Small/Medium, YOLOv8, YOLO26), sirve como referencia reproducible para nuevos experimentos.
- Filtrado y curacion de datasets: puede usarse para preetiquetar imagenes de carretera y acelerar la anotacion manual de nuevos conjuntos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (576 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). No verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 65,08 % |
| mAP@50-95 | 36,02 % |
| Precision | 71,18 % |
| Recall | 55,98 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 59,57 | 31,99 |
| transverse_crack | 59,86 | 30,22 |
| alligator_crack | 66,22 | 35,37 |
| pothole | 74,68 | 46,48 |

Comparativa dentro del zoo del autor (misma receta y mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium (este modelo) | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 33,7 M de parametros y entrada de 576 px, el modelo es ligero y cabe con holgura en GPU de consumo, pero el autor no publica cifras de memoria.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos 4-6 GB de VRAM deberia ser suficiente para inferencia en precision FP32/FP16, aunque no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4060, RTX 4090, etc.), sin cifras publicadas por el autor.
- Opciones de despliegue: la via documentada es la libreria `rfdetr` en Python, descargando el checkpoint con `huggingface_hub`. No se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (son herramientas de LLM y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (RDD2022) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium (este) | 33,7 M | 576 px | 65,08 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | 576 px | 64,71 | no disponible | zoo DetectionBench |
| YOLOv8m | no disponible | 576 px | 62,03 | no disponible | zoo DetectionBench |
| YOLOv8n | no disponible | 576 px | 58,8 | no disponible | zoo DetectionBench |

Las cifras de mAP proceden de la misma receta y split del autor, por lo que son comparables entre si. No se dispone de datos de parametros, licencia ni disponibilidad de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el split de test del reto no tiene etiquetas publicas y aqui se usa un 15 % reservado de imagenes etiquetadas publicamente, mezcladas entre paises.
- Desequilibrio de clases: `longitudinal_crack` representa el 44,0 % de las cajas, frente a `pothole` (18,1 %) y `alligator_crack` (17,9 %); el rendimiento por clase difiere de forma notable.
- Taxonomia reducida a cuatro clases: se descarto la categoria "other" del conjunto original (unos 6.500 cuadros de bloqueo de grietas, reparaciones y codigos por pais), por lo que esos tipos de dano no se detectan.
- Objetivos dispersos y finos: alrededor de un tercio de las imagenes no contiene dano dentro de la taxonomia, con una media de 1,5 cajas por imagen; las grietas son estructuras finas que se pierden facilmente al reescalar imagenes grandes (algunas de mas de 4000 px de ancho) a 576 px.
- Mezcla desigual de paises y sistemas de captura (movil, camara de salpicadero, dron) en proporciones muy distintas; la generalizacion a regiones no vistas o a otras convenciones de dano no esta probada.
- Riesgo de falsos positivos y falsos negativos en produccion: con recall del 55,98 % y precision del 71,18 %, no es adecuado como unico criterio para decisiones criticas sin revision humana.
- Licencia del modelo Apache 2.0, pero los datos de entrenamiento RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y comparticion igual; conviene revisar los terminos del dataset antes de uso comercial.
- Las metricas declaradas no estan verificadas de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-medium
- Dataset RDD2022 (Hugging Face): https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Medium: https://huggingface.co/Roboflow/rf-detr-medium
- Articulo RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Articulo RDD2022: https://arxiv.org/abs/2209.08538
- Articulo DINOv2: https://arxiv.org/abs/2304.07193
