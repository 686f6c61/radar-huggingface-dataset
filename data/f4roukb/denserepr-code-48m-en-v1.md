# f4roukb/denserepr-code-48M-EN-v1

## Resumen

denserepr-code-48M-EN-v1 es un modelo de embeddings densos de 48M de parámetros especializado en recuperación de código (code retrieval), desarrollado por el usuario f4roukb. Convierte cada fragmento de texto o código en un único vector de 384 dimensiones, de modo que la similitud coseno entre vectores aproxima la relevancia semántica entre una consulta en lenguaje natural y un fragmento de código (o viceversa). Está construido sobre granite-embedding-small-english-r2 de IBM mediante un proceso de dos etapas: un preentrenamiento contrastivo sobre unos 23M de pares de código y un ajuste fino sobre 4,4M de muestras de recuperación.

La relevancia del modelo reside en su relación calidad/tamaño: con solo 48M de parámetros alcanza un 68,86 de nDCG@10 medio en las 10 tareas de CoIR (MTEB), superando a modelos de hasta tres veces su tamaño como F2LLM-v2-80M (68,38) y a alternativas multi-vector como LateOn-Code-edge (17M, 64,96). El autor lo sitúa en la frontera de Pareto de MTEB CoIR en la fecha de publicación (23 de noviembre de 2026).

Arquitectura ModernBERT, contexto de 8.192 tokens, licencia Apache 2.0 y soporte nativo en sentence-transformers y text-embeddings-inference lo hacen apto para desplegarse en infraestructura modesta. Está entrenado exclusivamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), embedding denso |
| Parámetros totales | 47.662.464 (≈48M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Dimensión de embedding | 384 |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización estándar de sentence-transformers, sin datos publicados) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Función de similitud | coseno |
| Modelo base | f4roukb/denserepr-code-48M-pretrain-EN-v1 (a su vez, fine-tune de ibm-granite/granite-embedding-small-english-r2) |
| Tamaño del repositorio | 0,2 GB |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 48M de parámetros que produce un vector denso de 384 dimensiones por entrada, con similitud coseno como métrica. No requiere prompts ni instrucciones diferenciadas: consultas y documentos se codifican de la misma forma. Admite entradas de hasta 8.192 tokens, lo que permite indexar funciones o ficheros completos sin truncado agresivo.

El entrenamiento consta de dos etapas. La primera es un preentrenamiento contrastivo continuado sobre granite-embedding-small-english-r2 con aproximadamente 23M de pares de código. La segunda, que da lugar a este modelo, es un ajuste fino contrastivo con negativos duros minados (mined hard negatives) y destilación listwise desde google/embeddinggemma-2, sobre un corpus de unos 4,4M de muestras deduplicadas y decontaminadas frente a los conjuntos de test de CoIR. La composición del corpus de ajuste fino es: 50,0% splits de entrenamiento de CoIR-Retrieval (CodeSearchNet, CodeSearchNet-CCR, CodeFeedback-ST/MT, synthetic Text2SQL, StackOverflow-QA, CodeTransOcean), 36,6% de codefuse-ai/F2LLM-v2 (OCGI, ProCQA, xCodeEval), 6,9% de seeklhy/SynSQL-2.5M (subconjunto de 300K), 3,6% de microsoft/rStar-Coder y el resto de thinkerhui/CoSQA_Plus y otros conjuntos de problemas de programación (deepmind/code_contests, BAAI/TACO, open-r1/codeforces). No se menciona RLHF ni DPO; el entrenamiento es puramente contrastivo con destilación.

## Capacidades

- Generación de embeddings densos para recuperación de código a partir de consultas en lenguaje natural (text-to-code) y de código a código (code-to-code).
- Recuperación texto-a-SQL y pregunta-a-SQL, con buen rendimiento en SyntheticText2SQL (63,04 nDCG@10) y WikiSQLRetrieval (98,01).
- Búsqueda semántica sobre documentación, Stack Overflow y preguntas de programación (StackOverflowQA: 92,14).
- Recuperación de soluciones de código para problemas de programación (HumanEvalRetrieval: 84,98; MBPPRetrieval: 83,54).
- Recuperación entre lenguajes de programación (CodeTransOceanContest: 81,30).
- Indexación de fragmentos largos gracias a su contexto de 8.192 tokens.
- No soporta tool calling, agentes, visión ni audio: es exclusivamente un modelo de embeddings.
- Capacidad multilingüe: no disponible; entrenado solo en inglés.

## Casos de uso

- Búsqueda de código en repositorios internos: indexar funciones y ficheros como vectores de 384 dimensiones y responder consultas en lenguaje natural ("leer un CSV en una lista de diccionarios"), con contexto de 8.192 tokens para fragmentos grandes.
- Asistentes de autocompletado y RAG sobre bases de código: recuperar los fragmentos relevantes antes de pasarlos a un LLM generador, reduciendo el coste de contexto y mejorando la precisión de las sugerencias.
- Búsqueda en documentación técnica y foros: el alto rendimiento en StackOverflowQA (92,14) lo hace adecuado para motores de búsqueda semántica sobre preguntas y respuestas de programación.
- Deduplicación y clustering de código: agrupar fragmentos semánticamente equivalentes en pipelines de análisis estático o de calidad de código.
- Recuperación de consultas SQL: mapear preguntas de negocio a consultas SQL existentes (63,04 en SyntheticText2SQL, 98,01 en WikiSQLRetrieval) para asistentes de análisis de datos.
- Enrutado y clasificación de issues: asignar incidencias o pull requests a módulos o equipos comparando embeddings de descripciones con embeddings de código.
- Recuperación ligera en producción: al ocupar 0,2 GB y 48M de parámetros, puede servirse en CPU o GPU de gama baja con text-embeddings-inference, apto para entornos con presupuesto de latencia y memoria ajustado.

