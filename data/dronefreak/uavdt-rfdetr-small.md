# dronefreak/uavdt-rfdetr-small

## Resumen
`dronefreak/uavdt-rfdetr-small` es un detector de objetos aéreos obtenido al afinar el modelo `Roboflow/rf-detr-small` sobre el conjunto de datos UAVDT (imágenes captadas desde drones). Lo publica el usuario dronefreak junto con el repositorio DetectionBench, que unifica receta de entrenamiento y evaluación para comparar distintas familias de detectores sobre ese mismo dataset. El modelo está orientado a detección de vehículos (coche, camión y autobús) en tomas aéreas con objetos muy pequeños, un régimen exigente donde la mediana de la caja ocupa solo el 0,14 % del área de la imagen.

La arquitectura es RF-DETR Small, un transformer de detección con 32,1 millones de parámetros que trabaja a resolución de 640 px y expone una inferencia de 2,37 ms (423 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Se distribuye bajo licencia Apache 2.0 con pesos en formato PyTorch (`.pth`), y soporta las tres clases anotadas del dataset (car, truck y bus), aunque con un desequilibrio severo. Su interés ahora es que el zoo comparativo publicado demuestra que RF-DETR Small iguala o supera a los YOLO más modernos en mAP@50-95 sobre UAVDT (20,21 frente a 19,56 de YOLO26m y 17,16 de YOLO11s) manteniendo precisión y recall muy superiores por su convención de umbral sin NMS.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (transformer de detección) |
| Parámetros totales | 32,1 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponibles en la información; se cita inferencia en TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de visión, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, `checkpoint_best_total.pth`); repo en Hugging Face de 0,4 GB |

## Arquitectura y entrenamiento
El modelo parte del checkpoint `Roboflow/rf-detr-small`, un detector basado en transformer con 32,1 millones de parámetros y resolución nativa de 640 px, que en la evaluación realizada no necesita NMS posterior. Se ha afinado sobre el conjunto UAVDT según la receta común de DetectionBench: 20 épocas planificadas con parada temprana en la época 8 por paciencia 5, tamaño de batch 12, resolución 640 px, optimizador AdamW con tasa de aprendizaje 5e-5 y semilla 42.

Las métricas se midieron con el paquete Supervision sobre el split de test a 640 px, y precisión/recall se calculan en el umbral de confianza que maximiza F1 con IoU 0,5. Detalles relevantes del proceso: el dataset contiene aproximadamente 40,7 mil imágenes etiquetadas procedentes de 50 secuencias de vídeo (las 50 secuencias solo de tracking sin etiquetas de detección quedaron excluidas), la validación se separa por secuencia y no por fotograma para evitar fugas, y la densidad de instancias por imagen varía mucho entre splits (15,7 en train, 28,0 en valid y 22,7 en test), por lo que las métricas de validación no predicen directamente las de test.

## Capacidades
- Detección de objetos en imágenes aéreas con cajas delimitadoras y puntuaciones de confianza para las clases coche, camión y autobús.
- Detección de objetos pequeños en tomas de dron de alta densidad de instancias (mediana de caja del 0,14 % del área de imagen).
- Inferencia rápida orientada a vídeo: 2,37 ms por fotograma (423 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, lo que permite procesar análisis de flujo en tiempo real.
- No requiere NMS para el postprocesado de detecciones, según la medición del autor.
- No es un modelo multimodal ni de lenguaje: no hay soporte de tool calling, agentes, texto ni audio.

## Casos de uso
- **Conteo y seguimiento de vehículos en carretera captada por dron**: con 423 FPS de red y ventana de inferencia muy corta, el modelo puede alimentar pipelines de tracking sobre secuencias de vídeo aéreo, donde la matriz de detecciones por fotograma se entrega directamente al tracker sin NMS y a coste mínimo de latencia.
- **Monitorización de aforo y congestión en vías urbanas**: su capacidad de detectar coches con mAP@50 de 75,28 en la clase mayoritaria lo hace apto para estimar densidad de tráfico y colas, aunque con aviso explícito sobre clases minoritarias.
- **Prototipado rápido de sistemas de vigilancia aérea**: al integrarse en pocas líneas con el paquete `rfdetr` y `hf_hub_download`, sirve para construir demos de detección de vehículos y validar sensores de cámara de dron antes de invertir en entrenamiento propio.
- **Evaluación comparativa de detectores en entornos UAV**: junto con DetectionBench y el zoo publicado (YOLOv8/9/10/11/26 y otras variantes RF-DETR), permite reproducir la receta en un mismo dataset y contrastar familias por mAP, precisión, recall y latencia, útil como línea base en investigación.
- **Priorización en búsqueda de infracciones o incidentes**: la alta precisión (73,83 %) en el umbral que maximiza F1 permite reducir falsos positivos en triaje automático de fotogramas, dejando la revisión humana solo para los candidatos seleccionados.
- **Análisis offline por lotes de archivos UAVDT**: el modelo cabe en una GPU de consumo y su formato PyTorch permite procesar lotes de imágenes a 640 px para extraer estadísticas de detección por secuencia y clase.
- **Despliegue sobre hardware embebido o de borde**: con cuantización a bf16/TensorRT, el coste de cómputo es reducido y puede ejecutarse cerca de la fuente de imagen en sistemas de dron o instalaciones de borde.

## Benchmarks y rendimiento
Resultados declarados por el autor (slice de test, 640 px, métricas no verificadas independientemente):

| Métrica | Valor |
|---|---:|
| mAP@50 | 32,62 |
| mAP@50-95 | 20,21 |
| Precisión | 73,83 |
| Recall | 71,63 |
| Parámetros | 32,1 M |
| FLOPs | No disponible |
| Latencia | 2,37 ms (423 FPS) |

Por clase (mAP@50 / mAP@50-95):
| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 75,28 | 44,10 |
| truck | 5,78 | 3,86 |
| bus | 16,80 | 12,66 |

Comparativa del zoo UAVDT (receta DetectionBench, split de test 640 px; RF-DETR a 640 px, YOLO a 1024 px; latencias TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS cuando aplica):

| Modelo | mAP@50 | mAP@50-95 | Precisión | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| **RF-DETR Small** | **32,62** | **20,21** | **73,83** | **71,63** | **2,37** |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | - |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | - |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | - |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | - |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | - |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware
- **VRAM para inferencia**: no disponible explícitamente, pero con 32,1 M de parámetros en PyTorch a 640 px y lote 1 la huella es reducida (del orden de 1-2 GB de activaciones más los pesos), apta para cualquier GPU de consumo reciente.
- **GPU recomendadas**: RTX 4070 SUPER medida por el autor para la latencia publicada. Cualquier RTX 30/40/50 y tarjetas profesionales A100, H100, L40S o similares pueden ejecutarlo.
- **GPU de consumo**: sí, cabe con holgura en RTX 4090, RTX 4080, RTX 4070, RTX 3060 12 GB y similares; en integradas o Apple Silicon no hay datos.
- **Opciones de despliegue**: librería oficial `rfdetr` (`pip install rfdetr huggingface_hub`), exportación a TensorRT bf16 para la latencia medida, PyTorch directo. No hay información sobre vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un detector).
- **Latencia y throughput estimados**: 2,37 ms/FPS 423 en TensorRT bf16, batch 1, RTX 4070 SUPER, red pura sin NMS. No hay datos para otras GPUs ni para PyTorch.

