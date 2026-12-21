# dronefreak/pklot-yolov8m

## Resumen

`dronefreak/pklot-yolov8m` es un detector de objetos YOLOv8m afinado sobre el conjunto de datos PKLot para la tarea de ocupación de plazas de aparcamiento. El modelo trata cada plaza marcada como una caja que debe detectarse y clasificarse como `vacant` u `occupied`, en lugar de abordar la tarea original de PKLot (clasificación por plaza en ubicaciones fijas de cámara). Lo publica el usuario dronefreak como parte de un zoo de modelos entrenados con la misma receta (DetectionBench) y evaluados sobre el mismo split de test.

La arquitectura base es Ultralytics YOLOv8 en su variante media, con 25,89 millones de parámetros y unos 177,5 GFLOPs a 960 píxeles. El modelo es relevante para desarrolladores que necesitan un detector especializado en escenas densas de aparcamiento (unas 56 cajas por imagen de media, hasta 100) y quieren comparar familias de detectores bajo una receta reproducible. Su licencia AGPL-3.0 condiciona el uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics, detector de una etapa) |
| Parametros totales | 25.890.598 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; etiquetas en inglés: `vacant`, `occupied`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/PKLot |
| Resolucion de evaluacion | 960 px |
| Coste computacional | 177,5 GFLOPs a 960 px |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una etapa basado en una red troncal CSPDarknet con cuello PAN-FPN y cabeza de detección desacoplada (anchor-free). El modelo se ha afinado desde los pesos preentrenados de Ultralytics/YOLOv8 sobre el conjunto PKLot, que contiene 12.417 fotogramas procedentes de tres cámaras fijas (PUCPR, UFPR04 y UFPR05). La receta de entrenamiento documentada es de 60 épocas con parada temprana en la época 43, paciencia de 15, batch automático, resolución de 960 píxeles, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0.

La tarea reformulada convierte cada plaza marcada en una caja con etiqueta binaria (`vacant`/`occupied`), lo que difiere de la clasificación por plaza original de PKLot. Los splits están agrupados por (aparcamiento, día de captura), de modo que la validación y el test miden generalización a días no vistos en cámaras ya vistas, no a aparcamientos o colocaciones de cámara nuevas. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa, propias de modelos de lenguaje.

## Capacidades

- Detección de objetos en escenas densas de aparcamiento, con hasta 100 cajas por imagen.
- Clasificación binaria por plaza: `vacant` (libre) y `occupied` (ocupada).
- Inferencia sobre imágenes fijas a 960 píxeles mediante la API de Ultralytics (`model.predict`).
- Integración directa con el ecosistema Ultralytics para entrenamiento, validación y exportación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de visión general más allá de la detección de plazas.
- No se documentan modos especiales como thinking mode, audio o vídeo en tiempo real.

## Casos de uso

- Monitorización de ocupación de aparcamientos: el modelo detecta y clasifica cada plaza marcada en una imagen de cámara fija, permitiendo calcular la tasa de ocupación en tiempo real a partir del recuento de cajas `occupied` frente a `vacant`.
- Gestión de smart parking en infraestructura existente: al reutilizar cámaras ya instaladas (como las del conjunto PKLot), se puede desplegar sobre flujos de vídeo sin sensores adicionales por plaza.
- Cuadros de mando de movilidad urbana: agregando las detecciones por aparcamiento y franja horaria se obtienen series temporales de ocupación útiles para planificación de plazas y políticas de estacionamiento.
- Investigación comparativa de detectores: al formar parte de un zoo con la misma receta y split, sirve como referencia para comparar YOLOv8m frente a YOLO11n, YOLO26n o RF-DETR Nano en tareas de detección densa.
- Validación de pipelines de visión artificial: su API Ultralytics y su formato `best.pt` facilitan pruebas de integración en pipelines de CI/CD de modelos de detección antes de pasar a producción.
- Análisis de ocupación en condiciones meteorológicas variables: aunque los días lluviosos son escasos en el conjunto, el modelo permite medir la degradación de la detección bajo lluvia frente a días soleados o nublados.
- Prototipado de sistemas de vigilancia de aparcamientos: la salida de cajas con clase y confianza se puede conectar a alertas o registros de ocupación en instalaciones con cámaras fijas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de PKLot a 960 píxeles (Ultralytics `val`, conf 0,001, IoU 0,7; precisión y recall al mejor F1). No están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 98,41 |
| mAP@50-95 (%) | 95,4 |
| Precision (%) | 99,55 |
| Recall (%) | 97,67 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 98,49 | 96,92 |
| occupied | 98,33 | 93,87 |

Comparativa del zoo PKLot publicado por el autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,9 M de parámetros y 177,5 GFLOPs a 960 px, el modelo es ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se documentan; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia a 960 px.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se aportan medidas concretas.
- Opciones de despliegue: Ultralytics (Python), con exportación a formatos compatibles con el framework (no se documentan formatos exportados en la ficha); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| YOLOv8m (este) | 25,9 M | no aplica | 98,41 | 95,4 | AGPL-3.0 | Hugging Face |
| YOLOv8n | no disponible | no aplica | 99,42 | 94,85 | AGPL-3.0 (Ultralytics) | Zoo PKLot |
| YOLOv8s | no disponible | no aplica | 99,33 | 95,33 | AGPL-3.0 (Ultralytics) | Zoo PKLot |
| YOLO11n | no disponible | no aplica | 99,42 | 94,99 | AGPL-3.0 (Ultralytics) | Zoo PKLot |
| YOLO26m | no disponible | no aplica | 99,41 | 94,92 | no disponible | Zoo PKLot |
| RF-DETR Nano | no disponible | no aplica | 98,93 | 91,63 | no disponible | Zoo PKLot |

## Limitaciones y advertencias

- No es un detector general de coches: la tarea es clasificación por plaza en ubicaciones fijas de cámara; las métricas reflejan esa tarea más sencilla y consciente de la ubicación, no la detección general de vehículos.
- Memorización de cámara fija: los 12.417 fotogramas provienen de tres cámaras estacionarias, por lo que cada plaza ocupa una posición de píxel casi idéntica; el detector puede memorizar la disposición por cámara.
- Los splits están agrupados por (aparcamiento, día de captura), así que la validación y el test miden generalización a días no vistos en cámaras ya vistas, no a aparcamientos o colocaciones nuevas.
- mAP@50 satura muy rápido y deja de discriminar entre modelos; conviene usar mAP@50-95 para comparar.
- Escenas muy densas: unas 56 cajas por imagen de media (mediana 40, hasta 100); el aparcamiento PUCPR tiene más de 100 plazas marcadas y aproximadamente un tercio de las imágenes alcanzan ese techo.
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de polígono de contorno y solo tienen rectángulo rotado, con un IoU medio de ~0,85 frente a las cajas derivadas de contorno.
- Condiciones meteorológicas raras: los días soleados y nublados dominan el periodo de captura; los fotogramas con lluvia son comparativamente escasos, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial en productos propietarios.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y negativos en detección, especialmente en escenas densas o con oclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8m
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Paper de PKLot (doi): https://doi.org/10.1016/j.eswa.2015.02.009
