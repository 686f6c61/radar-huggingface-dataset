# dronefreak/uavdt-yolo11s

## Resumen

uavdt-yolo11s es un modelo de detección de objetos derivado de YOLO11s (Ultralytics) y ajustado con detección de vehículos en imagen aérea de dron sobre el conjunto de datos UAVDT. Lo publica el usuario dronefreak en Hugging Face mediante su receta y banco de evaluación DetectionBench, y está pensado para tareas de detección de objetos pequeños en secuencias de vídeo captadas desde UAV.

El modelo emplea la arquitectura YOLO11s de Ultralytics, con 9,46 millones de parámetros y un coste computacional de 55,6 GFLOPs a 1024 píxeles. Se distribuye en formato PyTorch (.pt) y safetensors, con licencia AGPL-3.0, y su modelo base es Ultralytics/YOLO11. Su relevancia radica en que forma parte de un zoo comparativo homogéneo que evalúa distintas familias de detectores (YOLOv8 a YOLO11, YOLO26, RF-DETR) bajo una misma receta sobre UAVDT, lo que permite comparaciones relativas reproducibles.

El rendimiento absoluto es modesto (29,1 % mAP@50 y 17,16 % mAP@50-95 en el split de test), coherente con un régimen de objetos muy pequeños y fuerte desbalance de clases. El autor lo presenta explícitamente como referencia comparativa de investigación, no como detector listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de una etapa basado en CNN |
| Parametros totales | 9.458.937 (9,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de inferencia evaluada a 1024 px |
| Tipos de cuantizacion | no disponible (se reporta latencia con TensorRT bf16, pero no se publican pesos cuantizados) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt) y safetensors |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una etapa de la familia YOLO de Ultralytics, con backbone y cuello convolucionales y cabeza de detección densa. El modelo aquí publicado parte de los pesos preentrenados Ultralytics/YOLO11 y se ajusta mediante DetectionBench sobre el conjunto UAVDT (dronefreak/UAVDT), orientado a detección de vehículos (car, truck, bus) en imagen aérea de dron.

El ajuste se realizó durante 30 épocas con parada temprana en la época 10 (paciencia 8), batch automático, resolución de 1024 píxeles, optimizador AdamW con lr 0,0005 y semilla 0. La evaluación se hace con `val` de Ultralytics a 1024 px (conf 0,001, IoU 0,7) y la precisión/recall se reportan en la confianza de mejor F1. La latencia indicada (1,69 ms, 591 FPS) se midió con TensorRT bf16, batch 1, en una RTX 4070 SUPER, solo red y sin NMS; la precisión se midió en PyTorch, no en el motor bf16.

## Capacidades

- Detección de objetos en imágenes aéreas captadas desde dron (UAV), en tres clases: car, truck y bus.
- Detección de objetos pequeños: el conjunto tiene cajas con mediana del 0,14 % del área de la imagen, así que el modelo está entrenado específicamente en ese régimen difícil.
- Inferencia de alta velocidad: 591 FPS en red (sin NMS) con TensorRT bf16 en RTX 4070 SUPER.
- Integración directa con la librería Ultralytics (`YOLO(...)`, `model.predict`).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (sin componente de texto).
- Capacidades especiales: no disponible (sin modo thinking, audio ni visión generativa; es un detector).

## Casos de uso

- Vigilancia de tráfico desde dron: el modelo detecta coches, camiones y autobuses en fotogramas aéreos, adecuado para conteo y monitorización de flujo vehicular en carreteras y áreas urbanas.
- Análisis de vídeo aéreo en tiempo casi real: con 591 FPS de red en TensorRT en una GPU de gama media-alta, permite procesar secuencias UAVDT con margen amplio para el posprocesado (NMS y seguimiento).
- Investigación comparativa de detectores: sirve como fila de referencia (YOLO11s) dentro del zoo homogéneo de DetectionBench para comparar familias YOLO y RF-DETR bajo la misma receta.
- Detección de objetos pequeños en imagen aérea: útil en escenarios donde vehículos ocupan una fracción mínima del fotograma, como tomas a gran altitud.
- Prototipado de pipelines de visión en edge o dron embarcado: con 9,5 M de parámetros y pesos ligeros, puede exportarse para inferencia en plataformas con recursos limitados (siempre que se respete la licencia).
- Estimación de ocupación en aparcamientos y vías: los coches son la clase dominante (94,6 % de las cajas), por lo que el modelo es especialmente eficaz en esa clase (mAP@50 de 69,08).

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test, 1024 px, `val` de Ultralytics, conf 0,001, IoU 0,7; precisión y recall en el mejor F1). No verificados.

| Metrica | Valor |
|---|---:|
| mAP@50 | 29,1 % |
| mAP@50-95 | 17,16 % |
| Precision | 34,32 % |
| Recall | 37,31 % |
| FLOPs | 55,6 GFLOPs @ 1024 px |
| Latencia | 1,69 ms (591 FPS) |

Por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,08 | 38,97 |
| truck | 5,34 | 3,52 |
| bus | 12,89 | 8,98 |

