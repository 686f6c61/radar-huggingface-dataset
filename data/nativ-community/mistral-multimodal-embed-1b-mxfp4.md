# nativ-community/Mistral-Multimodal-Embed-1B-mxfp4

## Resumen

Mistral-Multimodal-Embed-1B-mxfp4 es una conversión nativa a MLX del modelo Mistral-Multimodal-Embed-1B (también conocido como Clipstral) de Mistral AI, un codificador multimodal que proyecta texto, imágenes y vídeo en un espacio compartido de embeddings de 1.024 dimensiones. No genera texto: su función es producir representaciones vectoriales normalizadas para tareas de recuperación (retrieval), búsqueda semántica y similitud entre modalidades. La conversión la publica nativ-community y está pensada para ejecutarse en Apple Silicon mediante MLX.

El modelo original emplea una arquitectura de tipo contrastivo (mistral_contrastive) con dos torres visuales y una torre de texto, más un codificador temporal específico para vídeo. Esta versión cuantiza a 4 bits mxfp4 (group size 32) únicamente la tabla de embeddings de texto y las capas lineales del transformer de texto; las torres visuales, los pesos de normalización y las proyecciones finales de texto e imagen permanecen en BF16, y logit_scale en FP32.

Es relevante porque permite ejecutar un modelo de embeddings multimodal de 1.241 millones de parámetros en hardware de consumo Apple con un peso de solo 1,337 GB, manteniendo una concordancia numérica alta con la referencia FP32 (coseno mínimo de 0,971 en texto y 0,996 en imagen frente al original). El modelo base es de Mistral AI y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer contrastivo multimodal (mistral_contrastive) con dos torres visuales, torre de texto y codificador temporal de 4 capas con 3D RoPE para vídeo |
| Parametros totales | 1.241.620.225 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit mxfp4, group size 32 (solo texto); torres visuales, normalización y proyecciones finales en BF16; logit_scale en FP32 |
| Idiomas soportados | Multilingüe (la model card cita pruebas en inglés, francés, polaco y chino); lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 1,4 GB, pesos de 1.337 GB |
| Dimension de embedding | 1.024 |
| Libreria | mlx-vlm |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un codificador contrastivo que alinea texto, imagen y vídeo en un mismo espacio de 1.024 dimensiones. La parte de texto es un transformer Mistral con pooling sobre el primer token EOS; la parte visual consta de dos torres (una para imagen y otra para vídeo) que procesan imágenes de tamaño variable sin padding ni atención cruzada entre imágenes. El vídeo se procesa frame a frame y luego pasa por un codificador temporal aprendido de 4 capas con 3D RoPE, que agrega la información a lo largo del tiempo.

En esta conversión MLX solo se cuantizan la tabla de embeddings de texto y las capas lineales del transformer de texto; el resto de componentes se mantienen en BF16 para preservar la fidelidad numérica. La conversión se hizo directamente desde el checkpoint BF16 original (revisión 4d0e936674cff0439f1727058fcf98fc15066090) sin recuantizar desde otro quant. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de embeddings de texto multilingüe en un espacio de 1.024 dimensiones.
- Embeddings de imagen con preservación de relación de aspecto (lado largo a 448 píxeles por defecto, configurable a 224).
- Embeddings de vídeo mediante muestreo de frames (16 frames equiespaciados en la evaluación de referencia) y codificador temporal de 4 capas.
- Recuperación imagen-texto (image-text-retrieval) y texto-vídeo (text-to-video-retrieval).
- Similitud semántica entre modalidades mediante producto escalar de embeddings normalizados.
- Soporte de texto sin imagen para obtener solo text_embeds.
- Proyecciones de texto sin normalizar disponibles vía get_text_features(..., normalize=False).
- API Python y endpoint /v1/embeddings (este último solo para texto e imagen, no vídeo).
- No genera texto ni realiza razonamiento generativo; es exclusivamente un modelo de representación.

## Casos de uso

