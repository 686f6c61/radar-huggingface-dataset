# cine-labs/cine-embed-minilm-v1

## Resumen

cine-embed-minilm-v1 es un modelo de embeddings de frases desarrollado por cine-labs, afinado a partir de sentence-transformers/all-MiniLM-L6-v2 y optimizado para similitud de catálogos de cine y televisión. Se integra como uno de los cinco espacios de embeddings del motor de recomendación cine-rec-engine, y su propósito es mapear títulos (con metadatos como título, año, overview y etiquetas cinematográficas) a vectores de 384 dimensiones que preserven similitud de género y tono narrativo.

El modelo resuelve el problema de recuperación y recomendación en catálogos audiovisuales con un coste computacional reducido: mantiene 384 dimensiones frente a los 768 o 1024 de alternativas como bge o e5, lo que permite ejecutar la búsqueda semántica en CPU o en presupuestos de almacenamiento ajustados. Según el autor, supera a su modelo base en +0,027 de Jaccard de género@5 en un conjunto de evaluación held-out de 80 títulos, con un intervalo de confianza del 95 % de [+0,007, +0,048].

Es relevante ahora porque el ecosistema de recomendación open source tiende a modelos densos de gran tamaño, mientras que esta variante demuestra que un ajuste fino específico de dominio sobre un encoder pequeño puede alcanzar una calidad estadísticamente comparable a modelos generales de mayor dimensión en una tarea vertical concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base MiniLM-L6) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base MiniLM-L6; el autor no la declara) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de la librería, sin datos oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 6 capas derivado de all-MiniLM-L6-v2, con 22,7 millones de parámetros y una dimensión de embedding de 384. La tarea de inferencia es feature-extraction / sentence-similarity: produce un vector por texto de entrada sin prefijos de consulta o pasaje.

El ajuste fino se realizó sobre datos aportados por usuarios y fuentes abiertas, aunque el autor declara que el conjunto de entrenamiento no se publica. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO. La innovación destacable no está en la arquitectura sino en el dominio: el formato de entrada esperado incluye líneas estructuradas de título, año, arco emocional, ritmo, narrativa, subgéneros y overview, lo que orienta el espacio de embeddings hacia atributos cinematográficos.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (feature-extraction).
- Similitud de catálogo de cine y televisión: el espacio vectorial está ajustado para que títulos con géneros y tonos afines queden próximos.
- Representación de metadatos estructurados mediante plantillas de texto (Title, Emotional arc, Pacing, Narrative, Sub-genres, Experience, Overview).
- Sin prefijos de consulta o pasaje: la entrada es texto plano con la plantilla del catálogo.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- No dispone de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think): es un encoder de embeddings, no un modelo generativo.
- Capacidad multilingüe limitada al inglés (heredada del modelo base); el autor menciona una sonda en hebreo en la evaluación, pero el modelo no declara soporte de hebreo.

## Casos de uso

- Recomendación de títulos similares en un catálogo de streaming: se embeden todos los títulos con la plantilla de metadatos y se recuperan los k vecinos más cercanos por similitud coseno; sus 384 dimensiones reducen el coste de índice frente a encoders de 768 o 1024.
- Búsqueda semántica sobre descripciones de películas: el usuario escribe una consulta en inglés y el modelo la embedde sin prefijos, recuperando títulos por afinidad de género y tono.
- Filtrado y deduplicación de catálogos: agrupar títulos con argumentos o etiquetas casi idénticas usando umbrales de distancia coseno para detectar duplicados o remakes.
- Construcción de un índice vectorial en CPU para prototipos: al ser un modelo de 22,7 millones de parámetros y 384 dimensiones, puede ejecutarse en máquinas sin GPU y con almacenamiento reducido.
- Feature engineering para modelos de ranking: usar los embeddings como características de entrada en un sistema de recomendación (recuperación en dos etapas) junto a señales colaborativas.
- Etiquetado automático de subgéneros y arco emocional: comparar la similitud de un título nuevo con títulos etiquetados por género para inferir etiquetas faltantes.
- Búsqueda visual de cartelera mediante texto: en un buscador de cine que traduce descripciones libres a consultas vectoriales sobre un catálogo en inglés.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (held-out, n=80 títulos TMDB, genre-Jaccard@5):

