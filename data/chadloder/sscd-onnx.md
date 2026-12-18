# chadloder/sscd-onnx

## Resumen

sscd-onnx es la exportación a ONNX del modelo SSCD (Self-Supervised Copy Detection) de Meta, en su variante `sscd_disc_mixup`, orientado a detección de copias y casi-duplicados de imágenes. Convierte cada imagen en un vector de 512 dimensiones L2-normalizado; dos imágenes se consideran copias cuando sus vectores son próximos en similitud coseno. El modelo base es `facebookresearch/sscd-copy-detection` y esta exportación la mantiene chadloder con los pesos de Meta sin modificar.

La arquitectura es una ResNet-50 con GeM pooling y salida de 512 dimensiones, entrenada de forma auto-supervisada sobre DISC2021 con mixup. El repositorio pesa 0,2 GB y publica grafos FP32 con batch dinámico y batch fijo de 8, además de un FP16 experimental. No es un modelo generativo: su pipeline es `image-feature-extraction` y su función es producir embeddings para búsqueda por similitud, deduplicación de datasets y moderación de contenido reutilizado.

Su relevancia práctica radica en que elimina la dependencia de PyTorch para servir el modelo: el paquete `sscd-onnx` gestiona preprocesado, selección de runtime (CPU, CUDA, CoreML, TensorRT) y verificación de integridad por SHA-256, con paridad numérica frente a la referencia TorchScript de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 con GeM pooling y salida de 512 dimensiones L2-normalizada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 320 x 320) |
| Tipos de cuantizacion | FP32 (recomendado) y FP16 (experimental, no recomendado) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); entrada `image` [N, 3, 320, 320] float32, salida `embedding` [N, 512] |

## Arquitectura y entrenamiento

El modelo es una ResNet-50 (paper arXiv:1512.03385) en la que la capa de pooling global se sustituye por GeM pooling (arXiv:1711.02512), seguida de una proyección a 512 dimensiones con normalización L2. El entrenamiento es auto-supervisado sobre el conjunto DISC2021 (arXiv:2106.09672) empleando mixup (arXiv:1710.09412) como aumento, según el paper de Pizzi et al., CVPR 2022 (arXiv:2202.10261). Esta exportación no reentrena ni modifica los pesos: reproduce el modelo de Meta en un grafo ONNX.

La exportación introduce un ajuste numérico en GeM pooling: cada canal se divide por su máximo espacial antes de elevar al cubo y se vuelve a multiplicar después, lo que evita desbordamientos. El preprocesado es parte del contrato del modelo: decodificación con Pillow, orientación EXIF aplicada, primer fotograma, conversión a RGB, redimensionado bilineal antialias a 320 x 320 ignorando el aspecto (primero ancho, luego alto), escalado a [0, 1] y normalización con media (0.485, 0.456, 0.406) y desviación (0.229, 0.224, 0.225). Usar `cv2.resize` con `INTER_LINEAR` no es equivalente y desplaza los vectores hasta 0,25 en coseno, con una pérdida de 1,2 a 1,9 puntos de mAP.

## Capacidades

- Extracción de embeddings de imagen de 512 dimensiones, normalizados a norma unitaria.
- Detección de copias y casi-duplicados: imágenes editadas, recortadas, recomprimidas o con superposiciones.
- Comparación por similitud coseno (producto escalar) entre pares de vectores.
- Clasificación binaria copia/no copia mediante umbral configurable (`is_copy`).
- Procesamiento por lotes: grafo con batch dinámico y grafo optimizado para batch 8.
- Ejecución en CPU, CUDA, CoreML y TensorRT mediante ONNX Runtime.
- Incluye salvaguardas: rechazo de entradas con NaN o infinito antes de la inferencia y validación de que la salida es finita y cumple |‖e‖ − 1| ≤ 1e-5 en FP32.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Deduplicación de datasets de entrenamiento: indexar millones de imágenes en un vector store y eliminar pares con coseno por encima de un umbral calibrado, reduciendo el coste de almacenamiento y el sesgo por repetición de ejemplos.
- Moderación de contenido reutilizado: detectar reposts de una imagen marcada (recortada, recomprimida o con marca de agua superpuesta) comparando su embedding contra una base de hashes perceptuales vectoriales.
- Búsqueda inversa de imágenes en catálogos: construir un índice ANN sobre los 512-d embeddings de un catálogo de producto y localizar la ficha original a partir de una foto de usuario.
- Detección de fraude en siniestros y seguros: comprobar si una fotografía de parte se corresponde con una imagen ya presentada en otro expediente, incluso tras recompresión o recorte.
- Monitorización de derechos de autor en medios: rastrear copias de fotografías de agencia en sitios web mediante comparación por lotes con el grafo `_b8` en CoreML o TensorRT.
- Verificación de integridad en pipelines de datos: ejecutar el modelo en CI para comprobar que dos versiones de un corpus de imágenes no contienen duplicados cruzados antes de publicar un release.
- Filtrado previo en anotación humana: agrupar imágenes casi idénticas para que un anotador etiquete una sola vez por clúster.

## Benchmarks y rendimiento

Evaluación sobre el subconjunto strong de CD10K (Copydays más 30.000 distractores de YFCC100M, espejo público de multimedia-commons, no el conjunto de Meta; códecs PCA ajustados sobre 20.000 imágenes de blanqueo). Métrica: mAP.