Comparativa dentro del zoo UAVDT del autor (misma receta, split de test). Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1024 px y RF-DETR a 640 px.

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | – |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | – |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| **YOLO11s** | **29,1** | **17,16** | **34,32** | **37,31** | **1,69** |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- VRAM estimada: no publicada; con 9,46 M de parámetros (pesos del orden de decenas de MB en fp32, y ~18,9 MB en bf16 solo de pesos) el modelo cabe con holgura en cualquier GPU consumer, incluidas tarjetas de 4 GB o menos para imágenes de 1024 px con batch 1.
- GPU de referencia del autor: RTX 4070 SUPER, con 591 FPS en TensorRT bf16 (batch 1, solo red, sin NMS).
- Cabe en GPU consumer: sí; los números publicados corresponden a una RTX 4070 SUPER y son extrapolables a otras RTX de gama media/alta.
- Opciones de despliegue: Exportación a TensorRT bf16 (método empleado para medir latencia), PyTorch vía `ultralytics`, y por la ligereza de la arquitectura es compatible con despliegues edge en dron; no se ha publicado información específica sobre vLLM, llama.cpp ni Ollama (no son aplicables a un detector CNN de estas características).
- Latencia y throughput: 1,69 ms y 591 FPS en red con TensorRT bf16, batch 1, RTX 4070 SUPER; nótese que la velocidad medida excluye NMS y que la precisión no se revalidó sobre el motor bf16.

## Comparativa con modelos similares

Comparativa sobre el mismo conjunto UAVDT y misma receta (datos del autor). Todos los modelos de la tabla tienen licencia y disponibilidad en el zoo de DetectionBench; los parámetros de cada fila no se listan completos en la información disponible.

| Criterio | YOLO11s (este modelo) | YOLO11n | YOLO26s | RF-DETR Nano |
|---|---|---|---|---|
| Parametros | 9,5 M | no disponible | no disponible | no disponible |
| mAP@50 (UAVDT test) | 29,1 % | 28,56 % | 32,98 % | 32,78 % |
| mAP@50-95 (UAVDT test) | 17,16 % | 16,3 % | 19,61 % | 20,31 % |
| Precision / Recall | 34,32 / 37,31 | 38,04 / 32,26 | 43,86 / 40,38 | 73,6 / 66,98 |
| Latencia (ms) | 1,69 | 0,89 | 1,79 | 2,31 |
| Licencia | AGPL-3.0 | AGPL-3.0 (base Ultralytics) | no disponible en la informacion | no disponible en la informacion |
| Disponibilidad | Hub, DetectionBench | zoo UAVDT | zoo UAVDT | zoo UAVDT |

Lectura: YOLO11s ofrece precisión y latencia intermedias; es mejor que YOLO11n en mAP pero inferior a YOLO26s y RF-DETR Nano, mientras que mantiene una latencia competitiva (1,69 ms frente a 1,79 ms de YOLO26s). RF-DETR Nano y Small presentan la mejor precisión/recall con una latencia ligeramente superior.

## Limitaciones y advertencias

- Desbalance de clases severo: `car` supone el 94,6 % de las cajas anotadas, frente al 3,1 % de `truck` y el 2,3 % de `bus`; el rendimiento en las clases minoritarias es muy bajo (mAP@50 de 5,34 en truck y 12,89 en bus) y se mide sobre pocos ejemplos.
- Objetos muy pequeños: la mediana de caja cubre el 0,14 % del área de la imagen (media 0,26 %); los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparación relativa, no como detector de calidad de producción.
- Frames muy correlacionados: las ~40,7 k imágenes etiquetadas provienen de 50 secuencias de vídeo, con fotogramas consecutivos casi duplicados; la diversidad efectiva es menor que el número de imágenes. Las 50 secuencias de solo seguimiento de UAVDT, sin etiquetas de detección, quedan excluidas.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en validación y 22,7 en test, lo que impide extrapolar directamente las métricas de validación a test.
- Datos solo para investigación: UAVDT se distribuye «for research purpose only» sin permiso de redistribución, por lo que no se replica el dataset aquí; debe obtenerse de la fuente oficial y comprobar sus términos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribución; hay que revisar su compatibilidad con despliegues comerciales o cerrados antes de usarlo en producción.
- Riesgo de alucinación detectado en el dominio: detecciones falsas y confusiones entre clases minoritarias (`truck`, `bus`) y `car`; conviene umbralizar la confianza y validar con datos propios.
- Métricas no verificadas: los resultados del model-index están marcados como no verificados por el autor, y la precisión se midió en PyTorch, no sobre el motor TensorRT bf16 usado para medir latencia.
- No incluye NMS en la latencia reportada, por lo que el rendimiento real de extremo a extremo en producción será ligeramente inferior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11s
- Conjunto de datos UAVDT (repositorio en el Hub): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Referencia arXiv: 2410.17725 (https://arxiv.org/abs/2410.17725)
- Recursos de demo en el repo del modelo: `assets/demo_banner.mp4`, `assets/demo_banner_poster.jpg`, `confusion_matrix_normalized.png` (dentro del repo de Hugging Face)
