# AARecords/AAR-AnimeRerank

## Resumen

AAR-AnimeRerank es una familia de rerankers de tipo cross-encoder especializados en el dominio anime, manga, novelas ligeras, novelas visuales, personajes, episodios y escenas. Lo desarrolla AAR (Anime Akashic Records) y se construye mediante ajuste fino sobre los modelos Qwen3-Reranker-4B y Qwen3-Reranker-0.6B de Qwen, aplicando un pipeline de minado de currículo en tres etapas y destilación KL listwise entre escalas sobre tripletas de lore, personajes, episodios y recuerdos ruidosos de fans.

El modelo resuelve un problema concreto de recuperación de información: la búsqueda semántica genérica falla cuando el usuario describe vagamente un anime, confunde temporadas con OVA o recuerda solo fragmentos de una trama. Al especializar la atención cruzada sobre entidades del dominio y variantes de lanzamiento, la variante de 4B supera a Cohere Rerank 3.5 en un 10,0 % y a Amazon Rerank 1.0 en un 11,6 % sobre los mismos pools de candidatos, a costa de rendir peor que los rerankers generalistas en dominios ajenos (web, código, legal, financiero, biomédico).

El repositorio incluye pesos en precisión completa (FP16/BF16) y cuantizados (FP8 E4M3FN row-wise) para ambas escalas, con licencia Apache-2.0. Es relevante ahora porque demuestra que un reranker pequeño destilado (0,6B) puede igualar a uno grande (4B) en búsqueda de catálogo limpio, lo que abarata el despliegue de motores de búsqueda verticales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer Qwen3 (fine-tune de Qwen3-Reranker) |
| Parametros totales | Dos variantes: 4B y 0,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16, BF16, FP8 E4M3FN (row-wise) |
| Idiomas soportados | No disponible (dominio centrado en contenido anime, presumiblemente multilingüe por herencia de Qwen3) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); checkpoints en `4b/` y `0.6b/` en fp16 y fp8 |
| Tamano del repo | 14,4 GB (incluye ambas escalas en FP16 y FP8) |
| Pipeline | text-ranking |
| Modelo base | Qwen/Qwen3-Reranker-4B y Qwen/Qwen3-Reranker-0.6B |

## Arquitectura y entrenamiento

La arquitectura es un cross-encoder derivado de los rerankers Qwen3: el modelo puntúa pares consulta-documento mediante atención cruzada, en lugar de comparar embeddings independientes. Sobre esta base, AAR aplica un pipeline de minado de currículo en tres etapas combinado con destilación KL listwise entre escalas (el 4B actúa como profesor del 0,6B), entrenando sobre tripletas procedentes de múltiples colecciones de lore anime, personajes, episodios y recuerdos ruidosos de fans.

La innovación principal es la especialización de la atención cruzada sobre entidades del dominio, variantes de lanzamiento (temporada 1 frente a 2, OVA frente a película) y descripciones de trama ruidosas. El entrenamiento se orienta a la desambiguación estricta de temporada, episodio y escena. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Reranking de pares consulta-documento en dominio anime, manga, novelas ligeras y novelas visuales.
- Desambiguación de variantes de lanzamiento: temporadas, OVA, películas y episodios concretos.
- Resolución de consultas vagas o incompletas del tipo "¿de qué anime es esta escena?" (TOMT, tip-of-my-tongue).
- Búsqueda semántica sobre catálogos de personajes, obras y tramas.
- Razonamiento multi-pista cuando la consulta combina recuerdos ruidosos u omite el título (la variante 4B destaca aquí).
- Puntuación de escenas individuales y de episodios completos.
- No soporta tool calling, agentes, visión ni audio: es un reranker puro de texto.

## Casos de uso

- Motor de búsqueda de catálogo de anime: el reranker reordena los 100 candidatos recuperados por un embedder denso y mejora la precisión en el primer resultado (Ex@1) del 44 % al 82 % en catálogo no visto, usando la variante 0,6B por su bajo coste.
- Resolución de consultas TOMT en foros y comunidades: cuando un usuario describe una escena vaga sin recordar el título, la variante 4B obtiene un 25,39 % de Ex@1 frente al 20,54 % de Cohere Rerank 3.5, lo que la hace adecuada para asistentes de recomendación conversacionales.
- Desambiguación de temporadas y episodios en plataformas de streaming: el modelo distingue Season 1 de Season 2, OVA o película, lo que permite enrutar al episodio correcto en un buscador interno.
- Enriquecimiento de bases de datos de lore y wikis de fans: reordenar resultados de búsqueda sobre fichas de personajes y tramas para herramientas de consulta tipo "¿en qué episodio aparece este personaje?".
- Búsqueda en novelas visuales y novelas ligeras: indexar pasajes y escenas y reordenar por relevancia con el cross-encoder, aprovechando la especialización en entidades del dominio.
- Pipeline de recomendación personalizada: usar las puntuaciones del reranker como señal de relevancia para ordenar recomendaciones de obras similares a partir de una descripción del usuario.
- Recuperación aumentada (RAG) sobre documentación de franquicias: integrar el reranker como segunda etapa sobre un índice vectorial de sinopsis y fichas para asistentes de preguntas y respuestas del dominio.

## Benchmarks y rendimiento

