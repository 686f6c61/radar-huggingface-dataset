# dronefreak/pklot-yolov8m

## Resumen

`dronefreak/pklot-yolov8m` es un detector de objetos derivado de YOLOv8m (Ultralytics) y afinado sobre el conjunto de datos PKLot para estimar la ocupación de plazas de aparcamiento. El autor, dronefreak, lo entrena como parte de su zoo de modelos PKLot y lo publica con la receta y la evaluación de su marco DetectionBench, de modo que todos los modelos publicados en ese zoo se entrenan y se miden con el mismo procedimiento.

El modelo resuelve una tarea concreta: localizar cada plaza delimitada en la imagen y clasificarla como `vacant` u `occupied`. No es un detector genérico de vehículos, sino un adaptador específico para cámaras fijas de aparcamiento. Aporta 25,89 millones de parámetros, 177,5 GFLOPs a 960 px y una latencia de red de 3,86 ms (259 FPS) en una RTX 4070 SUPER con TensorRT en bf16.

Su interés radica en que ofrece métricas muy altas en un escenario denso (unos 56 cuadros por imagen de media, hasta 100) y en que el autor documenta con detalle las trampas metodológicas del dataset (memorización de cámaras fijas, cajas menos ajustadas en una parte de UFPR04, escasez de días lluviosos), algo poco habitual en adaptadores publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics), detector de objetos de una etapa basado en CNN |
| Parametros totales | 25.890.598 (25,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable (modelo de detección de imágenes; entrada de 960 px en la evaluación) |
| Tipos de cuantizacion | no disponible oficialmente (los pesos se publican en safetensors y `best.pt` en PyTorch/TensorRT; la latencia reportada usa TensorRT bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, PyTorch (`best.pt`) |
| Tarea | Detección de objetos (`object-detection`) |
| Numero de clases | 2 (`vacant`, `occupied`) |
| Datos de entrenamiento | PKLot (3 cámaras: PUCPR, UFPR04, UFPR05; 12.417 fotogramas) |
| Coste computacional | 177,5 GFLOPs a 960 px |
| Latencia reportada | 3,86 ms (259 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 189 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLOv8m, una arquitectura de detección de una etapa con cuello y cabeza tipo anchor-free que predice cajas y clases directamente sobre una rejilla por niveles de resolución. El adaptador conserva las 25,9 M de parámetros del Backbone y del cabezal originales y las 2 clases de salida del dominio: `vacant` e `occupied`. No se ha publicado ninguna modificación estructural respecto a YOLOv8m base.

El ajuste fino se realizó sobre el conjunto PKLot durante 60 épocas configuradas, con parada temprana real a la época 43 y paciencia 15, con tamaño de entrada de 960 px, optimizador AdamW con `lr` 0.001, *auto batch* y semilla 0. No se indica en la información disponible si hubo fases de preentrenamiento adicionales, aumentado de datos específico ni técnicas como decodificación especulativa, pois YOLO no aplica esta familia de optimizaciones. La evaluación declarada corresponde al *split* de test a 960 px usando `val` de Ultralytics con confianza 0,001 e IoU 0,7; la precisión y el recuerdo se informan en la confianza de mejor F1.

## Capacidades

- Detección densa de plazas de aparcamiento con clasificación binaria (`vacant` / `occupied`) en imágenes de cámara fija.
- Manejo de escenarios muy densos: unos 56 cuadros por imagen de media, mediana de 40 y máximo de 100.
- Inferencia en tiempo real: 259 FPS de red en TensorRT bf16 sobre RTX 4070 SUPER.
- Integración con el ecosistema Ultralytics: API `YOLO(...).predict(...)`, exportación a TensorRT, ONNX y otros formatos soportados por la librería.
- Descarga directa desde Hugging Face con `hf_hub_download` y carga mediante la librería `ultralytics`.
- Sin capacidades de generación de texto, razonamiento, matemáticas, visión general, tool calling, agentes ni multilingüismo: es un detector de objetos, no un modelo de lenguaje.
- Sin modo *thinking* ni etiquetas think porque no es un modelo de razonamiento.

## Casos de uso

- Monitorización de ocupación en aparcamientos de empresa: el modelo puede ejecutarse sobre los fotogramas de las cámaras fijas existentes (PUCPR, UFPR04, UFPR05 o similares) y emitir el conteo de plazas libres y ocupadas por franja horaria, con 3,86 ms de latencia de red que permiten procesar flujos de vídeo a varios FPS.
- Información de plazas libres para conductores: integración en paneles de señalización o apps de movilidad con datos por zona, aprovechando la clasificación por plaza `vacant`/`occupied` y su alta precisión en escenarios densos (99,55 % de precisión en el test).
- Analítica de ocupación para gestores de aparcamientos: series temporales de ocupación por plaza y por lotes, con detección de patrones de saturación; el modelo está entrenado para ubicaciones de cámara fijas, que es exactamente el régimen de estos despliegues.
- Detección de doble aparcamiento o uso indebido de plazas: aunque no tiene clase de vehículo, la coincidencia de estado `occupied` en plazas contiguas y el elevado número de cajas detectadas (hasta 100 por imagen) permiten señalar plazas que no deberían estar ocupadas.
- Vigilancia de accesos y auditoría de ocupación nocturna: el modelo mantiene la inferencia en GPU consumer con bf16, de modo que se puede desplegar en un nodo perimetral con una GPU RTX 4070 SUPER.
- Evaluación de políticas de movilidad: uso del adaptador como referencia para medir la tasa de ocupación antes y después de cambios tarifarios, con la advertencia de que las métricas solo son válidas para las cámaras vistas durante el entrenamiento.
- Pruebas comparativas de modelos en pipelines de visión: sirve como línea base de YOLOv8m dentro del zoo PKLot del autor y permite contrastar contra YOLO11n, YOLO26n/s/m, YOLOv8n/s y RF-DETR Nano con la misma receta de DetectionBench.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (split de test a 960 px, `val` de Ultralytics con confianza 0,001 e IoU 0,7; precisión y recuerdo en la confianza de mejor F1; todos los valores marcados como no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 98,41 % |
| mAP@50-95 | 95,40 % |
| Precision | 99,55 % |
| Recall | 97,67 % |

Resultados por clase declarados en la model card:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 98,49 | 96,92 |
| occupied | 98,33 | 93,87 |

Comparativa del zoo PKLot con la misma receta (datos de la model card; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, YOLO a 960 px y RF-DETR a 512 px; NMS no incluido para YOLOv8 y YOLO11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| YOLOv8m (este modelo) | 98,41 | 95,40 | 99,55 | 97,67 | 3,86 |

Observación técnica: el autor señala explícitamente que en esta tarea el mAP@50 satura muy rápido (todos los modelos rondan 98-99,4 %) y que el mAP@50-95 es la métrica que discrimina. En esa métrica, YOLOv8m ocupa el primer puesto del zoo con 95,40, por delante de YOLOv8s (95,33) y YOLO11n (94,99). La latencia reportada se midió con TensorRT bf16, mientras que la precisión se midió en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial en la información del modelo. Con 25,9 M de parámetros y pesos en PyTorch/safetensors de tipo `float32` (aproximadamente 100 MB), el coste en VRAM está dominado por las activaciones a 960 px (del orden de varios cientos de MB en batch 1); un cálculo exacto no está publicado.
- GPU recomendadas: la latencia de referencia (3,86 ms, 259 FPS) se obtuvo en una RTX 4070 SUPER con TensorRT bf16, por lo que esa GPU es el punto de referencia del autor. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño reducido del modelo (25,9 M de parámetros, 0,1 GB de repositorio); sin embargo, no hay cifras de VRAM publicadas que permitan confirmar la configuración mínima.
- Opciones de despliegue: librería `ultralytics` (inferencia PyTorch), descarga con `huggingface_hub` y exportación a TensorRT u otros formatos soportados por Ultralytics. No se documenta soporte para Ollama, vLLM ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 3,86 ms y 259 FPS de red en TensorRT bf16, batch 1, RTX 4070 SUPER, excluyendo NMS. No hay datos de throughput en PyTorch ni de latencia end-to-end con preprocesado y postprocesado.

## Comparativa con modelos similares

La comparación natural es con los demás modelos del zoo PKLot del mismo autor, entrenados con la misma receta de DetectionBench:

| Modelo | mAP@50-95 | mAP@50 | Parametros | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| **YOLOv8m (este)** | 95,40 | 98,41 | 25,9 M | 3,86 | AGPL-3.0 | Hugging Face (189 descargas, 0 likes) |
| YOLOv8s | 95,33 | 99,33 | no disponible | 1,62 | no disponible | zoo PKLot del mismo autor |
| YOLO11n | 94,99 | 99,42 | no disponible | 0,84 | no disponible | zoo PKLot del mismo autor |
| YOLO26m | 94,92 | 99,41 | no disponible | 3,71 | no disponible | zoo PKLot del mismo autor |
| YOLOv8n | 94,85 | 99,42 | no disponible | 0,77 | no disponible | zoo PKLot del mismo autor |
| RF-DETR Nano | 91,63 | 98,93 | no disponible | 1,58 | no disponible | zoo PKLot del mismo autor |

Lectura de la tabla: YOLOv8m lidera en mAP@50-95 (95,40) pero es el más lento del grupo YOLO (3,86 ms) y el que menor mAP@50 obtiene (98,41). Para aplicaciones cheap el equilibrio de YOLOv8s (95,33 de mAP@50-95 con 1,62 ms) resulta más favorable en latencia, mientras que YOLOv8m aporta la mejor localización fina. La información disponible no incluye comparaciones con modelos externos al zoo (por ejemplo, detectores específicos de ocupación entrenados sobre PKLot en la literatura), por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- No es detección libre de coches: la tarea de PKLot es clasificación por plaza en ubicaciones fijas y específicas de cada cámara. El adaptador trata cada plaza delimitada como una caja a detectar y clasificar, así que sus métricas reflejan esa tarea más fácil y dependiente de la posición, no la detección de vehículos de propósito general ni los números de la literatura de clasificación.
- Memorización de cámara fija: todos los fotogramas provienen de 3 cámaras estáticas (PUCPR, UFPR04, UFPR05), de modo que cada plaza aparece en una posición de píxel casi idéntica a lo largo de 12.417 fotogramas. Un detector puede memorizar en buena medida la disposición de plazas por cámara. Los *splits* están agrupados por (lote, día de captura), por lo que validación y test miden generalización a días no vistos sobre cámaras vistas, no a lotes nuevos ni a nuevas colocaciones de cámara.
- Saturación del mAP@50: en consecuencia, el mAP@50 es muy alto y se satura rápido (todos los modelos rondan 98-99 %). Conviene usar mAP@50-95, que sí discrimina entre modelos.
- Densidad extrema: unos 56 cuadros por imagen de media, mediana de 40 y hasta 100; el lote PUCPR por sí solo supera las 100 plazas marcadas, de modo que aproximadamente un tercio de las imágenes alcanzan ese techo. Esto implica que el modelo puede perder plazas en el límite superior y que el postprocesado (NMS) es crítico.
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen polígono de contorno en la publicación, solo un rectángulo rotado, por lo que su caja alineada a los ejes es menos ajustada que el resto (IoU medio aproximado de 0,85 frente a las cajas derivadas de contorno donde ambas existen).
- Condiciones meteorológicas raras: predominan los días soleados y nublados, y los fotogramas lluviosos son comparativamente escasos, de modo que el rendimiento bajo lluvia se mide sobre menos ejemplos y con mayor incertidumbre.
- Métricas declaradas como no verificadas (`"verified": false` en el `model-index`), con precisión y recuerdo en la confianza de mejor F1, un umbral optimista que hay que tener en cuenta para producción.
- Licencia AGPL-3.0: es una licencia copyleft que obliga a liberar el código derivado si se distribuye o se ofrece como servicio en red. Para uso comercial propietario puede ser necesario adquirir la licencia comercial de Ultralytics o aislar la integración; conviene revisarlo antes de desplegar.
- Latencia de referencia sin NMS y con TensorRT bf16: el rendimiento end-to-end en producción (preprocesado, NMS, postprocesado) será superior a los 3,86 ms publicados.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; sin embargo, la dependencia de tres cámaras y de fotogramas mayoritariamente diurnos introduce un sesgo hacia esas condiciones de captura.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8m
- Dataset PKLot (usado para el ajuste): https://huggingface.co/datasets/dronefreak/PKLot
- Marco de evaluación y receta DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio y citación de la arquitectura base: https://github.com/ultralytics/ultralytics
- Artículo de PKLot: https://doi.org/10.1016/j.eswa.2015.02.009
- No se han proporcionado en la información disponible otros enlaces a papers, blogs o demos.
