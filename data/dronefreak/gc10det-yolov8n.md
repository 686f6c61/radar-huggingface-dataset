# dronefreak/gc10det-yolov8n

## Resumen

`dronefreak/gc10det-yolov8n` es un detector de objetos YOLOv8n ajustado (fine-tuning) sobre el conjunto de datos GC10-DET, un benchmark de detección de defectos superficiales en superficies metálicas. Lo desarrolla el autor de DetectionBench, un framework orientado a reproducir recetas de entrenamiento y evaluación idénticas entre distintos detectores modernos, de modo que las comparativas sean justas. El modelo parte de los pesos preentrenados de Ultralytics/YOLOv8 y se reentrena para las diez clases de defectos industriales del dataset.

Con 3.023.198 parámetros, es un detector extremadamente compacto: la variante "n" (nano) de la familia YOLOv8, pensada para inferencia en tiempo real incluso en hardware modesto. No es un modelo de lenguaje ni un modelo multimodal; es una red convolucional de detección de una sola etapa, con salida de cajas delimitadoras y clases, entrenada exclusivamente para visión por computador industrial.

Su relevancia actual radica en dos factores: por un lado, demuestra que un modelo de 3,2 M de parámetros puede alcanzar un mAP@50 de 73,25 % en un benchmark de defectos metálicos, compitiendo con detectores más grandes de la misma familia y con alternativas como RF-DETR; por otro, forma parte de un zoo de modelos reproducible que permite comparar arquitecturas bajo condiciones controladas. Es útil como línea base ligera para control de calidad automatizado en fabricación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de detección de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 3.023.198 (3,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen; 640 px en la configuración de referencia) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, formato Ultralytics); repo con safetensors declarados en los tags |
| FLOPs | 8,7 B a 640 px |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/GC10-DET |
| Modelo base | Ultralytics/YOLOv8 |

## Arquitectura y entrenamiento

YOLOv8n es una red convolucional de detección de una sola etapa con cuello tipo PAN-FPN y cabecera de predicción desacoplada (anchor-free), que produce simultáneamente cajas y puntuaciones de clase. La variante nano reduce la profundidad y el ancho de los bloques respecto a las variantes s, m, l y x, lo que explica sus 3,2 M de parámetros y sus 8,7 GFLOPs a 640 px de resolución. El modelo se inicializa desde los pesos preentrenados de Ultralytics/YOLOv8 y se ajusta sobre GC10-DET.

El entrenamiento se realizó con el framework Ultralytics YOLO sobre el dataset GC10-DET, que contiene diez clases de defectos superficiales en superficies metálicas: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line. La evaluación se hizo con el pipeline estándar de DetectionBench (`detectionbench-evaluate`) sobre el split de test. La model card no detalla el número de épocas, el tamaño del dataset, la composición exacta de los splits ni si se aplicaron técnicas de aumento de datos específicas; esos datos no están disponibles en la información proporcionada. Tampoco se documenta el uso de RLHF, DPO ni ninguna fase de alineación, algo que no aplica a un detector de objetos.

## Capacidades

- Detección de objetos en imágenes: localiza y clasifica las diez clases de defectos superficiales de GC10-DET en una sola pasada.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase, apta para umbrales ajustables (`conf` en la API de Ultralytics).
- Inferencia en tiempo real gracias a su tamaño reducido (3,2 M de parámetros, 8,7 GFLOPs a 640 px).
- Integración directa con la librería Ultralytics: carga mediante `YOLO(weights)` y predicción con `model.predict(source=..., conf=...)`.
- Capacidad de servir como línea base reproducible dentro de DetectionBench para comparar con otros detectores bajo la misma receta.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un modelo de visión para detección.
- Capacidades multilingües: no aplica.

## Casos de uso

- Control de calidad en líneas de fabricación de chapa metálica: el modelo inspecciona imágenes de superficie y detecta defectos como rolled_pit, punching_hole o welding_line en tiempo real, aprovechando su bajo coste computacional para procesar cada pieza en la línea.
- Inspección automatizada con cámaras industriales: al ser un detector nano, puede desplegarse en dispositivos de borde (edge) junto a la cámara, reduciendo la latencia y el ancho de banda frente a enviar las imágenes a un servidor central.
- Triaje y priorización de revisiones manuales: las detecciones con alta confianza se aceptan automáticamente y las de confianza media se envían a un operario, usando los umbrales de precisión y recall reportados (67,99 % y 70,87 %) para calibrar el punto de corte.
- Monitorización de defectos por clase: gracias a las métricas por clase de la model card (por ejemplo, rolled_pit con mAP@50 de 99,5 % frente a crease con 32,63 %), se puede usar el modelo para las clases en las que rinde mejor y complementarlo con otro detector para las débiles.
- Benchmarking interno de detectores: sirve como referencia ligera en experimentos de comparación de arquitecturas dentro de DetectionBench, ya que comparte receta de entrenamiento y evaluación con el resto del zoo.
- Prototipado rápido de sistemas de visión industrial: con `pip install ultralytics` y la descarga de `best.pt` desde Hugging Face, un equipo puede tener un detector funcional en minutos para validar un caso de uso antes de invertir en un modelo mayor.
- Generación de datasets etiquetados de forma asistida: el modelo puede preanotar imágenes nuevas de superficies metálicas y un humano revisa y corrige, acelerando la creación de datos para reentrenamientos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET (no verificados de forma independiente, `verified: false` en el model-index):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 73,25 |
| mAP@50-95 | 38,74 |
| Precision | 67,99 |
| Recall | 70,87 |
| F1 | 69,4 |

