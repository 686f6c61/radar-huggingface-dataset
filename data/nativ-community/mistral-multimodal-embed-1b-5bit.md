# nativ-community/Mistral-Multimodal-Embed-1B-5bit

## Resumen

Mistral-Multimodal-Embed-1B-5bit es una conversión cuantizada a 5 bits del modelo Mistral-Multimodal-Embed-1B (también conocido como Clipstral), desarrollado originalmente por Mistral AI. Se trata de un codificador multimodal que proyecta texto, imágenes y vídeo en un espacio compartido de 1.024 dimensiones, pensado exclusivamente para generar embeddings y no para generar texto. La versión aquí descrita la publica nativ-community como conversión nativa para MLX, el framework de Apple para Apple Silicon.

El modelo resuelve tareas de recuperación cross-modal (texto-imagen, texto-vídeo) y búsqueda semántica multilingüe. Su relevancia actual radica en que permite ejecutar un encoder multimodal de 1.240 millones de parámetros en hardware de Apple Silicon con un peso de solo 1,46 GB gracias a la cuantización afín de 5 bits con tamaño de grupo 64, manteniendo una alta fidelidad numérica respecto al checkpoint BF16 original.

La arquitectura combina una torre de texto basada en transformer con dos torres visuales (imagen y vídeo) y un encoder temporal de 4 capas con RoPE 3D para vídeo. La licencia Apache 2.0 facilita su uso comercial, y la conversión conserva las torres visuales y las proyecciones finales en BF16 para preservar la calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal contrastivo (torre de texto + torres visuales de imagen y vídeo + encoder temporal de 4 capas con RoPE 3D) |
| Parámetros totales | 1.241.620.225 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 bits afín, tamaño de grupo 64 (solo tabla de embeddings de texto y capas Linear del transformer de texto; torres visuales, normalizaciones y proyecciones finales en BF16; logit_scale en FP32) |
| Idiomas soportados | multilingüe (la model card cita pruebas con inglés, francés, polaco y chino; no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.459 GB (1.458.518.696 bytes) |

## Arquitectura y entrenamiento

El modelo es un encoder contrastivo que alinea tres modalidades en un espacio común de 1.024 dimensiones. La torre de texto procesa secuencias con pooling sobre el primer token EOS, conservando los tokens BOS/EOS del tokenizer. Las torres visuales procesan imágenes de tamaño variable sin padding ni atención cruzada entre imágenes, con un transform por defecto que preserva la relación de aspecto, redimensiona el lado largo a 448 píxeles y redondea cada dimensión a múltiplo de 28. Para vídeo se emplea un encoder temporal aprendido de 4 capas con RoPE 3D, muestreando 16 fotogramas equiespaciados por clip.

La cuantización se aplicó directamente desde el checkpoint BF16 original mediante `mlx_vlm convert`, sin recuantizar desde otra cuantización. Solo se cuantizaron la tabla de embeddings de texto y las capas Linear del transformer de texto; las dos torres visuales, los pesos de normalización y las proyecciones finales de texto e imagen permanecen en BF16. Se verificaron 319 tensores no cuantizados para confirmar valores y dtypes exactos tras el mapeo de layout de convolución. La model card no detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Generación de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y vídeo.
- Recuperación texto-imagen (image-text-retrieval) mediante similitud coseno entre `image_embeds` y `text_embeds`.
- Recuperación texto-vídeo (text-to-video-retrieval) usando el encoder temporal de 4 capas.
- Procesamiento multilingüe de texto (probado con inglés, francés, polaco y chino).
- Extracción de características (pipeline `feature-extraction`).
- Procesamiento de imágenes de tamaño variable sin padding ni atención cruzada entre imágenes.
- Embeddings normalizados en FP32 incluso en exportaciones cuantizadas; proyecciones de texto sin normalizar disponibles con `get_text_features(..., normalize=False)`.
- No genera texto: es un encoder, no un modelo generativo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica de imágenes: indexar un catálogo de imágenes con `image_embeds` y consultar con texto mediante similitud coseno, aprovechando el espacio compartido de 1.024 dimensiones para recuperación cross-modal.
- Búsqueda de vídeo por descripción textual: muestrear 16 fotogramas por clip, generar `video_embeds` con el encoder temporal y comparar contra `text_embeds` para localizar clips relevantes en un archivo audiovisual.
- Deduplicación y clustering de contenido visual: generar embeddings de imágenes o vídeos y agrupar por similitud para detectar duplicados o construir colecciones temáticas.
- Moderación y clasificación de contenido: usar los embeddings como características de entrada para clasificadores posteriores sobre texto e imágenes en pipelines de revisión.
- Sistemas de recomendación multimodal: representar ítems (imágenes de producto, descripciones textuales, clips) en un mismo espacio vectorial para calcular afinidad entre usuarios e ítems.
- Búsqueda multilingüe en bases documentales con componentes visuales: consultar en un idioma y recuperar imágenes o vídeos etiquetados en otro, gracias al soporte multilingüe del encoder de texto.
- Prototipado en Apple Silicon: desplegar recuperación multimodal en un Mac con MLX sin necesidad de GPU dedicada, con un peso de 1,46 GB y sin dependencia de PyTorch ni código remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de recuperación en la información disponible. La model card solo reporta comprobaciones numéricas de fidelidad de la conversión frente a la referencia FP32:

| Comprobación | Resultado |
|---|---|
| Acuerdo mínimo de coseno en texto (vs. referencia FP32) | 0,995932 |
| Acuerdo mínimo de coseno en imagen | 0,996366 |
| Acuerdo mínimo de coseno en vídeo | 0,999348 |
| Error absoluto de modelos FP32 en CPU vs. referencia | dentro de 1,8e-7 |
| Ejemplos de recuperación en inglés con candidato correcto en primera posición | 3 de 3 |

Estas cifras son verificaciones numéricas y de humo, no puntuaciones de benchmarks de recuperación ni validación de texto largo, vídeo largo o alta resolución.

## Requisitos de hardware

- Peso del modelo: 1,459 GB (1.458.518.696 bytes) en safetensors cuantizados a 5 bits.
- Hardware objetivo: Apple Silicon con MLX (probado con MLX 0.32.5 y Transformers 5.23.0).
- VRAM/unified memory estimada para inferencia: no disponible de forma explícita; el peso de 1,46 GB más activaciones y torres visuales en BF16 sugiere un consumo moderado, apto para equipos con memoria unificada de gama consumer.
- GPU recomendadas: no se documentan GPU NVIDIA; el modelo está diseñado para Apple Silicon. Para CUDA habría que recurrir al modelo base original en BF16.
- Cabe en GPU consumer: sí en Apple Silicon; no se confirma compatibilidad con GPU consumer NVIDIA en esta conversión MLX.
- Opciones de despliegue: MLX-VLM (rama fuente, commit `87d5492e4711c2db754aa70dc11b05500a3487fb`), API Python y endpoint `/v1/embeddings` (solo texto e imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-5bit (esta ficha) | 1.241.620.225 | no disponible | texto, imagen, vídeo | Apache 2.0 | MLX, safetensors, 1,46 GB |
| mistralai/Mistral-Multimodal-Embed-1B (base) | 1.241.620.225 | no disponible | texto, imagen, vídeo | Apache 2.0 | Hugging Face, BF16 |
| Otros encoders multimodales de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente al modelo base es la cuantización a 5 bits y el formato MLX, con una reducción de peso y fidelidad numérica verificada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede generar texto, código ni respuestas.
- La cuantización a 5 bits puede alterar rankings en conjuntos de candidatos grandes; la model card recomienda comparar la calidad en los datos de recuperación propios.
- Las comprobaciones de conversión no validan texto largo, vídeo largo ni cargas de alta resolución.
- Sesgos conocidos: no documentados en la información disponible; al ser un encoder multilingüe hereda los sesgos del dataset de entrenamiento original, no detallado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones incorrectas en dominios fuera de distribución.
- Idiomas: la lista completa no está disponible; solo se confirman pruebas en inglés, francés, polaco y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribución a Mistral AI y a nativ-community según la model card.
- Dependencia de una rama fuente de MLX-VLM no publicada en PyPI; se requiere instalar un commit concreto.
- El endpoint `/v1/embeddings` solo soporta texto e imagen, no vídeo.
- Compatibilidad limitada a Apple Silicon con MLX; no hay soporte documentado para CUDA en esta conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-5bit
- Modelo base original: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revisión del checkpoint fuente: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementación de referencia de Mistral AI: https://github.com/mistralai/mistral-multimodal-embed
- Commit de conversión en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Rama fuente validada de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm.git (commit 87d5492e4711c2db754aa70dc11b05500a3487fb)
