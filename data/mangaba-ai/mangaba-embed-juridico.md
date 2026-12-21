# mangaba-ai/Mangaba-Embed-Juridico

## Resumen

Mangaba-Embed-Juridico es un modelo de embeddings de frases (sentence-transformers) desarrollado por Mangaba AI, afinado a partir de BAAI/bge-m3 para la recuperación semántica de legislación brasileña. Su propósito es localizar el artículo de ley que responde a una consulta formulada en lenguaje natural por ciudadanos, contadores o abogados, integrándose en pipelines de RAG y búsqueda híbrida (BM25 + denso) dentro de los especialistas verticales de Mangaba (tributario, telecomunicaciones, salud suplementaria, jurídico, laboral, financiero, licitaciones y agro).

El modelo parte de la arquitectura XLM-RoBERTa de bge-m3 (567.754.752 parámetros) y se ha ajustado con 10.854 preguntas realistas de 8 áreas del derecho brasileño, cada una con su fragmento legal correcto y tres negativos difíciles recuperados por la propia búsqueda. Está optimizado para fragmentos de hasta 512 tokens con el formato `"<artigo> da <norma>: <texto>"`, y se distribuye bajo licencia MIT en formato safetensors compatible con sentence-transformers y text-embeddings-inference.

Su relevancia radica en el dominio específico: frente a embeddings genéricos multilingües, ofrece una mejora medida de 93,5% a 99,0% de acierto en el top-6 tras reranqueo (y de 96,4% a 99,6% en los 30 candidatos de búsqueda híbrida) sobre un conjunto de 60 preguntas de test por área fuera de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base de BAAI/bge-m3) |
| Parámetros totales | 567.754.752 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (recomendado para los fragmentos de entrada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder de BAAI/bge-m3 (XLM-RoBERTa) y se presenta como un ajuste fino orientado a similitud de frases (`sentence-similarity`) para el dominio jurídico brasileño. La entrada esperada son fragmentos legislativos formateados como `"<artigo> da <norma>: <texto>"`, con un límite práctico de 512 tokens, y las representaciones se normalizan (`normalize_embeddings=True`) para su uso en búsqueda por similitud coseno.

El ajuste se realizó con 10.854 preguntas realistas procedentes de 8 áreas del derecho brasileño (tributario, telecomunicaciones, salud suplementaria, jurídico, laboral, financiero, licitaciones y agro). Cada ejemplo incluía el fragmento de ley correcto y tres fragmentos similares devueltos por la propia búsqueda como negativos difíciles. El entrenamiento se ejecutó durante 1 época en una GPU L40S de Mangaba en Brasil, con una duración de 19 minutos. Las preguntas del conjunto de test quedaron excluidas del entrenamiento. No se especifica en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a modelos de embedding).

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información (retrieval).
- Búsqueda densa de fragmentos de legislación brasileña a partir de consultas en lenguaje natural.
- Integración en pipelines de búsqueda híbrida combinada con BM25.
- Soporte para reranqueo posterior (el modelo se usa junto a un reranqueador de Mangaba para alcanzar los mejores resultados reportados).
- Codificación de fragmentos legales con el formato `"<artigo> da <norma>: <texto>"` hasta 512 tokens.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidad multilingüe limitada al portugués (etiqueta de idioma `pt`); no se declaran capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda jurídica para ciudadanos: el modelo permite que una consulta coloquial ("posso tirar férias em 3 períodos?") recupere el artículo de la CLT correspondiente, gracias a su ajuste sobre preguntas realistas y su formato de entrada estructurado.
- Asistentes legales verticales de Mangaba: se emplea como capa de recuperación en los especialistas tributario, telecom, salud suplementaria, jurídico, laboral, financiero, licitaciones y agro, alimentando al generador con los fragmentos legales más relevantes.
- Sistemas RAG sobre normativa brasileña: combinado con BM25 en búsqueda híbrida, reduce los candidatos a un conjunto manejable (top-30) antes del reranqueo y la generación.
- Atención al cliente en entidades financieras o aseguradoras: recupera la cláusula o artículo aplicable a una consulta regulatoria concreta, con una tasa de acierto en top-6 del 98% en el área financiera y del 100% en salud suplementaria.
- Automatización de compliance y auditoría: indexación de corpus legislativos para localizar rápidamente la norma que respalda una obligación o restricción en procesos internos.
- Herramientas de consulta para contadores y despachos de abogados: búsqueda semántica sobre códigos (CF, CC, CPC, CDC) con un 98% de acierto en top-6 tras reranqueo en el área jurídica.
- Plataformas de licitaciones públicas: recuperación de artículos aplicables a preguntas sobre procesos de contratación, con un 100% de acierto en top-6 reportado en esa área.

