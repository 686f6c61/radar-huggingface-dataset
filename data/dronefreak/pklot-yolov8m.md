# dronefreak/pklot-yolov8m

## Resumen

`dronefreak/pklot-yolov8m` es un ajuste fino (*fine-tuning*) del detector de objetos YOLOv8m de Ultralytics para clasificación de ocupación de plazas de aparcamiento en imágenes de cámaras fijas. Lo publica el usuario `dronefreak` sobre el conjunto de datos PKLot (Universidad Católica de Paraná y Universidad Federal de Paraná) y lo entrena con su propio recetario, DetectionBench. El modelo detecta cada plaza marcada como una caja y la clasifica en dos clases: `vacant` (libre) y `occupied` (ocupada).

Técnicamente es una red convolucional de detección en una sola etapa con 25,9 millones de parámetros y 177,5 GFLOPs a 960 píxeles de resolución de entrada. Sobre el split de test de PKLot declara un mAP@50 del 98,41 % y un mAP@50-95 del 95,40 %, con una latencia de 3,86 ms por imagen (259 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. El repositorio pesa 0,1 GB y se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios.

Su relevancia práctica está en la gestión de aparcamientos inteligentes: permite sustituir la clasificación por plaza de la literatura original (que asume posiciones fijas conocidas) por un detector de cajas genérico evaluado con métricas estándar de detección. Conviene leer con atención la model card: los resultados se obtienen sobre cámaras fijas ya vistas en entrenamiento, lo que infla el mAP@50 y reduce la validez de la métrica como indicador de generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector convolucional en una sola etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 25.890.598 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no procesa texto) |
| Tipos de cuantizacion | No disponible (la model card solo cita evaluación en TensorRT bf16; no documenta cuantizaciones INT8/FP16 propias) |
| Idiomas soportados | No disponible (sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics); el repo declara safetensors en metadatos, tamaño 0,1 GB |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos en una sola etapa con backbone y cuello basados en convoluciones y bloques C2f, cabeza de detección desacoplada (anchor-free) y post-procesado NMS. El modelo base es `Ultralytics/YOLOv8` y aquí se ha ajustado sobre PKLot con dos clases (`vacant`, `occupied`). El entrenamiento declarado en la model card es: 60 épocas con parada temprana en la 43, paciencia 15, tamaño automático de batch, resolución de 960 píxeles, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0.

No se documenta un proceso de alineación por preferencias (RLHF/DPO), ni composición detallada del dataset de entrenamiento más allá de que proviene de PKLot. El conjunto original comprende 12.417 fotogramas de tres cámaras fijas (PUCPR, UFPR04 y UFPR05) y los splits están agrupados por (aparcamiento, día de captura). En el fingerprint del autor, las imágenes contienen de media unas 56 cajas, con mediana de 40 y máximo de 100; aproximadamente 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) solo tienen rectángulo rotado en lugar de polígono de contorno, lo que produce cajas eje-alineadas más holgadas (IoU medio ~0,85 frente a las derivadas de contorno).

## Capacidades

- Detección de cajas delimitadoras con clasificación binaria por plaza: `vacant` y `occupied`.
- Detección densa: soporta hasta 100 plazas por imagen en un único pase, con unas 56 detecciones de media.
- Inferencia en alta resolución (960 píxeles de entrada) para preservar marcas de plaza y estado.
- Integración con el pipeline de Ultralytics (`YOLO`, `predict`, `val`, exportación a TensorRT/ONNX no documentada aquí pero estándar en la librería).
- No soporta tool calling, agentes, razonamiento mult-paso ni generación de texto: es una tarea exclusivamente de visión por computador.

## Casos de uso

