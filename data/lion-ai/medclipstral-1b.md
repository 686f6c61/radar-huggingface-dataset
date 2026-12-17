# lion-ai/MedClipstral-1B

## Resumen

MedClipstral-1B es un modelo de embeddings multimodales desarrollado por lion-ai, derivado por ajuste fino de Mistral Multimodal Embed 1B (Clipstral) de Mistral AI. Su funcion es proyectar radiografias, volumenes de CT y MRI, y texto en un espacio compartido de 1.024 dimensiones, lo que permite recuperacion imagen-texto, ranking de descripciones candidatas para una imagen y extraccion de caracteristicas para investigacion posterior. No genera informes clinicos.

El modelo resuelve un problema concreto: los embeddings generalistas rinden mal en dominio radiologico. Sobre la evaluacion held-out del autor a 560 px, el macro AUROC zero-shot en NIH ChestX-ray14 sube de 0,5796 a 0,7910 respecto al modelo base, y el recall@1 medio en ROCOv2 pasa de 0,2120 a 0,4260. En una suite propia de nueve datasets (cuatro 2D y cinco volumetricos), el macro AUROC medio por dataset alcanza 0,7342 frente a 0,5414 del base.

Con 1.241.620.225 parametros, licencia Apache 2.0 y soporte para ingles, espanol y polaco, es relevante ahora porque demuestra que un ajuste contrastivo especifico de dominio sobre un backbone multimodal de 1B puede superar a sistemas medicos dedicados como MedSigLIP (0,716) o MedImageInsight (0,700) en la evaluacion del propio autor, manteniendo un coste de inferencia contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal contrastivo (mistral_contrastive), derivado de Mistral Multimodal Embed 1B |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de tokenizacion usa max_length=128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere trust_remote_code) |

## Arquitectura y entrenamiento

MedClipstral-1B es un ajuste fino contrastivo del modelo base Mistral Multimodal Embed 1B. La arquitectura combina codificadores de imagen y texto que se alinean en un espacio comun de 1.024 dimensiones mediante aprendizaje contrastivo. Para volumenes (CT y MRI) emplea codificacion 3D nativa con 16 cortes ordenados por estudio, en lugar de promediar embeddings de cortes individuales, lo que segun el autor marca diferencia frente a los sistemas comparados. El pipeline declarado es zero-shot-image-classification y la extraccion de caracteristicas se realiza con `get_image_features`, `get_text_features` y `get_video_features`.

El entrenamiento se realizo sobre el dataset lion-ai/Radstral-1B-Train y la evaluacion sobre lion-ai/MedClipstral-Eval. No se detallan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el ajuste es de post-training sobre Mistral y que el modelo pertenece a la White Circle Halo Competition (version v14). Los datos de evaluacion se reportan como media aritmetica de tres ejecuciones con semillas 42, 43 y 44 sobre pesos fijos, no como ejecuciones de entrenamiento independientes.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para imagen, volumen y texto.
- Recuperacion imagen-texto y texto-imagen (retrieval) en dominio radiologico.
- Ranking zero-shot de descripciones candidatas para una imagen mediante similitud coseno.
- Clasificacion zero-shot de imagenes (pipeline declarado: zero-shot-image-classification).
- Extraccion de caracteristicas para modelos downstream y analisis de investigacion.
- Codificacion 3D nativa de volumenes CT y MRI (16 cortes ordenados por estudio).
- Soporte multilingue en ingles, espanol y polaco.
- No genera informes clinicos ni texto libre; es un modelo de representacion, no de generacion.

## Casos de uso

- Recuperacion de casos similares en un PACS: indexar los embeddings de imagen de estudios previos y recuperar los mas cercanos a un estudio nuevo para revision comparativa, aprovechando el espacio compartido de 1.024 dimensiones.
- Busqueda de radiografias por descripcion textual: introducir una frase como "radiografia de torax con derrame pleural" y recuperar las imagenes mas afines, con recall@1 medio de 0,4260 en ROCOv2 segun el autor.
- Etiquetado asistido zero-shot: rankear un conjunto de hallazgos candidatos para cada imagen y usarlo como preanotacion para revisores humanos, con macro AUROC zero-shot de 0,7910 en NIH ChestX-ray14.
- Analisis de cambios longitudinales: comparar pares de imagen y texto con RadDelta 2D, donde el modelo alcanza 0,8300 de precision de direccion frente a 0,5183 del base.
- Extraccion de caracteristicas para investigacion: generar embeddings de cohortes de CT-RATE o LIDC-IDRI para entrenar clasificadores ligeros o estudiar agrupaciones de fenotipos.
- Filtrado y deduplicacion de datasets radiologicos: detectar estudios casi identicos o duplicados mediante similitud coseno en el espacio de embeddings.
- Triaje de volumenes: codificar estudios volumetricos con 16 cortes y ordenar candidatos por relevancia antes de la lectura del radiologo, con codificacion 3D nativa.

## Benchmarks y rendimiento

Evaluacion held-out a 560 px (media de tres ejecuciones con semillas 42, 43 y 44):

