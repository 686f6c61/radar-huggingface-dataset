# dronefreak/uavdt-yolo11m

## Resumen

`dronefreak/uavdt-yolo11m` es un detector de objetos YOLO11m (Ultralytics) afinado sobre el conjunto de datos UAVDT, formulado para detección de vehículos en imágenes aéreas capturadas desde drones. Lo publica el usuario dronefreak del Hub de Hugging Face y se apoya en un pipeline reproducible de su propio proyecto, DetectionBench, que aplica la misma receta de entrenamiento y evaluación a toda una familia de detectores (YOLOv8, YOLOv9, YOLO10, YOLO11, YOLO26 y RF-DETR).

El modelo pesa 20,1 millones de parámetros y consume 175,4 GFLOPs a 1024 px por imagen. El problema que aborda es el de la detección de objetos muy pequeños y densos (vehículos de tráfico) en fotogramas de vídeo aéreo, un régimen en el que la mediana del área de la caja ocupa solo el 0,14 % de la imagen. Su relevancia práctica reside sobre todo en que el autor publica resultados de referencia frente a 26 detectores comparables bajo el mismo protocolo, de modo que permite situar su rendimiento relativo, siempre que se tengan presentes los avisos sobre calidad del dato y licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector one-stage tipo CNN basado en Ultralytics, con C3k2/SPPF y cabezal de detección acoplado) |
| Parametros totales | 20.101.273 (≈20,1 M) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible (no aplica a un detector de objetos; procesa 1024 px por imagen) |
| Tipos de cuantizacion | No disponibles en la model card; se reporta una compilación TensorRT en bf16 para medir latencia |
| Idiomas soportados | No disponibles (el modelo no es textual; etiquetas de clase: `car`, `truck`, `bus`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (según etiquetas del Hub) y `best.pt` (PyTorch/Ultralytics, distribución principal según el ejemplo de uso) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa de la familia YOLO11, partido del peso base `Ultralytics/YOLO11` (variante de tamaño medio, «m»), con 20,1 M de parámetros y 175,4 GFLOPs a 1024 px. El ajuste fino sobre UAVDT se hizo con el framework Ultralytics (`library_name: ultralytics`), lo que da como resultado un modelo de pytorch cargable con `YOLO(...)` y exportable a TensorRT o a otros formatos soportados por Ultralytics. La etiqueta `safeTensors` aparece en el Hub junto al tamaño de repo de 0,1 GB.

El entrenamiento se realizó con 30 epochs configuradas y parada temprana en la epoch 14, con paciencia 8, batch automático, resolución de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. El conjunto de datos es UAVDT (dronefreak/UAVDT), aproximadamente 40,7 k imágenes etiquetadas extraídas de 50 secuencias de vídeo, de las cuales se excluyen las 50 secuencias solo de *tracking* por no tener etiquetas de detección. La partición de validación se separa por secuencia (no por fotograma) para evitar fuga de información. El autor documenta que la receta empleada se aplica a todos los modelos de la familia YOLO y RF-DETR formados en UAVDT, lo que permite comparaciones controladas.

## Capacidades

- Detección de objetos en imágenes aéreas con tres clases de vehículo: `car`, `truck` y `bus`.
- Regime de objetos muy pequeños: la mediana del área de la caja en UAVDT es del 0,14 % y la media del 0,26 % de la imagen.
- Actúa sobre resolución de 1024 px por imagen, adecuada para cielos de cámara con muchas instancias por fotograma (15,7–28,0 instancias por imagen según la partición).
- Rigurosa ausencia de soporte textual: el modelo no genera texto, no cuenta con *tool calling*, no razona ni mantiene conversaciones.
- No dispone de capacidades de *tracking*, segmentación, pose, Ni*thinking mode*ni atención multimodal de ningún tipo.
- Compatible con la API `ultralytics` (`predict`, `val`) y con el ecosistema de exportación de Ultralytics (TensorRT, ONNX y similares según la librería base, aunque la model card solo confirma TensorRT bf16 para la latencia).
- Sin soporte de agentes, ni razonamiento multi-paso, ni funciones de texto.

## Casos de uso

- **Vigilancia de tráfico aéreo en tiempo real**: con 20,1 M parámetros y 3,95 ms por imagen a 1024 px en TensorRT bf16 sobre RTX 4070 SUPER, el modelo permite procesar vídeo a más de 250 FPS (sin contar NMS), suficiente para cámaras de drone a 30–60 FPS y monitorización aérea de flujo vehicular en intersecciones.
- **Análisis a*posteriori* de grabaciones**: el autor provee un vídeo demostración sobre dos clips de prueba de UAVDT; el modelo puede ser usado en *pipelines* offline de conteo y clasificación de vehículos a lo largo de secuencias de vídeo, más allá de detección fotograma a fotograma.
- **Investigación y evaluación de detectores**: es útil como *baseline* reproducible en 1024 px frente a YOLO26, RF-DETR y versiones de YOLOv8–YOLO10, dado que todos fueron formados con la receta común del proyecto DetectionBench.
- **Detección de objetos pequeños en imágenes de alta resolución con fines de investigación**: el modelo está afinado sobre un dominio donde objetos de 0,14 % de área dominan; es aplicable a estudios sobre sensibilidad en objetos de baja superficie en geolocalización aérea.
- **Sistemas de conteo de vehículos embarcados en dron con NVIDIA Jetson**: la inferencia a 1024 px a 3,95 ms por lote 1 en bf16 permite ejecución en GPUs discretas de bajo consumo; como referencia, los modelos de la familia con latencias por debajo de 1 ms (YOLO11n, 0,89 ms; YOLO26n, 0,98 ms) serían candidatos para ese despliegue si se requiere más margen.
- **Prototipado de alertas de congestión en vías urbanas**: combinando detección de `car`/`bus`/`truck` en fotogramas de drone y agregación temporal, es posible generar indicadores de ocupación de tráfico y alertas por embotellamiento, teniendo presente la baja precisión en `truck` y `bus`.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index del Hub, no verificados):