- Gestión de aparcamientos en tiempo real: el modelo clasifica plaza a plaza sobre las fotos de cámaras fijas y a 259 FPS en TensorRT bf16 permite procesar múltiples flujos de vídeo simultáneamente en una única GPU.
- Cuadro de mando de ocupación: agregando las detecciones `occupied`/`vacant` por aparcamiento se obtienen tasas de ocupación por franja horaria, sin necesidad de etiquetado manual, siempre que las cámaras sean las mismas del dataset.
- Paneles de disponibilidad para app de usuario: con la posición de las cajas detectadas se puede indicar al conductor qué zona del aparcamiento tiene plazas libres, a partir de la geometría ya conocida de cada plaza.
- Detección de plazas ocupadas indebidamente y control de accesos: registro de eventos de ocupación en zonas reservadas o de carga/descarga combinando las cajas `occupied` con reglas de negocio.
- Auditoría de datos de aparcamiento: el modelo sirve para etiquetar o reetiquetar grandes volúmenes de fotogramas de PKLot de forma automática antes de entrenar otros modelos.
- Investigación y benchmarking de detección densa: el zoo PKLot del autor (YOLO11n, YOLO26n, YOLOv8n, YOLOv8s, RF-DETR Nano) y este YOLOv8m aportan una referencia reutilizable con el mismo recetario y evaluación.
- Validación de prototipos de smart parking sobre Raspberry/jetson o GPU de borde: el coste de 25,9 M parámetros y 0,1 GB de pesos permite desplegar en entornos con presupuesto de memoria moderado.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card, split de test de PKLot, 960 px, ULtralytics `val` con conf 0,001 e IoU 0,7; precisión y recall al umbral de mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 98,41 % |
| mAP@50-95 | 95,40 % |
| Precision | 99,55 % |
| Recall | 97,67 % |
| Latencia | 3,86 ms (259 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

A continuación, la comparativa del zoo PKLot del mismo autor con el mismo recetario:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 | 0,84 |
| YOLO26n | 99,42 | 94,60 | 99,66 | 99,37 | 0,91 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 | 0,77 |
| YOLO26m | 99,41 | 94,92 | 99,60 | 99,64 | 3,71 |
| YOLOv8s | 99,33 | 95,33 | 99,50 | 96,18 | 1,62 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 | 1,73 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 | 1,58 |
| **YOLOv8m (este)** | **98,41** | **95,40** | **99,55** | **97,67** | **3,86** |

Desglose por clase (model card):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| vacant | 98,49 | 96,92 |
| occupied | 98,33 | 93,87 |

Nota: en el zoo PKLot los modelos nano obtienen mAP@50 más altos que YOLOv8m; el autor atribuye los mAP@50 saturados al memorizado de la cámara fija y sugiere usar mAP@50-95 como métrica discriminante.

## Requisitos de hardware

- Inferencia mínima en GPU: pesos bf16/fp16 de ~52 MB (25,9 M parámetros × 2 bytes). El autor midió 3,86 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER (259 FPS, solo red).
- GPU de referencia: RTX 4070 SUPER para la cifra declarada; GPUs superiores (RTX 4080/4090, L4, A10, A100) deberían reducir todavía más la latencia, aunque no se han publicado medidas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con ≥4–6 GB de VRAM para vídeo o lotes pequeños en bf16 (no documentado por el autor; estimación basada en el tamaño de los pesos y la resolución de entrada).
- Opciones de despliegue: Ultralytics (`YOLO`), exportación a TensorRT observada en las métricas de latencia; soporte ONNX/OpenVINO/CPU no documentado en el repo.
- Throughput estimado: 259 FPS por stream en RTX 4070 SUPER en bf16 sin NMS. La latencia en CPU o en GPUs de borde no está publicada.

## Comparativa con modelos similares

Mismo dataset y mismo recetario (zoo del autor):

| Modelo | Params | mAP@50 | mAP@50-95 | Latencia bf16 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv8n | No declarado en la model card | 99,42 | 94,85 | 0,77 | AGPL-3.0 (heredada de Ultralytics) | Zoo PKLot |
| YOLOv8s | No declarado en la model card | 99,33 | 95,33 | 1,62 | AGPL-3.0 | Zoo PKLot |
| RF-DETR Nano | No declarado en la model card | 98,93 | 91,63 | 1,58 | No disponible | Zoo PKLot |
| **YOLOv8m (este)** | 25,9 M | 98,41 | 95,40 | 3,86 | AGPL-3.0 | Hugging Face (`dronefreak/pklot-yolov8m`) |

Frente a alternativas no publicadas en el zoo PKLot, no hay resultados comparables disponibles.

## Limitaciones y advertencias

- **Memorizado de cámara fija**: los fotogramas de PKLot provienen de tres cámaras estáticas (PUCPR, UFPR04, UFPR05) y cada plaza ocupa una posición de píxeles casi idéntica en los 12.417 fotogramas. Los splits se agrupan por (aparcamiento, día de captura), de modo que la evaluación mide generalización a días nuevos en cámaras ya vistas, no a nuevos aparcamientos ni colocaciones de cámara. El mAP@50 saturado (~98–99 %) refleja este sesgo.
- **Tarea no equivalente a detección genérica de vehículos**: el modelo trata cada plaza marcada como una caja `vacant`/`occupied`; no debe interpretarse como un detector de coches de propósito general ni compararse con cifras de la literatura de clasificación de PKLot.
- **Cajas holgadas en UFPR04**: 7.671 plazas etiquetadas (1,1 %) no tienen polígono de contorno y su caja eje-alineada es menos precisa (IoU medio ~0,85), lo que puede afectar la calibración de la localización.
- **Clima poco representado**: los días soleados y nublados dominan las capturas, con pocos ejemplos de lluvia, de modo que el rendimiento en condiciones de lluvia tiene una cobertura reducida.
- **Licencia AGPL-3.0**: obliga a liberar el código derivado si se ofrece como servicio de red; para uso comercial propietario es necesario negociar una licencia distinta con Ultralytics.
- **Riesgo de alucinación / falsos positivos**: en imágenes fuera de dominio (otro tipo de aparcamiento, otro ángulo, resolución distinta) no hay evidencia de robustez y deberán hacerse validaciones propias.
- **No soporta idiomas ni texto**: no tiene ninguna capacidad de lenguaje, cadena de pensamiento ni tool calling.
- **Métricas no verificadas**: todas las cifras del model-index tienen `verified: false`; la precisión y el recall se reportan al mejor F1, no en un umbral operativo estándar.
- **NMS no incluido en la latencia**: la cifra de 3,86 ms es solo red; añadir NMS y preprocesado incrementará la latencia real del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolov8m
- Dataset PKLot en Hugging Face: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench (recetario y evaluación): https://github.com/dronefreak/DetectionBench
- Entrada PKLot en Papers with Code (dataset): https://paperswithcode.com/dataset/pklot
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Artículo de PKLot (de Almeida et al., 2015, doi:10.1016/j.eswa.2015.02.009): https://doi.org/10.1016/j.eswa.2015.02.009
