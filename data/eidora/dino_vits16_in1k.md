# EIDORA/DINO_ViTS16_IN1k

## Resumen

DINO_ViTS16_IN1k es un paquete ONNX publicado por EIDORA que expone el encoder del modelo facebook/dino-vits16 como extractor de embeddings de imagen. El modelo subyacente es un Vision Transformer Small con parches de 16 píxeles, entrenado por Meta AI (Facebook AI Research) con el método DINO de aprendizaje autosupervisado sobre imágenes de ImageNet-1K, sin utilizar las etiquetas de clase como objetivo de entrenamiento. EIDORA no reentrena ni afina el modelo: toma la representación del token CLS del encoder, de 384 dimensiones, la normaliza en L2 y la empaqueta en formato ONNX (opset 17) para su uso con ONNX Runtime.

El interés práctico de este paquete es que convierte un checkpoint de investigación en un artefacto de inferencia listo para producción: entrada única `pixel_values` de tipo float32 con forma `[batch, 3, 224, 224]` y salida única `embedding` de forma `[batch, 384]`, con todo el preprocesado (redimensionado, conversión a RGB, normalización con media y desviación estándar de ImageNet) resuelto por el runtime de EIDORA. El tamaño del repositorio es de 0,1 GB, lo que refleja la escala reducida del modelo.

Es relevante ahora porque los embeddings visuales autosupervisados de DINO siguen siendo una referencia sólida para similitud visual, recuperación de imágenes y comparación de representaciones frente a alternativas CNN o CLIP, y porque la distribución en ONNX elimina la dependencia de PyTorch en el despliegue. El modelo tiene un uso muy limitado en la comunidad (61 descargas, 0 likes) y fue creado en octubre de 2026, por lo que debe tratarse como un artefacto reciente y poco validado por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S) con parches de 16 píxeles; encoder DINO autosupervisado |
| Parametros totales | no disponible (ViT-S/16, del orden de 21-22 M, no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 píxeles) |
| Tipos de cuantizacion | no disponible; el paquete distribuido usa float32 |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), runtime ONNX Runtime |
| Dimension del embedding | 384 (un vector por imagen, L2-normalizado) |
| Tamano de entrada | 224 × 224 píxeles, NCHW, float32 |
| Pooling | token CLS |
| Normalizacion de pixeles | rescale 0.00392156862745098; media [0.485, 0.456, 0.406]; desviacion [0.229, 0.224, 0.225] |
| Proveedores de ejecucion declarados | CUDA, CoreML, CPU |
| Version del paquete | 0.2.0 |
| Version minima de EIDORA | 0.1.0 |
| Checkpoint de origen | facebook/dino-vits16, revision abe3b354cb6a9b6f146096b14a4a9d7eecbcb4bd |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer Small con parches de 16 píxeles, entrenado con DINO (self-distillation with no labels), un método de aprendizaje autosupervisado en el que una red estudiante predice la distribución de salida de una red profesora actualizada por media móvil. El entrenamiento se realizó sobre imágenes de ImageNet-1K sin usar sus 1.000 categorías como objetivos supervisados; la etiqueta "IN1k" en el nombre de EIDORA identifica únicamente el conjunto de imágenes de origen, no un entrenamiento de clasificación. El checkpoint de origen es un encoder preentrenado sin cabeza de clasificación afinada.

La aportación de EIDORA es de empaquetado, no de modelado: extrae la representación del token CLS del encoder, la normaliza en L2 y la expone como tensor de salida `embedding`. El preprocesado por defecto estira la imagen a 224 × 224 con interpolación bilinear, lo que altera las proporciones de imágenes no cuadradas; el paquete permite ajustar modo de redimensionado, interpolación, posición de recorte, tamaño del lado corto y fondo para transparencias, y cualquier cambio en estos controles modifica los embeddings resultantes. No se documenta en la información disponible ningún proceso de RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Extracción de features de imagen: genera un vector de 384 dimensiones por imagen, L2-normalizado, apto para similitud coseno.
- Similitud visual: comparación de imágenes por cercanía en el espacio de embeddings autosupervisado.
- Recuperación de imágenes: búsqueda por vecino más cercano sobre índices de vectores.
- Agrupamiento y proyección: agrupación de imágenes por formas o composiciones repetidas y visualización en proyecciones 2D.
- Comparación de representaciones: contraste de features autosupervisados DINO frente a representaciones CNN o CLIP.
- Procesamiento por lotes: el tensor de entrada admite dimensión de batch.
- Formatos de entrada: JPEG, PNG, BMP, GIF, TIFF y WebP; solo se lee el primer fotograma de imágenes animadas y la primera página de imágenes multipágina.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni generación de ningún tipo.

## Casos de uso

