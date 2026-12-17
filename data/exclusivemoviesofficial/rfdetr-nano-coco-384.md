# ExclusiveMoviesOfficial/rfdetr-nano-coco-384

## Resumen

rfdetr-nano-coco-384 es una exportación a ONNX de RF-DETR Nano, el modelo de detección de objetos de Roboflow basado en la arquitectura RF-DETR (Real-Time Detection Transformer). El paquete original se distribuye como checkpoint de PyTorch y este repositorio ofrece una conversión a un grafo ONNX de opset 17, pensado para su ejecución con onnxruntime en entornos de producción donde no se dispone de un stack de PyTorch.

El artefacto contiene un único archivo `rfdetr-nano-coco-384.onnx` de unos 107,8 MB (frente a los 366,3 MB del checkpoint original), con entrada fija `[1, 3, 384, 384]` en RGB normalizada con media (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225). Las salidas son `dets` `[1, 300, 4]` con cajas normalizadas (cx, cy, w, h) y `labels` `[1, 300, 91]` con logits por clase, una fila por query.

Es relevante porque RF-DETR Nano es un detector en tiempo real de tamaño reducido, entrenado sobre COCO, con licencia Apache 2.0 y uso comercial permitido, y esta conversión facilita el despliegue en inferencia ligera sin dependencias de PyTorch. El autor declara explícitamente que se trata de una conversión y no de un reentrenamiento: no se ha modificado ningún tensor de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), detector basado en transformer con queries de detección |
| Parametros totales | no disponible (checkpoint PyTorch de 366.287.238 bytes; ONNX de 107.826.617 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija 384x384) |
| Tipos de cuantizacion | no disponible (el archivo distribuido es float32; el formato ONNX permite cuantización posterior con herramientas externas) |
| Idiomas soportados | no aplica (detección de objetos; clases COCO) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), archivo único `rfdetr-nano-coco-384.onnx` |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer que emplea queries de detección (300 en este caso) para predecir cajas y clases en una sola pasada, sin necesidad de anclas ni de post-procesado NMS complejo. La variante Nano es la de menor tamaño de la familia RF-DETR de Roboflow, orientada a inferencia en tiempo real con un presupuesto computacional reducido.

El checkpoint original (`rf-detr-nano.pth`, sha256 `d8d6b9ee57d4d0ed2b1f305163624712a0532cb7bce0c747317984fc5457440d`) fue entrenado por Roboflow sobre COCO y distribuido a través del registro de paquetes de `rfdetr`. Esta conversión no ha reentrenado, ajustado ni podado los pesos: únicamente se ha cambiado el contenedor (de PyTorch a ONNX) y la interfaz (nombres fijos de entrada y salida, batch fijo de 1). El export se realizó con `rfdetr` 1.13.2, torch 2.14.1+cpu, onnx 1.23.2 y onnxruntime 1.23.2.

La verificación de paridad frente al checkpoint original reporta `detections_identical` 1.0 (22 de 22 detecciones en el frame de paridad), con una deriva en queries confiables (score sigmoide > 0.3) de 1.639e-07 en cajas y 1.431e-05 en logits, frente a una tolerancia de 0.01. Dos exportaciones independientes produjeron archivos idénticos byte a byte.

## Capacidades

