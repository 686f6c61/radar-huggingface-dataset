# chadloder/sscd-onnx

## Resumen

SSCD (Self-Supervised Copy Detection) es un modelo de extracción de características visuales desarrollado originalmente por Meta AI (Facebook Research) y exportado a ONNX por chadloder. Convierte cada imagen en un vector de 512 dimensiones con normalización L2, de forma que dos imágenes son consideradas copias si sus vectores presentan una similitud coseno elevada. Resuelve el problema de la detección de copias y casi-duplicados: imágenes recortadas, recompresionadas, con overlays o transformadas que siguen siendo la misma imagen original.

La arquitectura subyacente es una ResNet-50 con GeM pooling y salida de 512 dimensiones, entrenada de forma auto-supervisada sobre DISC2021 con mixup. El repositorio exporta los pesos de Meta sin modificaciones a formato ONNX (opset 17), con entrada `image` de forma [N, 3, 320, 320] float32 y salida `embedding` de forma [N, 512]. El tamaño del repositorio es de 0,2 GB.

Es relevante porque ofrece una implementación ONNX portable y verificable (hashes SHA-256 y atestaciones de CI) del modelo original, ejecutable en CPU, CUDA, CoreML y TensorRT, con precisión FP32 que iguala la referencia de Meta en TorchScript. El pipeline declarado es `image-feature-extraction` y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con GeM pooling y salida L2-normalizada de 512 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 320 × 320) |
| Tipos de cuantizacion | FP32 (recomendado); FP16 experimental (no recomendado) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |
| Entrada | `image` [N, 3, 320, 320] float32 |
| Salida | `embedding` [N, 512] float32, vectores unitarios |
| Modelo base | facebookresearch/sscd-copy-detection |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet-50 con GeM pooling (generalized mean pooling) que agrega las activaciones espaciales y produce un descriptor global de 512 dimensiones, normalizado en L2. Fue entrenado de forma auto-supervisada sobre el dataset DISC2021 con la técnica de mixup, según se describe en Pizzi et al., CVPR 2022. La exportación a ONNX mantiene los pesos de Meta sin cambios, e incluye una modificación en el GeM pooling: cada canal se divide por su máximo espacial antes de elevar al cubo y se multiplica de vuelta, evitando desbordamiento en FP16.

El repositorio incluye tres ficheros: `sscd_disc_mixup_fp32.onnx` con batch dinámico para CPU, CUDA y TensorRT; `sscd_disc_mixup_fp32_b8.onnx` con batch fijo de 8 para el execution provider de CoreML; y `experimental/sscd_disc_mixup_fp16_b8.onnx`, que no coincide con el modelo de Meta en imágenes de bajo detalle y no se recomienda. El preprocesado es un contrato estricto: decodificación con Pillow, orientación EXIF, primer frame, conversión a RGB, redimensionado bilineal antialiased a 320 × 320 ignorando el aspecto (primero ancho, luego alto), escalado a [0, 1] y normalización con media (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225). Usar `cv2.resize` con INTER_LINEAR no es equivalente y desplaza los vectores hasta 0,25 en coseno, con una pérdida de 1,2 a 1,9 puntos de mAP.

## Capacidades

- Extracción de embeddings de imagen: genera un vector de 512 dimensiones por imagen, normalizado en L2.
- Detección de copias y casi-duplicados: identifica imágenes editadas, recortadas, recompresionadas o con overlays.
- Comparación por similitud coseno (producto escalar) entre vectores.
- Umbralización configurable mediante `is_copy` con umbral por defecto de 0,37.
- Procesamiento por lotes: batch dinámico en el grafo FP32 y batch fijo de 8 en el grafo `_b8`.
- Ejecución multiplataforma: CPU, CUDA, CoreML y TensorRT mediante ONNX Runtime.
- Verificación de integridad: hashes SHA-256 y atestaciones de CI para los ficheros.
- API Python (`sscd_onnx.SSCD`) y CLI (`uvx 'sscd-onnx[cpu]'`) para comparar imágenes y generar embeddings.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Detección de reposts en plataformas de contenido: comparar la imagen subida contra una base de datos de embeddings y marcar coincidencias por encima de un umbral calibrado, gracias a la invariancia a recortes y recompresión.
- Moderación de contenido duplicado: identificar copias de imágenes ya reportadas o retiradas, filtrando previamente imágenes de bajo detalle (colores sólidos, marcos en blanco) que puntúan alto entre sí.
- Búsqueda visual inversa: indexar un catálogo de imágenes en una base de datos vectorial y recuperar las más similares a una consulta mediante similitud coseno.
- Protección de derechos de autor: detectar uso no autorizado de imágenes de un fotógrafo o agencia mediante comparación contra un corpus de referencia.
- Deduplicación de datasets de entrenamiento: eliminar imágenes casi idénticas de un corpus antes de entrenar otros modelos, reduciendo sesgos y fugas de datos.
- Verificación de integridad de catálogos de producto: detectar imágenes duplicadas o manipuladas en inventarios de comercio electrónico.
- Monitorización de campañas publicitarias: rastrear la reutilización de creatividades visuales en distintos medios mediante embeddings y umbrales ajustados.
- Despliegue en producción: al ser ONNX, puede servirse con ONNX Runtime en CPU o GPU, con latencias adecuadas para pipelines de ingesta por lotes.