| Sistema | Flat | PCA512 | PCAW512 |
|---|---|---|---|
| Referencia TorchScript de Meta | 85,94 | 86,03 | 84,49 |
| FP32, CoreML / CUDA / TensorRT | 85,94 | 86,03 | 84,49 |
| FP16, CUDA / TensorRT | 85,94 | 85,71 | 84,45 |

Medido con ONNX Runtime 1.24.4 (CoreML, Apple M2) y ONNX Runtime 1.31.0 con TensorRT 10.16.1 (NVIDIA A10, driver 620.70.10). Sobre 470 imágenes públicas (`chadloder/sscd-onnx-data`), los grafos FP32 en CPU, CoreML, CUDA y TensorRT se mantienen dentro de 4e-5 por elemento respecto al modelo de Meta calculado en float64. La inferencia FP16 cae a coseno 0,965–0,976 en imágenes de bajo detalle (colores sólidos, fotogramas en blanco, marcadores de posición) en todos los runtimes, por lo que no se recomienda.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,2 GB; el grafo FP32 con batch dinámico cabe holgadamente en cualquier GPU con 2 GB o más. No se publican cifras exactas de memoria en inferencia.
- GPU recomendadas: NVIDIA A10 (entorno de medida del autor) con TensorRT 10.16.1; cualquier GPU CUDA con soporte de ONNX Runtime sirve. En Apple silicon, CoreML con el grafo `_b8` y opciones `{"ModelFormat": "MLProgram", "MLComputeUnits": "ALL"}`.
- Cabe en GPU de consumo: sí, al tratarse de una ResNet-50 a 320 x 320; el requisito real es más de memoria de sistema que de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, TensorRT), paquete `sscd-onnx` con CLI (`sscd-onnx compare`, `sscd-onnx embed`) y API Python (`SSCD().embed(...)`). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un modelo de visión.
- Configuraciones obligatorias: en CUDA, `{"use_tf32": "0"}`; en TensorRT, definir `NVIDIA_TF32_OVERRIDE=0` antes de inicializar CUDA, o las capas FP32 se ejecutan como TF32.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Dimensión de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| sscd-onnx (este) | ResNet-50 + GeM, ONNX | 512 | MIT | Hugging Face y GitHub Releases |
| facebookresearch/sscd-copy-detection | ResNet-50 + GeM, TorchScript | 512 | no disponible en la información | Repositorio de Meta |
| Otros modelos de near-duplicate detection | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa disponible es la del propio autor frente a la referencia TorchScript de Meta, con paridad exacta en mAP (85,94 / 86,03 / 84,49 en Flat / PCA512 / PCAW512) y una desviación máxima de 4e-5 por elemento frente al cálculo en float64. No se han aportado datos de otros sistemas comparables.

## Limitaciones y advertencias

- Fuera de alcance explícito: reconocimiento de identidad o caras, imágenes con mucho texto, distinción entre fotos distintas de un mismo monumento o escena, y copias de una región pequeña dentro de una imagen mayor.
- Las imágenes de bajo detalle (colores sólidos, fotogramas en blanco, marcadores de posición) se parecen entre sí con puntuaciones altas independientemente del umbral; hay que filtrarlas antes de comparar.
- No existe un umbral universal: el 0,75 de upstream apunta a 90 % de precisión en DISC2021 y captura menos del 10 % de copias strong de CD10K; el 0,37 dio 99 % de precisión en CD10K strong frente a 10.000 distractores, ajustado en muestra. Los falsos positivos crecen con el tamaño de la base de datos, así que hay que calibrar con pares etiquetados propios.
- FP16 no es recomendable: degrada el coseno a 0,965–0,976 en imágenes de bajo detalle en todos los runtimes.
- CoreML con opciones por defecto (NeuralNetwork) deriva a coseno 0,9745 en imágenes de bajo detalle; hay que usar MLProgram con el grafo `_b8`.
- El preprocesado debe seguirse al pie de la letra: `cv2.resize` con `INTER_LINEAR` introduce hasta 0,25 de coseno de error y 1,2–1,9 puntos de mAP.
- Las entradas con NaN o infinito deben rechazarse antes de la inferencia: CoreML y TensorRT FP16 devuelven vectores unitarios aparentemente normales para esas entradas.
- Licencia MIT, sin restricción conocida para uso comercial; los pesos proceden de Meta y la exportación no los modifica.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima; la procedencia se verifica por SHA-256 y atestación de GitHub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadloder/sscd-onnx
- Modelo base: https://huggingface.co/facebookresearch/sscd-copy-detection
- Repositorio de código y exportador: https://github.com/chad-loder/sscd-onnx
- Documentación de umbrales, bases vectoriales y despliegue en GPU: https://github.com/chad-loder/sscd-onnx#documentation
- Informe de evaluación: https://github.com/chad-loder/sscd-onnx/blob/main/docs/EVALUATION.md
- Dataset de evaluación: https://huggingface.co/datasets/chadloder/sscd-onnx-data
- Repositorio original de SSCD: https://github.com/facebookresearch/sscd-copy-detection
- Paper SSCD (Pizzi et al., CVPR 2022): https://arxiv.org/abs/2202.10261
- ResNet: https://arxiv.org/abs/1512.03385
- GeM pooling: https://arxiv.org/abs/1711.02512
- DISC2021: https://arxiv.org/abs/2106.09672
- Mixup: https://arxiv.org/abs/1710.09412
