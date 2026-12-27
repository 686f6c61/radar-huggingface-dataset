# dronefreak/pklot-yolo26s

## Resumen

pklot-yolo26s es un detector de objetos YOLO26s afinado por el usuario dronefreak sobre el conjunto de datos PKLot para clasificar la ocupación de plazas de aparcamiento. Cada plaza marcada se trata como una caja que el modelo etiqueta como `vacant` u `occupied`, de modo que la salida es directamente un mapa de ocupación por plaza. El modelo deriva de Ultralytics/YOLO26 y se ha entrenado con el framework DetectionBench, con una receta y una evaluación comunes al resto de modelos del zoo publicado por el autor.

El modelo pesa aproximadamente 10,0 M de parámetros (9.987.396 según los metadatos del Hub) y se distribuye en formato safetensors junto con pesos `best.pt` para la librería Ultralytics. Sobre el split de test a 960 px declara un mAP@50 del 99,31 %, un mAP@50-95 del 94,32 %, una precisión del 99,52 % y un recall del 92,31 %, con una latencia de red de 1,73 ms (unos 580 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia práctica está en la vigilancia de aparcamientos con cámaras fijas: resuelve la detección densa (unas 56 cajas por imagen de media, hasta 100) a velocidad de tiempo real y con licencia AGPL-3.0. Conviene tener presente que las métricas reflejan una tarea más sencilla que la detección genérica de vehículos, porque las plazas ocupan posiciones de píxel casi idénticas en las tres cámaras del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa; familia y versión exacta del backbone no detalladas en la información disponible |
| Parametros totales | 9.987.396 (≈10,0 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen a 960 px en la evaluación declarada) |
| Tipos de cuantizacion | No disponible en la información proporcionada; el autor reporta latencia con TensorRT en bf16 |
| Idiomas soportados | No disponible (tarea de visión, sin idioma de texto asociado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del Hub) y `best.pt` para Ultralytics; el repositorio ocupa 0.0 GB según el Hub |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Ultralytics/YOLO26, un detector de objetos de una etapa de la familia YOLO. La model card cita el artículo «Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models» (arXiv:2606.03748) y menciona que la inferencia en TensorRT no requiere NMS, lo que apunta a un diseño end-to-end sin post-procesado de supresión de no máximos; el detalle interno de capas y bloques no se describe en la información disponible.

El ajuste se realizó con DetectionBench sobre el conjunto PKLot (12.417 fotogramas de tres cámaras fijas: PUCPR, UFPR04 y UFPR05). La configuración declarada es de 60 épocas con parada temprana en la época 35, paciencia 15, batch automático, resolución de 960 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. Los splits están agrupados por (aparcamiento, día de captura), de modo que validación y test miden la generalización a días no vistos en cámaras ya vistas. No se menciona uso de RLHF ni DPO (no aplica a un detector), ni se detalla la composición del dataset de entrenamiento más allá de las clases `vacant` y `occupied`.

## Capacidades

- Detección de objetos densa con clasificación binaria por plaza: `vacant` (libre) y `occupied` (ocupada).
- Localización y clasificación simultánea de cada plaza marcada como una caja, con unas 56 cajas por imagen de media (mediana 40, máximo 100).
- Inferencia de tiempo real: 1,73 ms de red por imagen a 960 px en TensorRT bf16 sobre RTX 4070 SUPER (≈580 FPS).
- Ejecución sin NMS en el motor TensorRT reportado por el autor, lo que simplifica el pipeline de despliegue.
- Integración nativa con la librería Ultralytics (`YOLO(...).predict(...)`), incluyendo carga directa desde el Hub con `hf_hub_download`.
- Capacidades multilingües, de texto, razonamiento, código, matemáticas, visión general, tool calling y agentes: no aplican o no están disponibles; el modelo es exclusivamente de detección de objetos.
- No se declaran capacidades de segmentación, seguimiento temporal ni estimación de profundidad en la información disponible.

## Casos de uso

- Gestión de ocupación en aparcamientos con cámaras fijas: el modelo clasifica cada plaza como libre u ocupada en una sola pasada, lo que permite generar un mapa de ocupación por planta y alimentar paneles de disponibilidad en tiempo real.
- Aplicaciones móviles de búsqueda de plaza: con una inferencia de 1,73 ms en GPU de gama media-alta, un servidor puede procesar decenas de cámaras por segundo y devolver al usuario las plazas libres más cercanas.
- Control de aforo y analítica de rotación: el registro de transiciones libre/ocupada permite calcular tiempos de estancia medios, picos de ocupación y tasa de rotación por franja horaria.
- Automatización de marquesinas y señalización dinámica: la salida por plaza se traduce en indicadores de plazas libres por zona, con actualización continua a partir del flujo de vídeo.
- Integración en pipelines de visión con Ultralytics: al cargarse con `YOLO`, el modelo se puede encadenar con utilidades de tracking o exportación a TensorRT/ONNX sin reescribir el código de inferencia.
- Validación y auditoría de sistemas de aparcamiento: sirve como referencia de precisión (99,52 % de precisión declarada) para comparar contra reglas heurísticas o modelos propietarios en el mismo conjunto de cámaras.
- Investigación en detección densa: el zoo del autor incluye YOLOv8, YOLO11, YOLO26 y RF-DETR evaluados con la misma receta, lo que facilita estudios comparativos reproducibles.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de PKLot a 960 px, con `val` de Ultralytics (conf 0,001, IoU 0,7); precisión y recall al mejor F1. La precisión se midió en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 99,31 |
| mAP@50-95 (%) | 94,32 |
| Precision (%) | 99,52 |
| Recall (%) | 92,31 |
| Parametros | 10,0 M |
| FLOPs | 51,3 B @ 960 px |
| Latencia | 1,73 ms (580 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| vacant | 99,44 | 96,76 |
| occupied | 99,17 | 91,87 |

Comparativa del zoo del autor (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 512 px, sin incluir NMS en YOLOv8 y YOLO11.

## Requisitos de hardware

- Modelo de 9.987.396 parámetros y 51,3 GFLOPs a 960 px: la huella de pesos en FP32 ronda los 40 MB y en FP16/bf16 unos 20 MB, por lo que cabe con holgura en cualquier GPU de consumo.
- Cabe en GPU de consumo: la referencia del autor es una RTX 4070 SUPER con TensorRT bf16 a 1,73 ms por imagen. Con este tamaño también es razonable esperar ejecución en GPUs de gama media (RTX 3060/4060) y en GPUs integradas o CPU con menor throughput, aunque no hay datos medidos para esos casos en la información disponible.
- Para despliegue en servidor con muchas cámaras simultáneas se pueden emplear A100, H100 o L40S, pero no se proporcionan cifras de throughput para esas GPUs.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a TensorRT (formato en el que se midió la latencia), y en principio los formatos soportados por Ultralytics (ONNX, OpenVINO, CoreML, TFLite); llama.cpp, vLLM, Ollama o TGI no son aplicables a un detector YOLO y no se mencionan en la documentación disponible.
- Latencia declarada: 1,73 ms por imagen a 960 px, batch 1, TensorRT bf16 sobre RTX 4070 SUPER, solo red y sin NMS en el caso de YOLO26.
- No se han publicado datos de consumo de VRAM pico, ni de latencia en CPU, ni de throughput agregado multi-stream.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Recall | Latencia (ms) | Tamaño | Licencia |
|---|---:|---:|---:|---:|---|---|
| YOLO26s (este modelo) | 99,31 | 94,32 | 92,31 | 1,73 | 10,0 M | AGPL-3.0 |
| YOLO11n | 99,42 | 94,99 | 99,92 | 0,84 | No disponible | No disponible en la información proporcionada |
| YOLO26n | 99,42 | 94,60 | 99,37 | 0,91 | No disponible | No disponible en la información proporcionada |
| YOLOv8s | 99,33 | 95,33 | 96,18 | 1,62 | No disponible | No disponible en la información proporcionada |
| RF-DETR Nano | 98,93 | 91,63 | 99,81 | 1,58 | No disponible | No disponible en la información proporcionada |

Todos los modelos de la tabla proceden del zoo del mismo autor con la misma receta DetectionBench sobre PKLot, por lo que la comparación es homogénea en datos y evaluación. YOLO26s queda por debajo de YOLO11n y YOLO26n en mAP@50 y mAP@50-95 y también en recall, y por debajo de YOLOv8s en mAP@50-95, a cambio de una latencia intermedia. En la información disponible no constan los tamaños ni las licencias de los modelos comparados, ni comparaciones contra detectores afinados por terceros.

## Limitaciones y advertencias

- No es detección genérica de vehículos: la tarea de PKLot es clasificación por plaza en posiciones fijas por cámara. El adaptador trata cada plaza marcada como una caja a clasificar como `vacant` u `occupied`, por lo que las métricas no son comparables con la literatura de detección general de coches.
- Memorización de cámara fija: los 12.417 fotogramas provienen de 3 cámaras estáticas (PUCPR, UFPR04, UFPR05) y cada plaza aparece en posiciones de píxel casi idénticas. Los splits agrupan por (aparcamiento, día de captura), así que el test mide generalización a días nuevos en cámaras vistas, no a aparcamientos o encuadres nuevos. Se espera un mAP@50 muy alto y saturado; el autor recomienda usar mAP@50-95 para discriminar entre modelos.
- Densidad extrema: unas 56 cajas por imagen de media (mediana 40, máximo 100). En el aparcamiento PUCPR hay más de 100 plazas marcadas, de modo que cerca de un tercio de las imágenes alcanza ese techo.
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen polígono de contorno en la publicación, solo un rectángulo rotado, por lo que su caja alineada a ejes es menos precisa (IoU medio de ~0,85 frente a las derivadas de contorno donde coexisten).
- Condiciones meteorológicas escasas: dominan días soleados y nublados; los fotogramas de lluvia son comparativamente raros, por lo que el rendimiento con lluvia se evalúa sobre menos ejemplos.
- Licencia AGPL-3.0: implica obligaciones de copyleft para uso en red; si se integra en un servicio ofrecido a terceros, hay que evaluar la obligación de liberar el código fuente del servicio o negociar una licencia comercial con Ultralytics.
- Riesgo de alucinación en el sentido clásico de LLM no aplica, pero sí existe riesgo de falsos positivos y negativos en plazas con oclusión parcial, sombras o vehículos en movimiento, no cuantificado por separado en la información disponible.
- No se declaran sesgos demográficos ni multilingües por ser un detector de visión sin texto.
- Ausencia de validación independiente: las métricas están marcadas como no verificadas (`verified: false`) en el model-index y proceden del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26s
- Dataset PKLot en el Hub: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Artículo de YOLO26: arXiv:2606.03748 (Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models)
- Artículo original del dataset PKLot: de Almeida et al., «PKLot – A robust dataset for parking lot classification», Expert Systems with Applications 42(11), 2015, doi:10.1016/j.eswa.2015.02.009
- Imagen de demostración (en el repositorio del Hub): pklot_yolo26s_showcase.jpg
- Matriz de confusión (en el repositorio del Hub): confusion_matrix_normalized.png
