# AARecords/AAR-AnimeEmbed

## Resumen

AAR-AnimeEmbed es una familia de modelos de embeddings de texto densos especializados en el dominio ACG (anime, manga, novelas ligeras y novelas visuales), desarrollada por AAR (Anime Akashic Records). Se construye mediante ajuste fino de dos modelos base de la familia Qwen3-Embedding de Alibaba: una variante de 4B parametros (dimension nativa 2560, con Matryoshka a 1024) y una variante de 0.6B parametros (dimension nativa 1024, Matryoshka a 512). El modelo resuelve el problema del retrieval semantico dentro de catalogos de animacion japonesa, donde los embeddings de proposito general fallan al desambiguar titulos, personajes, escenas y descripciones difusas del tipo "no recuerdo el nombre".

La propuesta central es un pipeline de entrenamiento en tres etapas (curriculum de dominio y destilacion entre escalas) sobre 1.512.647 puntos de conocimiento repartidos en 37.025 obras canonicas, 89.824 personajes, 113.061 episodios y 833.372 escenas. El resultado es una mejora de Exact Hit@1 de entre +36,6% y +45,3% frente a los Qwen3-Embedding sin ajustar en consultas de catalogo, a costa de un rendimiento inferior en dominios generales.

Es relevante ahora porque demuestra que el ajuste de dominio agresivo sobre un embedding open source de tamano medio puede superar a APIs comerciales (Voyage-4-Large y Cohere) en tareas verticales, manteniendo licencia Apache-2.0 y pesos en FP16/BF16 y FP8. Distribuye unicamente pesos e `inference.py`, sin scripts ni transcripciones con derechos de autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (derivado de Qwen3-Embedding), con embeddings Matryoshka |
| Parametros totales | 4B (variante grande) y 0.6B (variante pequena) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, BF16, FP8 E4M3FN row-wise (incluidos en el repo); INT8 recomendado; INT4 W4A16 desaconsejado |
| Idiomas soportados | 10 idiomas evaluados: EN, ES, FR, RO, DE, JA, HI, AR, EL, BN (con degradacion en la variante 0.6B para escrituras no latinas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16 y FP8), con `inference.py` incluido |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer denso heredado de Qwen3-Embedding, con cabezas de embedding de dimension 2560 (4B) y 1024 (0.6B), ambas compatibles con truncamiento Matryoshka (1024 y 512 respectivamente). El entrenamiento sigue un curriculum de tres etapas: la etapa 1 aplica LoRA sobre 473.046 pares de anime/personaje/episodio para fijar el vocabulario del dominio; la etapa 2 entrena sobre 9 colecciones multi-entidad (obras, vibes, fortalezas, personajes, arcos, episodios, escenas) con entre 122K y 192K grupos supervisados; la etapa 3 refina la tolerancia a consultas ruidosas y la vinculacion escena-obra. Se aplica ademas destilacion cruzada entre la escala 4B y la 0.6B.

La innovacion tecnica destacable es la combinacion de Matryoshka (compresion de 2560d a 1024d con perdida practicamente nula: 68,7% frente a 69,0%) y cuantizacion FP8 row-wise con paridad coseno de 0,9958 y ~45% menos VRAM. El autor advierte explicitamente que INT4 W4A16 degrada el recall en consultas ruidosas (-3,5%) y no debe usarse en produccion.

## Capacidades

- Generacion de embeddings densos para busqueda semantica en catalogos de anime, manga, novelas ligeras y visual novels.
- Desambiguacion de titulos, personajes, arcos argumentales, episodios y escenas.
- Recuperacion cross-lingue: alineacion de consultas en 10 idiomas contra vectores de catalogo en ingles, con Top-100 Pool Recall del 100% en la variante 4B.
- Compresion Matryoshka: truncamiento de dimensiones sin reentrenamiento.
- Cuantizacion FP8 lista para produccion con perdida de recall despreciable.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de feature-extraction, no generativo.
- No dispone de vision, audio ni modo thinking.

## Casos de uso

- Busqueda en catalogo de anime: indexar las 37.025 obras canonicas y permitir consultas en lenguaje natural ("anime de mechas con protagonista que pierde la memoria") con recuperacion Exact@1 del 69% en la variante 4B.
- Resolucion de "tip-of-my-tongue": un usuario describe vagamente una escena o personaje; el modelo recupera candidatos del pool denso, que luego se refinan con un cross-encoder en etapa 2 (recall de pool del 56,4%-58,7% en consultas de Reddit).
- Recomendacion cross-lingue: un usuario hispanohablante busca contenido descrito en espanol contra un catalogo indexado en ingles, aprovechando la alineacion del 100% de pool recall en ES.
- Vinculacion escena-obra: dado un fragmento de memoria de una escena concreta, recuperar la obra y el episodio correspondientes mediante fusion hibrida con busqueda lexica.
- Moderacion y deduplicacion de fichas: detectar personajes o entradas duplicadas en bases de datos de wikis de anime comparando similitud coseno entre embeddings.
- Sistemas de recomendacion de contenido ACG: construir vecindarios de obras por similitud semantica de premisa, tono y tropos para alimentar un motor de recomendaciones.
- Enriquecimiento de bases de conocimiento: mapear descripciones de fans a entidades canonicas para poblar grafos de conocimiento de lore.

