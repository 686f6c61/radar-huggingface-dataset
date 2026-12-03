# nativ-community/Mistral-Multimodal-Embed-1B-6bit

## Resumen

Mistral-Multimodal-Embed-1B-6bit es una conversión nativa a MLX del modelo Mistral-Multimodal-Embed-1B (también conocido como Clipstral) de Mistral AI, publicada por la comunidad nativ-community. Se trata de un encoder multimodal que proyecta texto, imágenes y vídeo en un espacio compartido de 1.024 dimensiones, lo que permite calcular similitudes coseno entre modalidades para tareas de recuperación (retrieval). No es un modelo generativo: su pipeline es feature-extraction y su salida son embeddings normalizados en FP32.

El modelo base resuelve el problema de la búsqueda cross-modal multilingüe con una única arquitectura: dado un texto en varios idiomas, recupera imágenes o clips de vídeo relevantes, y viceversa. La versión 6bit aplica cuantización afín de 6 bits con group size 64 exclusivamente a la tabla de embeddings de texto y a las capas lineales del transformer de texto, manteniendo ambos towers visuales, las normalizaciones y las proyecciones finales en BF16. El resultado es un checkpoint de 1,556 GB (1.556.118.264 bytes) con 1.241.620.225 parámetros.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue en Apple Silicon sin dependencia de PyTorch ni de código remoto; por otro, permite evaluar el compromiso entre ahorro de memoria y fidelidad numérica, con una concordancia coseno mínima de 0,999110 frente a la referencia FP32 en texto y de 0,996366 en imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal contrastivo (transformer de texto + towers visuales + encoder temporal de 4 capas con 3D RoPE para vídeo) |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afín, group size 64 (solo texto); towers visuales, normalizaciones y proyecciones en BF16; logit_scale en FP32 |
| Idiomas soportados | multilingüe (la model card cita pruebas con inglés, francés, polaco y chino; no se publica lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,556 GB en el repo de 1,6 GB |
| Dimension de embedding | 1.024 |
| Libreria | mlx-vlm |
| Resolucion de imagen por defecto | lado largo 448 px, redondeo a múltiplo de 28; configurable a 224 |
| Muestreo de video | 16 frames equiespaciados |

## Arquitectura y entrenamiento

El modelo base es un encoder contrastivo con tres ramas: un transformer de texto, towers visuales para imagen y un encoder temporal aprendido de 4 capas con 3D RoPE que agrega los frames de un clip en un único embedding de vídeo. Las tres modalidades se proyectan a un espacio compartido de 1.024 dimensiones y se normalizan para permitir similitud coseno directa. El pooling de texto utiliza el primer token EOS, por lo que es imprescindible conservar los tokens BOS/EOS del tokenizer.

La conversión de nativ-community no reentrena el modelo: parte del checkpoint BF16 original (revisión 4d0e936674cff0439f1727058fcf98fc15066090) y aplica cuantización afín de 6 bits con group size 64 mediante `mlx_vlm convert`, sin recuantizar desde otros cuantizados. Solo se cuantizan la tabla de embeddings de texto y las capas lineales del transformer de texto; 319 tensores no cuantizados se verificaron para coincidir exactamente en valores y dtypes con el origen tras el mapeo de layout de convoluciones. El preprocesado de imagen usa OpenCV con `INTER_AREA` en coma flotante y no requiere PyTorch ni código remoto (`trust_remote_code=False`). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto multilingüe en un espacio de 1.024 dimensiones, con pooling sobre el primer EOS.
- Generación de embeddings de imagen con preservación de aspecto y resolución variable sin padding ni atención cruzada entre imágenes.
- Generación de embeddings de vídeo a partir de 16 frames RGB en orden temporal, mediante encoder temporal de 4 capas con 3D RoPE.
- Recuperación imagen-texto (image-text-retrieval) y texto-vídeo (text-to-video-retrieval) por similitud coseno.
- Soporte de lotes heterogéneos: varias imágenes de distinto tamaño en una misma llamada.
- API Python vía mlx-vlm y endpoint `/v1/embeddings` para peticiones de texto e imagen (el vídeo solo por API Python).
- Proyecciones de texto sin normalizar disponibles con `get_text_features(..., normalize=False)`.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda visual multilingüe en catálogos: indexar imágenes de producto y consultar en francés, polaco o chino con el mismo encoder, aprovechando el espacio compartido de 1.024 dimensiones para recuperar por coseno.
- Moderación y deduplicación de imágenes: calcular embeddings de un flujo de imágenes y agrupar duplicados o near-duplicates con umbral de similitud, sin necesidad de GPU NVIDIA al ejecutarse en MLX.
- Recuperación de clips en archivos audiovisuales: muestrear 16 frames por clip y buscar por descripción textual ("a statue in a sunny square"), útil en mediatecas y archivos de broadcast.
- Prototipado en Apple Silicon: validar pipelines de retrieval multimodal en un Mac antes de escalar a producción, con un checkpoint de 1,556 GB que cabe en memoria unificada de 16 GB o superior.
- Sistemas de recomendación híbridos: combinar el embedding de texto de la consulta con el de la miniatura del ítem para puntuar relevancia sin entrenar un modelo propio.
- Búsqueda dentro de documentación técnica con capturas: indexar capturas de pantalla y diagramas junto a texto para recuperación cruzada en herramientas internas.
- Filtrado previo en pipelines de anotación: precalcular embeddings de imagen para preseleccionar candidatos y reducir el volumen que revisa un anotador humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de retrieval en la información disponible. La model card solo reporta comprobaciones numéricas de fidelidad frente a la referencia FP32 del modelo original:

| Comprobacion | Acuerdo coseno minimo |
|---|---|
| Texto (8 textos EN/FR/PL/ZH) | 0,999110 |
| Imagen (2 imagenes de distinto tamano) | 0,996366 |
| Video (1 clip de 16 frames a 224 px) | 0,999348 |
| Modelos FP32 en CPU vs referencia | error absoluto <= 1,8e-7 |

Los propios autores advierten que son smoke tests numéricos y no puntuaciones de benchmark; el error de cuantización en texto puede alterar rankings en conjuntos de candidatos grandes.

## Requisitos de hardware

- VRAM/memoria estimada: 1,556 GB de pesos en 6 bits; en la práctica se recomienda al menos 4-6 GB de memoria unificada libre para el modelo, buffers de activación y preprocesado.
- Hardware objetivo: Apple Silicon con MLX (probado con MLX 0.32.5 y Transformers 5.23.0). No se documenta soporte CUDA en esta conversión.
- Cabe en cualquier Mac con memoria unificada de 16 GB o superior; en configuraciones de 8 GB es ajustado pero probablemente viable para texto e imagen a 224 px.
- Despliegue: mlx-vlm desde el commit validado `87d5492e4711c2db754aa70dc11b05500a3487fb` (puede no estar en la release de PyPI); endpoint `/v1/embeddings` para texto e imagen.
- No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este checkpoint MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-6bit (esta ficha) | 1,24 B | no disponible | texto, imagen, video | Apache 2.0 | safetensors MLX 6-bit |
| mistralai/Mistral-Multimodal-Embed-1B (original BF16) | 1,24 B | no disponible | texto, imagen, video | Apache 2.0 | safetensors BF16 |
| Otros encoders multimodal de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el checkpoint BF16 original: misma arquitectura y licencia, con menor huella de memoria (1,556 GB frente al peso BF16) a costa de un error coseno mínimo de 8,9e-4 en texto. No se dispone de datos de benchmarks ni de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo devuelve embeddings.
- El error de cuantización en texto puede reordenar resultados en conjuntos de candidatos grandes; conviene validar con datos propios de retrieval antes de producción.
- Las comprobaciones de conversión no cubren texto largo, vídeo largo ni resoluciones altas; el comportamiento en esos regímenes no está validado.
- La lista completa de idiomas soportados no se publica; las pruebas solo cubren inglés, francés, polaco y chino.
- La longitud de contexto del transformer de texto no está documentada.
- Dependencia de una rama de mlx-vlm no publicada en PyPI: hay que fijar el commit exacto para reproducibilidad.
- Ejecución limitada a Apple Silicon con MLX; no hay soporte documentado para CUDA ni para otros runtimes.
- Riesgo de sesgos heredados del modelo base de Mistral AI, no evaluados en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original para condiciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revisión del checkpoint fuente: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- Implementación de referencia: https://github.com/mistralai/mistral-multimodal-embed
- Commit de conversión: https://github.com/Neywa-Labs/mlx-vlm/commit/26c376dd9691128e080f9cc77c6154ec2a069ab0
- Commit validado de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/commit/87d5492e4711c2db754aa70dc11b05500a3487fb
- Fichero conversion.json: https://huggingface.co/nativ-community/Mistral-Multimodal-Embed-1B-6bit/blob/main/conversion.json
