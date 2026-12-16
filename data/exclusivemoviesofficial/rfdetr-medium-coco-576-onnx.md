# ExclusiveMoviesOfficial/rfdetr-medium-coco-576-onnx

## Resumen

`rfdetr-medium-coco-576-onnx` es una exportación a ONNX de RF-DETR Medium, el detector de objetos basado en transformer (DETR) desarrollado por Roboflow. El modelo original se entrena sobre COCO para detección de objetos genérica en 80 clases (más la clase de fondo, 91 logits por consulta). Esta ficha describe el artefacto ONNX publicado por el usuario `ExclusiveMoviesOfficial`, que no entrena ni modifica pesos: convierte el checkpoint PyTorch `rf-detr-medium.pth` a un grafo ONNX opset 17 con entrada fija de 576×576 píxeles y lote 1 Κυ.

El interés práctico radica en que RF-DETR es una arquitectura DETR con backbone DINOv2 y decodificación de consultas (queries), que ofrece detección end-to-end sin NMS. La versión ONNX facilita el despliegue en entornos de inferencia ligeros (onnxruntime) sin dependencia de PyTorch, lo que resulta útil en producción, edge computing y pipelines de visión por computador. El archivo pesa 120.764.985 bytes (aproximadamente 0,1 GB) y se distribuye bajo licencia Apache 2.0, la misma que los checkpoints upstream de Roboflow para las variantes Nano, Small, Medium y Large.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer DETR con backbone DINOv2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el artefacto distribuido es float32) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), entrada float32 `[1, 3, 576, 576]`, salidas `dets` `[1, 300, 4]` y `labels` `[1, 300, 91]` |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en la familia DETR (Detection Transformer), que emplea un backbone de visión (DINOv2 en las variantes Medium y superiores) y un decoder transformer con consultas aprendidas para predecir cajas y clases de forma end-to-end. A diferencia de los detectores clásicos tipo YOLO, no requiere supresión de no máximos (NMS) posterior, ya que cada consulta produce una detección única. La variante Medium se entrena sobre el dataset COCO para detección de objetos en 80 clases.

El artefacto publicado aquí es una **conversión, no un reentrenamiento**. Según la model card, los pesos provienen del checkpoint `rf-detr-medium.pth` distribuido por Roboflow (`checkpoint_best_regular.pth`, sha256 `749ff6071828aaffac63e204c4f4135ed3d6cdae4d702e086c360edc3b5768c8`), y la exportación se realizó con `rfdetr` 1.13.2 (torch 2.14.1+cpu, onnx 1.23.2, onnxruntime 1.23.2). La paridad frente al checkpoint original se verificó sobre una entrada fija: `detections_identical` 1.0 (9 de 9 en el frame de paridad), con deriva en consultas de alta confianza de 3,576e-06 en cajas y 1,544e-03 en logits, dentro de la tolerancia de 0,01. Dos exportaciones independientes produjeron archivos byte-idénticos.

## Capacidades

- Detección de objetos en imágenes RGB de 576×576 píxeles, con normalización estándar ImageNet (media 0.485, 0.456, 0.406; desviación 0.229, 0.224, 0.225).
- Predicción end-to-end de hasta 300 detecciones por imagen (cajas normalizadas cx, cy, w, h y logits por clase).
- Decodificación: aplicar sigmoid a `labels`, tomar la mejor clase por consulta, aplicar umbral y escalar las cajas al tamaño de la imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No incluye modo de pensamiento, visión generativa, audio ni otras modalidades.
- Inferencia mediante onnxruntime, sin dependencia de PyTorch.

## Casos de uso

