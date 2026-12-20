# dronefreak/hrp4k-yolov8m

## Resumen

hrp4k-yolov8m es un modelo de deteccion de objetos basado en YOLOv8m (Ultralytics) y ajustado por el usuario dronefreak sobre el dataset HRP4K, un conjunto de imagenes de carretera en perspectiva de muy alta resolucion (3840x2160) para la deteccion de baches. El modelo resuelve una tarea de vision por computador muy concreta: localizar baches (una unica clase, `pothole`) en imagenes 4K de superficie de carretera, un escenario de inspeccion de infraestructuras donde los objetivos son pequenos y dispersos.

La relevancia practica del modelo radica en su receta reproducible: todos los modelos del zoo HRP4K comparten el mismo pipeline de entrenamiento y evaluacion (DetectionBench), lo que permite comparar familias (YOLOv8, YOLO26, RF-DETR) en igualdad de condiciones. El modelo tiene 25,9 millones de parametros, un coste computacional de 454,5 GFLOPs a 1536 px y se distribuye en formato PyTorch (`best.pt`) bajo licencia AGPL-3.0.

No es un modelo de lenguaje ni un modelo multimodal general: es un detector especializado de una sola clase, pensado para integrarse en pipelines de inspeccion vial y mantenimiento predictivo de infraestructuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics), detector CNN de una etapa |
| Parametros totales | 25.890.019 (25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `best.pt`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors en el repo |
| Tarea | Object detection (una clase: `pothole`) |
| Resolucion de entrenamiento/evaluacion | 1536 px |
| Coste computacional | 454,5 GFLOPs @ 1536 px |
| Dataset | dronefreak/HRP4K |
| Modelo base | Ultralytics/YOLOv8 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un YOLOv8m estandar de Ultralytics, un detector de una etapa con backbone CNN, cuello de agregacion multi-escala y cabeza de deteccion anclaje-libre. Se ha ajustado (fine-tuning) sobre el dataset HRP4K con el pipeline DetectionBench, manteniendo la receta comun del zoo para permitir comparaciones justas entre familias de detectores.

El entrenamiento se realizo durante 150 epocas configuradas, deteniendose en la epoca 87 por early stopping con paciencia 30. Se uso batch automatico, resolucion de entrada de 1536 px, optimizador AdamW con learning rate de 0,001 y semilla 0. El conjunto de entrenamiento efectivo fue de 2.286 imagenes con 2.790 cajas, porque el archivo `train.json` oficial referencia 4.203 imagenes pero el archivo publicado solo incluye 2.286; las particiones de validacion y test estan completas con 900 imagenes cada una. Todas las imagenes son de 3840x2160 y la mediana del bache es de unos 61 px de ancho (0,05% del area de la imagen), con el 5% mas pequeno por debajo de 16 px. Las cajas son anchas y en perspectiva: la mediana es aproximadamente 2,9 veces mas ancha que alta.

## Capacidades

- Deteccion de objetos de una sola clase: localiza baches (`pothole`) en imagenes de carretera en perspectiva de alta resolucion (4K).
- Deteccion de objetos pequenos en imagenes grandes, siempre que se use una resolucion de entrada adecuada (entrenado y evaluado a 1536 px).
- Salida de cajas delimitadoras con puntuaciones de confianza, integrable con la API de Ultralytics (`model.predict`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision general mas alla de la deteccion de baches.
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Inspeccion automatizada de carreteras con vehiculo: montar el modelo en un sistema embarcado o en un servidor que procese imagenes capturadas por camaras de vehiculo en perspectiva y genere un inventario georreferenciado de baches para planificar reparaciones.
- Mantenimiento predictivo de infraestructura: procesar lotes de imagenes 4K de campanas de inspeccion y priorizar tramos con mayor densidad de baches, usando las cajas detectadas para estimar severidad y extension.
- Analisis de flotas de drones o vehiculos de reconocimiento: aunque el modelo se entreno con vistas en perspectiva, puede servir como punto de partida para evaluar deteccion de baches en imagenes aereas tras un reajuste adicional.
- Integracion en pipelines de vision con Ultralytics: el modelo se carga directamente con `YOLO(hf_hub_download(...))` y se puede encadenar con tareas de segmentacion, conteo o clasificacion de severidad.
- Prototipado academico y benchmarking: forma parte del zoo HRP4K con receta y evaluacion comunes, por lo que es util como linea base reproducible para comparar detectores en deteccion de baches.
- Control de calidad en obras y auditoria vial: detectar baches en imagenes de reportes ciudadanos o de inspecciones tecnicas para verificar el estado del firme antes y despues de una reparacion.
- Generacion de datasets aumentados: usar las detecciones como preetiquetado para acelerar la anotacion de nuevas imagenes de carretera.

## Benchmarks y rendimiento

Resultados declarados por el autor en el test split de HRP4K, a 1536 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. Todos los valores son no verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 47,26 |
| mAP@50-95 | 26,77 |
| Precision | 59,56 |
| Recall | 44,52 |

Resultados por clase (unica clase):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pothole | 47,26 | 26,77 |

Comparativa del zoo HRP4K publicada por el autor (mismo test split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 56,04 | 31,54 | 62,01 | 55,48 |
| RF-DETR Medium | 55,66 | 31,81 | 64,25 | 51,90 |
| RF-DETR Nano | 52,06 | 28,62 | 62,03 | 47,88 |
| YOLO26m | 51,62 | 29,83 | 57,33 | 49,89 |
| YOLO26s | 48,65 | 27,16 | 60,04 | 46,91 |
| YOLOv8n | 48,58 | 26,24 | 58,00 | 46,58 |
| YOLOv8s | 47,59 | 26,71 | 59,81 | 44,30 |
| YOLOv8m (este modelo) | 47,26 | 26,77 | 59,56 | 44,52 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 25,9 M de parametros y entradas de 1536 px, la inferencia en FP32 ronda el orden de 1-2 GB de VRAM, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; las entradas a 1536 px aumentan el consumo de memoria y el tiempo de inferencia frente a resoluciones estandar de 640 px.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque a 1536 px conviene disponer de 8 GB o mas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX/TensorRT/OpenVINO mediante las utilidades de Ultralytics; no se mencionan integraciones con vLLM, llama.cpp u Ollama, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de 454,5 GFLOPs a 1536 px indica que la resolucion de entrada es el principal factor de coste.

## Comparativa con modelos similares

Comparativa dentro del zoo HRP4K (misma receta y mismo test split):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hrp4k-yolov8m (este) | 25,9 M | 47,26 | 26,77 | AGPL-3.0 | Hugging Face |
| YOLOv8s (HRP4K) | no disponible | 47,59 | 26,71 | AGPL-3.0 | Hugging Face (zoo) |
| YOLOv8n (HRP4K) | no disponible | 48,58 | 26,24 | AGPL-3.0 | Hugging Face (zoo) |
| YOLO26m (HRP4K) | no disponible | 51,62 | 29,83 | no disponible | Hugging Face (zoo) |
| RF-DETR Small (HRP4K) | no disponible | 56,04 | 31,54 | no disponible | Hugging Face (zoo) |

Observaciones: en este dataset, YOLOv8m no supera a YOLOv8s ni a YOLOv8n en mAP@50, y solo mejora ligeramente a YOLOv8n en mAP@50-95; las diferencias de aproximadamente un punto de mAP estan dentro del ruido segun el propio autor (test de 900 imagenes con 921 cajas). Los modelos RF-DETR y YOLO26m obtienen resultados claramente superiores en el mismo zoo.

## Limitaciones y advertencias

- Dataset de entrenamiento incompleto: el `train.json` oficial referencia 4.203 imagenes, pero solo se publicaron 2.286, por lo que el entrenamiento uso menos datos de los previstos.
- Clase unica y objetivos dispersos: solo detecta `pothole`, con unas 1,2 cajas por imagen; aproximadamente un tercio de las imagenes de cada split no contienen ningun bache (300 de 900 en test), lo que penaliza la precision por falsos positivos en carreteras limpias.
- Objetivos muy pequenos en imagenes muy grandes: la mediana del bache es de unos 61 px en un fotograma de 3840x2160; a 640 px de entrada muchos baches se reducen a unos pocos pixeles y el rendimiento cae drasticamente. Es imprescindible usar resoluciones de entrada altas.
- Cajas en perspectiva: la mediana es unas 2,9 veces mas ancha que alta; la generalizacion a otras posiciones de camara (aerea o montada en vehiculo) no esta probada.
- Test split pequeno: 900 imagenes y 921 cajas, por lo que diferencias de alrededor de un punto de mAP entre modelos estan dentro del ruido.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso en red; para uso comercial cerrado conviene revisar la compatibilidad o negociar una licencia alternativa con Ultralytics.
- Riesgo de alucinacion en el sentido de falsos positivos: el modelo puede marcar baches en superficies limpias, especialmente con texturas oscuras o sombras.
- No hay datos de sesgo, idioma ni contexto porque no aplican a un detector de una clase; no se ha validado en condiciones de iluminacion, clima o paises distintos a los del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hrp4k-yolov8m
- Dataset HRP4K: https://huggingface.co/datasets/dronefreak/HRP4K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper del dataset HRP4K: https://doi.org/10.1038/s41597-026-07317-w