## Benchmarks y rendimiento

CoIR (MTEB), nDCG@10 ×100 a 8.192 tokens, medido con `mteb` de forma homogénea para los tres modelos:

| Tarea | granite-small-r2 (base) | pretrain-EN-v1 | este modelo |
|---|---|---|---|
| AppsRetrieval | 13,48 | 30,75 | 48,69 |
| CodeFeedbackMT | 52,20 | 81,19 | 87,71 |
| CodeFeedbackST | 76,84 | 81,26 | 83,40 |
| CodeSearchNetCCRetrieval | 48,42 | 75,97 | 84,17 |
| CodeTransOceanContest | 77,63 | 80,00 | 81,30 |
| CodeTransOceanDL | 33,63 | 34,84 | 35,19 |
| CosQA | 35,40 | 33,84 | 31,87 |
| COIRCodeSearchNetRetrieval | 60,42 | 79,90 | 81,06 |
| StackOverflowQA | 90,04 | 90,97 | 92,14 |
| SyntheticText2SQL | 46,44 | 59,69 | 63,04 |
| Media | 53,45 | 64,84 | 68,86 |

RTEB(Code) (MTEB), 7 tareas públicas, nDCG@10 ×100 a 8.192 tokens:

| Tarea | este modelo |
|---|---|
| AppsRetrieval | 48,69 |
| DS1000Retrieval | 55,01 |
| HumanEvalRetrieval | 84,98 |
| MBPPRetrieval | 83,54 |
| WikiSQLRetrieval | 98,01 |
| FreshStackRetrieval | 30,08 |
| SWEbenchCodeRetrieval | 4,01 |
| Media | 57,76 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (0,2 GB de pesos); en fp16, aproximadamente 0,1 GB de pesos más memoria de activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, T4, L4); también viable en CPU para cargas moderadas.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (compatible con endpoints), llama.cpp no aplica (no es un modelo generativo); integrable en pipelines de búsqueda vectorial (FAISS, Qdrant, pgvector).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CoIR (nDCG@10) | Tipo | Licencia |
|---|---|---|---|---|---|
| denserepr-code-48M-EN-v1 | 48M | 8.192 | 68,86 | denso | Apache 2.0 |
| F2LLM-v2-80M | 80,1M | no disponible | 68,38 | denso | no disponible |
| LateOn-Code-edge | 17M | no disponible | 64,96 | multi-vector | no disponible |
| granite-embedding-small-english-r2 | no disponible | no disponible | 53,45 | denso | no disponible |
| gte-modernbert-base | 149M | no disponible | superior a 68,86 | denso | no disponible |
| LateOn-Code | 149M | no disponible | superior a 68,86 | multi-vector | no disponible |

Según el autor, este modelo supera a todos los modelos del leaderboard de MTEB CoIR con menos de 149M de parámetros. En RTEB(Code), el modelo más pequeño que lo supera es embeddinggemma-300m (308M, 65,36) y, excluyendo SWEbench, jina-embeddings-v5-text-nano (212M, 71,35 frente a 66,72).

## Limitaciones y advertencias

- Solo inglés: las consultas y el código deben estar en inglés; el rendimiento en otros idiomas no está evaluado.
- Rendimiento bajo en SWEbenchCodeRetrieval (4,01) y FreshStackRetrieval (30,08): no es adecuado para recuperación sobre issues o parches de repositorios reales sin ajuste adicional.
- Ligero descenso en CosQA (31,87 frente a 35,40 del modelo base): posible regresión en ese dominio concreto.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver fragmentos irrelevantes con alta similitud coseno; conviene validar umbrales en producción.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre corpus públicos de código, puede heredar sesgos de esos datos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los conjuntos de datos de entrenamiento subyacentes.
- Los resultados de CoIR son mediciones locales del autor, no del leaderboard oficial de MTEB; la comparación con otros modelos usa resultados reportados por terceros.
- Existe un sucesor, denserepr-code-48M-EN-v1.1-matryoshka (59,26 en RTEB(Code) frente a 57,76), que puede ser preferible para nuevas integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1
- Modelo de preentrenamiento: https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Sucesor Matryoshka: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1.1-matryoshka
- Modelo base original: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- Modelo de destilación: https://huggingface.co/google/embeddinggemma-2
- Dataset F2LLM-v2: https://huggingface.co/datasets/codefuse-ai/F2LLM-v2
- Organización CoIR-Retrieval: https://huggingface.co/CoIR-Retrieval
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
- Dataset rStar-Coder: https://huggingface.co/datasets/microsoft/rStar-Coder
- Dataset CoSQA_Plus: https://huggingface.co/datasets/thinkerhui/CoSQA_Plus
- Dataset StackOverflowQA: https://huggingface.co/datasets/mteb/StackOverflowQA
- Dataset cornstack: https://huggingface.co/datasets/lightonai/cornstack
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
