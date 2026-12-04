# MHRDYN7/clipstral-hf

## Resumen

Clipstral (nombre oficial Mistral Multimodal Embed) es un codificador dual de 1.241.620.225 parámetros desarrollado por Mistral AI que proyecta imágenes, vídeos y texto multilingüe a un espacio de embeddings compartido de 1.024 dimensiones. Resuelve el problema de la búsqueda y clasificación multimodal unificada: un mismo modelo sirve para recuperación texto-imagen, texto-vídeo, vídeo-texto, búsqueda visual inversa y clasificación zero-shot, sin necesidad de cabezales específicos por tarea.

El modelo destaca por procesar imágenes a resolución y relación de aspecto nativas, con precisión estable entre 224 y 1036 píxeles, y por incorporar un codificador espacio-temporal ligero de 4 capas para vídeo (16 fotogramas por clip en entrenamiento y evaluación). Su torre de texto emplea un tokenizador multilingüe de 131.000 entradas y no impone un límite fijo de contexto.

Es relevante ahora porque, con solo 1,24B parámetros, supera en recuperación de imagen y vídeo a codificadores abiertos de hasta 4B bajo un protocolo zero-shot de 37 benchmarks, y permite indexar grandes colecciones en una única NVIDIA H100. La licencia Apache 2.0 y el empaquetado autocontenido (pesos, tokenizador, procesador de imagen y código de inferencia) facilitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) contrastivo; ViT de visión a resolución nativa + codificador espacio-temporal de 4 capas para vídeo + torre de texto transformer |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite fijo declarado para texto; vídeo con 16 fotogramas por clip en entrenamiento y evaluación |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Multilingüe; tokenizador de 131.000 entradas; evaluación en 36 idiomas (XM3600) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,5 GB) |
| Dimension del embedding | 1.024 |
| Resoluciones de imagen | 224 a 1036 px, resolución y relación de aspecto nativas |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Clipstral es un codificador dual contrastivo: dos torres independientes (visión y texto) entrenadas para alinear sus salidas en un espacio común de 1.024 dimensiones, de modo que pares texto-visual coincidentes quedan próximos. La torre de visión es un transformer de imagen que opera a resolución y relación de aspecto nativas, lo que evita el reescalado forzado y mantiene la precisión entre 224 y 1036 px. Para vídeo, se añade un codificador espacio-temporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 fotogramas), de forma que el coste adicional sobre el ViT por fotograma es reducido.

La torre de texto usa un tokenizador multilingüe de 131.000 entradas y no fija un límite de contexto, lo que permite procesar leyendas largas (evaluadas en DOCCI, ActivityNet Captions, PVD y DiDeMo). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el entrenamiento es contrastivo por naturaleza. La innovación principal es la unificación de imagen, vídeo y texto multilingüe en un único espacio de embeddings con un modelo compacto, más el procesamiento a resolución nativa y el codificador temporal ligero.

## Capacidades

- Generación de embeddings de texto multilingüe, imagen y vídeo en un espacio compartido de 1.024 dimensiones.
- Recuperación texto-imagen y texto-vídeo (text-to-image, text-to-video retrieval).
- Recuperación inversa: imagen-texto, vídeo-texto y búsqueda visual con imagen o vídeo como consulta.
- Clasificación zero-shot de imágenes y de vídeos.
- Procesamiento de imágenes a resolución y relación de aspecto nativas, con robustez entre 224 y 1036 px.
- Procesamiento de vídeo con codificador espacio-temporal de 4 capas sobre 16 fotogramas por clip.
- Manejo de leyendas largas y texto multilingüe sin límite fijo de contexto.
- Curación de datasets: deduplicación y filtrado de pares texto-visual mal emparejados.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica de imágenes en bibliotecas de producto: se indexan las imágenes con el ViT a resolución nativa y se consultan con texto en varios idiomas; el espacio compartido de 1.024 dimensiones permite recuperar por similitud coseno con un índice vectorial estándar.
- Búsqueda de vídeo por descripción textual: el codificador temporal de 4 capas resume 16 fotogramas por clip, de modo que un catálogo de vídeos se indexa una sola vez y se consulta con frases en lenguaje natural.
- Búsqueda visual inversa: usar una imagen o un clip de vídeo como consulta para encontrar elementos similares en un archivo, útil en gestión de activos digitales y derechos de imagen.
- Clasificación zero-shot de contenido: etiquetar imágenes y vídeos con categorías definidas en texto sin entrenamiento adicional, por ejemplo moderación o taxonomía de catálogo.
- Curación y deduplicación de datasets multimodales: detectar pares texto-imagen mal emparejados o duplicados comparando embeddings, antes de entrenar otros modelos.
- Atención al cliente multimodal: recuperar el vídeo o la imagen de producto más relevante para una consulta escrita en cualquiera de los 36 idiomas evaluados, con latencia baja al caber en una sola H100.
- Indexación a gran escala: al ser un modelo de 1,24B, permite construir índices de imagen y vídeo en una única NVIDIA H100, reduciendo coste de infraestructura frente a codificadores de 4B u 8B.