## Benchmarks y rendimiento

Evaluación sobre el subconjunto strong de CD10K (Copydays más 30.000 distractores de YFCC100M), medida en mAP:

| Sistema | Flat | PCA512 | PCAW512 |
|---|---|---|---|
| Referencia Meta TorchScript | 85,94 | 86,03 | 84,49 |
| FP32, CoreML / CUDA / TensorRT | 85,94 | 86,03 | 84,49 |
| FP16, CUDA / TensorRT | 85,94 | 85,71 | 84,45 |

Medido con ONNX Runtime 1.24.4 (CoreML, Apple M2) y ONNX Runtime 1.31.0 con TensorRT 10.16.1 (NVIDIA A10, driver 620.70.10). En 470 imágenes públicas, los grafos FP32 en CPU, CoreML, CUDA y TensorRT se mantienen dentro de 4e-5 por elemento respecto al modelo de Meta calculado en float64, más cerca que el propio modelo de Meta en PyTorch FP32 (2,1e-5 de desviación). La inferencia FP16 cae a coseno 0,965–0,976 en imágenes de bajo detalle en todos los runtimes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 0,2 GB y el modelo es una ResNet-50, por lo que la inferencia FP32 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: NVIDIA A10 (usada en la evaluación con TensorRT), así como A100, H100 y RTX 4090 por capacidad; el modelo es lo bastante pequeño para GPUs consumer.
- Cabe en GPU consumer: sí, al ser una ResNet-50 con entrada 320 × 320.
- Opciones de despliegue: ONNX Runtime con execution providers CPU, CUDA, CoreML y TensorRT; CLI mediante `uvx 'sscd-onnx[cpu]'`; API Python `sscd_onnx.SSCD`.
- Configuración recomendada: CUDA con `{"use_tf32": "0"}`; TensorRT con `NVIDIA_TF32_OVERRIDE=0` antes de inicializar CUDA; CoreML con `{"ModelFormat": "MLProgram", "MLComputeUnits": "ALL"}` y el grafo `_b8`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimension de embedding | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| sscd-onnx (este) | ResNet-50 + GeM | 512 | MIT | ONNX | Hugging Face |
| SSCD original (Meta) | ResNet-50 + GeM | 512 | MIT (según upstream) | PyTorch / TorchScript | GitHub facebookresearch |
| Otros detectores de copia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Fuera de alcance: identificación de identidad o caras, imágenes con mucho texto, distinción entre fotos distintas del mismo monumento o escena, y copias de una región pequeña de una imagen mayor.
- Las imágenes de bajo detalle (marcos en blanco, colores sólidos, placeholders) puntúan alto entre sí; deben filtrarse antes de comparar.
- No existe un umbral universal: el 0,75 de upstream apunta a 90% de precisión en DISC2021 y captura menos del 10% de copias fuertes de CD10K; el 0,37 dio 99% de precisión en CD10K frente a 10.000 distractores, ajustado in-sample. Los falsos positivos crecen con el tamaño de la base de datos, por lo que hay que calibrar con pares etiquetados propios.
- FP16 no es recomendable: no coincide con el modelo de Meta en imágenes de bajo detalle y cae a coseno 0,965–0,976.
- CoreML con opciones por defecto (NeuralNetwork) deriva a coseno 0,9745 en imágenes de bajo detalle; usar MLProgram con el grafo `_b8`.
- TensorRT ejecuta capas FP32 como TF32 salvo que se defina `NVIDIA_TF32_OVERRIDE=0` antes de inicializar CUDA.
- Rechazar entradas con NaN o infinito antes de la inferencia: CoreML y TensorRT FP16 devuelven vectores unitarios aparentemente normales para tales entradas.
- Aceptar una salida solo si es finita y cumple |‖e‖ − 1| ≤ 1e-5 (FP32).
- El preprocesado debe seguir el contrato exacto; usar OpenCV `INTER_LINEAR` degrada la precisión.
- Riesgo de alucinación y sesgos: no aplica en el sentido de generación de texto, pero el modelo puede producir falsos positivos en imágenes visualmente similares sin ser copias.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/chadloder/sscd-onnx
- Modelo base: https://github.com/facebookresearch/sscd-copy-detection
- Repositorio del exportador: https://github.com/chad-loder/sscd-onnx
- Documentación: https://github.com/chad-loder/sscd-onnx#documentation
- Evaluación: https://github.com/chad-loder/sscd-onnx/blob/main/docs/EVALUATION.md
- Dataset de evaluación: https://huggingface.co/datasets/chadloder/sscd-onnx-data
- Paper SSCD (Pizzi et al., CVPR 2022): https://arxiv.org/abs/2202.10261
- Paper ResNet: https://arxiv.org/abs/1512.03385
- Paper GeM pooling: https://arxiv.org/abs/1711.02512
- Paper DISC2021: https://arxiv.org/abs/2106.09672
- Paper mixup: https://arxiv.org/abs/1710.09412