- Búsqueda visual inversa en catálogos: indexar los embeddings de 384 dimensiones de un catálogo de productos y recuperar las imágenes más similares a una consulta mediante similitud coseno, con un coste de almacenamiento de 1,5 KB por imagen en float32.
- Deduplicación de imágenes: detectar duplicados y near-duplicates en repositorios fotográficos comparando la similitud coseno entre embeddings, con umbral ajustable según la tolerancia deseada.
- Moderación y triaje de contenido visual: agrupar imágenes por similitud para revisión humana por lotes, usando la proyección de embeddings como criterio de agrupamiento previo.
- Organización de archivos y activos digitales: agrupar fotografías e ilustraciones por composición o formas repetidas para etiquetado asistido y ordenación de bibliotecas.
- Evaluación comparativa de encoders: usar los embeddings como línea base autosupervisada frente a CLIP o redes CNN en experimentos de representación visual, dado que el paquete es ONNX y no requiere PyTorch.
- Prototipado de sistemas de recomendación visual: calcular similitud entre imágenes de usuario e ítems de un catálogo en un servicio ligero con ONNX Runtime en CPU o CUDA.
- Detección de contenido visualmente repetido en flujos de ingesta: comparar cada imagen entrante contra un índice de referencia para marcar repeticiones antes de almacenarla.
- Preprocesado para pipelines de visión: generar features de bajo coste (modelo ViT-S, repo de 0,1 GB) como entrada de clasificadores o modelos posteriores más pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación, precisión de clasificación lineal ni comparaciones cuantitativas con otros encoders.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es un ViT-S con pesos en float32 y el repositorio completo ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; también es viable en CPU. No se requieren A100 ni H100 para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en hardware de gama baja; el cuello de botella es el preprocesado de imágenes, no el modelo.
- Opciones de despliegue: ONNX Runtime con los proveedores declarados CUDA, CoreML y CPU; el paquete está diseñado para ejecutarse dentro de la aplicación EIDORA (versión mínima 0.1.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Embedding | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| EIDORA/DINO_ViTS16_IN1k | ViT-S/16 (no confirmado) | 224 × 224 | 384 | Apache-2.0 | ONNX | Paquete de inferencia de EIDORA sobre DINO |
| facebook/dino-vits16 | ViT-S/16 (no confirmado) | 224 × 224 | 384 (CLS) | Apache-2.0 | PyTorch (safetensors/bin) | Checkpoint de origen de Meta AI; requiere preprocesado manual |
| CLIP ViT-B/32 | no disponible | 224 × 224 | 512 | no disponible | PyTorch/ONNX | Multimodal imagen-texto; útil si se necesita alineación con lenguaje |
| ResNet-50 (ImageNet) | no disponible | 224 × 224 | 2048 | no disponible | múltiples | Línea base CNN supervisada; requiere cabeza de clasificación para features |

La comparación cuantitativa de rendimiento entre estas alternativas no está disponible en la información proporcionada. La diferencia principal frente a CLIP es que DINO no ofrece alineación imagen-texto, y frente a ResNet-50, que DINO es autosupervisado y no depende de etiquetas de clase.

## Limitaciones y advertencias

- La similitud visual no implica una interpretación semántica o histórica compartida: dos imágenes cercanas en el espacio de embeddings no comparten necesariamente sujeto, autoría, fecha ni procedencia.
- El redimensionado por defecto estira la imagen a 224 × 224, lo que distorsiona las proporciones de imágenes no cuadradas y puede alterar las similitudes; los controles avanzados permiten cambiarlo, pero modifican los embeddings.
- Solo se procesa el primer fotograma de imágenes animadas y la primera página de imágenes multipágina; el resto se descarta silenciosamente.
- La calidad de la imagen (bordes, fondos, daños, calidad de reproducción) afecta a las similitudes; puede ser necesario recortar detalles previamente.
- El modelo no tiene capacidades de texto, razonamiento, código, tool calling ni agentes; cualquier uso en esos ámbitos es inadecuado.
- No se documentan sesgos concretos, pero al derivar de ImageNet-1K el espacio de representaciones puede reflejar la distribución y los sesgos de ese conjunto de imágenes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de interpretar agrupamientos como relaciones reales inexistentes.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar la atribución y los avisos aplicables al redistribuir pesos adaptados; conviene verificar la licencia del checkpoint de origen en la revisión fijada.
- El paquete es reciente y con muy poca adopción (61 descargas, 0 likes); no hay validación independiente de su comportamiento en producción.
- Los proveedores de ejecución declarados dependen del runtime, sistema operativo y hardware instalados; la lista no garantiza que todos hayan sido probados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EIDORA/DINO_ViTS16_IN1k
- Configuración del paquete: https://huggingface.co/EIDORA/DINO_ViTS16_IN1k/blob/main/config.yaml
- Checkpoint de origen: https://huggingface.co/facebook/dino-vits16
- Model card del checkpoint de origen (revisión fijada): https://huggingface.co/facebook/dino-vits16/blob/abe3b354cb6a9b6f146096b14a4a9d7eecbcb4bd/README.md
- Paper DINO (Emerging Properties in Self-Supervised Vision Transformers): https://arxiv.org/abs/2104.14294
- Sitio web de EIDORA: https://www.eidora.org/
