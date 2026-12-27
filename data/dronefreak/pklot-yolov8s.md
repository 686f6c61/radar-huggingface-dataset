# dronefreak/pklot-yolov8s

## Resumen

pklot-yolov8s es un ajuste fino (*fine-tuning*) del detector de objetos YOLOv8s de Ultralytics, adaptado específicamente a la detección y clasificación de plazas de aparcamiento (vacías u ocupadas) sobre el conjunto de datos PKLot. Lo publica el usuario de Hugging Face `dronefreak` dentro del proyecto DetectionBench, una iniciativa que unifica la receta de entrenamiento y la evaluación de varios modelos sobre el mismo dataset para permitir comparaciones homogéneas.

El modelo resuelve un problema concreto de visión por computador aplicada a infraestructura: determinar la ocupación plaza a plaza en aparcamientos vigilados por cámara fija. Con 11,16 millones de parámetros y 64,4 GFLOPs por imagen a 960 px, es un modelo ligero pensado para despliegue en tiempo real o en dispositivos de borde. Su relevancia radica en que ofrece una línea base reproducible y comparada con otras familias (YOLO11, YOLO26, RF-DETR) bajo una misma metodología de evaluación.

La ficha debe leerse con cautela: las métricas declaradas (mAP@50 de 99,33 %) corresponden a una tarea más sencilla que la detección genérica de vehículos, porque todas las plazas están en posiciones fijas y memorizables en tres cámaras estacionarias. No es, por tanto, un detector de coches de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (red neuronal convolucional de una etapa, detección de objetos) |
| Parametros totales | 11.156.406 (11,2 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | No disponible en la información proporcionada (el autor reporta latencia con TensorRT en bf16) |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); el repositorio se sirve vía Ultralytics |
| Biblioteca | ultralytics |
| Tarea (pipeline) | object-detection |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de ajuste | dronefreak/PKLot |
| Entrada de imagen | 960 px (durante entrenamiento y evaluación) |
| Carga computacional | 64,4 GFLOPs @ 960 px |
| Fecha de creación | 2026-09-23 |
| Última actualización | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo parte de YOLOv8s, la variante "small" de la familia YOLOv8 de Ultralytics: un detector de una sola etapa con columna vertebral convolucional, cuello de tipo PAN-FPN y cabeza de detección desacoplada (clasificación y regresión de cajas separadas), que predicen cajas y clases sin propuesta regional. Con 11,2 M de parámetros y 64,4 GFLOPs por imagen a 960 px, ocupa el escalón intermedio de la familia, entre las variantes nano y medium.

El ajuste se realizó con la receta de DetectionBench sobre el conjunto PKLot: 60 épocas configuradas (detención anticipada en la época 41, paciencia 15), tamaño de lote automático, resolución de 960 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El objeto de detección son las plazas de aparcamiento, clasificadas en dos clases: `vacant` y `occupied`. La evaluación se hace con la herramienta `val` de Ultralytics con confianza 0,001 e IoU 0,7, y los valores de precisión y exhaustividad se reportan en el punto de mejor F1. No se documenta en la información disponible si hubo fases de RLHF/DPO (no aplican a un detector) ni detalles sobre datos adicionales más allá de PKLot.

## Capacidades

- Detección de objetos en imágenes: localiza y clasifica plazas de aparcamiento como `vacant` u `occupied`.
- Detección densa: entorno a 56 cajas por imagen de media (mediana 40, hasta 100 en el aparcamiento PUCPR).
- Clasificación por caja con dos etiquetas en un único pase (sin propuesta regional, sin NMS incluido en la latencia reportada).
- Inferencia en tiempo real: 1,62 ms por imagen (unas 619 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, solo red, sin NMS.
- Integración directa con la librería Ultralytics (`YOLO(...).predict(...)`).
- Evaluación reproducible mediante el marco DetectionBench.
- No soporta tool calling, agentes, razonamiento multi-paso, visión conversacional ni capacidades multilingües: es un detector puro.

## Casos de uso

- Gestión de ocupación en aparcamientos con cámara fija: el modelo clasifica cada plaza como libre u ocupada en una imagen; al operar a 960 px y ~619 FPS (sin NMS) es apto para refrescar el estado de todas las plazas varias veces por segundo en una RTX 4070 SUPER o equivalentes.
- Sistemas de señalización dinámica: integrar el recuento de plazas `vacant` en paneles de información vial o aplicaciones móviles de aparcamiento, actualizando el aforo cada pocos segundos.
- Analítica histórica de ocupación: registrar la evolución temporal de plazas libres/ocupadas por franja horaria para estudios de movilidad, tarificación dinámica o dimensionamiento de plazas.
- Despliegue en borde: con 11,2 M de parámetros y ~64 GFLOPs, el modelo cabe en GPUs de consumo o en dispositivos NVIDIA Jetson; puede procesar imágenes de una cámara de aparcamiento sin enviar el vídeo a la nube.
- Prototipado de visión en infraestructura: servir como línea base de referencia frente a YOLO11, YOLO26 o RF-DETR en la misma receta (DetectionBench) para decidir qué arquitectura desplegar.
- Detección de plazas bloqueadas o mal ocupadas: usar las cajas `occupied` para comprobar si un vehículo ocupa más de una plaza en aparcamientos con marcas conocidas y fijas.
- Validación en laboratorio de algoritmos de ocupación: como referencia reproducible para comparar nuevas técnicas (posprocesado, fusión temporal, cuantización) sobre PKLot en lugar de sobre conjuntos propietarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados externamente), sobre el split de test de `dronefreak/PKLot`, a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,33 % |
| mAP@50-95 | 95,33 % |
| Precision | 99,5 % |
| Recall | 96,18 % |