## Comparativa con modelos similares
| Modelo | Parámetros | Resolución | mAP@50 (UAVDT) | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Small (este) | 32,1 M | 640 px | 32,62 | 20,21 | Apache 2.0 | Hugging Face (rfdetr) |
| RF-DETR Medium | No disponible | 640 px | 33,28 | 20,54 | No disponible en la card | Zoo DetectionBench |
| RF-DETR Nano | No disponible | 640 px | 32,78 | 20,31 | No disponible en la card | Zoo DetectionBench |
| YOLO26m | No disponible | 1024 px | 33,43 | 19,56 | No disponible en la card | Zoo DetectionBench |
| YOLO11s | No disponible | 1024 px | 29,10 | 17,16 | No disponible en la card | Zoo DetectionBench |

En el eje de precisión/recall, RF-DETR Small (73,83/71,63) supera a todas las variantes YOLO listadas en el zoo (que se quedan por debajo del 44 %), si bien conviene tener en cuenta que la convención de umbral y la ausencia de NMS influyen en la comparación.

## Limitaciones y advertencias
- **Desequilibrio severo de clases**: los coches representan el 94,6 % de las cajas anotadas, mientras que camión (3,1 %) y autobús (2,3 %) son raros. La precisión en esas clases minoritarias es muy baja (mAP@50 de 5,78 y 16,80) y está medida sobre muy pocos ejemplos.
- **Objetos extremadamente pequeños**: la mediana de caja ocupa el 0,14 % del área (media 0,26 %). Según el propio autor, los valores absolutos de mAP son bajos para todas las arquitecturas y sirven como comparación relativa, no como calidad de producción.
- **Fotogramas altamente correlacionados**: las 40,7 mil imágenes etiquetadas provienen de 50 secuencias de vídeo con fotogramas casi duplicados, por lo que la diversidad efectiva es mucho menor de lo que sugiere el recuento.
- **Densidades distintas por split**: las instancias por imagen varían (15,7 / 28,0 / 22,7 en train/valid/test); las métricas de validación no predicen de forma fiable las de test.
- **Riesgo de sobreajuste y early stopping**: el entrenamiento se detuvo en la época 8 de 20 previstas con paciencia 5; no se aportan curvas ni varianza entre semillas.
- **Licencia del modelo frente a la del dataset**: los pesos son Apache 2.0, pero UAVDT se distribuye "solo para fines de investigación" sin permiso de redistribución; el dataset no se replica en Hugging Face y debe obtenerse de la fuente oficial. El uso comercial de pesos entrenados con UAVDT está sujeto a la licencia original del dataset y no está cubierto por la licencia Apache.
- **Métricas no verificadas**: el model-index declara `verified: false`; no hay evaluación independiente de terceros.
- **No es un detector general**: solo cubre tres clases de vehículo en escenas aéreas; no detecta peatones, ciclistas, infraestructura ni objetos fuera de ese dominio.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/dronefreak/uavdt-rfdetr-small
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Paper citado en tags: https://arxiv.org/abs/2511.09554
- Paper citado en tags: https://arxiv.org/abs/2304.07193
- Librería rfdetr: https://pypi.org/project/rfdetr/
- Librería huggingface_hub: https://pypi.org/project/huggingface_hub/
