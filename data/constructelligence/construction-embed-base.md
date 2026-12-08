# constructelligence/construction-embed-base

## Resumen

construction-embed-base es un modelo de embeddings de texto especializado en documentación de construcción, desarrollado por Constructelligence. Se trata de un fine-tune de BAAI/bge-base-en-v1.5 (110M parámetros, 768 dimensiones) orientado a la búsqueda semántica y la recuperación de pasajes en manuales de proyecto, especificaciones técnicas, addendas, contratos, cláusulas contractuales federales y normativa OSHA de construcción. Resuelve el problema de que los modelos de embeddings genéricos rinden de forma subóptima con la terminología y la estructura particular del sector AEC (arquitectura, ingeniería y construcción).

El modelo mantiene la arquitectura BERT del modelo base, con 109.482.240 parámetros reales según los pesos en safetensors, y una longitud máxima de 256 tokens. Su relevancia radica en que mejora de forma medible la recuperación en dominios específicos: en documentos de proyecto pasa de 0,7588 a 0,862 de nDCG@10 frente al base, y en normativa y especificaciones de 0,8736 a 0,9108, con un coste mínimo fuera de dominio (SciFact baja de 0,7367 a 0,7268).

Está pensado para integrarse en pipelines RAG y motores de búsqueda documental sobre corpus en inglés de EE. UU. La licencia MIT y el formato sentence-transformers facilitan su despliegue en producción sin fricción legal ni de infraestructura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), fine-tune de BAAI/bge-base-en-v1.5 |
| Parámetros totales | 109.482.240 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; compatible con cuantización estándar de sentence-transformers, no especificada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 110M parámetros y 768 dimensiones de embedding, heredado de BAAI/bge-base-en-v1.5. Genera embeddings normalizados de frases y pasajes para similitud semántica. La longitud de lectura es de 256 tokens y los pasajes de entrenamiento tenían hasta unas 160 palabras.

El entrenamiento se organiza en una segunda ronda (round 2) en la que cada pasaje dispone de hasta dos queries: una en frase completa y otra en búsqueda corta por palabras clave, cada una con un negativo duro. Se usa CachedMultipleNegativesRankingLoss. Los pasajes proceden de guías de especificación UFGS (USACE/NAVFAC), 29 CFR 1926 (OSHA construcción), 48 CFR Part 52 (cláusulas FAR), todos de dominio público de EE. UU., y de documentos de licitación publicados por agencias públicas estadounidenses. Las queries fueron generadas por Qwen3.5-4B y los negativos duros son pasajes de otras secciones situados entre las posiciones 4 y 16 según el modelo base. Se reservaron para evaluación 9 documentos de agencia, el 15% de las secciones OSHA, el 15% de las secciones UFGS y de las cláusulas FAR. No se incluye texto de documentos en el repositorio.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de pasajes (retrieval).
- Similitud de frases y pasajes mediante sentence-similarity.
- Recuperación en pipelines RAG sobre documentación técnica de construcción.
- Manejo de queries en formato instrucción: se antepone "Represent this sentence for searching relevant passages: " solo a las queries, no a los pasajes.
- Búsqueda por palabras clave cortas (2 a 8 palabras), además de búsqueda en frase completa.
- Recuperación por títulos de sección y cláusula reales.
- Cobertura de dominios: manuales de proyecto, especificaciones UFGS, normativa OSHA 1926, cláusulas FAR.
- No soporta tool calling, agentes, visión ni audio: es un modelo de embeddings, no generativo.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Búsqueda documental en manuales de proyecto: indexar los 5.864 pasajes de manuales y addendas y recuperar el pasaje correcto para una consulta; el modelo logra 0,862 de nDCG@10 y 0,9699 de recall@10 en este escenario.
- RAG sobre especificaciones técnicas: usar el modelo como retriever en un pipeline que alimente a un LLM generativo con secciones UFGS relevantes, reduciendo respuestas sin fundamento al recuperar pasajes concretos.
- Consulta de normativa OSHA: recuperar secciones del 29 CFR 1926 ante preguntas de seguridad en obra, con 0,9108 de nDCG@10 en normativa y especificaciones.
- Búsqueda de cláusulas contractuales FAR: localizar cláusulas del 48 CFR Part 52 por título o por contenido para revisión contractual.
- Búsqueda por palabras clave en obra: consultas cortas como "grout water dye test" sobre el corpus de manuales, con 0,7839 de nDCG@10 frente a 0,6786 del base.
- Navegación por títulos de sección: usar títulos reales de sección o cláusula como query para localizar cualquier pasaje de esa sección (0,7066 de nDCG@10).
- Deduplicación y agrupación de pasajes similares en corpus de licitaciones públicas.
- Asistencia a licitadores: recuperar requisitos y especificaciones relevantes de un pliego para preparar ofertas.

