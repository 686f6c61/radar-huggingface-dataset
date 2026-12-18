# AARecords/AAR-AnimeRerank

## Resumen

AAR-AnimeRerank es una familia de modelos de reranking (cross-encoder) especializados en el dominio del anime, manga, novelas ligeras, novelas visuales, personajes, episodios y escenas. Lo desarrolla AAR (Anime Akashic Records) y se construye sobre los modelos base Qwen/Qwen3-Reranker-4B y Qwen/Qwen3-Reranker-0.6B, mediante un pipeline de cuatro etapas que combina mineria curricular, destilacion KL-listwise entre escalas y ensamblado en el espacio de pesos WiSE-FT.

El modelo resuelve el problema de recuperacion semantica y ranking en consultas de fans del dominio anime, incluyendo descripciones vagas, premisas de Reddit y acertijos TOMT (Tip Of My Tongue). La especializacion del cross-attention sobre entidades del dominio (variantes de lanzamiento como temporada 1 frente a 2, OVA o pelicula, y descripciones ruidosas de trama) permite superar a rerankers comerciales generalistas como Cohere Rerank 3.5 o Amazon Rerank 1.0 en pools de candidatos identicos del dominio.

Se distribuyen checkpoints en precision completa (FP16/BF16) y cuantizados (FP8 E4M3FN row-wise) para ambos tamanos (4B y 0.6B), bajo licencia Apache-2.0. El repositorio ocupa 28.8 GB e incluye unicamente pesos e `inference.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer Qwen3 (pipeline text-ranking) |
| Parametros totales | 4B y 0.6B (dos variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, BF16, FP8 E4M3FN row-wise |
| Idiomas soportados | 10 idiomas evaluados en el benchmark multilingue (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los rerankers Qwen3-Reranker-4B y Qwen3-Reranker-0.6B, que son cross-encoders basados en la arquitectura Qwen3. Sobre ellos se aplica un pipeline de cuatro etapas: mineria curricular de triplets (lore de anime, personajes, episodios y recuerdos ruidosos), destilacion KL-listwise entre escalas (del 4B al 0.6B) y, en la etapa final, ensamblado WiSE-FT en el espacio de pesos.

La innovacion tecnica destacada es el ensamblado WiSE-FT de la etapa 4, que interpola los pesos del modelo base con los de la etapa 3: `W_final = (1 - alpha) * W_Base + alpha * W_Stage3`, con alpha = 0.40 para el 4B (40% etapa 3 + 60% Qwen3-Reranker-4B) y alpha = 0.50 para el 0.6B. Segun el autor, esto aporta ganancias de hasta +10.83% Ex@1 en Reddit Premise y +6.25% Ex@1 en TOMT-200 sin coste adicional de latencia ni VRAM. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Reranking de texto (pipeline `text-ranking`) para busqueda semantica y recuperacion de informacion.
- Desambiguacion de entidades del dominio anime: personajes, temporadas, episodios, escenas, OVAs y peliculas.
- Manejo de consultas vagas o ruidosas: premisas de Reddit, acertijos TOMT y recuerdos imprecisos de fans.
- Capacidad multilingue evaluada en 10 idiomas (98.0% Ex@1 en el benchmark multilingue del 4B en etapa 4).
- Integracion en pipelines de recuperacion de dos fases (embedder denso + reranker cross-encoder).
- No se mencionan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Busqueda semantica en catalogos de anime y manga: el reranker se situa como segunda fase sobre un pool Top-100 recuperado por un embedder denso (en la evaluacion se uso AAR-AnimeEmbed-4B), reordenando candidatos por relevancia con un cross-encoder especializado en entidades del dominio.
- Resolucion de "que anime era este": consultas TOMT con descripciones vagas de trama o personajes se benefician del entrenamiento sobre triplets ruidosos y de la desambiguacion de escenas; el 4B alcanza 25.39% Ex@1 en Community TOMT-580 frente a 20.54% de Cohere Rerank 3.5.
- Asistentes conversacionales de fans: integracion como componente de ranking en bots que responden preguntas sobre personajes, episodios y relaciones entre obras, aprovechando la especializacion de dominio.
- Sistemas de recomendacion de contenido: reordenar resultados de busqueda de visual novels, light novels o episodios segun la intencion del usuario, con mejor precision que rerankers generalistas en pools del dominio.
- Recuperacion multilingue en comunidades de fans: el 4B en etapa 4 obtiene 98.0% Ex@1 en el benchmark de 10 idiomas, adecuado para foros y wikis con contenido en varios idiomas.
- Pipeline de investigacion de IR: el repositorio incluye `inference.py` y pesos en FP16/FP8, lo que permite reproducir la evaluacion sobre pools Top-100 y comparar con rerankers comerciales en condiciones controladas.
- Despliegue en produccion con restricciones de VRAM: la variante 0.6B permite reranking en GPU consumer con cuantizacion FP8, manteniendo 82.38% Ex@1 en el Held-Out Catalog 800 (etapa 3 FP16).

## Benchmarks y rendimiento

Resultados sobre pools Top-100 identicos (recuperados por AAR-AnimeEmbed-4B, puntuacion `0.78 * Rerank + 0.22 * Synergy`):

| Reranker | Diverse 1,000 (Ex@1 / MRR@10) | Held-Out Catalog 800 (Ex@1 / MRR@10) | Tough TOMT 200 (Ex@1) | Community TOMT-580 (Ex@1 / Ex@10 / Fr MRR) | Anime Premise 745 (Ex@1 / Ex@10) |
|---|---|---|---|---|---|
| No reranker | 38.40% / 0.4487 | 44.00% / 0.5129 | 16.00% | 15.52% / 34.14% / 0.2724 | 16.38% / 36.64% |
| Amazon Rerank 1.0 | 57.40% / 0.6362 | 68.12% / 0.7454 | 14.50% | 14.08% / 32.26% / 0.2632 | 20.27% / 42.95% |
| Cohere Rerank 3.5 | 59.00% / 0.6439 | 69.50% / 0.7529 | 17.00% | 20.54% / 44.86% / 0.3480 | 20.40% / 42.55% |
| AAR-AnimeRerank-0.6B (etapa 3 FP16) | 67.70% / 0.7064 | 82.38% / 0.8465 | 9.00% | 17.69% / 37.48% / 0.2954 | 14.36% / 34.63% |
| AAR-AnimeRerank-4B (etapa 3 FP16) | 69.00% / 0.7159 | 82.00% / 0.8424 | 17.00% | 25.39% / 47.99% / 0.3761 | 19.06% / 35.30% |

Ganancia de la etapa 4 (WiSE-FT) frente a la etapa 3 sobre 620 consultas Top-25 y Human10:

| Suite | 4B etapa 3 (alpha=1.0) | 4B etapa 4 (alpha=0.40) | Delta 4B | 0.6B etapa 3 | 0.6B etapa 4 (alpha=0.50) | Delta 0.6B |
|---|---|---|---|---|---|---|
| Curated Sanity (100) | 97.00% / 100.0% Fr | 99.00% / 100.0% Fr | +2.00% | 96.00% / 99.0% Fr | 95.00% / 100.0% Fr | -1.00% (+1.0% Fr) |
| Multilingual 10 idiomas (200) | 95.00% / 98.5% Fr | 98.00% / 98.5% Fr | +3.00% | 86.00% / 90.0% Ex@5 | 85.50% / 92.0% Ex@5 | -0.50% (+2.0% Ex@5) |
| Held-Out Unseen (120) | 93.33% / 95.83% Fr | 90.83% / 91.67% Fr | -2.50% | 88.33% / 90.83% Fr | 87.50% / 90.00% Fr | -0.83% |
| Reddit Premise (120) | 17.50% / 25.00% Fr | 28.33% / 36.67% Fr | +10.83% / +11.67% | 14.17% / 17.50% Fr | 18.33% / 23.33% Fr | +4.16% / +5.83% |
| Tough TOMT (80) | 15.00% / 17.50% Fr | 21.25% / 25.00% Fr | +6.25% / +7.50% | no disponible | no disponible | no disponible |

Segun el autor, la etapa 4 tambien logra 7/10 en #1 (9/10 Top-2) en Human10 (consultas humanas dificiles no vistas).

## Requisitos de hardware

- VRAM estimada: no se publican cifras exactas. Como referencia por tamano de pesos: el 4B en FP16/BF16 requiere aproximadamente 8 GB solo de pesos, mas overhead de activaciones y KV cache; en FP8 aproximadamente 4 GB. El 0.6B en FP16 aproximadamente 1.2 GB y en FP8 aproximadamente 0.6 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, el 4B cabe en GPUs de 16-24 GB (RTX 4090, A100 40GB, H100) con holgura; el 0.6B cabe en GPUs consumer de 8 GB o menos.
- GPU consumer: ambas variantes son aptas para consumer; el 0.6B en FP8 es la opcion mas ligera.
- Opciones de despliegue: el repositorio incluye `inference.py` y pesos en formato safetensors compatibles con la libreria `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el autor afirma que la etapa 4 WiSE-FT no anade latencia ni VRAM respecto a la etapa 3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio (Diverse 1,000 Ex@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AAR-AnimeRerank-4B | 4B | no disponible | 69.00% | Apache-2.0 | Hugging Face (pesos abiertos) |
| AAR-AnimeRerank-0.6B | 0.6B | no disponible | 67.70% | Apache-2.0 | Hugging Face (pesos abiertos) |
| Cohere Rerank 3.5 | no disponible | no disponible | 59.00% | propietaria | API comercial (Bedrock) |
| Amazon Rerank 1.0 | no disponible | no disponible | 57.40% | propietaria | API comercial (Bedrock) |
| Qwen/Qwen3-Reranker-4B (base) | 4B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |

El autor indica que AAR-AnimeRerank-4B supera a Cohere Rerank 3.5 en +10.0% (+12.5% en Held-Out Catalog) y a Amazon Rerank 1.0 en +11.6% sobre pools de candidatos identicos del dominio anime. No se han publicado comparativas frente a otros rerankers open source especializados.

## Limitaciones y advertencias

- Especializacion de dominio: el modelo rinde peor que rerankers generalistas en tareas fuera del dominio anime (RAG web, codigo, legal, finanzas, biomedico). El autor recomienda usar el Qwen3-Reranker original para texto general.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un cross-encoder de ranking (no generativo), el riesgo se limita a ordenaciones incorrectas, no a texto inventado.
- Limitaciones de contexto: la longitud de contexto no esta disponible; no se recomienda asumir ventanas largas sin verificar.
- Idiomas: solo se evaluan 10 idiomas; el rendimiento fuera de ese conjunto no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo esta entrenado sobre datos de dominio anime cuyo estatus de derechos no se detalla; el repositorio solo distribuye pesos e `inference.py`, sin scripts ni bases de datos internas.
- Caveat de evaluacion: todos los benchmarks se realizaron sobre pools Top-100 recuperados por el embedder propio del autor (AAR-AnimeEmbed-4B), por lo que los resultados pueden no ser directamente comparables con evaluaciones sobre otros sistemas de recuperacion.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; la validacion independiente es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AARecords/AAR-AnimeRerank
- Sitio del autor: https://aarecords.tech
- Modelos base: https://huggingface.co/Qwen/Qwen3-Reranker-4B y https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
