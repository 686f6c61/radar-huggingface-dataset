# lion-ai/MedClipstral-1B

## Resumen

MedClipstral-1B es un modelo de embeddings multimodales especializado en radiología, desarrollado por lion-ai (thelion.ai) como adaptación del modelo base Mistral Multimodal Embed 1B (Clipstral) de Mistral. Su función es proyectar radiografías, volúmenes de CT y MRI, y texto médico en un espacio compartido de 1.024 dimensiones, lo que permite tareas de recuperación imagen-texto, ranking de descripciones candidatas y extracción de características para investigación downstream. No genera informes clínicos.

El modelo aborda un problema concreto: los embeddings multimodales de propósito general rinden de forma mediocre en imagen médica. Según la model card, en su evaluación held-out a 560 px el AUROC macro zero-shot en NIH ChestX-ray14 pasó de 0,5796 (Clipstral) a 0,7910 (MedClipstral), y el recall@1 medio en ROCOv2 subió de 0,2120 a 0,4260. En la evaluación separada de nueve datasets, el AUROC macro medio fue de 0,7342 frente a 0,5414 del base.

Con 1.241.620.225 parámetros y un repositorio de 5,0 GB, es un modelo compacto orientado a feature extraction más que a generación. Soporta entrada 2D (radiografías) y volúmenes 3D nativos mediante 16 cortes ordenados por estudio, y declara soporte para inglés, español y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal contrastivo (mistral_contrastive) sobre Mistral Multimodal Embed 1B |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, es, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code, requiere trust_remote_code) |
| Dimension del embedding | 1.024 |
| Entrada | imagen 2D (560 px en evaluacion) y volumenes de 16 cortes ordenados |
| Pipeline | zero-shot-image-classification / feature-extraction |

## Arquitectura y entrenamiento

Se trata de un modelo contrastivo multimodal construido por post-entrenamiento sobre Mistral Multimodal Embed 1B (Clipstral). La arquitectura combina un codificador de imagen y un codificador de texto que se alinean en un espacio compartido de 1.024 dimensiones mediante aprendizaje contrastivo. Para volúmenes, el modelo emplea codificación temporal nativa (native 3D encoding) en lugar de promediar embeddings de cortes, con un protocolo de 16 cortes ordenados por estudio. El cargador requiere código personalizado (etiqueta custom_code, con soporte declarado para halo) y Transformers 5.24.1 en el ejemplo de la model card.

Los datos de entrenamiento provienen de los datasets lion-ai/Radstral-1B-Train y lion-ai/Radstral-1B-Eval, si bien la model card no detalla el número de tokens, la composición exacta del corpus ni si se aplicaron etapas de RLHF o DPO. La evaluación reportada incluye conjuntos como NIH ChestX-ray14, ROCOv2, RadDelta 2D, Flickr8k, CheXpert, CT-RATE, LIDC-IDRI, VinDr-CXR, CQ500, AbdomenAtlas, GRAZPEDWRI-DX y TotalSegmentator MRI. La model card advierte que las métricas held-out son evaluaciones repetidas de pesos fijos con semillas 42, 43 y 44, no ejecuciones de entrenamiento independientes.

## Capacidades

- Extracción de embeddings de imagen médica 2D (radiografías) y de volúmenes 3D (CT y MRI) mediante `get_video_features` con tensores de forma `[frames, 3, height, width]`.
- Extracción de embeddings de texto con `get_text_features` y tokenizador propio.
- Recuperación imagen-texto y texto-imagen (retrieval) en dominio radiológico.
- Ranking zero-shot de descripciones candidatas para una imagen mediante similitud coseno.
- Clasificación zero-shot de hallazgos radiológicos (macro AUROC reportado en múltiples datasets).
- Evaluación de cambios dirigidos (RadDelta 2D: direction accuracy y exact finding set hit@5).
- Feature extraction para modelos downstream y linear probing.
- Capacidades multilingües declaradas en inglés, español y polaco.
- No soporta generación de texto libre ni generación de informes clínicos; es un modelo de embeddings, no un LLM generativo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (fuera del alcance del modelo).

## Casos de uso

- Recuperación de estudios similares en un PACS: indexar los embeddings de imagen de un archivo de radiografías y recuperar los estudios más próximos a una consulta visual, usando el espacio compartido de 1.024 dimensiones y el recall@10 de 0,8030 reportado en ROCOv2.
- Búsqueda de imágenes por descripción textual: dado un prompt como "radiografía de tórax con derrame pleural", recuperar las imágenes compatibles del archivo; útil para construir interfaces de búsqueda sobre repositorios docentes o de investigación.
- Etiquetado zero-shot y triaje de hallazgos: puntuar imágenes frente a pares de prompts de presencia y ausencia de un hallazgo, aprovechando el AUROC macro de 0,7910 en NIH ChestX-ray14 como referencia de rendimiento en ese protocolo.
- Análisis de volúmenes CT y MRI: codificar estudios completos con 16 cortes ordenados y compararlos entre sí o con texto, evitando el promediado de cortes que degrada la señal en sistemas alternativos.
- Detección de cambios dirigidos entre pares de estudios: usar RadDelta 2D (direction accuracy 0,8300) para comprobar si el cambio en la imagen y el cambio en el texto asociado son coherentes, por ejemplo en seguimiento longitudinal.
- Construcción de datasets y curación de corpus: extraer características para deduplicar, agrupar o filtrar imágenes médicas antes de entrenar otros modelos, aprovechando el linear probe macro AUROC de 0,7995 en ChestX-ray14.
- Investigación en alineación multimodal médica: servir como baseline reproducible (licencia Apache 2.0) para comparar adaptaciones radiológicas de modelos de embeddings.