## Benchmarks y rendimiento

| Metrica | 0.6B base | 0.6B ajustado | 4B base | 4B ajustado |
|---|---|---|---|---|
| Diverse 1k Ex@1 | 18,9% | 58,5% (etapa 2) | 32,4% | 66,1% (etapa 2) |
| Unseen 800 Ex@1 | 22,62% | 71,12% (etapa 2) | 37,88% | 79,88% (etapa 2) |
| TOMT 200 Ex@1 | 4,0% | no disponible | 10,5% | no disponible |
| Held-out dev R@1 | 68,3% | 94,75% (etapa 1) | 79,2% | 95,45% (etapa 1) |
| Premise Pool@100 (745) | 8,46% (etapa 1) | 37,18% (etapa 2) | no disponible | 47,92% (etapa 2) |
| Unseen 800 Ex@1 (etapa 1 densa) | no disponible | 77,25% | no disponible | 82,25% |
| Stack completo vs comercial (Unseen Works) | no disponible | no disponible | 82,00% vs 65,75% | — |
| Stack completo vs comercial (Diverse 1.000) | no disponible | no disponible | 69,00% vs 57,60% | — |
| Single-Scene retrieval | no disponible | no disponible | 11,86% vs 9,75% | — |
| Matryoshka 1024d (4B) | no disponible | no disponible | 68,7% vs 69,0% a 2560d | — |
| Paridad coseno FP8 (4B) | no disponible | no disponible | 0,9958 | — |

## Requisitos de hardware

- VRAM estimada: la variante 4B en FP16 ocupa aproximadamente 8 GB de pesos; en FP8 ronda los 4,5 GB (reduccion de ~45% segun el autor). La variante 0.6B en FP16 ocupa ~1,2 GB y en FP8 ~0,7 GB.
- GPU recomendadas: A100 o H100 para servir la variante 4B a escala con FP8; RTX 4090 (24 GB) para 4B en FP16 o FP8 con margen sobrado; RTX 3060/4060 (8-12 GB) suficientes para 0.6B.
- Cabe en GPU de consumo: si, ambas variantes. 0.6B en cualquier GPU con 4 GB o mas; 4B en GPUs de 8 GB o mas en FP8.
- Opciones de despliegue: `transformers` (soporte nativo del repo), servidores de embeddings compatibles con el formato de Hugging Face, y despliegue en FP8 mediante kernels que soporten E4M3FN row-wise. No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Rendimiento en catalogo anime |
|---|---|---|---|---|---|
| AAR-AnimeEmbed 4B | 4B | no disponible | ACG especializado | Apache-2.0 | 69,0% Ex@1 (Diverse 1k), 82,0% stack Unseen |
| AAR-AnimeEmbed 0.6B | 0.6B | no disponible | ACG especializado | Apache-2.0 | 58,5% Ex@1 (Diverse 1k) |
| Qwen3-Embedding-4B | 4B | no disponible | General | Apache-2.0 | 32,4% Ex@1 (Diverse 1k) |
| Qwen3-Embedding-0.6B | 0.6B | no disponible | General | Apache-2.0 | 18,9% Ex@1 (Diverse 1k) |
| Voyage-4-Large + Cohere (stack comercial) | no disponible | no disponible | General | propietaria | 65,75% stack Unseen, 57,60% Diverse 1.000 |

## Limitaciones y advertencias

- Rendimiento fuera de dominio deliberadamente inferior: no usar para busqueda web, noticias, legal, codigo o QA general de Wikipedia; para esos casos emplear Qwen3-Embedding sin ajustar.
- La variante 0.6B degrada gravemente en escrituras no latinas: bengali 15% Ex@1, griego 5%, arabe 40%, hindi 40%. Usar 4B cuando importe la precision multilingue.
- Consultas vagas tipo Reddit `r/tipofmytongue`: el pool recall denso de etapa 1 (56,4%-58,7% para 4B) queda por debajo de embedders comerciales de razonamiento general (~65%).
- Consultas de escena aislada: Ex@1 de solo 2,5%-3,8% con matching denso puro; requiere fusion lexica e hibrida con reranker cross-encoder (11,86% end-to-end).
- No usar cuantizacion INT4 W4A16: paridad coseno de 0,9217 frente a FP16 y perdida de -3,5% en recall de consultas ruidosas.
- Riesgo de alucinacion no aplica directamente (es un modelo de embeddings, no generativo), pero si existe riesgo de falsos positivos en recuperacion con umbrales de similitud mal calibrados.
- Sesgos: el corpus de entrenamiento refleja la ontologia y terminologia de la comunidad ACG, con posible infrarrepresentacion de obras de nicho o regionales.
- Licencia Apache-2.0 permite uso comercial, pero el autor no redistribuye scripts, transcripciones ni bases de datos internas; verificar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Fecha de creacion del repositorio: 2026-12-07; el modelo es muy reciente y no cuenta con validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/AARecords/AAR-AnimeEmbed
- Sitio del desarrollador: https://aarecords.tech
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo base 0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