Resultados sobre pools idénticos de Top-100 recuperados por AAR-AnimeEmbed-4B (puntuación `0,78 * Rerank + 0,22 * Synergy`):

| Reranker | Diverse 1.000 (Ex@1 / MRR@10) | Held-Out Catalog 800 (Ex@1 / MRR@10) | TOMT-580 (Ex@1 / Ex@10) | Anime Premise 745 (Ex@1 / Ex@10) | Single-Scene 236 (Work Ex@1) |
|---|---|---|---|---|---|
| Sin reranker | 38,40 % / 0,4487 | 44,00 % / 0,5129 | 15,52 % / 34,14 % | 16,38 % / 36,64 % | 9,75 % |
| Amazon Rerank 1.0 | 57,40 % / 0,6362 | 68,12 % / 0,7454 | 14,08 % / 32,26 % | 20,27 % / 42,95 % | 9,32 % |
| Cohere Rerank 3.5 | 59,00 % / 0,6439 | 69,50 % / 0,7529 | 20,54 % / 44,86 % | 20,40 % / 42,55 % | 7,63 % |
| AAR-AnimeRerank-0.6B | 67,70 % / 0,7064 | 82,38 % / 0,8465 | 17,69 % / 37,48 % | 14,36 % / 34,63 % | 10,59 % |
| AAR-AnimeRerank-4B | 69,00 % / 0,7159 | 82,00 % / 0,8424 | 25,39 % / 47,99 % | 19,06 % / 35,30 % | 11,86 % |

La variante 0,6B alcanza un 95,0 % de Ex@1 en consultas curadas de entidad y trama, y es entre 2,4 y 2,7 veces más rápida que la 4B, con pesos FP8 de 753 MB frente a 4,41 GB. La 4B supera a la 0,6B en un 7,70 % en TOMT-580, un 4,70 % en Premise-745 y un 3,07 % en Global Episode-293.

## Requisitos de hardware

- VRAM estimada: la variante 0,6B en FP8 ocupa 753 MB de pesos (1,19 GB en FP16); la 4B en FP8 ocupa 4,41 GB (8,04 GB en FP16). Añadir margen para activaciones y batch.
- GPU recomendadas: L40S y L4 aparecen en las mediciones del autor; A100 y H100 son adecuadas para la 4B con lotes grandes.
- Cabe en GPU de consumo: la 0,6B en FP8 o FP16 cabe en tarjetas de 8 GB o más (RTX 3060, 4060, 4070); la 4B en FP8 requiere al menos 8-12 GB y en FP16 16 GB o más (RTX 4080, 4090).
- Despliegue: transformers, vLLM (el autor cita vLLM FP8) y llama.cpp/Ollama si se convierten los pesos a GGUF.
- Latencia: aproximadamente 1 s por petición de 100 documentos en L40S con vLLM FP8; 4,84 s (0,6B) y 13,24 s (4B) de latencia mediana de pipeline completo en FP16 secuencial. Poda a Top-25/Top-30 reduce la latencia de reranking aislado en L4 a 500-615 ms (0,6B) o 2,80-3,31 s (4B).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Diverse 1.000 Ex@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AAR-AnimeRerank-4B | 4B | No disponible | 69,00 % | Apache-2.0 | Hugging Face (pesos abiertos) |
| AAR-AnimeRerank-0.6B | 0,6B | No disponible | 67,70 % | Apache-2.0 | Hugging Face (pesos abiertos) |
| Cohere Rerank 3.5 | No disponible | No disponible | 59,00 % | Propietaria | API comercial (Bedrock) |
| Amazon Rerank 1.0 | No disponible | No disponible | 57,40 % | Propietaria | API comercial (Bedrock) |
| Qwen3-Reranker-4B (base) | 4B | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparación es válida solo en dominio anime y sobre los mismos pools de candidatos; en dominios generales los rerankers comerciales y el Qwen3-Reranker original rinden mejor.

## Limitaciones y advertencias

- Fuera de dominio: no es un reranker generalista; rinde peor que Qwen3-Reranker en web, código, legal, financiero y biomédico.
- Coste computacional: puntuar 100 documentos largos es intensivo (aproximadamente 1 s por petición en L40S con FP8); conviene podar a Top-25 o Top-30.
- Compromiso en consultas tipo Reddit Premise: la etapa 3 priorizó la desambiguación estricta de temporada, episodio y escena, lo que puede penalizar consultas de premisa ruidosas frente a la etapa 2 y a las APIs comerciales.
- El techo de rendimiento lo fija el recall de la primera etapa: el pool de recuperación del embedder AAR-AnimeEmbed (89,70 % en Diverse 1.000, 99,12 % en Held-Out Unseen 800, 60,00 % en Reddit Premise) limita la precisión final.
- Riesgo de alucinación: inherente a los cross-encoders al puntuar documentos con lore ambiguo o contradictorio; no genera texto, pero puede ordenar mal candidatos con tramas similares.
- Idiomas soportados no declarados explícitamente; verificar el comportamiento en castellano antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio solo distribuye pesos e `inference.py`, sin scripts ni bases de datos internas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AARecords/AAR-AnimeRerank
- Sitio del desarrollador: https://aarecords.tech
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Modelo base 0,6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