- Búsqueda semántica multilingüe: indexar un corpus documental en varios idiomas y recuperar por similitud coseno usando los embeddings de texto de 1.024 dimensiones, aprovechando el soporte multilingüe del modelo.
- Búsqueda de imágenes por descripción textual: generar image_embeds de un catálogo de imágenes y text_embeds de las consultas, y ordenar por producto escalar; adecuado para motores de búsqueda visual en aplicaciones de comercio electrónico.
- Recuperación de vídeo por texto: muestrear 16 frames por clip, obtener video_embeds con el codificador temporal y comparar con text_embeds para localizar fragmentos de vídeo descritos en lenguaje natural.
- Deduplicación y clustering de contenido multimodal: calcular embeddings de imágenes o textos y agrupar por similitud para eliminar duplicados o clasificar contenido automáticamente.
- Sistemas de recomendación basados en contenido: representar ítems (texto, imagen, vídeo) en un espacio común y calcular afinidades entre ítems y perfiles de usuario.
- Filtrado y moderación de contenido visual: comparar embeddings de imágenes contra un conjunto de referencia de contenido no deseado para detectar proximidad semántica.
- Prototipado en local sobre Apple Silicon: ejecutar el modelo en un Mac con MLX sin dependencia de PyTorch ni código remoto, útil para experimentación e investigación con hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperación en la información disponible. La model card solo reporta comprobaciones numéricas de conversión frente a la referencia FP32:

| Comprobacion | Concordancia coseno minima |
|---|---|
| Texto (8 textos en inglés, francés, polaco y chino) | 0,971109 |
| Imagen (2 imágenes de distinto tamano) | 0,996366 |
| Vídeo (1 vídeo de 16 frames a 224 px) | 0,999348 |

Además, los tres ejemplos de recuperación en inglés conservaron el candidato principal esperado. El autor advierte que estas son comprobaciones de humo y numéricas, no puntuaciones de benchmarks de recuperación.

## Requisitos de hardware

- Pesos del repo: 1,4 GB; pesos del modelo: 1,337 GB (4-bit mxfp4 con torres visuales en BF16).
- Requiere Apple Silicon con MLX; probado con MLX 0.32.5 y Transformers 5.23.0.
- VRAM/unified memory estimada: no disponible de forma explícita; por el tamaño de pesos, cabe holgadamente en equipos con 8 GB o más de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA.
- Opciones de despliegue: MLX-VLM (rama de código fuente con el commit validado 87d5492e4711c2db754aa70dc11b05500a3487fb), API Python y endpoint /v1/embeddings para texto e imagen.
- No requiere PyTorch ni código remoto para el preprocesado por defecto (NumPy/OpenCV) y la inferencia nativa MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-mxfp4 (esta ficha) | 1.241 M | No disponible | Texto, imagen, vídeo | Apache 2.0 | Hugging Face, MLX |
| mistralai/Mistral-Multimodal-Embed-1B (original BF16) | 1.241 M | No disponible | Texto, imagen, vídeo | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings multimodales de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento comparativo con alternativas de la misma categoría, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo no genera texto; cualquier uso que requiera generación o razonamiento generativo queda fuera de su alcance.
- Los errores de cuantización a 4 bits en la parte de texto pueden alterar el orden de resultados en conjuntos de candidatos grandes; se recomienda comparar la calidad sobre los propios datos de recuperación.
- Las comprobaciones de conversión no validan textos largos, vídeos largos ni cargas de alta resolución.
- La lista completa de idiomas soportados no está disponible; las pruebas citadas cubren inglés, francés, polaco y chino.
- El endpoint /v1/embeddings no soporta vídeo; para vídeo hay que usar la API Python.
- Los frames de un mismo clip deben tener la misma forma procesada.
- No se dispone de información sobre sesgos ni sobre tasas de alucinación (no aplica generación, pero sí posibles fallos de recuperación).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la model card original de Mistral AI para condiciones adicionales.
- La implementación MLX-VLM requiere instalar un commit concreto desde el repositorio de GitHub; puede no estar en la versión de PyPI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-mxfp4
- Modelo base original: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revisión del checkpoint fuente: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementación de referencia de Mistral AI: https://github.com/mistralai/mistral-multimodal-embed
- Repositorio MLX-VLM (rama con soporte validado): https://github.com/Neywa-Labs/mlx-vlm
- Commit de conversión: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Commit validado para instalación: https://github.com/Neywa-Labs/mlx-vlm/commit/87d5492e4711c2db754aa70dc11b05500a3487fb