- Detección de objetos en imágenes RGB con resolución de entrada fija de 384x384 píxeles.
- Predicción de hasta 300 detecciones por imagen, con cajas normalizadas (cx, cy, w, h) y logits por clase para las 91 clases del espacio COCO (80 clases efectivas más clase de fondo).
- Decodificación directa: aplicar sigmoide a `labels`, tomar la mejor clase por query, aplicar umbral y escalar las cajas por el tamaño de la imagen.
- Inferencia con onnxruntime, sin dependencia de PyTorch en tiempo de ejecución.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual de detección).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Detección de objetos en pipelines de visión por computador en producción: el grafo ONNX se integra directamente en servicios de inferencia con onnxruntime, evitando el despliegue de PyTorch y reduciendo el tamaño del artefacto de 366 MB a 108 MB.
- Procesamiento en el borde (edge) y dispositivos con recursos limitados: al ser la variante Nano con entrada 384x384 y un archivo de 108 MB en float32, es adecuada para CPUs y GPUs de gama baja donde un detector grande no cabría en memoria.
- Análisis de vídeo en tiempo real: la arquitectura transformer con queries permite detectar múltiples objetos por fotograma con un post-procesado sencillo (sigmoide, argmax y umbral), apto para vigilancia, conteo de personas o control de aforo.
- Automatización de inventario y retail: detección de productos en estanterías o lineales usando las clases COCO como base y, si se requiere, ajuste posterior con datos propios.
- Moderación y filtrado de contenido visual: identificación de objetos y personas en imágenes subidas por usuarios antes de su publicación, con umbral de confianza configurable.
- Sistemas de asistencia a la conducción o robótica ligera: detección de peatones, vehículos y señales en entornos controlados donde el presupuesto de cómputo es reducido.
- Generación de datasets etiquetados de forma automática: usar el modelo como pre-etiquetador para acelerar la anotación de imágenes antes de entrenar un detector específico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de verificación reportada por el autor es la paridad numérica frente al checkpoint original (detections_identical 1.0, 22 de 22 detecciones en el frame de paridad, deriva de cajas 1.639e-07 y de logits 1.431e-05 en queries confiables). En el frame de referencia `000000000139.jpg` el modelo produce 21 detecciones con umbral de confianza 0.25. No se proporcionan métricas COCO (AP, AP50, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX en float32 ocupa unos 108 MB, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM en GPU y en unos pocos cientos de MB de RAM en CPU, dependiendo del runtime y de los buffers intermedios.
- GPU recomendadas: cualquier GPU con soporte de onnxruntime (CUDA o TensorRT), incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo bastante pequeño para no requerir GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas con onnxruntime en CPU.
- Opciones de despliegue: onnxruntime (CPU o CUDA), TensorRT tras conversión desde ONNX, OpenVINO, y cualquier runtime compatible con ONNX opset 17. No se distribuye en GGUF ni en formatos de llama.cpp/Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rfdetr-nano-coco-384 (este) | no disponible (ONNX 108 MB) | imagen 384x384 | paridad verificada con checkpoint; sin métricas COCO publicadas aquí | Apache 2.0 | Hugging Face (ONNX) |
| RF-DETR Nano (checkpoint original) | no disponible (PyTorch 366 MB) | imagen 384x384 | mismas predicciones que esta conversión | Apache 2.0 | Registro de Roboflow / paquete rfdetr |
| RF-DETR Small / Medium / Large | no disponible | imagen (resolución variable según variante) | no disponible | Apache 2.0 | Registro de Roboflow / paquete rfdetr |
| RF-DETR Atto / Femto / Pico / XL / 2XL | no disponible | imagen | no disponible | Roboflow Platform Model License (no Apache 2.0) | Registro de Roboflow |

La comparativa se limita a la propia familia RF-DETR porque la información disponible no incluye datos de modelos alternativos de detección (por ejemplo, variantes de YOLO o DETR) que permitan una comparación numérica rigurosa.

## Limitaciones y advertencias

- El autor declara explícitamente que la calidad de detección sobre imágenes propias no está medida por la verificación de paridad: lo establecido es únicamente que el grafo ONNX computa lo mismo que el checkpoint y el resultado sobre un frame de referencia fijo.
- Entrada fija: batch de 1 y resolución 384x384; no admite lotes mayores ni resoluciones distintas sin reexportar el grafo.
- El modelo está entrenado sobre COCO, por lo que su vocabulario de clases se limita a las 80 clases COCO (más fondo); no detecta categorías fuera de ese conjunto sin ajuste adicional.
- No se dispone de información sobre sesgos del dataset COCO ni sobre el comportamiento en dominios alejados del entrenamiento (imágenes médicas, satelitales, etc.).
- Riesgo de alucinación en el sentido de detecciones falsas positivas con umbrales bajos: el post-procesado requiere aplicar un umbral de confianza adecuado tras el sigmoide.
- Licencia: Apache 2.0 para RF-DETR Nano, Small, Medium y Large según la declaración de Roboflow; las variantes Atto, Femto, Pico, XL y 2XL quedan cubiertas por la Roboflow Platform Model License y no por Apache 2.0. Esta conversión corresponde a Nano y se distribuye bajo Apache 2.0.
- El repositorio no incluye archivo NOTICE porque el repositorio upstream tampoco lo tiene.
- Uso comercial: permitido bajo Apache 2.0, incluido el despliegue autoalojado, según la declaración del proyecto upstream.
- No hay garantía de mantenimiento ni de soporte por parte del autor de la conversión; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/rfdetr-nano-coco-384
- Checkpoint upstream (Roboflow): https://repo.roboflow.com/rfdetr/nano_coco/checkpoint_best_regular.pth
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del proyecto RF-DETR: https://github.com/roboflow/rf-detr/blob/develop/LICENSE