## Benchmarks y rendimiento

nDCG@10 sobre pasajes reservados (mayor es mejor). Nada de lo evaluado estuvo en entrenamiento.

| Test | bge-base-en-v1.5 | construction-embed-base | all-MiniLM-L6-v2 |
|---|---|---|---|
| Documentos de proyecto | 0,7588 | 0,862 | 0,642 |
| Normativa y especificaciones | 0,8736 | 0,9108 | 0,8353 |
| Búsquedas por palabras clave | 0,6786 | 0,7839 | no evaluado |
| Títulos de sección | 0,6498 | 0,7066 | 0,638 |
| SciFact (ciencia general) | 0,7367 | 0,7268 | 0,6451 |

En documentos de proyecto, recall@10 pasó de 0,9098 a 0,9699. Las queries de los dos primeros tests fueron generadas por un modelo de lenguaje (Qwen3.5-4B) a partir de cada pasaje, igual que en el entrenamiento, por lo que favorecen el estilo de query del fine-tune; el test de títulos de sección usa títulos reales escritos por personas y muestra la misma mejora. El fine-tune es ligeramente peor fuera de construcción (SciFact). Evaluado solo con documentos de EE. UU.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (420 MB de pesos); menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU para cargas moderadas.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints compatibles; también es posible exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| construction-embed-base | 109,5M | 256 tokens | Construcción (AEC, OSHA, FAR) | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 110M | 512 tokens | Propósito general | MIT | Hugging Face |
| all-MiniLM-L6-v2 | 22,7M | 256 tokens | Propósito general, ligero | Apache 2.0 | Hugging Face |
| construction-embed-small | no disponible | no disponible | Construcción | no disponible | Hugging Face |

Frente a bge-base-en-v1.5, el fine-tune gana entre 0,03 y 0,10 de nDCG@10 en dominios de construcción y pierde 0,0099 en SciFact. Frente a all-MiniLM-L6-v2, la mejora es mayor (hasta 0,22 en documentos de proyecto) a costa de un tamaño cinco veces superior. La versión small del mismo autor ofrece una alternativa más ligera, aunque sus especificaciones no se detallan en la información disponible.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- Longitud máxima de 256 tokens, inferior a los 512 del modelo base; los pasajes largos deben trocearse.
- Evaluado únicamente con documentos de EE. UU.; el rendimiento en normativa de otros países no está validado.
- El fine-tune empeora ligeramente en dominios generales (SciFact); para búsqueda general conviene usar el modelo base.
- Las queries de dos de los tests de evaluación fueron generadas por un LLM con el mismo estilo que el entrenamiento, lo que puede inflar las métricas; el test de títulos reales mitiga parcialmente este sesgo.
- Riesgo de sesgo derivado de los corpus de entrenamiento (documentación pública de agencias estadounidenses).
- Como modelo de embeddings, no genera texto y no puede alucinar contenido, pero una recuperación errónea puede propagar pasajes irrelevantes al LLM que consuma los resultados.
- Licencia MIT permite uso comercial sin restricciones adicionales conocidas.
- El repositorio no incluye texto de los documentos de entrenamiento, lo que limita la reproducibilidad exacta del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-embed-base
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Versión small: https://huggingface.co/constructelligence/construction-embed-small
- Dataset ConstructBench: https://huggingface.co/datasets/constructelligence/ConstructBench
- Clasificador MasterFormat: https://huggingface.co/constructelligence/masterformat-classifier
- Detección de riesgos en obra: https://huggingface.co/constructelligence/construction-site-safety-hazards