## Benchmarks y rendimiento

Protocolo zero-shot sobre 37 benchmarks (6 de recuperación de imagen, 18 de clasificación de imagen, 5 de recuperación de vídeo, 8 de clasificación de vídeo), evaluado a 224, 336, 672 y 1036 px con tres transformaciones de entrada, conservando la mejor puntuación por dataset. Recuperación es R@1 promediado en ambas direcciones; clasificación es top-1.

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---|---|---|---|---|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | 81,6 | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | 46,0 | 48,1 |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | 49,7 |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | 49,3 |
| SigLIP2-g | 1,87B | 73,4 | 78,4 | 47,4 | 50,0 |
| TIPSv2-L | 0,49B | 60,1 | 67,4 | 43,6 | 39,2 |
| TIPSv2-g | 1,53B | 62,3 | 69,7 | 47,4 | 41,2 |
| VideoPrism-LvT-L | 0,58B | – | – | 58,5 | 51,5 |
| EmbeddingGemma 2 | 0,44B | 75,8 | 69,0 | 61,0 | 49,9 |
| C-RADIOv4-So400m | 1,15B | 75,1 | 76,1 | 46,4 | 46,8 |
| C-RADIOv4-H | 1,37B | 75,6 | 77,3 | 47,5 | 47,6 |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 69,5 | 61,9 | 57,8 |
| Qwen3-VL-Embedding-8B (referencia) | 8,14B | 82,7 | 72,9 | 66,2 | 61,7 |

Evaluaciones focalizadas: en leyendas largas (DOCCI, ActivityNet Captions, PVD, DiDeMo) Clipstral obtiene el mejor R@1 medio entre modelos de hasta 4B (71,2, frente a 69,8 de Qwen3-VL-Embedding-2B y 69,7 de EmbeddingGemma 2). En XM3600 (36 idiomas) alcanza 59,7 R@1 global, el mejor entre modelos de hasta 4B, con 59,7 en los 35 idiomas no ingleses frente a 57,8 en inglés. La información disponible sobre robustez a resolución queda truncada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,24B parámetros en FP16 el peso ronda los 2,5 GB, y el repo completo ocupa 2,5 GB.
- GPU recomendadas: NVIDIA H100 para indexación de grandes colecciones de imagen y vídeo en una sola unidad, según la model card.
- Cabe en GPU de consumo: no se confirma en la información disponible; por tamaño (1,24B) es plausible en GPUs consumer con suficiente VRAM, pero no hay medición oficial.
- Opciones de despliegue: transformers (librería declarada, con código de inferencia incluido en el repo); integración con sentence-transformers por los tags; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card remite a las mediciones de throughput del paper.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clipstral | 1,24B | 80,2 | 64,0 | Apache 2.0 | Hugging Face (MHRDYN7/clipstral-hf) |
| Qwen3-VL-Embedding-2B | 2,13B | 77,5 | 61,9 | No disponible en la información | Referencia en el paper |
| EmbeddingGemma 2 | 0,44B | 75,8 | 61,0 | No disponible en la información | Referencia en el paper |
| SigLIP2-g | 1,87B | 73,4 | 47,4 | No disponible en la información | Referencia en el paper |
| Qwen3-VL-Embedding-8B | 8,14B | 82,7 | 66,2 | No disponible en la información | Referencia en el paper |

Clipstral ofrece la mejor recuperación de imagen y vídeo entre modelos de hasta 4B, con la mitad de parámetros que Qwen3-VL-Embedding-2B y menos de una sexta parte que la variante de 8B, que solo le supera en recuperación de imagen (82,7 frente a 80,2). En clasificación de imagen queda por detrás de PE-Core-G (81,6) y en clasificación de vídeo por detrás de Qwen3-VL-Embedding-2B (57,8) y de la variante de 8B (61,7).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web multimodales es esperable sesgo de representación, pero no hay análisis publicado en la ficha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones falsas positivas en colecciones grandes; conviene umbral de similitud y validación.
- Limitaciones de contexto o idioma: el texto no tiene límite fijo declarado, pero el rendimiento multilingüe se mide en 36 idiomas y puede degradarse fuera de ellos; el vídeo se limita a 16 fotogramas por clip en entrenamiento y evaluación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento, no detalladas.
- Caveats para producción: no se documentan cuantizaciones oficiales ni soporte en vLLM, llama.cpp u Ollama; el despliegue declarado es vía transformers con código personalizado (custom_code), lo que exige confiar en el código del repo.
- Robustez a resolución: la información disponible sobre el rango 224-1036 px está truncada en la model card; verificar en el paper antes de fijar resolución en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/MHRDYN7/clipstral-hf
- Paper: https://arxiv.org/abs/2611.40240
- Blog post: https://mistral.ai/news/mistral-multimodal-embed
- GitHub: https://github.com/mistralai/mistral-multimodal-embed
