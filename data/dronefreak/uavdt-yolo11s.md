# dronefreak/uavdt-yolo11s

## Resumen

`dronefreak/uavdt-yolo11s` es un detector de objetos YOLO11s ajustado (fine-tuning) sobre el conjunto de datos UAVDT, un benchmark de visión aérea con imágenes capturadas desde drones. Lo publica el usuario `dronefreak` como parte de un zoo de modelos comparados bajo una misma receta de entrenamiento y evaluación gestionada con DetectionBench. El modelo está pensado para detectar vehículos (coche, camión y autobús) en imágenes aéreas de tráfico y vigilancia.

Arquitectura YOLO11s de Ultralytics con 9,46 millones de parámetros y 55,6 GFLOPs a 1024 px. El entrenamiento se realizó durante 30 épocas (con parada temprana en la 10), con AdamW, learning rate 0,0005, batch automático y resolución de 1024 px. Se distribuye en formato PyTorch (`best.pt`) y safetensors, con licencia AGPL-3.0.

Su relevancia es doble: por un lado, ofrece un punto de referencia reproducible para detección de objetos pequeños en escenarios UAV; por otro, la model card documenta de forma explícita las limitaciones del dataset (desequilibrio severo de clases, objetos muy pequeños y frames altamente correlacionados), lo que lo convierte en un caso útil para evaluar la fiabilidad de métricas en dominios aéreos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, familia YOLO de detección en una etapa) |
| Parametros totales | 9.458.937 (9,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 1024 px en entrenamiento/evaluación) |
| Tipos de cuantizacion | No disponible (pesos PyTorch/safetensors; cuantización no documentada) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors |
| Cómputo por imagen | 55,6 GFLOPs a 1024 px |
| Tarea | Detección de objetos (object-detection) |
| Clases | car, truck, bus |
| Librería | ultralytics |
| Dataset de entrenamiento | dronefreak/UAVDT |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11s, la variante "small" de la familia YOLO11 de Ultralytics, una arquitectura de detección de objetos en una sola etapa basada en redes convolucionales con cuello de agregación de características y cabeza de detección. El checkpoint base es `Ultralytics/YOLO11` y se ha ajustado sobre el dataset UAVDT (Unmanned Aerial Vehicle Benchmark), que contiene aproximadamente 40,7 mil imágenes etiquetadas derivadas de 50 secuencias de vídeo, con anotaciones de tres clases: coche (94,6 % de las cajas), camión (3,1 %) y autobús (2,3 %).

La receta de entrenamiento fue de 30 épocas con parada temprana en la época 10 (paciencia 8), batch automático, resolución de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La evaluación se realizó con la utilidad `val` de Ultralytics a 1024 px, con confianza 0,001 e IoU 0,7; las métricas de precisión y recall se reportan en el punto de mejor F1. No se documenta el uso de técnicas como RLHF, DPO ni decodificación especulativa, que no aplican a un detector de objetos.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas desde drones (UAV), concretamente vehículos de las clases car, truck y bus.
- Detección de objetos muy pequeños: la caja mediana ocupa solo el 0,14 % del área de la imagen (media 0,26 %), por lo que el modelo está ajustado a un régimen de objetos diminutos.
- Inferencia sobre imágenes individuales mediante la API de Ultralytics (`model.predict`), con umbral de confianza configurable.
- Integración con el ecosistema Ultralytics: entrenamiento, validación, exportación y despliegue mediante la misma librería.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de visión generalista ni de entrada de audio o texto: es exclusivamente un detector de imágenes.

## Casos de uso