## Benchmarks y rendimiento

Evaluación held-out a 560 px (media de tres ejecuciones con semillas 42, 43 y 44):

| Dataset | Metrica | Clipstral | MedClipstral | Cambio |
|---|---|---:|---:|---|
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

Evaluación separada de nueve datasets (AUROC macro zero-shot, protocolo distinto):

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
| **Media** | 0,5414 | 0,7342 |

Según la model card, en el ranking zero-shot de nueve datasets MedClipstral obtuvo 0,734 frente a MedSigLIP (0,716), MedImageInsight (0,700), BiomedCLIP (0,649) y Clipstral (0,541). El modelo queda por debajo del base en AbdomenAtlas (0,6054 frente a 0,6128).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,24 mil millones de parámetros, en fp16 serían aproximadamente 2,5 GB de pesos, más el coste de activaciones del codificador de imagen a 560 px y del procesamiento de volúmenes de 16 cortes.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU con 8-16 GB de VRAM debería acomodar el modelo en precisión reducida, aunque el pico de memoria depende del tamaño de lote y de la resolución de entrada.
- Cabe en GPU de consumo: probable por el número de parámetros, si bien no hay confirmación oficial ni cifras medidas de VRAM.
- Opciones de despliegue: Transformers (versión 5.24.1 en el ejemplo) con `trust_remote_code=True`; requiere revisar los archivos Python personalizados antes de habilitar código remoto. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC macro zero-shot (9 datasets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedClipstral-1B | 1,24 B | no disponible | 0,734 | Apache 2.0 | Hugging Face |
| MedSigLIP | no disponible | no disponible | 0,716 | no disponible | no disponible |
| MedImageInsight | no disponible | no disponible | 0,700 | no disponible | no disponible |
| BiomedCLIP | no disponible | no disponible | 0,649 | no disponible | no disponible |
| Clipstral (Mistral Multimodal Embed 1B) | 1,24 B (base) | no disponible | 0,541 | Apache 2.0 | Hugging Face |

Los datos de parámetros y licencia de MedSigLIP, MedImageInsight y BiomedCLIP no figuran en la información proporcionada. La comparación de AUROC procede del ranking zero-shot publicado por el autor; MedClipstral y Clipstral usaron codificación 3D nativa para volúmenes, mientras que los otros sistemas promediaron embeddings de cortes.

## Limitaciones y advertencias

- No genera informes ni texto: es un modelo de embeddings; cualquier uso como generador clínico queda fuera de su alcance.
- Las similitudes coseno dependen de la redacción de los prompts y no son probabilidades calibradas; no deben interpretarse como confianza diagnóstica.
- El rendimiento cae en AbdomenAtlas respecto al modelo base (0,6054 frente a 0,6128), lo que indica que la adaptación no mejora uniformemente todos los dominios.
- La evaluación held-out son repeticiones sobre pesos fijos con tres semillas, no ejecuciones de entrenamiento independientes; las métricas deterministas pueden coincidir entre semillas.
- Las dos evaluaciones de NIH ChestX-ray14 (0,7910 y 0,8291) usan protocolos distintos y no son intercambiables.
- El protocolo de volúmenes usa 16 cortes ordenados; los archivos DICOM en bruto requieren preprocesamiento separado no incluido en el modelo.
- La comparación de nueve datasets mezcla resoluciones de entrada (448 px frente a 560 px), por lo que no aísla el efecto del entrenamiento.
- El rendimiento en fotografías generales se degrada ligeramente (Flickr8k recall@1: 0,8700 a 0,8630).
- Requiere `trust_remote_code=True` y revisión del código Python personalizado antes de su ejecución; conviene fijar los tres cargadores (modelo, procesador y tokenizador) a la misma revisión del Hub.
- No se documentan sesgos demográficos ni de adquisición, ni evaluaciones por subgrupo poblacional.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado como dispositivo médico; cualquier aplicación clínica exige validación regulatoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lion-ai/MedClipstral-1B
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/lion-ai/Radstral-1B-Train
- Dataset de evaluación: https://huggingface.co/datasets/lion-ai/Radstral-1B-Eval
- Métricas agregadas y por semilla: evaluation.json (referenciado en la model card, dentro del repositorio del modelo)
