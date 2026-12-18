# AARecords/AAR-AnimeEmbed

## Resumen

AAR-AnimeEmbed es una familia de modelos de embeddings densos de texto especializados en el dominio anime, manga, novelas ligeras y visual novels, desarrollada por AAR (Anime Akashic Records). Se construye mediante ajuste fino sobre los modelos base Qwen3-Embedding-4B y Qwen3-Embedding-0.6B, e incorpora dos variantes por escala (4B y 0.6B), cada una en precisión completa (FP16/BF16) y cuantizada (FP8 E4M3FN row-wise).

El modelo resuelve un problema concreto: la recuperación semántica de obras, personajes, escenas y episodios dentro del dominio ACG (Anime, Comics, Games), donde los embeddings generalistas rinden de forma insuficiente. Según la model card, supera al Qwen3-Embedding base en un +36,6 % (4B) y +45,3 % (0.6B) en Exact Hit@1 sobre consultas de catálogo anime, a costa de un rendimiento inferior en dominios generales.

La relevancia actual radica en su pipeline de entrenamiento en cuatro etapas con destilación entre escalas y ensamblado en espacio de pesos WiSE-FT, que recupera conocimiento general y generalización multilingüe sin coste adicional de latencia ni VRAM. La versión 4B emplea una dimensión de 2560 con Matryoshka a 1024, mientras que la 0.6B usa 1024 con Matryoshka a 512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-Embedding) |
| Parametros totales | 4B y 0.6B (dos escalas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16/BF16, FP8 E4M3FN row-wise, INT8 (recomendado); INT4 desaconsejado |
| Idiomas soportados | 10 idiomas evaluados: EN, ES, FR, RO, DE, JA, HI, AR, EL, BN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16/BF16 y FP8) |
| Dimension de embedding | 2560 (4B, Matryoshka 1024); 1024 (0.6B, Matryoshka 512) |
| Pipeline | feature-extraction |
| Tamano del repo | 28,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de embedding denso derivado de Qwen3-Embedding, con dimensiones de salida configurables mediante Matryoshka Representation Learning. El entrenamiento se estructura en cuatro etapas curriculares de dominio, con destilación cruzada entre las escalas 4B y 0.6B.

La etapa final aplica WiSE-FT (Weight-Space Ensembling), una interpolación lineal de pesos entre el modelo de la etapa 3 y el base de Qwen3-Embedding (α = 0,65 para 4B y α = 0,80 para 0.6B). Esta técnica recupera el conocimiento del mundo y la generalización multilingüe perdidos durante el ajuste fino agresivo, sin añadir latencia ni VRAM en inferencia. La evaluación se realizó sobre 1.512.647 puntos de lore, 37.025 obras canónicas, 89.824 personajes, 113.061 episodios y 833.372 escenas.

## Capacidades

- Generación de embeddings densos de texto para búsqueda semántica y recuperación.
- Especialización en ontología ACG: personajes, escenas, episodios, sinopsis, tropos y descripciones difusas tipo "lo tengo en la punta de la lengua".
- Recuperación multilingüe entre 10 idiomas (EN, ES, FR, RO, DE, JA, HI, AR, EL, BN) con alineamiento cross-lingual.
- Compresión Matryoshka: reducción de dimensión (2560 a 1024 en 4B; 1024 a 512 en 0.6B) con pérdida mínima de recall.
- Compatibilidad con cuantización FP8 row-wise con paridad coseno de 0,9958+.
- Diseñado para integrarse en pipelines de recuperación híbrida y reranking (con AAR-AnimeRerank).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en catálogos de anime y manga: indexar sinopsis, fichas de personajes y descripciones de episodios para recuperar obras relevantes a partir de consultas en lenguaje natural, aprovechando el +36,6 % de Exact Hit@1 sobre el modelo base.
- Sistemas de recomendación de visual novels y manga: generar vectores de obras y personajes para calcular similitud y sugerir títulos afines según preferencias del usuario.
- Resolución de consultas difusas ("tip-of-my-tongue"): recuperar una obra o personaje a partir de recuerdos vagos del usuario, escenario donde el modelo está específicamente entrenado.
- Búsqueda cross-lingual en plataformas internacionales: permitir consultas en español, japonés, árabe o bengalí contra un catálogo indexado en inglés, con 100 % de Top-100 Pool Recall en los 10 idiomas evaluados (variante 4B).
- Recuperación de escenas y episodios para bases de datos de lore: indexar 833.372 escenas y 113.061 episodios para búsqueda de momentos concretos, combinando con fusión léxica y reranking cross-encoder para escenas aisladas.
- Moderación y clasificación de contenido ACG: usar los embeddings como características para detectar duplicados, agrupar obras relacionadas o clasificar contenido por temática.
- Integración en motores de búsqueda de comunidades de fans: desplegar la variante 0.6B en FP8 para búsqueda en tiempo real con menor huella de VRAM en servidores modestos.