- Vigilancia de tráfico aéreo: el modelo puede procesar fotogramas capturados por drones para localizar vehículos en carreteras y áreas urbanas, aprovechando su entrenamiento específico en el dominio UAVDT con objetos pequeños y vistas cenitales.
- Monitorización de flujo vehicular en infraestructuras: combinado con un pipeline de conteo sobre detecciones, permite estimar densidad y ocupación de vías a partir de secuencias aéreas, aunque con las reservas de precisión que se detallan en limitaciones.
- Investigación comparativa de detectores: al formar parte de un zoo de modelos evaluados con la misma receta (YOLO11, YOLOv8, YOLOv9, YOLOv10, YOLO26, RF-DETR), sirve como línea base reproducible para estudiar el rendimiento de arquitecturas en detección de objetos pequeños.
- Prototipado de sistemas de inspección con drones: integrado en la librería Ultralytics, puede desplegarse rápidamente en un dron o en un servidor de borde para tareas de exploración y pruebas de concepto en detección de vehículos.
- Análisis de escenas aéreas en investigación académica: útil para experimentos de detección en dominios con desequilibrio de clases y objetos de baja resolución, donde el modelo y su documentación de limitaciones sirven de referencia metodológica.
- Generación de anotaciones asistidas: las detecciones del modelo pueden emplearse como preetiquetado preliminar en pipelines de anotación de nuevas imágenes aéreas, siempre con revisión humana dada la precisión moderada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, a 1024 px (Ultralytics `val`, confianza 0,001, IoU 0,7; precisión y recall en el mejor F1). Los valores están marcados como no verificados en el model-index.

| Metrica | Valor |
|---|---:|
| mAP@50 | 29,1 % |
| mAP@50-95 | 17,16 % |
| Precision | 34,32 % |
| Recall | 37,31 % |
| Parametros | 9,5 M |
| FLOPs | 55,6 B @ 1024 px |

Resultados por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,08 % | 38,97 % |
| truck | 5,34 % | 3,52 % |
| bus | 12,89 % | 8,98 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,5 M de parámetros y 55,6 GFLOPs a 1024 px, el modelo es muy ligero y cabe holgadamente en GPU de consumo, aunque no se publican cifras exactas de memoria.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente para inferencia; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información disponible.
- Cabe en GPU de consumo: sí, por tamaño (9,5 M de parámetros) y cómputo (55,6 GFLOPs por imagen a 1024 px); no se detallan modelos concretos.
- Opciones de despliegue: la librería Ultralytics (carga de `best.pt` vía `huggingface_hub` y `YOLO`), con las opciones de exportación que ofrece Ultralytics; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El autor publica un zoo de modelos entrenados con la misma receta sobre UAVDT (test split, 1024 px). Comparativa con las alternativas más cercanas en rendimiento:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| **YOLO11s (este modelo)** | **29,1** | **17,16** | **34,32** | **37,31** |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

En términos de parámetros, contexto y licencia, la información disponible solo detalla los 9,5 M de parámetros de este modelo y su licencia AGPL-3.0; el resto de datos de los modelos comparados (parámetros, contexto, licencia) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son minoritarias; el rendimiento en estas últimas es muy bajo (mAP@50 de 5,34 % y 12,89 % respectivamente) y se mide sobre pocos ejemplos.
- Objetos muy pequeños: la caja mediana cubre solo el 0,14 % del área de la imagen, un régimen difícil; el autor advierte que los valores absolutos de mAP son bajos para todas las arquitecturas y deben leerse como comparación relativa, no como detector de calidad de producción.
- Frames altamente correlacionados: las ~40,7 mil imágenes provienen de 50 secuencias de vídeo, por lo que frames consecutivos son casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes. Las 50 secuencias de solo seguimiento de UAVDT sin etiquetas de detección quedan excluidas.
- Densidad distinta por split: instancias por imagen de 15,7 (train), 28,0 (valid) y 22,7 (test), por lo que las métricas de validación no predicen directamente las de test.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" sin permiso de redistribución; el dataset no se replica en el Hub y debe obtenerse de la fuente oficial comprobando sus términos antes de cualquier uso más allá de la investigación.
- Licencia AGPL-3.0: impone obligaciones de código abierto en caso de uso comercial o distribución, lo que debe revisarse antes de integrar el modelo en productos propietarios.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y falsos negativos en detección, agravado por la precisión y el recall moderados (34,32 % y 37,31 %).
- Métricas no verificadas: los resultados del model-index figuran como `verified: false`, es decir, declarados por el autor sin verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11s
- Dataset UAVDT (Hugging Face): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
- Paper de UAVDT (Du et al., ECCV 2018): https://arxiv.org/abs/2410.17725 (referencia arxiv indicada en los tags del modelo)
- Demo (vídeo en la model card): https://huggingface.co/dronefreak/uavdt-yolo11s/resolve/main/assets/demo_banner.mp4