Resultados por clase (split de test):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,46 | 97,7 |
| occupied | 99,19 | 92,96 |

Comparativa interna de la "zoo" PKLot reportada por el autor (misma receta DetectionBench, test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,6 | 99,64 | 3,71 |
| **YOLOv8s** | **99,33** | **95,33** | **99,5** | **96,18** | **1,62** |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 | 3,86 |

Nota de metodología declarada por el autor: latencias con TensorRT bf16, lote 1, RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 512 px; NMS no incluido en YOLOv8 ni YOLO11; la precisión se midió en PyTorch y no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por tamaño (11,2 M de parámetros), el peso en bf16 ronda las decenas de megabytes; el grueso del consumo vendría de las activaciones a 960 px y del NMS posterior.
- GPU recomendadas: RTX 4070 SUPER (el autor reporta 1,62 ms/imagen con TensorRT bf16, batch 1, red sola). Otras GPU no se mencionan en la información disponible.
- Cabe en GPU de consumo: sí. Con 11,2 M de parámetros y ~64 GFLOPs, cualquier GPU NVIDIA reciente de gama media puede ejecutarlo; el autor lo demuestra en una RTX 4070 SUPER. No se dan cifras concretas para otras tarjetas.
- Opciones de despliegue: librería Ultralytics (entrenamiento, `val` y `predict`), TensorRT en bf16 (el formato en que se midió la latencia). No se confirma en la información el soporte de vLLM (no aplica), ONNX, OpenVINO, llama.cpp ni Ollama; el autor no los documenta para este modelo.
- Latencia y throughput estimados: 1,62 ms por imagen (~619 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS. La precisión se midió en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

Tabla resumen con alternativas de la misma familia (todas sobre PKLot, misma receta DetectionBench, datos del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8s (este) | 11,2 M | 99,33 | 95,33 | 1,62 | AGPL-3.0 | Hugging Face `dronefreak/pklot-yolov8s` |
| YOLO11n | no disponible | 99,42 | 94,99 | 0,84 | AGPL-3.0 (Ultralytics) | Hugging Face (zoo PKLot) |
| YOLO26s | no disponible | 99,31 | 94,32 | 1,73 | no disponible | Hugging Face (zoo PKLot) |
| RF-DETR Nano | no disponible | 98,93 | 91,63 | 1,58 | no disponible | Hugging Face (zoo PKLot) |
| YOLOv8m | no disponible | 98,41 | 95,4 | 3,86 | AGPL-3.0 | Hugging Face (zoo PKLot) |

Comparativa de contexto: todos los modelos son detectores de objetos sin ventana de contexto textual y orientados a la misma tarea de ocupación de plazas; difieren en arquitectura, tamaño y velocidad. En mAP@50 las diferencias entre las variantes nano y s quedan por debajo de 0,2 puntos, mientras que mAP@50-95 sí discrimina (YOLOv8s y YOLOv8m destacan en 95,3 y 95,4 frente a 94-95 del resto). En velocidad, YOLOv8n (0,77 ms) y YOLO11n (0,84 ms) son más rápidos que YOLOv8s (1,62 ms); YOLOv8m (3,86 ms) es el más lento del grupo.

## Limitaciones y advertencias

- No es un detector general de coches: la tarea de PKLot es la clasificación de plazas en posiciones fijas y conocidas por cámara. El adaptador trata cada plaza marcada como una caja a detectar y clasificar (`vacant` / `occupied`), por lo que las puntuaciones reflejan una tarea más fácil y dependiente de la ubicación, no detección genérica de vehículos ni los números de la literatura de clasificación.
- Memorización de cámara fija: las 12.417 imágenes provienen de tres cámaras estacionarias (PUCPR, UFPR04, UFPR05), de modo que cada plaza ocupa casi la misma posición de píxeles; el detector puede memorizar el diseño de plazas por cámara. Los splits están agrupados por (aparcamiento, día de captura), así que validación y test miden generalización a días nuevos en cámaras ya vistas, no a aparcamientos nuevos ni a cámaras reubicadas. Es esperable un mAP@50 muy alto y saturado (véase mAP@50-95 como métrica más discriminante).
- Densidad muy alta: entorno a 56 cajas por imagen de media (mediana 40, hasta 100; el aparcamiento PUCPR tiene más de 100 plazas marcadas, por lo que cerca de un tercio de las imágenes alcanzan ese techo).
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen polígono de contorno en la publicación, solo un rectángulo rotado, por lo que su caja alineada a los ejes es más holgada (IoU medio ~0,85 frente a las derivadas de contorno donde existen ambas).
- Condiciones meteorológicas raras: los días soleados y nublados dominan el periodo de captura; las imágenes con lluvia son poco frecuentes, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Evaluación no verificada: los resultados del model-index están marcados como `verified: false` y proceden del autor; no hay validación independiente.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial y la distribución o el servicio de red con el modelo obligan a liberar el código fuente derivado bajo las mismas condiciones. Debe revisarse antes de llevarlo a producción con fines comerciales.
- Sin información sobre sesgos ni idiomas aplicables (modelo de visión sin texto). No se documentan datos de RLHF/DPO ni de seguridad.
- Precauciones de medición: la latencia reportada (1,62 ms) no incluye NMS y se midió en TensorRT bf16, mientras que la precisión se midió en PyTorch; no se puede asumir que el bf16 mantenga los mismos valores exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8s
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Cita (año 2023): https://github.com/ultralytics/ultralytics
- Paper PKLot (2015), DOI: https://doi.org/10.1016/j.eswa.2015.02.009
- Paper PKLot (referencia de publicación): Expert Systems with Applications, vol. 42, nº 11, pp. 4937-4949, 2015