| Encoder | Dimensión | Genre-Jaccard@5 | Δ frente a su base (IC 95 %) |
|---|---|---|---|
| cine-embed-bge-v1 | 768 | 0,325 | +0,026 [−0,004, +0,055] |
| cine-embed-e5-enrich-v1 | 768 | 0,310 | +0,054 [+0,026, +0,083] |
| BAAI/bge-base-en-v1.5 | 768 | 0,299 | — |
| cine-embed-mpnet-enrich-v1 | 768 | 0,290 | +0,026 [+0,002, +0,049] |
| cine-embed-mpnet-v1 | 768 | 0,281 | +0,016 [−0,009, +0,040] |
| BAAI/bge-m3 | 1024 | 0,274 | — |
| intfloat/multilingual-e5-large | 1024 | 0,272 | — |
| sentence-transformers/all-mpnet-base-v2 | 768 | 0,271 | — |
| sentence-transformers/paraphrase-multilingual-mpnet-base-v2 | 768 | 0,264 | — |
| beeformer/Llama-movielens-mpnet | 768 | 0,263 | −0,008 [−0,037, +0,021] |
| cine-embed-minilm-v1 | 384 | 0,259 | +0,027 [+0,007, +0,048] |
| intfloat/multilingual-e5-base | 768 | 0,257 | — |
| sentence-transformers/all-MiniLM-L6-v2 | 384 | 0,232 | — |

El autor señala que el modelo es estadísticamente equivalente a beeFormer en esta evaluación (−0,004, IC [−0,032, +0,026]) y que las métricas se midieron sobre un catálogo demo de 828 títulos con un split held-out de 80 títulos, por lo que diferencias inferiores a ±0,03 deben tratarse como paridad.

## Requisitos de hardware

- Huella de pesos: 22,7 millones de parámetros (repo de 0,1 GB), ejecutable íntegramente en CPU.
- VRAM estimada para inferencia: inferior a 1 GB en fp32; reducible por debajo de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobredimensionada para este modelo; también funciona en Apple Silicon y en CPU multinúcleo.
- Cabe holgadamente en GPUs consumer y en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (declarado en los tags), y el script `models/fetch_encoders.py` del repo cine-rec-engine.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Dimensión | Contexto | Genre-Jaccard@5 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cine-embed-minilm-v1 | 22,7 M | 384 | no disponible | 0,259 | Apache-2.0 | Hugging Face (54 descargas) |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 384 | 256 tokens (base) | 0,232 | Apache-2.0 | Hugging Face (ampliamente usado) |
| BAAI/bge-base-en-v1.5 | ~109 M | 768 | no disponible | 0,299 | MIT (según el modelo base) | Hugging Face |
| beeformer/Llama-movielens-mpnet | no disponible | 768 | no disponible | 0,263 | no disponible | Hugging Face |
| intfloat/multilingual-e5-base | ~118 M | 768 | no disponible | 0,257 | MIT | Hugging Face |

Frente a encoders generales de mayor tamaño (bge-base, e5, NeoBERT), cine-embed-minilm-v1 pierde entre 0,013 y 0,066 puntos de Jaccard, pero con un sexto de los parámetros y la mitad de la dimensión vectorial. Frente a beeFormer, es estadísticamente equivalente.

## Limitaciones y advertencias

- Rendimiento absoluto inferior a cine-embed-bge-v1 (0,259 frente a 0,325): el autor recomienda elegirlo por velocidad y almacenamiento, no por calidad máxima.
- Solo inglés: heredado de all-MiniLM-L6-v2; no soporta hebreo ni otros idiomas pese a que el autor evalúa con una sonda en hebreo.
- Evaluación limitada: los resultados se miden sobre un único catálogo demo de 828 títulos con un split de 80, por lo que no hay garantía de generalización a catálogos grandes o de otros dominios.
- El dataset de entrenamiento no está publicado; existe riesgo de contaminación o sesgo hacia los datos de origen (TMDB, datos aportados por usuarios).
- Riesgo de alucinación no aplicable en el sentido generativo (el modelo no genera texto), pero sí de vecinos semánticamente plausibles y factualmente incorrectos en recuperación.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar el LICENSE del repo y la procedencia de los datos de ajuste.
- El modelo depende de la plantilla de entrada del catálogo; usarlo con formatos muy distintos puede degradar la similitud.
- No soporta tool calling ni razonamiento multi-paso; no es apto como modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/cine-labs/cine-embed-minilm-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Repositorio cine-rec-engine: https://github.com/cine-labs/cine-rec-engine
- Script de evaluación: https://github.com/cine-labs/cine-rec-engine/blob/main/eval/compare_encoders.py
- MANIFEST con hashes: https://github.com/cine-labs/cine-rec-engine/blob/main/models/MANIFEST.json
- Cita (software): DovBer Kaplan, cine-rec-engine, 2026, licencia MIT
- Búsqueda web: los resultados devueltos (allocine.fr, paris-cine.info) corresponden a portales de cartelera y no son relevantes para la ficha técnica del modelo.
