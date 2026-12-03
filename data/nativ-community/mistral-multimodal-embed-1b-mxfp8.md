# nativ-community/Mistral-Multimodal-Embed-1B-mxfp8

## Resumen

Mistral-Multimodal-Embed-1B-mxfp8 es una conversion cuantizada a 8 bits (formato mxfp8, group size 32) del modelo Mistral-Multimodal-Embed-1B de Mistral AI, tambien conocido como Clipstral. El modelo original es un codificador multimodal que proyecta texto, imagenes y video en un espacio compartido de 1.024 dimensiones, disenado para tareas de recuperacion (retrieval) y busqueda semantica cross-modal. Esta version concreta la publica nativ-community y esta pensada para ejecutarse en Apple silicon mediante MLX y la libreria mlx-vlm.

La relevancia de esta ficha esta en que no se trata de un modelo generativo, sino de un modelo de embeddings: no produce texto, produce vectores normalizados en FP32 que permiten comparar similitud coseno entre modalidades. Es una pieza util para construir sistemas RAG multimodales, motores de busqueda de imagenes o video, y clasificacion zero-shot, con la ventaja de un consumo de memoria reducido gracias a la cuantizacion mxfp8.

El modelo cuenta con 1.241.620.225 parametros (segun los safetensors del repo) y un peso total de 1.727 GB en esta exportacion cuantizada. La licencia es Apache 2.0, heredada del modelo base de Mistral AI, y la implementacion de referencia esta validada contra el checkpoint BF16 original con una concordancia coseno minima de 0,999010 en texto y 0,996366 en imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal contrastivo (encoder de texto + torres visuales + encoder temporal de video), basado en Mistral-Multimodal-Embed-1B |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8 8 bits, group size 32; tablas y capas lineales del transformer de texto cuantizadas; torres visuales, normalizaciones y proyecciones finales en BF16; logit_scale en FP32 |
| Idiomas soportados | multilingue (la model card cita ejemplos validados en ingles, frances, polaco y chino; el listado completo no esta disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un encoder contrastivo multimodal con tres vias: un transformer de texto, dos torres visuales (imagen) y un encoder temporal de 4 capas con RoPE 3D para video. Todas las modalidades se proyectan a un espacio compartido de 1.024 dimensiones y las salidas se normalizan, de modo que la similitud coseno entre `text_embeds`, `image_embeds` y `video_embeds` es directamente comparable. El pooling de texto utiliza el primer token EOS, por lo que es imprescindible conservar los tokens BOS/EOS del tokenizer.

El entrenamiento original corresponde a Mistral AI; la model card del port no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF/DPO, por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica relevante de esta exportacion es la conversion nativa a MLX: cada cuantizacion se genero directamente desde el checkpoint BF16 fuente (sin recuantizar desde otro quant), se mapeo el layout de convoluciones y se verificaron 319 tensores no cuantizados para valores y dtypes exactos. El preprocesado de imagen usa OpenCV `INTER_AREA` en float, preserva la relacion de aspecto, redimensiona el lado largo a 448 pixeles y redondea cada dimension a multiplo de 28; las imagenes de tamano variable se procesan sin padding ni atencion cruzada entre imagenes.

## Capacidades

- Generacion de embeddings de texto multilingue en un espacio de 1.024 dimensiones.
- Generacion de embeddings de imagen (retrieval imagen-texto y texto-imagen).
- Generacion de embeddings de video mediante un encoder temporal de 4 capas con RoPE 3D, muestreando 16 frames equiespaciados por clip.
- Recuperacion cross-modal: image-text-retrieval y text-to-video-retrieval.
- Similitud coseno entre modalidades para busqueda semantica y clasificacion zero-shot.
- Proyecciones de texto sin normalizar disponibles via `get_text_features(..., normalize=False)`.
- Soporte de API Python (MLX) y endpoint `/v1/embeddings` para peticiones de texto e imagen (el endpoint no soporta video).
- No genera texto, no hace tool calling ni razonamiento multi-paso: es exclusivamente un modelo de representacion.

## Casos de uso

- Busqueda de imagenes por descripcion textual: indexar un catalogo de imagenes con `image_embeds` y consultar con `text_embeds`; el espacio compartido de 1.024 dimensiones permite ranking por similitud coseno sin reentrenamiento.
- Busqueda de video por texto: muestrear 16 frames por clip, obtener `video_embeds` y comparar contra consultas textuales; util para archivos audiovisuales, catalogos de stock o moderacion de contenido.
- RAG multimodal: combinar embeddings de texto e imagen en una misma base vectorial para que un asistente recupere tanto documentos como figuras asociadas a una consulta.
- Clasificacion zero-shot de imagenes: comparar el embedding de una imagen contra embeddings de etiquetas textuales y asignar la clase de mayor similitud, sin entrenar un clasificador especifico.
- Deduplicacion y clustering de contenido visual: agrupar imagenes o clips similares por distancia coseno para limpieza de datasets o deteccion de duplicados.
- Moderacion y filtrado semantico: proyectar texto e imagen en el mismo espacio para detectar contenido que no coincide con la descripcion declarada o para filtrar por similitud con taxonomias predefinidas.
- Prototipado local en Apple silicon: ejecutar el modelo en un Mac con MLX para validar pipelines de retrieval antes de desplegar la version BF16 en servidor, gracias al menor consumo de memoria del mxfp8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de retrieval (por ejemplo, recall@k en COCO, Flickr o MSR-VTT) en la informacion disponible. La model card solo aporta verificaciones numericas de conversion frente al checkpoint BF16 original:

| Comprobacion | Resultado |
|---|---|
| Concordancia coseno minima en texto (vs. referencia FP32) | 0,999010 |
| Concordancia coseno minima en imagen (vs. referencia FP32) | 0,996366 |
| Concordancia coseno minima en video (vs. referencia FP32) | 0,999348 |
| Error absoluto de modelos FP32 CPU vs. referencia | <= 1,8e-7 |
| Preprocesado OpenCV por defecto | coincidencia exacta (keep-ratio, squash, center-crop) |

Estas cifras son comprobaciones de humo y numericas, no puntuaciones de retrieval. La propia model card advierte que el error del texto en bits bajos puede alterar rankings en conjuntos de candidatos grandes.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 1,7 GB; en inferencia hay que sumar activaciones y buffers de procesado, por lo que un presupuesto de 3-4 GB de memoria unificada es razonable para texto e imagen a 448 px.
- Plataforma: Apple silicon con MLX (probado con MLX 0.32.5 y Transformers 5.23.0). El preprocesado NumPy/OpenCV y la inferencia MLX nativa no requieren PyTorch ni codigo remoto.
- GPU recomendadas: el modelo esta pensado para chips Apple (M1/M2/M3/M4 y variantes Pro/Max/Ultra). Para servidor con CUDA habria que usar el checkpoint BF16 original de Mistral AI, no esta exportacion MLX.
- Cabe en GPU consumer: si, en cualquier Mac con memoria unificada suficiente; no es un formato ejecutable en GPUs NVIDIA/AMD via MLX.
- Opciones de despliegue: MLX-VLM (rama fuente, commit validado `87d5492e4711c2db754aa70dc11b05500a3487fb`), API Python y endpoint `/v1/embeddings` para texto e imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-mxfp8 (este) | 1,24 B | no disponible | texto, imagen, video | Apache 2.0 | MLX (Apple silicon) |
| mistralai/Mistral-Multimodal-Embed-1B (base BF16) | 1,24 B | no disponible | texto, imagen, video | Apache 2.0 | Hugging Face, referencia oficial |
| Otros modelos de embeddings multimodales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria (por ejemplo, CLIP o SigLIP de tamano comparable) no esta disponible en la informacion proporcionada; no se aportan datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde a instrucciones; solo genera embeddings.
- El endpoint `/v1/embeddings` no soporta video; el video solo esta disponible via API Python.
- Las verificaciones de la model card son numericas y de humo, no benchmarks de retrieval; el rendimiento real en recuperacion debe medirse sobre datos propios.
- La cuantizacion a 8 bits puede alterar rankings en conjuntos de candidatos grandes; se recomienda comparar la calidad frente al checkpoint BF16 en el corpus de uso.
- Requiere conservar los tokens BOS/EOS del tokenizer para que el pooling por primer EOS funcione correctamente.
- Dependencia de una rama fuente de mlx-vlm no publicada en PyPI; hay que instalar el commit exacto validado.
- Solo ejecutable en Apple silicon con MLX; no es portable a CUDA sin recurrir al modelo base.
- Sesgos y riesgos de alucinacion: no aplica alucinacion generativa, pero los embeddings pueden heredar sesgos del dataset de entrenamiento original, no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener la atribucion a Mistral AI y a nativ-community segun los terminos de la licencia.
- El listado completo de idiomas soportados no esta disponible; solo se validaron ejemplos en ingles, frances, polaco y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-mxfp8
- Modelo base original: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revision fuente del checkpoint: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementacion de referencia de Mistral AI: https://github.com/mistralai/mistral-multimodal-embed
- Commit de conversion en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Repositorio MLX-VLM (rama fuente): https://github.com/Neywa-Labs/mlx-vlm
- Fichero de conversion y errores medidos: conversion.json (incluido en el repo del modelo)