| Dataset | Metrica | Clipstral | MedClipstral | Cambio |
|---|---|---:|---:|---:|
| NIH ChestX-ray14 | Zero-shot macro AUROC | 0,5796 | 0,7910 | +0,2114 |
| NIH ChestX-ray14 | Sick vs. sick macro AUROC | 0,5386 | 0,7571 | +0,2186 |
| NIH ChestX-ray14 | Linear probe macro AUROC | 0,6760 | 0,7995 | +0,1235 |
| RadDelta 2D | Direction accuracy | 0,5183 | 0,8300 | +0,3117 |
| RadDelta 2D | Exact finding set hit@5 | 0,0900 | 0,1633 | +0,0733 |
| ROCOv2 | Mean recall@1 | 0,2120 | 0,4260 | +0,2140 |
| ROCOv2 | Mean recall@5 | 0,4160 | 0,7060 | +0,2900 |
| ROCOv2 | Mean recall@10 | 0,5315 | 0,8030 | +0,2715 |
| Flickr8k | Mean recall@1 | 0,8700 | 0,8630 | -0,0070 |
| Flickr8k | Mean recall@5 | 0,9830 | 0,9880 | +0,0050 |
| Flickr8k | Mean recall@10 | 0,9990 | 0,9970 | -0,0020 |

Suite separada de nueve datasets, zero-shot macro AUROC por dataset:

| Dataset | Clipstral (448 px) | MedClipstral (560 px) |
|---|---:|---:|
| AbdomenAtlas | 0,6128 | 0,6054 |
| CheXpert | 0,5287 | 0,8811 |
| CQ500 | 0,5473 | 0,6361 |
| CT-RATE | 0,4812 | 0,8646 |
| GRAZPEDWRI-DX | 0,5535 | 0,5787 |
| LIDC-IDRI | 0,4207 | 0,6361 |
| NIH ChestX-ray14 | 0,5675 | 0,8291 |
| TotalSegmentator MRI | 0,5166 | 0,7198 |
| VinDr-CXR | 0,6439 | 0,8564 |
| Media | 0,5414 | 0,7342 |

Comparativa zero-shot media del autor frente a otros sistemas: MedClipstral 0,734, MedSigLIP 0,716, MedImageInsight 0,700, BiomedCLIP 0,649 y Clipstral 0,541. El autor advierte que la suite de nueve datasets usa un protocolo distinto al de la comparacion a 560 px y que los dos resultados de NIH no son intercambiables.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 1,24 mil millones de parametros, la inferencia en fp16 se situa en el orden de 2,5 GB de pesos mas overhead de activaciones, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El codigo de ejemplo selecciona CUDA automaticamente si esta disponible y cae a CPU en caso contrario.
- GPU de consumo: no disponible de forma explicita; el tamano de parametros es compatible con tarjetas de consumo, pero no hay datos publicados de latencia ni memoria.
- Opciones de despliegue: transformers (AutoModel, AutoImageProcessor, AutoTokenizer) con trust_remote_code=True. El ejemplo usa PyTorch, torchvision, Pillow y Transformers 5.24.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio en el Hub: 5,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media zero-shot del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedClipstral-1B | 1.241.620.225 | no disponible | 0,734 | apache-2.0 | Hugging Face |
| MedSigLIP | no disponible | no disponible | 0,716 | no disponible | no disponible |
| MedImageInsight | no disponible | no disponible | 0,700 | no disponible | no disponible |
| BiomedCLIP | no disponible | no disponible | 0,649 | no disponible | no disponible |
| Clipstral (base) | no disponible | no disponible | 0,541 | no disponible | Hugging Face |

Los datos de parametros, contexto y licencia de los sistemas comparados no figuran en la informacion proporcionada. La comparativa de rendimiento corresponde a la evaluacion del propio autor sobre nueve datasets, por lo que debe interpretarse con cautela.

## Limitaciones y advertencias

- El modelo no genera informes clinicos ni texto libre; solo produce representaciones y puntuaciones de similitud.
- Las puntuaciones de similitud coseno dependen del enunciado de la consulta y no son probabilidades calibradas.
- En la suite de nueve datasets, MedClipstral obtiene un resultado inferior al modelo base en AbdomenAtlas (0,6054 frente a 0,6128).
- La recuperacion en fotografias generales (Flickr8k) empeora ligeramente en recall@1 (-0,0070) tras el ajuste radiologico.
- La comparacion a 560 px usa resolucion distinta a la del base (448 px en la suite de nueve datasets), por lo que no aisla el efecto del entrenamiento.
- Los archivos Python personalizados requieren trust_remote_code=True; el autor recomienda revisarlos antes de habilitar codigo remoto y fijar todos los loaders a la misma revision del Hub en despliegues reproducibles.
- Los volumenes requieren 16 cortes ordenados por estudio y los ficheros DICOM en bruto necesitan preprocesamiento aparte.
- Los resultados publicados son evaluaciones repetidas sobre pesos fijos, no ejecuciones de entrenamiento independientes.
- No se documentan sesgos conocidos, riesgos de alucinacion (limitados al no ser un modelo generativo) ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El uso en contexto clinico real exige validacion externa y supervision profesional; el modelo no esta presentado como dispositivo medico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/MedClipstral-1B
- Technical writeup (Space): https://huggingface.co/spaces/lion-ai/MedClipstral
- Interactive Atlas (Space): https://huggingface.co/spaces/lion-ai/MedClipstral-Atlas
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/lion-ai/Radstral-1B-Train
- Dataset de evaluacion: https://huggingface.co/datasets/lion-ai/MedClipstral-Eval