| Métrica (split test, 1024 px) | Valor |
|---|---:|
| mAP@50 | 30,47 |
| mAP@50-95 | 17,71 |
| Precision (mejor F1) | 37,70 |
| Recall (mejor F1) | 37,01 |
| Parámetros | 20,1 M |
| FLOPs | 175,4 GFLOPs @ 1024 px |
| Latencia (TensorRT bf16, batch 1) | 3,95 ms (253 FPS) |

Comparativa de la familia UAVDT (misma receta DetectionBench, split test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| **YOLO11m (este modelo)** | **30,47** | **17,71** | **37,70** | **37,01** | **3,95** |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | No medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLO11i | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,50 | 40,21 |
| truck | 9,33 | 6,00 |
| bus | 9,58 | 6,91 |

Notas: las latencias se midieron con TensorRT bf16, batch 1, sobre RTX 4070 SUPER, incluyendo solo la red (sin NMS), y la exactitud se midió en PyTorch, no sobre el motor bf16. YOLO a 1024 px, RF-DETR a 640 px. Los valores de precisión/recall siguen la convención de mejor F1 de cada framework y no son directamente comparables entre familias. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- **VRAM para inferencia**: no disponible de forma explícita; un detector YOLO11m de 20,1 M de parámetros consume en el entorno de 1–1,5 GB en float16/bf16 para lotes pequeños (estimación orientativa, no provista por la model card).
- **GPU recomendadas**: la única medición del autor es sobre RTX 4070 SUPER (12 GB) con TensorRT bf16 y lote 1; cualquier GPU Ampere/Ada/Hopper con al menos 4 GB de memoria puede servir en inferencia.
- **¿Cabe en GPU de consumo?** Sí: con 4–6 GB de VRAM es apto para RTX 3060, RTX 4060, RTX 4070 y superiores. Las métricas de latencia publicadas (3,95 ms/lote 1) corresponden a RTX 4070 SUPER.
- **Opciones de despliegue**: Ultralytics en PyTorch (`YOLO(...).predict`) y exportación a TensorRT (usado por el autor). La model card no menciona despliegue con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- **Latencia y throughput**: 3,95 ms por imagen (253 FPS) con TensorRT bf16, batch 1, solo red, RTX 4070 SUPER; el NMS no está incluido. La model card no proporciona throughput agregado ni latencias con otras GPU.

## Comparativa con modelos similares

Modelos de la misma familia UAVDT publicados por el mismo autor con la receta DetectionBench (split test):

| Modelo | Params | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO11m (este) | 20,1 M | 30,47 | 17,71 | AGPL-3.0 | Hugging Face |
| YOLO26m | No disponible | 33,43 | 19,56 | No disponible en esta ficha | Zoológico del autor |
| RF-DETR Medium | No disponible en esta ficha | 33,28 | 20,54 | No disponible | Zoológico del autor |
| YOLOv8m | No disponible | 31,42 | 18,80 | No disponible en esta ficha | Zoológico del autor |
| YOLO11s | No disponible | 29,10 | 17,16 | No disponible | Zoológico del autor |

No hay información de pesos y licencias de los modelos comparables dentro de la información proporcionada; las cifras provienen de la tabla del autor para el mismo conjunto de datos y receta.

## Limitaciones y advertencias

- **Fuerte desbalance de clases**: `car` supone el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias, con un mAP@50 por debajo del 10 %. Los resultados en clases minoritarias se miden sobre muy pocos ejemplos y no deben extrapolarse.
- **Objetos muy pequeños**: la mediana del área de las cajas es del 0,14 % (media 0,26 %), lo que da lugar a mAP absolutos bajos en todas las arquitecturas; el autor indica que estas cifras deben leerse como comparación relativa entre modelos, no como calidad de producción.
- **Marcos derivados de vídeo altamente correlacionados**: las ~40,7 k imágenes provienen de 50 secuencias de vídeo, con fotogramas consecutivos casi duplicados. La diversidad efectiva es muy inferior al número de imágenes.
- **Densidad distinta entre particiones**: instancias por imagen 15,7 (train), 28,0 (valid) y 22,7 (test). Las métricas de validación no son predictoras directas de las de test.
- **Licencia del conjunto de datos**: UAVDT se distribuye solo para fines de investigación y sin permiso de redistribución; el conjunto no está replicado en el Hub y debe obtenerse de la fuente oficial.
- **Licencia del modelo AGPL-3.0**: impone obligaciones de copyleft si se ofrece como servicio en red; para uso comercial cerrado habría que consultar las condiciones de Ultralytics (YOLO11 es AGPL en su licencia pública) o adquirir una licencia comercial.
- **Precisión y recall bajos**: 37,70 % y 37,01 % en el mejor F1 sobre test; insuficientes para aplicaciones productivas sin verificación humana o reentrenamiento.
- **Riesgo de alucinación**: no aplica al modelo, pero sí hay riesgo de detecciones espurias y falsos negativos en objetos pequeños; el autor advierte explícitamente de que no es un detector de calidad de producción.
- **Sin etiquetas de idioma ni contexto textual**: no es un modelo de lenguaje; no puede usarse en tareas textuales o multimodales generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11m
- Conjunto de datos UAVDT (referenciado): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Artículo arXiv asociado (arXiv:2410.17725, referenciado en tags, relativo a YOLO11): https://arxiv.org/abs/2410.17725
- Vídeo demo del autor: https://huggingface.co/dronefreak/uavdt-yolo11m/resolve/main/assets/demo_banner.mp4
- Póster de la demo: https://huggingface.co/dronefreak/uavdt-yolo11m/resolve/main/assets/demo_banner_poster.jpg
