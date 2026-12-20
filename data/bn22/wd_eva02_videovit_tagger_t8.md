# bn22/wd_eva02_videovit_tagger_T8

## Resumen

`wd_eva02_videovit_tagger_T8` es un modelo de clasificación de imágenes publicado por el usuario bn22 en Hugging Face, construido con la librería `timm` y empaquetado en formato `safetensors`. Por su nombre y su arquitectura declarada, combina un backbone EVA-02 con un módulo VideoViT (variante de Vision Transformer orientada a vídeo) y un cabezal de etiquetado multi-etiqueta, probablemente entrenado sobre el vocabulario de etiquetas de WD (Danbooru) para tareas de *tagging* de imágenes.

El modelo cuenta con 365.572.653 parámetros totales y un repositorio de 2,9 GB, lo que sugiere pesos en precisión alta (fp32) o múltiples ficheros. Está etiquetado como `image-classification` y su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de dicha licencia.

Su relevancia es limitada pero específica: se trata de un modelo nicho para etiquetado automático de imágenes con vocabulario tipo Danbooru, útil en pipelines de curación de datasets, moderación o generación asistida de prompts. No dispone de descargas ni *likes* en el momento de la consulta, y la model card es mínima (solo metadatos), por lo que la mayor parte de detalles técnicos no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA-02 + VideoViT (Vision Transformer híbrido, según nombre del modelo) |
| Parametros totales | 365.572.653 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se infiere del nombre del modelo: un backbone EVA-02 (Vision Transformer con atención de ventana y pre-entrenamiento contrastivo con CLIP) combinado con un módulo VideoViT, que introduce atención temporal o espacial-temporal para procesar secuencias de frames o parches. Sobre ese backbone se añade un cabezal de clasificación multi-etiqueta orientado a *tagging* (el sufijo `tagger` y la convención `wd_` apuntan a un vocabulario de etiquetas tipo Danbooru/WD14).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO (no aplica a un modelo de visión) ni innovaciones técnicas específicas. La model card no incluye detalles de entrenamiento, hiperparámetros ni recetas de aumento de datos. Tampoco se documenta si el componente VideoViT se entrenó con vídeo real o con secuencias sintéticas de parches.

## Capacidades

- Clasificación de imágenes: etiquetado multi-etiqueta sobre un vocabulario tipo Danbooru/WD (inferido del nombre `wd_` y `tagger`).
- Procesamiento de secuencias visuales: el componente VideoViT sugiere capacidad de procesar frames o parches en secuencia, aunque no está documentado el modo de uso.
- Extracción de características: al ser un backbone ViT, puede usarse como extractor de embeddings visuales.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de visión puro).
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión-lenguaje, audio ni otras capacidades especiales.

## Casos de uso

- Etiquetado automático de datasets de imágenes: el modelo puede asignar etiquetas Danbooru a grandes volúmenes de imágenes para curar datasets de entrenamiento de modelos generativos, aprovechando su cabezal multi-etiqueta y su backbone EVA-02.
- Moderación de contenido visual: las etiquetas tipo Danbooru incluyen categorías sensibles, por lo que el modelo puede integrarse en pipelines de filtrado previo a la publicación de imágenes.
- Generación asistida de prompts: a partir de una imagen de referencia, el modelo produce etiquetas que se traducen a prompts para modelos texto-a-imagen, acelerando el flujo de trabajo de artistas y diseñadores.
- Búsqueda semántica de imágenes: los embeddings del backbone EVA-02 pueden indexarse en una base vectorial para recuperación por similitud visual.
- Análisis de vídeo frame a frame: el componente VideoViT permite etiquetar secuencias de frames para clasificación de clips cortos, aunque el modo exacto de agregación temporal no está documentado.
- Clasificación de catálogos visuales: en entornos de comercio electrónico o archivo documental, el modelo puede etiquetar automáticamente imágenes para facilitar la organización y el filtrado.
- Investigación en visión por computador: como checkpoint `timm` con licencia Apache 2.0, sirve como base para *fine-tuning* en tareas de clasificación multi-etiqueta específicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (365 M parámetros × 4 bytes), más activaciones; en fp16/bf16 bajaría a unos 0,75 GB.
- VRAM estimada en fp16 con batch pequeño: 1-2 GB, apto para GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) para inferencia; A100/H100 solo si se requiere alto throughput en batch.
- Cabe en GPU consumer: sí, en todas las RTX modernas y en GPUs integradas con al menos 4 GB.
- Opciones de despliegue: `timm` (carga directa del checkpoint), `transformers` (pipeline `image-classification`), exportación a ONNX o TorchScript; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bn22/wd_eva02_videovit_tagger_T8 | 365 M | no aplica (visión) | Etiquetado multi-etiqueta | Apache 2.0 | Hugging Face (0 descargas) |
| EVA-02 (backbone original) | 86 M - 304 M según variante | no aplica (visión) | Clasificación de imágenes | Apache 2.0 / MIT según variante | Hugging Face, `timm` |
| WD14 Tagger (SmilingWolf) | ~100 M | no aplica (visión) | Etiquetado Danbooru | Apache 2.0 | Hugging Face, ampliamente usado |
| VideoViT (variantes públicas) | no disponible | no aplica (visión) | Clasificación de vídeo | variable | Repositorios de investigación |

La comparativa es aproximada: no hay benchmarks públicos de este checkpoint concreto, y las alternativas se listan por categoría funcional (etiquetado Danbooru y backbones ViT). El modelo de bn22 es más grande que WD14 Tagger y que las variantes pequeñas de EVA-02, pero carece de documentación y adopción que permitan validar su rendimiento frente a ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse presumiblemente sobre vocabulario Danbooru, hereda los sesgos de ese corpus (sesgo hacia contenido de anime/ilustración y etiquetas culturalmente específicas).
- Riesgo de alucinación: en clasificación multi-etiqueta se traduce en falsos positivos de etiquetas; no hay datos de precisión/recall publicados.
- Limitaciones de contexto o idioma: no aplica contexto textual; el vocabulario de etiquetas es probablemente en inglés y orientado a Danbooru, lo que limita su generalización a otros dominios visuales.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones de copyleft; no obstante, el vocabulario de etiquetas de Danbooru puede tener sus propias consideraciones si se redistribuye.
- Caveats para producción: la model card es mínima (solo metadatos), no hay descargas ni validación comunitaria, y no se documenta el modo de inferencia del componente VideoViT (número de frames, agregación temporal). Se recomienda validar el checkpoint en el caso de uso concreto antes de desplegarlo.
- El repositorio ocupa 2,9 GB para 365 M parámetros, lo que sugiere pesos en fp32 o ficheros redundantes; conviene revisar el contenido antes de descargar en entornos con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/bn22/wd_eva02_videovit_tagger_T8
- Librería `timm`: https://github.com/huggingface/pytorch-image-models
- Documentación de `transformers` para image-classification: https://huggingface.co/docs/transformers/tasks/image_classification
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