## Benchmarks y rendimiento

El autor reporta resultados sobre 60 preguntas de test por área, fuera del conjunto de entrenamiento. La métrica mide si el artículo correcto aparece entre los 6 fragmentos finales tras el reranqueo y entre los 30 candidatos de la búsqueda híbrida (BM25 + denso).

| Área | 6 finales, antes | 6 finales, Mangaba | 30 candidatos, antes | 30 candidatos, Mangaba |
|---|---|---|---|---|
| Tributario | 97% | 100% | 98% | 100% |
| Telecom | 93% | 97% | 98% | 98% |
| Salud suplementaria | 93% | 100% | 98% | 100% |
| Jurídico (CF, CC, CPC, CDC) | 87% | 98% | 88% | 100% |
| Laboral | 97% | 100% | 98% | 100% |
| Financiero | 93% | 98% | 97% | 100% |
| Licitaciones | 97% | 100% | 98% | 100% |
| Agro | 92% | 98% | 95% | 98% |
| **Media** | 93,5% | **99,0%** | 96,4% | **99,6%** |

El autor indica además que el embedding afinado por sí solo eleva la media de los 6 finales al 95,2%, y el reranqueador por sí solo al 96,0%, de modo que el 99,0% se alcanza con ambos componentes combinados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 567,7 millones de parámetros en safetensors (repo de 2,3 GB), la inferencia en fp32 rondaría los 2,3 GB de pesos y en fp16/bf16 alrededor de 1,1 GB, más el overhead de activaciones y batch.
- GPU recomendadas: el autor no especifica requisitos de inferencia; el entrenamiento se realizó en una NVIDIA L40S. Para inferencia son suficientes GPUs consumer, aunque no se confirma en la información disponible.
- Cabe en GPU consumer: sí, por tamaño de parámetros (menos de 1.200 millones), aunque el autor no lo declara explícitamente.
- Opciones de despliegue: sentence-transformers (uso declarado), text-embeddings-inference y endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Embed-Juridico | 567.754.752 | 512 tokens | Legislación brasileña | MIT | Hugging Face (52 descargas, 1 like) |
| BAAI/bge-m3 (modelo base) | no disponible en la información | no disponible en la información | Multilingüe general | MIT | Hugging Face |
| Reranqueador Mangaba (componente complementario) | no disponible | no disponible | Legislación brasileña | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros embeddings jurídicos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en legislación brasileña y en idioma portugués; su uso fuera de ese dominio o idioma no está validado.
- Los benchmarks reportados son internos del autor (60 preguntas por área) y no corresponden a suites estándar como MTEB, por lo que no son directamente comparables con otros modelos.
- La entrada debe respetar el formato `"<artigo> da <norma>: <texto>"` y el límite de 512 tokens; fragmentos más largos o con otro formato pueden degradar la recuperación.
- Los mejores resultados (99,0% en top-6) requieren combinar el embedding con el reranqueador de Mangaba y con búsqueda híbrida BM25 + denso; el embedding solo alcanza el 95,2%.
- No se documentan sesgos conocidos, riesgos de alucinación (el modelo no genera texto) ni restricciones adicionales de licencia más allá de la licencia MIT declarada.
- Aunque la licencia es MIT, el autor reclama la propiedad intelectual del ajuste, los pesos resultantes y la model card; conviene revisar los términos antes de un uso comercial.
- El modelo tiene un historial de uso muy reducido en el Hub (52 descargas, 1 like), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Embed-Juridico
- Colección de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://mangaba.ia.br
- Web de Mangaba AI (variante): https://www.mangaba.ia.br
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
