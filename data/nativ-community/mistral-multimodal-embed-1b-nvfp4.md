# nativ-community/Mistral-Multimodal-Embed-1B-nvfp4

## Resumen

Mistral-Multimodal-Embed-1B-nvfp4 es una conversión cuantizada a 4 bits (nvfp4, group size 16) del modelo Mistral-Multimodal-Embed-1B (también conocido como Clipstral) desarrollado por Mistral AI. Se trata de un encoder multimodal que proyecta texto, imágenes y vídeo en un espacio compartido de 1.024 dimensiones, diseñado específicamente para tareas de retrieval y búsqueda semántica cross-modal. No es un modelo generativo: produce embeddings normalizados en FP32, no texto.

La conversión la publica nativ-community y está orientada a Apple Silicon mediante MLX y la librería mlx-vlm. El modelo base cuenta con 1.241.620.225 parámetros totales y una licencia Apache 2.0. El repo de la conversión ocupa 1,4 GB y los pesos cuantizados pesan 1.361 GB (1.360.907.296 bytes).

Su relevancia radica en que permite ejecutar un encoder multimodal de 1B en hardware de consumo Apple sin PyTorch ni código remoto, manteniendo una alta fidelidad numérica respecto al checkpoint BF16 original (coseno mínimo de 0,952 en texto y superior a 0,996 en imagen y vídeo). Es útil para construir sistemas de búsqueda multimodal locales y privados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder multimodal (contrastivo, estilo CLIP) con torre de texto, torre visual y encoder temporal de vídeo de 4 capas con 3D RoPE |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit nvfp4 con group size 16 (solo capas Linear del transformer de texto y tabla de embeddings de texto; torres visuales, normalizaciones y proyecciones finales en BF16; logit_scale en FP32) |
| Idiomas soportados | multilingue (la model card cita pruebas en ingles, frances, polaco y chino; lista completa no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit nvfp4 |
| Dimension del embedding | 1.024 |
| Libreria | mlx-vlm |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El modelo base es un encoder contrastivo multimodal de Mistral AI con tres modalidades: texto, imagen y vídeo. La torre de texto produce embeddings a partir de tokens con pooling sobre el primer token EOS (por eso hay que conservar los tokens BOS/EOS del tokenizer). La torre visual procesa imágenes de tamaño variable sin padding ni atención cruzada entre imágenes, preservando la relación de aspecto. Para vídeo existe un encoder temporal aprendido de 4 capas con 3D RoPE que agrega 16 fotogramas equiespaciados por clip.

La conversión a nvfp4 se realizó directamente desde el checkpoint BF16 de origen (revisión 4d0e936674cff0439f1727058fcf98fc15066090) mediante `mlx_vlm convert`, sin recuantizar desde otra cuantización. Solo se cuantizan la tabla de embeddings de texto y las capas Linear del transformer de texto; el resto se mantiene en BF16. Se verificaron 319 tensores no cuantizados para valores y dtypes exactos. Los detalles de entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de texto multilingüe en un espacio de 1.024 dimensiones.
- Generación de embeddings de imagen con preservación de relación de aspecto (lado largo a 448 píxeles por defecto, redondeo a múltiplos de 28; configurable a 224).
- Generación de embeddings de vídeo mediante encoder temporal de 4 capas con 3D RoPE (16 fotogramas por clip).
- Búsqueda y retrieval cross-modal: texto-a-imagen, imagen-a-texto, texto-a-vídeo y combinaciones.
- Similitud coseno entre modalidades mediante producto de matrices de embeddings normalizados.
- Soporte de imágenes de tamaño variable sin padding ni atención cruzada.
- Proyecciones de texto sin normalizar disponibles con `get_text_features(..., normalize=False)`.
- API Python con MLX y endpoint `/v1/embeddings` para peticiones de texto e imagen.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.

## Casos de uso

- Búsqueda semántica local de imágenes: indexar una fototeca y recuperar imágenes por consulta textual usando la similitud coseno entre `image_embeds` y `text_embeds`, sin enviar datos a la nube.
- Búsqueda de vídeo por descripción: muestrear 16 fotogramas por clip, generar `video_embeds` con el encoder temporal y recuperar clips relevantes a partir de una consulta de texto.
- Sistemas RAG multimodales: usar los embeddings de texto e imagen como base de un índice vectorial para responder preguntas sobre documentos que mezclan texto y figuras.
- Moderación y deduplicación de contenido visual: calcular similitud entre imágenes para detectar duplicados o contenido casi idéntico en pipelines de ingestión.
- Clasificación zero-shot de imágenes: comparar el embedding de una imagen contra embeddings de etiquetas textuales y asignar la clase más próxima.
- Recomendación de contenido: construir vecindarios semánticos entre vídeos, imágenes y textos para sugerir contenido relacionado.
- Prototipado en Apple Silicon: desarrollo y validación local de pipelines de retrieval multimodal antes de desplegar en infraestructura mayor, gracias a la ausencia de dependencia de PyTorch y código remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de retrieval en la información disponible. La model card solo reporta comprobaciones numéricas de fidelidad frente al checkpoint FP32 original:

| Comprobacion | Resultado |
|---|---|
| Coseno minimo texto (8 textos EN/FR/PL/ZH) | 0,952482 |
| Coseno minimo imagen | 0,996366 |
| Coseno minimo video | 0,999348 |
| Error absoluto en modelos FP32 CPU de referencia | < 1,8e-7 |

Estas cifras son verificaciones de conversión y smoke tests, no puntuaciones de rendimiento en tareas de retrieval. La propia model card advierte que el error de la cuantización de texto en bits bajos puede alterar rankings en conjuntos de candidatos grandes.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1,4 GB para los pesos, más overhead de activaciones; cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX 0.32.5 y Transformers 5.23.0.
- No está pensado para GPU NVIDIA/AMD: la implementación es MLX nativa.
- Cabe en hardware de consumo Apple; no requiere GPU dedicada.
- Opciones de despliegue: MLX-VLM (rama de código con soporte, commit validado 87d5492e4711c2db754aa70dc11b05500a3487fb), API Python y endpoint `/v1/embeddings`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-nvfp4 (este) | 1,24B | no disponible | texto, imagen, vídeo | Apache 2.0 | Hugging Face, MLX |
| mistralai/Mistral-Multimodal-Embed-1B (base BF16) | 1,24B | no disponible | texto, imagen, vídeo | Apache 2.0 | Hugging Face |
| Otros encoders multimodales de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos que permitan contrastar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un encoder: no genera texto ni mantiene conversaciones; no sirve para tareas generativas, tool calling ni agentes.
- La cuantización a 4 bits del texto puede degradar el ranking en conjuntos de candidatos grandes; conviene validar sobre datos propios de retrieval.
- Las comprobaciones de la model card no cubren textos largos, vídeos largos ni imágenes de alta resolución.
- Requiere Apple Silicon y MLX; no es portable a ecosistemas CUDA sin reconversión.
- La implementación validada está en una rama de código y puede no estar incluida en una release de PyPI; hay que instalar el commit exacto.
- Riesgo de sesgos heredados del modelo base y de su dataset de entrenamiento, no documentados en la información disponible.
- Riesgo de alucinación no aplica a generación, pero sí puede haber falsos positivos en retrieval por embeddings próximos semánticamente pero incorrectos.
- Licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribución a Mistral AI y a nativ-community.
- El endpoint `/v1/embeddings` solo admite texto e imagen; el vídeo requiere la API Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-nvfp4
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revisión del checkpoint de origen: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementación de referencia: https://github.com/mistralai/mistral-multimodal-embed
- Commit de conversión: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Repositorio MLX-VLM (rama validada): https://github.com/Neywa-Labs/mlx-vlm
- Fichero de conversión y errores medidos: conversion.json (incluido en el repo del modelo)