## Benchmarks y rendimiento

| Benchmark | 4B (Stage 4) | 0.6B (Stage 4) | Qwen3-Embedding base |
|---|---|---|---|
| Stage-1 Exact@1 (800 obras no vistas) | 82,25 % | 77,25 % | No disponible |
| Stage-1 Exact@1 (catálogo diverso) | 69,0 % | 64,2 % | 32,4 % (4B) / 18,9 % (0.6B) |
| Multilingüe 10 idiomas (Stage-1 Ex@1) | 94,5 % | No disponible | 89,0 % (4B Stage-3) |
| Reddit Premise (Ex@1) | 27,11 % | No disponible | 24,30 % (4B Stage-3) |
| Curated Sanity (Ex@1) | 94,0 % | No disponible | 92,0 % (4B Stage-3) |
| ALL_620 End-to-End (Ex@1) | 73,39 % | No disponible | 69,68 % (4B Stage-3) |
| TOMT-200 (Ex@1) | 22,5 % | No disponible | 22,0 % (4B Stage-3) |
| Custom-100 (con reranker) | 99,0 % | No disponible | No disponible |
| 10-Language Multilingual (con reranker) | 98,0 % | No disponible | No disponible |
| Human10 #1 / Top-2 (con reranker) | 7/10 y 9/10 | No disponible | No disponible |
| Held-Out Unseen Works (stack 9 colecciones) | 82,00 % | No disponible | 65,75 % (baseline comercial) |
| Diverse 1,000 (stack) | 69,00 % | No disponible | 57,60 % (baseline comercial) |
| Single-Scene retrieval (stack) | 11,86 % | No disponible | 9,75 % (baseline comercial) |
| Matryoshka 1024d vs 2560d (4B) | 68,7 % vs 69,0 % | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: la variante 0.6B en FP16 requiere aproximadamente 1,2 GB de pesos; en FP8, alrededor de 0,6 GB. La variante 4B en FP16 requiere aproximadamente 8 GB; en FP8, alrededor de 4,4 GB (reducción de ~45 % de VRAM según la model card).
- GPU recomendadas: 4B en FP16 cabe en RTX 4090 (24 GB), A100 y H100; 4B en FP8 cabe en GPUs consumer de 8 GB o más. 0.6B cabe en GPUs consumer de gama media y en CPU.
- Cabe en GPU consumer: sí, ambas variantes. 0.6B en cualquier GPU con 2 GB o más; 4B en FP8 desde 6-8 GB.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles; el repositorio incluye `inference.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio anime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AAR-AnimeEmbed 4B | 4B | No disponible | 82,25 % Ex@1 (obras no vistas) | Apache-2.0 | Hugging Face |
| AAR-AnimeEmbed 0.6B | 0.6B | No disponible | 77,25 % Ex@1 (obras no vistas) | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-4B | 4B | No disponible | 32,4 % Ex@1 (catálogo diverso) | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-0.6B | 0.6B | No disponible | 18,9 % Ex@1 (catálogo diverso) | Apache-2.0 | Hugging Face |
| Baseline comercial (Voyage-4-Large + Cohere) | No disponible | No disponible | 65,75 % (Held-Out Unseen Works) | Propietaria | API comercial |

## Limitaciones y advertencias

- Rendimiento inferior en dominios generales (búsqueda web, noticias, legal, código, QA de Wikipedia) respecto a embeddings generalistas; para esos casos se recomienda usar Qwen3-Embedding directamente.
- La variante 0.6B degrada en scripts no latinos de bajos recursos (bengalí, griego); usar 4B cuando la precisión multilingüe sea crítica.
- Las consultas de escenas aisladas rinden bajo con coincidencia densa pura (~3,8 %–5,5 % Ex@1); requieren fusión léxica/híbrida y reranking cross-encoder.
- No usar cuantización INT4 (W4A16): la paridad coseno cae a 0,9217 frente a FP16 y el recall en consultas TOMT ruidosas baja un 3,5 %. Usar solo FP16/BF16, INT8 o FP8 en producción.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la recuperación puede devolver resultados irrelevantes fuera del dominio ACG.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución; el repositorio solo distribuye pesos, `inference.py` y archivos de atribución, sin guiones, transcripciones ni bases de datos con derechos de autor.
- El modelo está entrenado sobre datos de dominio ACG; su representación está sesgada hacia esa ontología y terminología.

## Enlaces

- Hugging Face: https://huggingface.co/AARecords/AAR-AnimeEmbed
- Sitio del desarrollador: https://aarecords.tech
- Modelo base 4B: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo base 0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
