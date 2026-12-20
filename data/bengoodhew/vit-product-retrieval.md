# bengoodhew/vit-product-retrieval

## Resumen

ViT Product Retrieval es un modelo de recuperación de imágenes de producto basado en un Vision Transformer ViT-Small/16 afinado mediante aprendizaje contrastivo supervisado. Lo desarrolla el usuario bengoodhew como parte de su proyecto de sistema de recuperación de productos con Vision Transformer, y el repositorio de Hugging Face contiene los pesos, la configuración y los embeddings del catálogo junto con identificadores y metadatos de producto que utiliza su web.

El modelo parte de ViT-Small/16 (`timm/vit_small_patch16_224.augreg_in21k_ft_in1k`) y añade una cabeza de proyección de 256 dimensiones sobre el encoder, que se afina para producir representaciones vectoriales comparables entre imágenes de producto. Se entrenó con el dataset Amazon Berkeley Objects (imágenes de catálogo y metadatos extraídos de los listados) y también con Products-10K bajo sus términos de investigación y educación no comercial.

Es relevante porque cubre un caso de uso muy concreto y frecuente en comercio electrónico (búsqueda visual y recuperación de productos similares) con un modelo pequeño (ViT-Small, ~22 M de parámetros en el encoder) y un artefacto autocontenido de 0,3 GB que incluye el catálogo indexado. La información pública disponible es escasa: no hay pipeline declarado, ni licencia explícita para el modelo combinado, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-Small/16 (patch 16, resolución 224) con cabeza de proyección de 256 dimensiones |
| Parametros totales | No disponible (encoder ViT-Small/16 de timm, del orden de ~22 M; la cabeza de proyección añade una cantidad no especificada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224x224 en ViT-Small/16) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | No disponible para el modelo combinado; componentes: ViT-Small/16 bajo Apache 2.0, Amazon Berkeley Objects bajo CC BY 4.0, Products-10K bajo términos no comerciales de investigación y educación |
| Formato de pesos | Pesos de timm/PyTorch (el repo incluye pesos, config, embeddings del catálogo, IDs y metadatos; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer ViT-Small/16 preentrenado en ImageNet-21k y afinado en ImageNet-1k (`vit_small_patch16_224.augreg_in21k_ft_in1k` de timm, con augmentación y regularización de timm). Sobre el encoder se añadió una cabeza de proyección de 256 dimensiones, y el encoder se afinó con aprendizaje contrastivo supervisado para la tarea de recuperación de productos. El resultado es un extractor de embeddings de 256 dimensiones pensado para comparar imágenes de producto por similitud (búsqueda visual y recuperación de artículos similares).

Los datos de entrenamiento provienen de Amazon Berkeley Objects (Collins et al., 2022), del que se generaron embeddings de las imágenes de catálogo y se extrajeron identificadores y metadatos de los listados, y de Products-10K, usado bajo sus términos no comerciales de investigación y educación. No se especifican en la información disponible el número de tokens/pares de entrenamiento, la composición exacta del dataset, ni si se aplicó RLHF/DPO (no aplica a un modelo de visión contrastivo). No se documentan innovaciones técnicas adicionales más allá del esquema contrastivo supervisado con cabeza de proyección.

## Capacidades

- Extracción de embeddings de imagen de 256 dimensiones para recuperación por similitud.
- Búsqueda visual de productos: dada una imagen, devuelve los productos más cercanos del catálogo indexado.
- Recuperación de productos similares a partir de una imagen de consulta.
- El repositorio incluye embeddings del catálogo, IDs de producto y metadatos, lo que permite construir un índice de búsqueda directamente.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documenta modo thinking, visión generativa, audio ni generación de texto: es un modelo discriminativo de representación visual.

## Casos de uso

- Búsqueda visual en comercio electrónico: el usuario sube una foto de un producto y el sistema calcula su embedding de 256 dimensiones y lo compara por similitud con los embeddings del catálogo incluidos en el repositorio para devolver los artículos más parecidos.
- Recomendación de productos similares: a partir de la ficha de un artículo, se recuperan vecinos cercanos en el espacio de embeddings para poblar secciones de "productos relacionados".
- Moderación y deduplicación de catálogo: detectar listados duplicados o imágenes repetidas comparando embeddings con un umbral de similitud, útil para limpiar catálogos de marketplace.
- Etiquetado y organización automática de inventario: agrupar imágenes de producto por similitud visual para asignar categorías o clusters sin etiquetas manuales.
- Búsqueda inversa en aplicaciones móviles: integrar el encoder en una app para que el usuario fotografíe un objeto y recupere coincidencias del catálogo, con un modelo pequeño (ViT-Small) adecuado para inferencia en servidor o edge.
- Control de calidad de imágenes de producto: comparar la imagen publicada con la imagen de referencia del catálogo para detectar sustituciones o errores de asociación.
- Prototipado de sistemas de recuperación visual: el repositorio ya incluye pesos, configuración, embeddings e IDs, lo que permite montar un índice (por ejemplo FAISS) y validar el pipeline sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un ViT-Small/16 (del orden de ~22 M de parámetros en el encoder más cabeza de proyección), la inferencia en FP32 ocupa aproximadamente 0,1 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer; el repositorio de 0,3 GB incluye además embeddings del catálogo y metadatos.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, por el tamaño del encoder (ViT-Small), aunque no se documenta una estimación oficial de VRAM.
- Opciones de despliegue: al estar en formato timm/PyTorch, se puede servir con PyTorch, TorchServe o exportando a ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la información disponible. Como alternativas de la misma categoría (recuperación visual de productos con Vision Transformers) cabría considerar otros modelos de embeddings de imagen como CLIP o DINOv2, pero no se han proporcionado resultados que permitan compararlos con este modelo.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bengoodhew/vit-product-retrieval | No disponible (encoder ViT-Small/16, ~22 M) | Imagen 224x224 | No disponible | No disponible (componentes Apache 2.0 / CC BY 4.0 / no comercial) | Hugging Face, repo de 0,3 GB |
| Alternativas (CLIP, DINOv2, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al entrenarse con Amazon Berkeley Objects y Products-10K, el modelo puede reflejar los sesgos de esos catálogos (categorías, distribución de productos, dominio de imágenes de marketplace).
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación por similitud puede devolver productos incorrectos si el catálogo no contiene el artículo o si las imágenes difieren mucho del dominio de entrenamiento.
- Limitaciones de contexto o idioma: es un modelo puramente visual, sin componente de texto; no procesa consultas en lenguaje natural ni tiene soporte multilingüe documentado.
- Restricciones de licencia: la licencia del modelo combinado no está declarada. Los componentes tienen licencias distintas (ViT-Small/16 Apache 2.0, Amazon Berkeley Objects CC BY 4.0, Products-10K con términos no comerciales de investigación y educación), lo que puede impedir o condicionar el uso comercial del modelo afinado.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin pipeline declarado ni documentación de evaluación; antes de usarlo en producción conviene validar la calidad de recuperación en un conjunto propio y revisar las obligaciones de atribución de las licencias de los datasets.
- No se documentan tipos de cuantización ni formatos de exportación (ONNX, TensorRT), por lo que el despliegue óptimo no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/bengoodhew/vit-product-retrieval
- Proyecto en GitHub: https://github.com/bengoodhew/Vision-Transformer-Based-Product-Retrieval-System
- Modelo base ViT-Small/16 (timm): https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k
- Amazon Berkeley Objects: https://registry.opendata.aws/amazon-berkeley-objects/
- Products-10K: https://products-10k.github.io/challenge.html
