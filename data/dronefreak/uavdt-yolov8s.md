# dronefreak/uavdt-yolov8s

## Resumen

`dronefreak/uavdt-yolov8s` es un detector de objetos YOLOv8s (variante *small* de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos UAVDT, un benchmark de imágenes aéreas capturadas desde drones para la detección de vehículos (coche, camión y autobús). Lo publica el usuario `dronefreak` como parte de su zoo de modelos UAVDT, entrenados todos con la misma receta y evaluados con el mismo protocolo dentro del proyecto DetectionBench.

El modelo resuelve un problema clásico de visión por computador en escenarios aéreos: detección de objetos muy pequeños en imágenes de alta resolución (1024 px) con fuerte desequilibrio entre clases. Con 11,2 millones de parámetros y 73,2 GFLOPs a 1024 px, está pensado para despliegues con restricciones de latencia (el autor reporta 1,75 ms o 572 FPS en TensorRT bf16 sobre una RTX 4070 SUPER, sin contar NMS).

Es relevante ahora porque sirve como referencia reproducible y comparativa abierta frente a otras familias de detectores (YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) en el mismo régimen de objetos pequeños; no obstante, sus métricas absolutas (mAP@50 de 27,12 %) lo sitúan como una línea base de investigación, no como un detector de calidad de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN de una etapa tipo anchor-free, encoder-decoder con C2f y cuello PAN-FPN), implementación Ultralytics |
| Parametros totales | 11.156.793 (~11,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no especificados por el autor; el formato original es PyTorch (`best.pt`) y se reporta un motor TensorRT bf16 |
| Idiomas soportados | no disponibles (tarea visual, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors (tag `safetensors`); exportable a TensorRT, ONNX y otros formatos de Ultralytics |

Datos adicionales de la model card: 73,2 GFLOPs a 1024 px, 1,75 ms de latencia (572 FPS) en TensorRT bf16, batch 1, solo red (sin NMS), medido en RTX 4070 SUPER. Tamaño del repositorio: 0,1 GB. Clases: `car`, `truck`, `bus`.

## Arquitectura y entrenamiento

El modelo parte del backbone y cuello de YOLOv8s de Ultralytics, una red convolucional de una etapa con predicción anchor-free y asignación dinámica de etiquetas; la cabeza produce las cajas y clases directamente y requiere NMS posterior. El fine-tuning se realizó con el framework DetectionBench del propio autor: 30 épocas configuradas con parada temprana en la época 13, paciencia de 8, batch automático, tamaño de entrada de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0.

El conjunto de datos UAVDT contiene unas 40,7k imágenes etiquetadas extraídas de 50 secuencias de vídeo, con etiquetas de detección de cajas para `car`, `truck` y `bus`. La validación se separó por secuencia (no por fotograma) para evitar fuga de datos, aunque el autor advierte que la diversidad efectiva es mucho menor que lo que sugiere el número de imágenes, al tratarse de fotogramas altamente correlacionados de vídeo. No se menciona en la información disponible el uso de RLHF, DPO ni sistemas de reinforcement learning: es un entrenamiento supervisado puro de detección. No hay innovaciones técnicas adicionales declaradas (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Detección de objetos en imágenes aéreas/UAV de alta resolución (hasta 1024 px).
- Detección de tres clases de vehículos: `car`, `truck` y `bus`.
- Detección de objetos muy pequeños: el box mediano cubre aproximadamente el 0,14 % del área de la imagen (media 0,26 %), lo que exige imágenes de alta resolución para que el objeto sea reconocible.
- Inferencia rápida: 572 FPS en TensorRT bf16 (batch 1, sin NMS) y 1,75 ms por imagen.
- Exportación a formatos de despliegue de Ultralytics (TensorRT, ONNX, etc.) y uso directo con la librería `ultralytics` en PyTorch.
- Soporte de carga vía `huggingface_hub` (`hf_hub_download`) para integrarlo en pipelines de Ultralytics.
- No dispone de capacidades de texto, tool calling, agentes, visión general en lenguaje natural ni multilingüismo: es un modelo puramente de visión por computador.

## Casos de uso

- **Vigilancia de tráfico aéreo con drones**: el modelo detecta vehículos en fotogramas de UAV a 1024 px, adecuado para flujos de vídeo de alta tasa (572 FPS en TensorRT sin NMS). Se usa como primera etapa de filtrado para contar o localizar vehículos en tomas aéreas.
- **Investigación comparativa en detección aérea**: sirve como línea base reproducible con el mismo protocolo que el resto del zoo UAVDT (YOLOv9, YOLOv10, YOLO11, YOLO26, RF-DETR), útil para comparar arquitecturas en el régimen de objetos pequeños.
- **Análisis de densidad de vehículos en entornos urbanos**: permite estimar la ocupación de vías o aparcamientos a partir de fotogramas aéreos procesados en lote, siempre que la calidad de detección de las clases minoritarias no sea crítica.
- **Prototipado de proxies para detección de objetos pequeños**: su tamaño (11,2 M parámetros, repo de 0,1 GB) permite entrenar y evaluar experimentos rápidos en una sola GPU de consumo, por ejemplo en RTX 4090 o 4070 SUPER.
- **Despliegue en plataformas edge de baja latencia**: su combinación de parámetros reducidos y TensorRT bf16 permite embarcarlo en estaciones de procesamiento de vídeo capaces de soportar bf16, como punto de partida para prototipos de monitorización aérea.
- **Generación de conjuntos de pseudoetiquetas**: se puede usar en pipelines de pre-etiquetado o filtrado de fotogramas de vídeo UAV para reducir el coste de anotación manual posterior, asumiendo la baja precisión global del modelo en clases minoritarias.

## Benchmarks y rendimiento

Resultados declarados por el autor (UAVDT, split de test a 1024 px, Ultralytics `val`, conf 0,001, IoU 0,7; precisión y exhaustividad al mejor F1; no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 27,12 |
| mAP@50-95 | 15,33 |
| Precision | 34,65 |
| Recall | 31,87 |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,0 | 37,15 |
| truck | 3,87 | 2,5 |
| bus | 8,48 | 6,33 |

Comparativa dentro del zoo UAVDT del autor (misma receta y protocolo, test split):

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
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | – |
| **YOLOv8s (este modelo)** | **27,12** | **15,33** | **34,65** | **31,87** | **1,75** |

Nota del autor: la latencia se midió en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS), con YOLO a 1024 px y RF-DETR a 640 px. La precisión (accuracy) se midió en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible como dato explícito del autor. Por el tamaño del modelo (11,2 M parámetros, pesos en fp32 alrededor de 44,6 MB; en bf16/fp16 aproximadamente 22,3 MB), una tarjeta con 4-8 GB de VRAM es suficiente para inferencia a 1024 px en batch pequeño, aunque no se ha publicado un valor medido de consumo de VRAM.
- **GPU recomendadas**: el autor reporta mediciones en una RTX 4070 SUPER con TensorRT bf16. Por el régimen de consumo, es apto para GPUs de consumo con soporte de bf16 (familia RTX 30/40 o superior); para entrenamiento o fine-tuning en batch grande se recomienda A100, H100 o GPUs con 16-24 GB de VRAM.
- **Cabe en GPU de consumo**: sí; es un modelo small (11,2 M parámetros), apto para GPUs de gama media y entrada compatibles con bf16/fp16.
- **Opciones de despliegue**: Ultralytics (`YOLO`), TensorRT (usado por el autor), ONNX exportado por Ultralytics, vLLM no aplica (no es un LLM), llama.cpp/Ollama no aplican. Para entornos web o CPU se puede usar la exportación ONNX o torchscript de Ultralytics, aunque no hay datos de rendimiento publicados para esos formatos.
- **Latencia y throughput estimados**: 1,75 ms por imagen y 572 FPS en TensorRT bf16 (batch 1, RTX 4070 SUPER, sin NMS). El coste de NMS y del preprocesado queda fuera de esa medición.

## Comparativa con modelos similares

Dentro del mismo zoo UAVDT del autor (mejor comparación disponible, misma receta y protocolo):

| Modelo | Params | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---:|---|---|
| YOLOv8s (este modelo) | 11,2 M | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolov8s`) |
| YOLO26s | no disponible | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 | no disponible en la información | zoo UAVDT |
| YOLOv9s | no disponible | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 | no disponible en la información | zoo UAVDT |
| YOLO11s | no disponible | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 | no disponible en la información | zoo UAVDT |
| RF-DETR Small | no disponible | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 | no disponible en la información | zoo UAVDT |

En resumen: YOLOv8s queda por debajo de las familias YOLO26s, YOLOv9s y YOLO11s en mAP en el mismo protocolo, con una latencia competitiva (1,75 ms). No se dispone de datos de parámetros ni de licencia de los modelos comparables dentro de la información proporcionada.

## Limitaciones y advertencias

- **Clases desequilibradas**: `car` concentra el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son muy raras. La precisión y el mAP en clases minoritarias son muy bajos (mAP@50 de 3,87 para `truck` y 8,48 para `bus`) y se miden sobre muy pocos ejemplos.
- **Objetos muy pequeños**: el box mediano cubre alrededor del 0,14 % del área de la imagen (media 0,26 %), un régimen muy difícil; el autor advierte que los valores absolutos de mAP son bajos para todas las arquitecturas y que las cifras deben leerse como comparación relativa, no como calidad de producción.
- **Fotogramas correlacionados**: las ~40,7k imágenes etiquetadas provienen de 50 secuencias de vídeo, con fotogramas consecutivos casi duplicados. Aunque la validación se separó por secuencia, la diversidad efectiva es mucho menor que el número de imágenes.
- **Densidad distinta por split**: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test; las métricas de validación no son predictivas directas de las de test.
- **Licencia AGPL-3.0**: restringe el uso comercial de código y derivados bajo condiciones copyleft fuertes; cualquier redistribución o servicio en red que use el modelo debe cumplir la AGPL.
- **Datos solo para investigación**: el conjunto UAVDT original está distribuido "for research purpose only" y sin permiso de redistribución, por lo que no se aloja en el Hub; hay que obtenerlo del origen oficial.
- **Riesgo de alucinación**: es un detector de objetos, no un modelo generativo; el riesgo pertinente es de falsos positivos y falsos negativos, especialmente en `truck` y `bus`, no de alucinación semántica.
- **Restricciones de contexto/entrada**: el modelo asume imágenes de entrada de alta resolución (1024 px) según la receta declarada; no se han publicado resultados con otras resoluciones.
- **Métricas no verificadas**: los resultados del model-index están marcados como `verified: false`; la precisión se midió en PyTorch y no sobre el motor TensorRT bf16 usado para latencia.
- **Despliegue**: la latencia reportada excluye NMS, por lo que el rendimiento real en producción será algo menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8s
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Hugging Face Hub de Ultralytics (modelo base YOLOv8): https://huggingface.co/Ultralytics/YOLOv8
- Documentación de Ultralytics YOLOv8: no disponible en la información proporcionada
