# EroEroz/zalo-legal-aiteam-ft

## Resumen

`zalo-legal-aiteam-ft` es un modelo de embeddings de frases (sentence-transformers) en vietnamita, desarrollado por el usuario EroEroz como parte de un proyecto académico (Capstone FA26AI48, RQ2). Se trata de un fine-tuning de `AITeamVN/Vietnamese_Embedding` (revisión `dea33aa1ab339f38d66ae0a40e6c40e0a9249568`, unos 568 millones de parámetros y 1024 dimensiones de embedding) entrenado sobre el split de entrenamiento del dataset Zalo AI 2021 Legal Text Retrieval.

El modelo resuelve la tarea de recuperación densa de artículos legales vietnamitas a partir de preguntas en lenguaje natural: dado un corpus de 61.425 artículos legales, devuelve los más relevantes para cada consulta. Su relevancia actual es, sobre todo, metodológica y de reproducibilidad: el propio autor documenta un resultado negativo, ya que el fine-tuning no mejora al modelo base (empata en dev y empeora de forma significativa en test), por lo que recomienda usar el modelo base público para aplicaciones reales.

El repositorio ocupa 3,4 GB e incluye tres carpetas (una por semilla: `s42/`, `s43/`, `s44/`) con pesos en FP16. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para embeddings de frases (sentence-transformers), basado en `AITeamVN/Vietnamese_Embedding` |
| Parametros totales | ~568 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens configurados en entrenamiento e inferencia (el modelo base mejora si se leen artículos a 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), organizados en carpetas por semilla: `s42/`, `s43/`, `s44/` |
| Dimension de embedding | 1024 |
| Pipeline | sentence-similarity |
| Tamano del repositorio | 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo sentence-transformers que produce embeddings de 1024 dimensiones para similitud semántica y recuperación densa. Parte de `AITeamVN/Vietnamese_Embedding` y se ajusta con la pérdida `CachedMultipleNegativesRankingLoss` sobre tuplas (pregunta, artículo correcto, 4 negativos duros). Los negativos duros se generaron combinando BM25 y los 50 mejores candidatos del modelo base, con un margen de 0,95 veces el coseno del artículo correcto y excluyendo copias de texto idéntico al artículo correcto.

Los datos provienen del dataset Zalo Legal (copia de GreenNode, revisión `12d76d4d`): un corpus de 61.425 artículos y splits de 2.153 preguntas de entrenamiento, 240 de dev y 788 de test, con separación por artículos (article-disjoint). El entrenamiento usó learning rate 1e-5, skip-top 0, batch global de 64, warmup del 10 %, longitud máxima de 512, precisión FP16 y early stopping sobre nDCG@10 en dev (paciencia 1, máximo 5 épocas), deteniéndose en la época 1 en las tres semillas. Una regla de parada pre-registrada terminó la búsqueda en rejilla de learning rate y skip-top tras comprobar que 1e-5 y 2e-5 no superaban al modelo base.

## Capacidades

- Generación de embeddings de frases en vietnamita para similitud semántica y recuperación de información.
- Recuperación densa sobre corpus legales: emparejamiento pregunta-artículo en el dominio del derecho vietnamita.
- No requiere prefijos de instrucción en la entrada (el autor indica "no prefixes").
- Soporte de lectura de artículos a 512 tokens; el modelo base se beneficia de ampliar a 2048 tokens, pero el fine-tuning se entrenó a 512.
- No dispone de generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de embeddings.
- Multilingüe: no, solo vietnamita.

## Casos de uso

