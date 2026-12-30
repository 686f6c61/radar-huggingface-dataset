# dronefreak/pklot-yolo26s

## Resumen

pklot-yolo26s es un modelo de detección de objetos especializado en la ocupación de plazas de aparcamiento, desarrollado por el usuario dronefreak como adaptación del detector Ultralytics YOLO26s. Se ha ajustado (fine-tuning) sobre el conjunto de datos PKLot para detectar y clasificar cada plaza marcada como `vacant` u `occupied` en imágenes de cámaras fijas de aparcamiento. Resuelve el problema de monitorización automatizada de plazas libres en infraestructuras de estacionamiento, un caso habitual en proyectos de ciudad inteligente y vigilancia.

El modelo parte de YOLO26s, un detector en tiempo real con aproximadamente 10 millones de parámetros, y lo adapta a una tarea de detección densa (unas 56 cajas por imagen de media, con hasta 100 en la parcela PUCPR). Reporta 99,31 de mAP@50 y 94,32 de mAP@50-95 en el split de test, con una latencia de 1,73 ms (580 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Es relevante porque demuestra un flujo reproducible (la receta DetectionBench) para tareas de clasificación por plaza a partir de un detector genérico.

El modelo se publica con licencia AGPL-3.0, con pesos en safetensors/`best.pt` para la librería Ultralytics y un uso claramente acotado: las puntuaciones reflejan detección y clasificación de plazas en cámaras conocidas, no detección general de vehículos ni generalización a nuevas ubicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia YOLO (Ultralytics YOLO26s), basado en Ultralytics/YOLO26 |
| Parametros totales | 9.987.396 (≈ 10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrenamiento 960 px |
| Tipos de cuantizacion | No disponible como cuantizaciones precompiladas; se menciona un engine TensorRT bf16 para la medición de latencia |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (Ultralytics), con configuración PyTorch |

## Arquitectura y entrenamiento

pklot-yolo26s es un ajuste fino del detector Ultralytics YOLO26s, una arquitectura de detección de objetos de una sola etapa orientada a inferencia en tiempo real. El modelo base se ha adaptado a la tarea de PKLot, que consiste en detectar cada plaza marcada como una caja y clasificarla en una de dos clases: `vacant` u `occupied`. La model card indica 51,3 B FLOPs a 960 px de resolución.

El entrenamiento se realizó con la receta DetectionBench: 60 épocas con parada temprana a la 35 (paciencia 15), batch automático, resolución de 960 px, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto PKLot consta de 12.417 fotogramas provenientes de tres cámaras estacionarias (PUCPR, UFPR04 y UFPR05), con los splits agrupados por (lot, día de captura). No hay información disponible sobre técnicas de alineamiento como RLHF, DPO o ajuste por preferencias, dado que es un modelo de visión sin componente de lenguaje.

## Capacidades

- Detección de objetos y clasificación binaria por plaza: detecta cada plaza marcada y la etiqueta como `vacant` u `occupied`.
- Detección densa: resuelve escenas con muchas cajas simultáneas (media de 56 por imagen, mediana 40, máximo 100).
- Inferencia en tiempo real: 580 FPS (1,73 ms por red en TensorRT bf16 a batch 1 sobre RTX 4070 SUPER).
- Procesamiento de imágenes de aparcamiento captadas por cámaras fijas (no se declara soporte para vídeo o secuencias).
- Integración en la librería Ultralytics mediante `YOLO(...).predict(...)`, con umbral de confianza ajustable.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso, texto, visión en sentido general, audio ni multimodalidad.

## Casos de uso

- Monitorización de ocupación en tiempo real en aparcamientos existentes: el modelo detecta en una imagen cada plaza y su estado, lo que permite construir un panel que actualiza plazas libres y ocupadas a 580 FPS por cámara en GPUs medias como la RTX 4070 SUPER.
- Gestión de rotación en aparcamientos comerciales o de aeropuerto: integrado en un pipeline de vídeo (muestreando fotogramas a 960 px), permite medir tiempos de estancia por plaza y estimar la rotación y la ocupación media diaria.
- Control de acceso y guiado de vehículos: la salida de cajas `vacant`/`occupied` puede alimentar un sistema de señalización que indique las zonas con plazas disponibles dentro de la parcela.
- Automatización de inventarios de plazas en auditorías: con cajas detectadas sobre una imagen conocida de la parcela, se puede verificar el número y la disposición de plazas marcadas y compararlas con la planimetría.
- Vigilancia y detección de usos indebidos: al clasificar cada plaza como `occupied`, se pueden detectar ocupaciones persistentes en zonas reservadas (solo si se dispone de una cámara fija con esa demarcación).
- Análisis offline de ocupación histórica: procesando lotes de imágenes de las tres cámaras PKLot, sirve para reproducir estudios de ocupación y generar datos etiquetados para nuevos modelos.
- Validación de pipelines de visión: por su latencia baja y su receta reproducible (DetectionBench), resulta útil como modelo de referencia para comparar variantes en tareas de detección densa en cámaras fijas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, sin verificar, PyTorch sobre el split de test a 960 px con la validación de Ultralytics: conf 0,001, IoU 0,7):

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP@50 | 99,31 | test split |
| mAP@50-95 | 94,32 | test split |
| Precision | 99,52 | test split (confianza de mejor F1) |
| Recall | 92,31 | test split (confianza de mejor F1) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,44 | 96,76 |
| occupied | 99,17 | 91,87 |

Comparativa dentro del zoo PKLot del autor (misma receta DetectionBench, latencia en TensorRT bf16 a batch 1 en RTX 4070 SUPER, red solamente; YOLO a 960 px, RF-DETR a 512 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| **YOLO26s** | **99,31** | **94,32** | **99,52** | **92,31** | **1,73** |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Se reportan 51,3 B FLOPs del modelo a 960 px y 10,0 M de parámetros.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con aproximadamente 10 M de parámetros, el coste en memoria de pesos es bajo (decenas de MB en fp32) y el consumo dominante proviene de las activaciones a 960 px y del número de cajas (hasta 100 por imagen).
- GPU recomendadas: la medición de latencia se realizó en una RTX 4070 SUPER; se puede ejecutar en GPUs NVIDIA con soporte TensorRT para bf16 (A100, H100, RTX 4090, RTX 4070 y similares).
- Cabe en GPU de consumo: sí, con los datos disponibles cabe en una GPU de consumo como la RTX 4070 SUPER empleada por el autor (1,73 ms por red, 580 FPS, sin NMS).
- Opciones de despliegue: librería Ultralytics (PyTorch), exportación a TensorRT bf16 (usada en las mediciones). No se mencionan explícitamente vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de visión.
- Latencia y throughput: 1,73 ms (580 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, únicamente la red y sin NMS. La precisión se midió en PyTorch, no en el engine bf16.

## Comparativa con modelos similares

Comparativa con modelos del mismo zoo PKLot (misma receta y evaluación; latencia TensorRT bf16 en RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26s (este modelo) | 99,31 | 94,32 | 1,73 | AGPL-3.0 | Hugging Face (dronefreak/pklot-yolo26s) |
| YOLO26n | 99,42 | 94,60 | 0,91 | AGPL-3.0 (Ultralytics) | Zoo PKLot del autor |
| YOLOv8s | 99,33 | 95,33 | 1,62 | AGPL-3.0 (Ultralytics) | Zoo PKLot del autor |
| RF-DETR Nano | 98,93 | 91,63 | 1,58 | No disponible | Zoo PKLot del autor |

En mAP@50-95, YOLOv8s (95,33) y YOLO26n (94,60) superan a este YOLO26s (94,32), mientras que RF-DETR Nano queda por debajo (91,63). En latencia, YOLO26n y YOLOv8n son más rápidos. En precisión y recall, este modelo presenta un recall notablemente menor (92,31) que YOLO26n (99,37) o YOLOv8s (96,18).

## Limitaciones y advertencias

- Tarea específica: no es detección libre de coches; PKLot clasifica plazas en ubicaciones fijas por cámara. Este adaptador trata cada plaza marcada como una caja a detectar y clasificar, de modo que las métricas reflejan esa tarea más sencilla y consciente de la ubicación, no detección general de vehículos ni los resultados de la literatura de clasificación.
- Memorización de cámara fija: todos los fotogramas proceden de tres cámaras estacionarias (PUCPR, UFPR04, UFPR05), con cada plaza en una posición de píxel casi idéntica en los 12.417 fotogramas; un detector puede memorizar la disposición por cámara. Los splits se agrupan por (lot, día de captura), así que validación y test miden generalización a días no vistos en cámaras vistas, no a nuevas parcelas ni a nuevas colocaciones de cámara.
- mAP@50 saturado: se espera un mAP@50 muy alto y de saturación rápida; mAP@50-95 es la métrica que discrimina entre modelos.
- Densidad elevada: aproximadamente 56 cajas por imagen de media (mediana 40, hasta 100), con cerca de un tercio de las imágenes alcanzando el techo de 100 en la parcela PUCPR.
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) carecen de polígono de contorno en la publicación y solo tienen rectángulo rotado, por lo que su caja alineada con los ejes es más holgada (IoU medio de ~0,85 frente a las derivadas de contorno donde existen ambas).
- Condiciones meteorológicas raras: dominan los días soleados y nublados; los fotogramas con lluvia son comparativamente escasos, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft en servicios en red; conviene revisar el uso comercial y la distribución del código derivado.
- Confianza y umbrales: precisión y recall se reportan a la confianza de mejor F1 en el test split; el despliegue real requiere recalibrar el umbral según la aplicación.
- Precisión medida en PyTorch: la precisión se midió en PyTorch, no en el engine TensorRT bf16 con el que se midió la latencia, por lo que puede haber pequeñas diferencias.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26s
- Dataset PKLot (Hugging Face): https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLO26: https://arxiv.org/abs/2606.03748 (arXiv:2606.03748)
- Paper de PKLot: de Almeida et al., "PKLot -- A robust dataset for parking lot classification", Expert Systems with Applications, 42(11), 4937-4949, 2015, doi:10.1016/j.eswa.2015.02.009
- Modelo base: Ultralytics/YOLO26 (Hugging Face)
