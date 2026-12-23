# arsentev-ai/inlegalbert-alternative-indian-legal-retriever

## Resumen

`inlegalbert-alternative-indian-legal-retriever` es un modelo de embeddings legales en ingles desarrollado por Evgenii Arsentev (arsentev-ai) para recuperacion de precedentes judiciales de la Corte Suprema de India. Se trata de un bi-encoder basado en ModernBERT-base de 22 capas, entrenado desde pesos aleatorios con un vocabulario propio de 50.368 tokens, que produce vectores de 768 dimensiones normalizados en L2 para comparacion por similitud coseno.

El modelo resuelve un problema concreto: dado un fallo judicial o una consulta legal, localizar las sentencias de la Corte Suprema de India que merece la pena citar. El autor lo entrenó con un archivo de 19,5 millones de decisiones de los High Courts y de la Corte Suprema (14,0 millones tras descartar escaneos y ordenes breves) sobre una unica GPU de 24 GB durante unos cuatro dias. Su relevancia actual radica en que ofrece una alternativa abierta, de 150M de parametros y con licencia Apache-2.0 (uso comercial permitido) a modelos legales indios como InLegalBERT o nyaya-embed-v1, y frente a embeddings generalistas como bge-m3 o Qwen3-Embedding-0.6B.

Con 150M de parametros frente a los 568M de bge-m3 o los 600M de Qwen3-Embedding-0.6B, el modelo prioriza eficiencia de despliegue. Soporta hasta 8.192 posiciones de contexto, aunque fue entrenado y evaluado con 2.048 tokens para la consulta y 1.024 para la decision candidata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base, 22 capas, bi-encoder de sentence-transformers |
| Parametros totales | 150M (149.014.272 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 8.192 posiciones; entrenado y evaluado con 2.048 tokens (consulta) y 1.024 tokens (decision) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (decisiones judiciales indias) |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors |
| Dimension de salida | 768 dimensiones, mean pooling, normalizado en L2 |
| Prefijos | Ninguno |
| Tamano del repositorio | 0,6 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT-base con 22 capas, entrenado desde pesos aleatorios y con un vocabulario propio de 50.368 tokens. La salida se obtiene mediante mean pooling y normalizacion L2, de modo que la similitud entre consulta y candidato se calcula con similitud coseno. No requiere prefijos de tarea (`query:` / `passage:`), lo que simplifica la integracion.

Los datos de entrenamiento proceden de un archivo de 19,5 millones de decisiones de los High Courts y de la Corte Suprema de India con licencia CC BY 4.0; tras descartar escaneos y ordenes breves quedaron 14,0 millones de documentos. El entrenamiento se realizo en una unica GPU de 24 GB en aproximadamente cuatro dias. La tarea objetivo es la recuperacion de precedentes citados por una sentencia. No se detalla en la informacion disponible si hubo fases de RLHF, DPO u otras tecnicas de ajuste posteriores.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (`sentence-similarity`, `feature-extraction`).
- Recuperacion de precedentes judiciales (prior case retrieval) y busqueda de jurisprudencia de la Corte Suprema de India.
- Recuperacion de estatutos y disposiciones legales (statute retrieval), evaluada en el conjunto IL-PCSR.
- Busqueda semantica sobre corpus legales largos gracias a ventanas de hasta 8.192 posiciones.
- Integracion directa con `sentence-transformers`, `transformers` y Text Embeddings Inference (endpoints compatibles).
- Capacidad multilingue: no disponible; el modelo esta orientado exclusivamente a ingles.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda de precedentes en un despacho legal: indexar un corpus de sentencias de la Corte Suprema y recuperar las mas relevantes para un fallo o cuestion juridica nueva; el modelo coloca el 64,7% de los precedentes correctos en el top 10 en la evaluacion propia del autor.
- Asistencia a abogados en India: dado el borrador de una demanda, recuperar sentencias citables para fundamentar el escrito, reduciendo el trabajo inicial de investigacion juridica.
- Sistemas RAG legales: usar el modelo como retriever en una arquitectura de generacion aumentada por recuperacion, alimentando a un LLM con jurisprudencia relevante antes de redactar respuestas.
- Automatizacion de compliance regulatorio: para empresas que operan en India (como el propio autor con Alveda, Ask-Ayurveda y AskDocDoc), localizar decisiones y estatutos aplicables a una consulta regulatoria concreta.
- Recuperacion de estatutos: localizar disposiciones legales relevantes (evaluado en IL-PCSR statutes con R@10 de 0,2345), util para construir indices normativos consultables.
- Analisis de jurisprudencia a escala: agrupar y deduplicar sentencias por similitud semantica para construir mapas tematicos de decisiones judiciales.
- Despliegue en infraestructura modesta: con 150M de parametros y salida de 768 dimensiones, es viable generar embeddings masivos en una GPU consumer o incluso en CPU para lotes pequenos, a diferencia de modelos de 600M.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Recuperacion de precedentes (tarea de entrenamiento) | 2.000 decisiones retenidas, 38.383 candidatos de la Corte Suprema | R@10 | 0,6471 |
| Recuperacion de precedentes (tarea de entrenamiento) | 2.000 decisiones retenidas, 38.383 candidatos de la Corte Suprema | R@100 | 0,7884 |
| Recuperacion de precedentes (tarea de entrenamiento) | 2.000 decisiones retenidas, 38.383 candidatos de la Corte Suprema | MRR@10 | 0,6376 |
| Recuperacion de precedentes | IL-PCR (test), Exploration-Lab/IL-TUR | R@10 | 0,3501 |
| Recuperacion de precedentes | IL-PCR (test), Exploration-Lab/IL-TUR | MAP | 0,2865 |
| Recuperacion de precedentes | IL-PCSR precedents (test), Exploration-Lab/IL-PCSR | R@10 | 0,2951 |
| Recuperacion de precedentes | IL-PCSR precedents (test), Exploration-Lab/IL-PCSR | MAP | 0,1516 |
| Recuperacion de estatutos | IL-PCSR statutes (test), Exploration-Lab/IL-PCSR | R@10 | 0,2345 |
| Recuperacion de estatutos | IL-PCSR statutes (test), Exploration-Lab/IL-PCSR | MAP | 0,1592 |

Comparaciones citadas en la model card (sin datos de modelo-index): BM25 obtiene un 17,8% de recall en la tarea de recuperacion de precedentes y Qwen3-Embedding-0.6B un 16,2%, ambos sin entrenamiento especifico para la tarea. El autor indica que en los dos benchmarks publicados de recuperacion de precedentes indios el modelo supera a InLegalBERT y a nyaya-embed-v1, aunque no se detallan los valores numericos de esos dos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 150M de parametros en fp16 el peso ocupa aproximadamente 300 MB, mas overhead de activaciones para secuencias de 1.024-2.048 tokens.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en fp16; el entrenamiento se realizo en una unica GPU de 24 GB durante unos cuatro dias.
- Cabe en GPU consumer: si, con holgura, en tarjetas como RTX 3060, RTX 4090 o superiores; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `sentence-transformers`, `transformers`, Text Embeddings Inference (TGI) y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inlegalbert-alternative-indian-legal-retriever | 150M | 8.192 posiciones (uso: 1.024-2.048) | Embeddings legales indios (precedentes y estatutos) | Apache-2.0 | Hugging Face (arsentev-ai) |
| InLegalBERT | No disponible en la informacion | No disponible | Modelo legal indio (referencia comparativa citada por el autor) | No disponible | No disponible |
| nyaya-embed-v1 | No disponible en la informacion | No disponible | Embeddings legales indios (referencia comparativa citada por el autor) | No disponible | No disponible |
| bge-m3 | 568M | No disponible | Embeddings multilingues generalistas | No disponible | No disponible |
| Qwen3-Embedding-0.6B | 600M | No disponible | Embeddings generalistas | No disponible | No disponible |

El autor afirma que el modelo supera a InLegalBERT y nyaya-embed-v1 en los dos benchmarks publicados de recuperacion de precedentes indios, y que obtiene 0,6471 de R@10 frente al 17,8% de BM25 y el 16,2% de Qwen3-Embedding-0.6B en su evaluacion propia. No se proporcionan los numeros completos de los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con decisiones de los High Courts y de la Corte Suprema de India, por lo que hereda los sesgos presentes en ese corpus; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero la recuperacion puede devolver precedentes poco relevantes; el R@10 en IL-PCR es de 0,3501 y en IL-PCSR de 0,2951, lo que implica que la mayoria de resultados en el top 10 no son el precedente correcto en esos conjuntos.
- Limitaciones de idioma: solo ingles; no cubre otros idiomas oficiales de India ni consultas en hindi u otras lenguas.
- Limitaciones de contexto: aunque soporta hasta 8.192 posiciones, fue entrenado y evaluado con 2.048 tokens para la consulta y 1.024 para la decision; el rendimiento con secuencias mas largas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte explicitamente que el modelo automatiza la investigacion inicial de un abogado y no ofrece asesoramiento juridico.
- Caveat para produccion: los resultados de benchmarks estan declarados por el autor y no verificados (`verified: false` en el model-index); conviene validar el rendimiento en el corpus concreto de cada despliegue antes de confiar en el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y sin adopcion publica documentada.

## Enlaces

- Hugging Face: https://huggingface.co/arsentev-ai/inlegalbert-alternative-indian-legal-retriever
- GitHub (codigo, graficas y numeros): https://github.com/arsentev-ai/inlegalbert-alternative-indian-legal-retriever
- ORCID del autor: https://orcid.org/0000-0002-9120-7298
- Benchmark IL-TUR (IL-PCR): Exploration-Lab/IL-TUR
- Benchmark IL-PCSR: Exploration-Lab/IL-PCSR