- **Detección de objetos en producción con onnxruntime**: el grafo ONNX se ejecuta directamente en entornos ligeros (servidores, contenedores, dispositivos edge) sin necesidad de instalar PyTorch, lo que simplifica el despliegue y reduce el tamaño de la imagen de contenedor.
- **Pipelines de visión por computador en tiempo real**: al ser un detector end-to-end sin NMS, la latencia es predecible y adecuada para aplicaciones de videovigilancia o análisis de vídeo donde se procesan frames consecutivos a 576×576.
- **Integración en aplicaciones web o móviles con backend ONNX**: el formato ONNX permite usar el mismo artefacto en distintos runtimes (onnxruntime, TensorRT, OpenVINO) según la plataforma destino.
- **Análisis de imágenes en entornos con recursos limitados**: el archivo de 0,1 GB y la entrada fija de 576×576 permiten desplegar el modelo en GPUs consumer o incluso en CPU con latencias aceptables para aplicaciones no críticas.
- **Prototipado y validación de modelos DETR**: investigadores que quieran evaluar RF-DETR Medium sin montar el entorno de entrenamiento de Roboflow pueden cargar directamente el ONNX y comparar resultados.
- **Sistemas de conteo y localización de objetos en escenas COCO**: aplicaciones de inventario, control de aforo o detección de vehículos y personas en imágenes estándar, aprovechando el entrenamiento sobre las 80 clases de COCO.
- **Base para fine-tuning posterior**: aunque este artefacto es solo inferencia, sirve como referencia de paridad para validar conversiones o cuantizaciones propias del checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de paridad de la conversión (detecciones idénticas 9/9 en un frame de referencia, deriva de cajas 3,576e-06 y de logits 1,544e-03 en consultas de confianza > 0,3) y el resultado sobre el frame `000000000139.jpg` (26 detecciones a confianza 0,25). No se proporcionan métricas COCO (AP, AR) ni comparativas con otros detectores.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. El archivo pesa 120,76 MB en float32, lo que sugiere un consumo de memoria moderado (del orden de cientos de MB a 1-2 GB según el runtime y el batch), pero no se ha publicado una medición concreta.
- **GPU recomendadas**: no disponible. Al ser un modelo de tamaño medio (Medium) con entrada 576×576, es plausible que funcione en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100), pero no hay datos publicados que lo confirmen.
- **¿Cabe en GPU consumer?**: no disponible de forma explícita; el tamaño del archivo (0,1 GB) sugiere que sí, pero no se aporta evidencia.
- **Opciones de despliegue**: onnxruntime (principal, según la model card), y potencialmente TensorRT u OpenVINO mediante conversión adicional, aunque no se mencionan en la información disponible.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa, RF-DETR Medium pertenece a la familia de detectores DETR de Roboflow (junto con Nano, Small, Large, Atto, Femto, Pico, XL y 2XL), pero no se aportan datos de parámetros, contexto ni rendimiento de esas variantes en esta ficha. Tampoco se comparan con alternativas como YOLO o DINO-DETR porque no hay información en la model card.

## Limitaciones y advertencias

- **No es un modelo de lenguaje**: no soporta texto, tool calling, agentes ni capacidades multilingües; cualquier uso fuera de detección de objetos en imágenes no está cubierto.
- **Entrada fija**: el grafo ONNX tiene entrada fija `[1, 3, 576, 576]` y lote 1; no admite resoluciones variables ni batches mayores sin reexportar.
- **Calidad de detección no medida**: la model card advierte explícitamente que la calidad de detección sobre imágenes propias no está medida por la verificación de paridad; solo se establece que el grafo ONNX computa lo mismo que el checkpoint y el resultado sobre un frame de referencia.
- **Riesgo de alucinación**: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos/negativos propios de cualquier detector COCO, especialmente en clases poco representadas o escenas fuera de dominio.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre COCO, hereda los sesgos de ese dataset (distribución de clases, sesgos geográficos y demográficos).
- **Licencia**: Apache 2.0, con atribución a Roboflow, Inc. (copyright 2025). La model card indica que las variantes Nano, Small, Medium y Large son comercialmente usables, mientras que Atto, Femto, Pico, XL y 2XL quedan bajo la Roboflow Platform Model License; este archivo corresponde a Medium, por lo que se distribuye bajo Apache 2.0.
- **Repositorio de origen**: el archivo se publicó en un repositorio público tras un rechazo de push al repositorio privado por límite de almacenamiento; el archivo público es byte-idéntico al privado (sha256 `ae58e84bf79c69f1c41ce3db43e5a003984c226040454dad463c5c3262bcb8fd`).
- **Sin NOTICE file**: el repositorio upstream no incluye NOTICE, por lo que no hay obligaciones adicionales de ese tipo.
- **Caveat de producción**: al ser una conversión no verificada en benchmarks COCO, se recomienda validar el rendimiento en el dominio de aplicación antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/rfdetr-medium-coco-576-onnx
- Checkpoint upstream (Roboflow): https://repo.roboflow.com/rfdetr/medium_coco/checkpoint_best_regular.pth
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del proyecto RF-DETR: https://github.com/roboflow/rf-detr/blob/develop/LICENSE
- Sidecar de exportación: `rfdetr-medium-coco-576.onnx.mrex.json` (incluido en el repositorio)
