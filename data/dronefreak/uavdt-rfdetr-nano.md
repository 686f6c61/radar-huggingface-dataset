# dronefreak/uavdt-rfdetr-nano

## Resumen

uavdt-rfdetr-nano es un detector de objetos basado en RF-DETR Nano, afinado por el usuario dronefreak sobre el conjunto de datos UAVDT para detección de vehículos (coche, camión y autobús) en imágenes aéreas captadas desde drones. El modelo parte de los pesos de Roboflow/rf-detr-nano, una arquitectura DETR (transformer de detección end-to-end), y se entrena con la receta y el harness de evaluación del proyecto DetectionBench.

El modelo es relevante en el nicho de la detección de objetos pequeños en vídeo aéreo, un régimen difícil donde la mediana de las cajas anotadas ocupa solo el 0,14 % del área de la imagen. Con 30,5 millones de parámetros y una latencia de 2,31 ms por imagen en TensorRT bf16 (433 FPS en una RTX 4070 SUPER), está pensado para despliegue en tiempo real embarcado o en estaciones de vigilancia de tráfico.

La ficha se apoya en los datos publicados por el autor en la model card (métricas en el split de test a 640 px, comparativa con la familia YOLO y notas de entrenamiento). Al tratarse de un afinado de investigación sobre un dataset con licencia solo para investigación, los números deben leerse como referencia comparativa y no como garantía de calidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector DETR basado en transformer, end-to-end, sin NMS) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada a 640 px en evaluación) |
| Tipos de cuantizacion | bf16 (medido en TensorRT); no disponible otra cuantización publicada |
| Idiomas soportados | no disponible (modelo de visión sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint_best_total.pth (PyTorch); repo de 0,4 GB |

## Arquitectura y entrenamiento

RF-DETR es una familia de detectores de objetos basados en transformer (estilo DETR) que eliminan la necesidad de NMS y de anclas, prediciendo directamente las cajas y sus etiquetas. La variante Nano tiene 30,5 M de parámetros; el autor no publica FLOPs. La inferencia de demostración usa el paquete `rfdetr` con la clase `RFDETRNano` cargando el checkpoint afinado.

El afinado se realizó sobre el dataset UAVDT con la receta del proyecto DetectionBench: 20 épocas planificadas pero detención temprana en la época 6 (paciencia 5), batch 14, resolución 640 px, optimizador AdamW con tasa de aprendizaje 5e-05 y semilla 42. No se menciona RLHF ni técnicas de refuerzo (es un modelo discriminativo). Los datos de entrenamiento proceden de unas 40.700 imágenes con etiquetas de detección extraídas de 50 secuencias de vídeo; las 50 secuencias de tracking de UAVDT no tienen etiquetas de detección y se excluyen. La validación se separa por secuencia (no por fotograma) para evitar fuga de información, aunque la correlación entre fotogramas consecutivos reduce la diversidad efectiva.

## Capacidades

- Detección de objetos en imágenes aéreas de dron para las clases coche, camión y autobús.
- Detección end-to-end sin NMS, lo que simplifica el pipeline de inferencia y reduce la latencia.
- Razonamiento sobre objetos muy pequeños (mediana de caja de 0,14 % del área de imagen).
- Inferencia en tiempo real: 2,31 ms por imagen en TensorRT bf16 en RTX 4070 SUPER (433 FPS), solo red.
- Integrable mediante la librería Python `rfdetr` y `huggingface_hub`.
- No dispone de capacidades de texto, tool calling, agentes, visión-lenguaje, audio ni multilingüismo.

## Casos de uso

- Vigilancia de tráfico aéreo con drones: el modelo detecta vehículos en fotogramas a 640 px con latencia de milisegundos, adecuado para inspección en tiempo real desde una estación conectada a un dron.
- Conteo y seguimiento de vehículos en carreteras: combinado con un tracker sobre las secuencias de vídeo, permite estimar flujos de tráfico usando las detecciones por fotograma.
- Búsqueda y rescate con UAV: la alta tasa de precisión (73,6 %) permite reducir falsos positivos al localizar vehículos en escenas aéreas.
- Monitorización de aparcamientos o zonas industriales: detección de coches y camiones en vuelos recurrentes para medir ocupación.
- Análisis offline de grabaciones aéreas: el modelo procesa lotes de fotogramas a 640 px en GPU de gama media para generar etiquetas o recuentos.
- Base para experimentación en detección de objetos pequeños: la receta y el harness de DetectionBench permiten reproducir y comparar arquitecturas sobre un régimen de objetos diminutos.
- Despliegue embarcado en estaciones ligeras: con 30,5 M de parámetros y TensorRT bf16, cabe en GPUs de gama media e incluso en plataformas tipo Jetson para cómputo en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card para el split de test de UAVDT (640 px, métricas de Supervision, precisión/recall al umbral de confianza que maximiza F1 con IoU 0,5). La precisión se midió en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 32,78 |
| mAP@50-95 | 20,31 |
| Precision | 73,6 |
| Recall | 66,98 |
| Latencia (TensorRT bf16, RTX 4070 SUPER, red sola) | 2,31 ms (433 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 72,1 | 42,36 |
| truck | 6,81 | 4,42 |
| bus | 19,42 | 14,15 |

Comparativa con otros modelos del zoo UAVDT del autor (mismos datos, misma receta de DetectionBench; latencia en TensorRT bf16 en RTX 4070 SUPER; YOLO a 1024 px, RF-DETR a 640 px; NMS de YOLO no incluido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| **RF-DETR Nano** | **32,78** | **20,31** | **73,6** | **66,98** | **2,31** |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |

## Requisitos de hardware

- VRAM para inferencia: no publicada por el autor; con 30,5 M de parámetros y checkpoint de 0,4 GB, la huella de pesos en bf16 es de aproximadamente 61 MB, más activaciones de un backbone pequeño a 640 px.
- GPUs de referencia: la latencia publicada se midió en una RTX 4070 SUPER (TensorRT bf16, batch 1); no hay datos para A100, H100 u otras GPUs.
- GPU de consumo: el modelo cabe con holgura en GPUs de consumo (RTX 4070 SUPER medida; cualquier GPU con soporte TensorRT o CUDA reciente es candidata).
- Despliegue: librería `rfdetr` en PyTorch, exportación a TensorRT (medido bf16); no se menciona soporte de llama.cpp, Ollama, vLLM ni TGI (no aplica a un detector).
- Latencia: 2,31 ms por imagen y 433 FPS en red sola sobre RTX 4070 SUPER; no se publica throughput para otras configuraciones ni el coste de pre/postprocesamiento.

## Comparativa con modelos similares

| Modelo | mAP@50 (UAVDT) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (afinado UAVDT) | 32,78 | 20,31 | 2,31 | Apache 2.0 | Hugging Face (dronefreak) |
| RF-DETR Small (afinado UAVDT) | 32,62 | 20,21 | 2,37 | Apache 2.0 | Hugging Face (misma receta DetectionBench) |
| RF-DETR Medium (afinado UAVDT) | 33,28 | 20,54 | 2,43 | Apache 2.0 | Hugging Face (misma receta DetectionBench) |
| YOLO26s | 32,98 | 19,61 | 1,79 | no disponible en la ficha | no disponible |
| YOLOv8n | 27,8 | 15,34 | 0,83 | no disponible en la ficha | no disponible |

El RF-DETR Nano ofrece un mAP@50 casi idéntico al RF-DETR Small y Medium (32,78 frente a 32,62 y 33,28) con la mitad o menos de parámetros, y una precisión notablemente superior a las variantes YOLO comparadas (73,6 % frente a 38–44 %), a costa de mayor coste computacional que las YOLO más ligeras (0,83–1,79 ms).

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, frente a un 3,1 % de `truck` y un 2,3 % de `bus`. El rendimiento en camión (mAP@50 de 6,81) y autobús (19,42) es muy bajo.
- Objetos muy pequeños: la mediana de caja ocupa 0,14 % del área de imagen (media 0,26 %), lo que produce valores absolutos de mAP bajos. El autor indica explícitamente que los números sirven para comparar modelos y no como detector de calidad de producción.
- Datos muy correlacionados: las ~40,7k imágenes proceden de 50 secuencias de vídeo, por lo que los fotogramas consecutivos son casi duplicados y la diversidad efectiva es menor que el número de imágenes.
- Diferente densidad entre splits: 15,7 instancias por imagen en entrenamiento, 28,0 en validación y 22,7 en test; las métricas de validación no predicen directamente las de test.
- Licencia de datos: UAVDT se distribuye solo para investigación y sin permiso de redistribución, por lo que el dataset no se replica en el repositorio; hay que verificar sus términos antes de cualquier uso comercial.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí de falsos positivos y falsos negativos en las clases poco representadas.
- Idiomas: no aplica (modelo de visión); las etiquetas de clase están en inglés.
- Caveat de medición: la precisión y el recall se calcularon en PyTorch, no sobre el motor TensorRT bf16 en el que se midió la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-nano
- Dataset UAVDT (autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper referenciado (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper referenciado (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Demo en vídeo (poster): https://huggingface.co/dronefreak/uavdt-rfdetr-nano/resolve/main/assets/demo_banner_poster.jpg
