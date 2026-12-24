# ExclusiveMoviesOfficial/rfdetr-nano-coco-384

## Resumen

rfdetr-nano-coco-384 es una exportación a ONNX de RF-DETR Nano, el modelo de detección de objetos de Roboflow basado en la familia RF-DETR (Real-Time Detection Transformer). El archivo contiene un grafo ONNX de opset 17 con entrada fija de 384x384 píxeles RGB y salidas de 300 consultas con cajas normalizadas y logits por clase para las 91 categorías de COCO.

El modelo resuelve la detección de objetos en tiempo real combinando la arquitectura DETR (transformer sobre características de un backbone) con una variante optimizada para velocidad de inferencia. Es relevante porque proporciona un checkpoint entrenado bajo licencia Apache 2.0, comercialmente usable, en un formato directamente desplegable con onnxruntime sin necesidad de PyTorch.

Se trata de una conversión de contenedor e interfaz, no de un reentrenamiento: los pesos son idénticos al checkpoint original de Roboflow. El archivo pesa aproximadamente 107,8 MB (con el repo en torno a 0,1 GB) y el modelo tiene 384x384 como resolución de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer): transformer de detección con queries aprendidos |
| Parametros totales | no disponible (checkpoint original en PyTorch de 366.287.238 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el archivo distribuido es float32) |
| Idiomas soportados | no disponible (modelo de detección, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), input float32 [1, 3, 384, 384], outputs `dets` [1, 300, 4] y `labels` [1, 300, 91] |

## Arquitectura y entrenamiento

RF-DETR Nano es un detector de objetos basado en transformer (DETR-like) desarrollado por Roboflow. Utiliza un backbone convolucional combinado con un decoder transformer que emite 300 queries, cada una con una caja normalizada (cx, cy, w, h) y logits por clase para las 91 categorías de COCO. El archivo ONNX expone un único tensor de entrada `input` float32 de forma [1, 3, 384, 384] con normalización RGB estándar (mean 0.485, 0.456, 0.406; std 0.229, 0.224, 0.225).

El checkpoint original (`rf-detr-nano.pth`) fue entrenado por Roboflow para detección en COCO y se distribuye vía el registro de `rfdetr`. La conversión a ONNX se realizó con la ruta de exportación de `rfdetr` 1.13.2 (torch 2.14.1+cpu, onnx 1.23.2, onnxruntime 1.23.2) y reproduce la misma computación que el checkpoint: la verificación de paridad sobre una imagen semilla dio detecciones idénticas (22 de 22) y una deriva en cajas de 1.639e-07 y en logits de 1.431e-05 para queries confidentes, muy por debajo de la tolerancia de 0.01. No se modificó ningún valor de los tensores de peso.

## Capacidades

- Detección de objetos en imágenes RGB a 384x384 píxeles de resolución.
- Salida de hasta 300 detecciones con cajas normalizadas (cx, cy, w, h) y logits por clase para las 91 categorías de COCO.
- Decodificación directa: sigmoide sobre los logits, selección de la mejor clase por query, umbralización y escalado de cajas por el tamaño de la imagen.
- Inferencia con onnxruntime (y por extensión, con cualquier runtime compatible con ONNX).
- Ejecución con batch fijo de 1.
- Capacidad de detección en tiempo real por el diseño RF-DETR.

## Casos de uso

- Vigilancia de vídeo o streams en tiempo real: el modelo puede procesar frames individuales a 384x384 en onnxruntime con latencias bajas, integrándose en un pipeline de captura de cámara para detección continua de objetos COCO.
- Análisis de inventario o estanterías: clasificación y localización de objetos (productos, cajas, vehículos) en fotografías fijas, usando la salida de 300 queries y el umbral sobre logits.
- Sistemas embebidos y edge: al ser un ONNX de ~108 MB y aceptar onnxruntime, puede desplegarse en dispositivos con recursos limitados sin necesidad de PyTorch.
- Procesado por lotes de imágenes en servidores: integración como microservicio que recibe imágenes, redimensiona a 384x384, normaliza y ejecuta el grafo ONNX para devolver cajas y etiquetas.
- Etiquetado asistido o pre-anotación de datasets: usar detecciones con umbral 0.25 como propuestas iniciales que un humano revisa después.
- Automatización de control de calidad visual: detección de objetos esperados o inesperados en líneas de producción a partir de la lista de 91 clases de COCO.
- Tareas de visión como etapa previa de seguimiento o conteo: detecciones por frame combinadas con un tracker externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el archivo ONNX es float32 de ~108 MB, por lo que la memoria de inferencia es reducida (orden de cientos de MB incluyendo activaciones).
- GPU recomendadas: no especificadas; el modelo puede ejecutarse con onnxruntime en GPU (CUDA) o en CPU.
- ¿Cabe en GPU de consumidor?: sí, dado el tamaño del archivo (~108 MB en float32) y la entrada fija 384x384; no se da una lista concreta de GPUs en las fuentes.
- Opciones de despliegue: onnxruntime (runtime objetivo declarado), y por compatibilidad ONNX, otros runtimes ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rfdetr-nano-coco-384 (esta ficha) | no disponible | 384x384 RGB | Apache 2.0 | ONNX opset 17 | Exportación de RF-DETR Nano |
| RF-DETR Nano (checkpoint PyTorch original) | no disponible | 384x384 RGB | Apache 2.0 | PyTorch (.pth) | Fuente de esta conversión; mismo peso |
| Otros detectores DETR/COCO | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparativos |

No se ha proporcionado información sobre benchmarks ni sobre otros modelos comparables en las fuentes.

## Limitaciones y advertencias

- Es una conversión de formato, no un reentrenamiento: no se ha evaluado la calidad de detección sobre imágenes propias, solo la paridad con el checkpoint original y el resultado sobre un frame de referencia fijo (21 detecciones a confianza 0.25).
- El grafo ONNX tiene batch fijo de 1 y entrada fija [1, 3, 384, 384]; no admite otros tamaños ni batches sin reexportar.
- La salida requiere post-procesado manual (sigmoide sobre logits, selección de clase por query, umbralización y escalado de cajas); no se incluye una capa de NMS ni un pipeline de decodificación en el grafo.
- Las etiquetas son las 91 categorías de COCO; el modelo no detecta clases fuera de ese conjunto.
- Riesgo de alucinación/errores inherentes a los detectores DETR: no se documentan tasas de falsos positivos ni de sesgos.
- Restricciones de licencia: Apache 2.0, uso comercial permitido según la declaración de Roboflow para las variantes Nano, Small, Medium y Large; las variantes Atto, Femto, Pico, XL y 2XL tienen otra licencia (Platform Model License), que no aplica a este archivo.
- Es un repositorio con 0 descargas y 0 likes, con autoría de un tercero (ExclusiveMoviesOfficial / EXCLUSIVE MOVIES LTD, MR EX) y no de Roboflow; conviene verificar el sha256 del archivo antes de usarlo en producción.
- No se disponen datos sobre idiomas, cuantizaciones alternativas ni rendimiento medido en hardware concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/rfdetr-nano-coco-384
- Checkpoint upstream de Roboflow: https://repo.roboflow.com/rfdetr/nano_coco/checkpoint_best_regular.pth
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Licencia RF-DETR: https://github.com/roboflow/rf-detr/blob/develop/LICENSE
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sidecar de metadatos incluido en el repo: `rfdetr-nano-coco-384.onnx.mrex.json`