Comparativa dentro del zoo de GC10-DET publicado por el autor (mismos datos, misma receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| **YOLOv8n (este modelo)** | **73,25** | **38,74** | **67,99** | **70,87** |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase en GC10-DET (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 32,63 | 13,23 |
| crescent_gap | 96,78 | 61,17 |
| inclusion | 40,45 | 9,81 |
| oil_spot | 47,72 | 21,42 |
| punching_hole | 90,23 | 49,13 |
| rolled_pit | 99,5 | 69,65 |
| silk_spot | 54,39 | 19,51 |
| waist_folding | 94,14 | 56,46 |
| water_spot | 87,65 | 57,78 |
| welding_line | 89,01 | 29,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB a 1-2 GB según resolución de entrada y tamaño de lote; con 3,2 M de parámetros el modelo cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y también en GPUs integradas o aceleradores de borde (Jetson, NPU).
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU de consumo de los últimos años, e incluso en CPU para inferencia por lotes no críticos en latencia.
- Opciones de despliegue: Ultralytics (nativo, con `best.pt`), exportación a ONNX, TensorRT, OpenVINO y TFLite a través de las utilidades de Ultralytics; también es posible servir el modelo con TorchServe o FastAPI envolviendo la API de Ultralytics. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explícita en la información proporcionada; por el perfil de FLOPs (8,7 B a 640 px) es un modelo de tiempo real, pero el autor no publica cifras de FPS ni latencia medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3,2 M | imagen 640 px | 73,25 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv8s | no disponible en la información | imagen 640 px | 72,54 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLO11n | no disponible en la información | imagen 640 px | 70,44 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| RF-DETR Nano | no disponible en la información | imagen 640 px | 70,17 | no disponible | Hugging Face (Roboflow) |

En esta comparativa, YOLOv8n queda por delante en mAP@50 de YOLOv8s, YOLO11n y RF-DETR Nano, y por detrás de RF-DETR Small y Medium, YOLO26s/n/m y YOLO11s. Destaca su recall relativamente alto (70,87 %) para su tamaño, aunque su precisión (67,99 %) es la más baja del grupo mostrado, lo que implica más falsos positivos. La licencia AGPL-3.0 es la restricción más relevante frente a alternativas con licencias permisivas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede exigir la publicación del código fuente derivado; conviene revisar la compatibilidad con el modelo de negocio antes de desplegarlo.
- Sesgo de dominio: entrenado exclusivamente con GC10-DET (superficies metálicas y diez clases de defectos); su rendimiento fuera de ese dominio industrial no está garantizado y probablemente se degrade.
- Clases débiles: crease (mAP@50 32,63 %), inclusion (40,45 %) y oil_spot (47,72 %) tienen un rendimiento notablemente bajo, lo que limita su uso en inspección de esos defectos sin un modelo complementario o más datos.
- Precisión moderada (67,99 %): genera una tasa de falsos positivos apreciable; en producción conviene calibrar el umbral de confianza y combinar con revisión humana.
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos y cajas mal localizadas; no hay garantía de calibración de confianza.
- Métricas no verificadas: los resultados del model-index están marcados como `verified: false` y proceden del propio autor; no se han reproducido de forma independiente en la información disponible.
- Documentación incompleta: no se detallan épocas, tamaño del dataset, composición de splits, aumentos de datos ni variantes cuantizadas; la reproducibilidad exacta depende del repositorio DetectionBench.
- Idiomas y texto: no aplica, pero conviene subrayar que no es un modelo de lenguaje y no debe evaluarse con métricas de NLP.
- Formato de pesos: el repo publica `best.pt` (PyTorch/Ultralytics); no se ofrecen pesos en GGUF ni ONNX preexportados, por lo que la conversión corre a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Documentación de Ultralytics: https://docs.ultralytics.com/