- Búsqueda legal interna para despachos: indexar los 61.425 artículos del corpus Zalo Legal y recuperar los artículos relevantes para consultas de abogados mediante similitud coseno de embeddings. Adecuado como referencia reproducible en vietnamita, aunque el autor recomienda el modelo base para precisión.
- Sistemas de preguntas y respuestas sobre normativa: usar el modelo como recuperador en un pipeline RAG legal en vietnamita, pasando las preguntas del usuario por el encoder y los artículos recuperados a un generador posterior.
- Clasificación y deduplicación de documentos legales: calcular embeddings de fragmentos normativos para agrupar artículos similares o detectar duplicados.
- Evaluación de sistemas de recuperación: emplear los tres checkpoints (`s42`, `s43`, `s44`) para medir la varianza entre semillas en experimentos de nDCG@10 sobre el benchmark Zalo AI 2021 Legal Text Retrieval.
- Investigación académica sobre fine-tuning de embeddings: el modelo sirve como caso documentado de resultado negativo (el fine-tuning empeora en test), útil para estudiar protocolos de evaluación y reglas de parada pre-registradas.
- Filtrado de candidatos en motores de búsqueda híbridos: combinar la recuperación densa del modelo con BM25 para reordenar resultados en vietnamita.
- Prototipado de asistentes jurídicos en vietnamita: integrar el encoder en una API de similitud de frases para consultas frecuentes sobre artículos concretos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (recuperación densa, nDCG@10):

| Modelo | dev (240) | test (788) |
|---|---|---|
| Este modelo, s42 | 0,7813 | 0,8003 |
| Este modelo, s43 | 0,7812 | 0,8086 |
| Este modelo, s44 | 0,7821 | 0,8087 |
| `AITeamVN/Vietnamese_Embedding` (base) | 0,7828 | 0,8320 |

En test, el fine-tuning empeora de forma significativa en todas las semillas (−0,023 a −0,032). El autor señala que leer los artículos a 2048 tokens en lugar de 512 mejora mucho más al modelo base (test 0,832 → 0,872).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~568 millones de parámetros en FP16, el peso del modelo ronda 1,1 GB y la memoria total dependerá del tamaño de lote y de la longitud de secuencia (512 tokens).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090, aunque el autor no lo documenta.
- Cabe en consumer GPU: sí, por tamaño de parámetros, aunque no hay confirmación en la model card.
- Opciones de despliegue: `sentence-transformers` (librería declarada), con descarga selectiva de una semilla mediante `snapshot_download` y `allow_patterns=["s42/*"]`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 test (Zalo Legal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zalo-legal-aiteam-ft` (este) | ~568 M | 512 tokens | 0,8003–0,8087 | Apache 2.0 | Hugging Face, 3 semillas |
| `AITeamVN/Vietnamese_Embedding` (base) | ~568 M | 512 tokens (mejora a 2048) | 0,8320 (0,872 a 2048 tokens) | no disponible en la información | Hugging Face |
| Otros modelos de embeddings en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El fine-tuning empeora el rendimiento en test respecto al modelo base: el autor recomienda usar `AITeamVN/Vietnamese_Embedding` para aplicaciones reales.
- Solo soporta vietnamita; no es apto para consultas en otros idiomas.
- Longitud de contexto limitada a 512 tokens en el entrenamiento; los artículos legales largos pueden requerir truncado o el modelo base con 2048 tokens.
- Es un modelo de embeddings, no un generador: no produce respuestas ni texto.
- Riesgo de sesgo y alucinación no evaluado en la información disponible; al ser un recuperador, los errores se manifiestan como artículos irrelevantes recuperados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base subyacente tiene condiciones no detalladas en la información proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.
- Los pesos se publican en tres carpetas por semilla; es necesario seleccionar una explícitamente al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EroEroz/zalo-legal-aiteam-ft
- Modelo base: `AITeamVN/Vietnamese_Embedding` (revisión `dea33aa1ab339f38d66ae0a40e6c40e0a9249568`)
- Dataset Zalo Legal (copia de GreenNode, revisión `12d76d4d`)
- Código y protocolo: rama `huy/zalo-rq2-embedding`, carpeta `artifacts/zalo-legal/rq2/` en el repositorio del equipo (no se proporciona URL directa)
