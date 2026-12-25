# dronefreak/uavdt-yolov9m

## Resumen

`dronefreak/uavdt-yolov9m` es un detector de objetos YOLOv9m (variante medium de la familia YOLOv9 de Ultralytics) ajustado con el conjunto de datos UAVDT para detectar vehículos (coche, camión y autobús) en imagen aérea captada por drones. Lo publica el usuario `dronefreak` como parte de su zoo de modelos UAVDT, entrenados y evaluados con una receta común gestionada por la herramienta DetectionBench.

El modelo resuelve un problema concreto y difícil: la detección de objetos muy pequeños en vídeo aéreo, donde la caja mediana ocupa solo el 0,14 % del área de la imagen (media del 0,26 %). Con 20,2 millones de parámetros, 199,4 GFLOPs a 1024 px y una latencia de red de 4,98 ms (201 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, es relevante para quien necesite una línea base rápida y ligera en vigilancia de tráfico aéreo, inspección con drones o investigación en detección de objetos pequeños.

Su principal advertencia es el rendimiento absoluto: mAP@50 de 29,43 % y mAP@50-95 de 16,97 % en el split de test, muy por debajo de lo que sería un detector listo para producción, y con resultados desequilibrados por clase (69,28 % de mAP@50 en coche frente a 7,97 % en camión y 11,03 % en autobús). Debe interpretarse como una comparativa relativa dentro del zoo UAVDT y no como un modelo de despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9m (Ultralytics), red convolucional de detección en una etapa |
| Parametros totales | 20.203.201 (20,2 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la model card; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | no disponible (no aplica: modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); tamaño del repositorio 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un YOLOv9m de Ultralytics, es decir, una red convolucional de detección en una sola etapa con la arquitectura PGI/GELAN característica de YOLOv9, ajustada desde el modelo base `Ultralytics/YOLOv9`. El modelo consume imágenes aéreas de UAVDT y predice cajas y clases para tres categorías: `car`, `truck` y `bus`. El coste computacional declarado es de 199,4 GFLOPs a resolución de 1024 píxeles.

El ajuste fino se realizó con el recetario de DetectionBench sobre el split de entrenamiento de UAVDT, que contiene unas 40,7 mil imágenes etiquetadas procedentes de 50 secuencias de vídeo (las 50 secuencias de solo seguimiento, sin etiquetas de detección, quedan excluidas). Se entrenó durante 30 épocas configuradas, con parada temprana en la época 11 (paciencia 8), tamaño de lote automático, resolución de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La validación se separó por secuencia (no por fotograma) para evitar fugas de información, aunque la correlación entre fotogramas consecutivos reduce la diversidad efectiva del conjunto. No se informa de técnicas de aumento de datos, destilación ni ajuste por RLHF (no aplica).

## Capacidades

- Detección de objetos en imagen aérea: devuelve cajas delimitadoras con clase y confianza para `car`, `truck` y `bus`.
- Detección de objetos pequeños: operable a 1024 px con objetos cuya caja mediana ocupa el 0,14 % del área (media del 0,26 %).
- Integración con Ultralytics: carga directa mediante `YOLO(...)` y ejecución de `predict` con umbral de confianza configurable.
- Inferencia optimizada: el autor reporta ejecución con TensorRT en bf16, con latencias de red de 4,98 ms por imagen a 1024 px (batch 1).
- Procesamiento de fotogramas de vídeo: apto para secuencias derivadas de UAVDT, aunque no se documenta un módulo de seguimiento (`track`) específico.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no aplica).
- Capacidades especiales: no se documentan modos adicionales como thinking, visión múltiple, audio o segmentación; los pesos son de detección únicamente.

## Casos de uso

- Vigilancia de tráfico con drones: el modelo puede procesar fotogramas a 1024 px en tiempo real (4,98 ms de red por imagen en RTX 4070 SUPER) para contar y localizar vehículos en carreteras captadas desde aeronaves no tripuladas, con una tasa de salida de 201 FPS que deja margen para NMS y preprocesado.
- Investigación en detección de objetos pequeños: sirve como línea base reproducible (receta, split y métricas compartidas con el resto del zoo UAVDT) para comparar arquitecturas YOLO, RF-DETR y YOLO26 en un régimen de objetos muy pequeños y clases desequilibradas.
- Auditoría de conjuntos de datos: sus resultados por clase (coche 69,28 % de mAP@50 frente a camión 7,97 % y autobús 11,03 %) permiten ilustrar el efecto del desequilibrio extremo (coche 94,6 % de las cajas, camión 3,1 %, autobús 2,3 %) en los experimentos de validación.
- Prototipado de pipelines con Ultralytics: el código de inicio (descarga desde el Hub y `YOLO(...).predict(...)`) permite incorporar el detector en prototipos de análisis aéreo en pocas líneas, sin reentrenar.
- Selección de modelos en un zoo: la tabla comparativa del autor (29 posiciones, desde YOLO26m con 33,43 % de mAP@50 hasta YOLOv8s con 27,12 %) permite situar a YOLOv9m en el puesto 14 y decidir si compensa su relación precisión/latencia frente a alternativas.
- Análisis de vídeo aéreo con recursos limitados: con 20,2 M de parámetros y 0,1 GB de repositorio, el peso encaja en GPUs de consumo y en entornos embebidos, adecuado para experimentos en estaciones de trabajo con una sola GPU.
- Evaluación comparativa de latencias: el autor reporta latencias de todos los modelos del zoo bajo la misma configuración (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red), lo que permite usar este modelo como referencia en estudios de throughput.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT, a 1024 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7); precisión y recall al mejor F1. La precisión se midió en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (test) | 29,43 % |
| mAP@50-95 (test) | 16,97 % |
| Precision (test) | 35,92 % |
| Recall (test) | 35,7 % |
| Parametros | 20,2 M |
| FLOPs | 199,4 B @ 1024 px |
| Latencia | 4,98 ms (201 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase en test:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,28 % | 37,65 % |
| truck | 7,97 % | 5,16 % |
| bus | 11,03 % | 8,1 % |

Comparativa dentro del zoo UAVDT del autor (mismos datos y receta; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, YOLO a 1024 px):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| **YOLOv9m (este modelo)** | **29,43** | **16,97** | **35,92** | **35,7** | **4,98** |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 20,2 M de parámetros en precisión completa y activaciones a 1024 px, la inferencia en bf16 requiere del orden de 1-2 GB de memoria; la estimación exacta no la publica el autor.
- GPU recomendadas: el autor mide latencia en una RTX 4070 SUPER (gama de consumo). No se documentan pruebas en A100, H100, L4 ni otros aceleradores.
- GPU de consumo: cabe en tarjetas de gama media y alta (la referencia de latencia es una RTX 4070 SUPER); el tamaño de repositorio (0,1 GB) y los 20,2 M de parámetros indican compatibilidad amplia con GPUs de consumo.
- Opciones de despliegue: Ultralytics con PyTorch (el autor pide `ultralytics` y `huggingface_hub`), y exportación a TensorRT bf16 para reducir latencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput estimados: 4,98 ms por imagen de red a 1024 px, batch 1, equivalente a 201 FPS (TensorRT bf16, RTX 4070 SUPER); esta cifra no incluye NMS ni el resto del pipeline. No se aportan datos de batch > 1.

## Comparativa con modelos similares

Alternativas del mismo zoo UAVDT del autor (misma receta, split de test, misma configuración de medida). No hay parametarización publicada para los modelos RF-DETR ni YOLO26 en esta información, por lo que esas columnas figuran como no disponibles.

| Modelo | Params | mAP@50 (%) | mAP@50-95 (%) | Precision / Recall (%) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| YOLOv9m (este modelo) | 20,2 M | 29,43 | 16,97 | 35,92 / 35,7 | 4,98 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | 38,14 / 39,84 | 4,03 | no disponible | Zoo UAVDT del autor |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 73,03 / 70,03 | 2,43 | no disponible | Zoo UAVDT del autor |
| YOLOv9s | no disponible | 31,82 | 18,71 | 39,83 / 38,12 | 2,35 | AGPL-3.0 (base Ultralytics/YOLOv9) | Zoo UAVDT del autor |
| YOLOv8m | no disponible | 31,42 | 18,8 | 40,27 / 37,79 | 4,16 | AGPL-3.0 (base Ultralytics) | Zoo UAVDT del autor |

En el zoo, YOLOv9m ocupa el puesto 14 de 29 por mAP@50. Los modelos de la familia RF-DETR muestran precisiones y recalls sensiblemente superiores (73-74 % de precisión frente al 35,92 % de YOLOv9m), aunque el autor advierte que las convenciones de mejor F1 y el umbral para precisión/recall difieren entre frameworks.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: mAP@50 de 29,43 % y mAP@50-95 de 16,97 %. El propio autor indica que los números deben leerse como comparativa relativa entre modelos, no como detector de calidad de producción.
- Fuerte desequilibrio de clases: `car` concentra el 94,6 % de las cajas etiquetadas, `truck` el 3,1 % y `bus` el 2,3 %. La precisión en clases minoritarias se mide sobre muy pocos ejemplos y todos los modelos del zoo rinden mucho peor en ellas (7,97 % y 11,03 % de mAP@50).
- Objetos muy pequeños: la caja mediana ocupa el 0,14 % del área de la imagen (media del 0,26 %), un régimen exigente que explica los mAP bajos de todas las arquitecturas.
- Datos altamente correlacionados: las aproximadamente 40,7 mil imágenes etiquetadas provienen de 50 secuencias de vídeo; los fotogramas consecutivos son casi duplicados, por lo que la diversidad efectiva es muy inferior al recuento de imágenes.
- Distribución distinta por split: 15,7 instancias por imagen en entrenamiento, 28,0 en validación y 22,7 en test, por lo que las métricas de validación no predicen directamente las de test.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" y sin permiso de redistribución, así que el conjunto no está replicado en el Hub; debe obtenerse de la fuente oficial y verificarse sus condiciones.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código y, en la interpretación restrictiva habitual, sobre servicios en red que incorporen el modelo; hay que revisarlo antes de un uso comercial o de un despliegue SaaS.
- Riesgo de sobreajuste al dominio: el ajuste fino está ligado a la resolución de 1024 px y a la apariencia de UAVDT; no hay datos sobre generalización a otras cámaras, alturas de vuelo, iluminación o regiones geográficas.
- Sin validación de terceros: las métricas del model-index aparecen con `verified: false` y proceden del propio autor.
- Precisión medida en PyTorch, no sobre el motor bf16, y la latencia de 4,98 ms excluye NMS; el rendimiento real en producción será peor que ambas cifras.
- No se publican idiomas, cuantizaciones alternativas ni documentación de sesgos; no hay información sobre comportamiento en escenas nocturnas, con oclusión o con vehículos distintos de los tres etiquetados.
- No dispone de funciones de seguimiento, segmentación ni conteo; para esas tareas habría que combinar el detector con componentes adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9m
- Conjunto de datos UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLOv9 (arXiv 2402.13616): https://arxiv.org/abs/2402.13616
- Demostración en vídeo (banner): https://huggingface.co/dronefreak/uavdt-yolov9m/resolve/main/assets/demo_banner.mp4
- Matriz de confusión normalizada: https://huggingface.co/dronefreak/uavdt-yolov9m/resolve/main/confusion_matrix_normalized.png
- Modelo base: https://huggingface.co/Ultralytics/YOLOv9
