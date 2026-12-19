# flintglass/Gemma-4-26B-A4B-PrismData-GGUF

## Resumen

Gemma-4-26B-A4B-PrismData-GGUF es una distribucion cuantizada en formato GGUF (Q4_K_M) del ajuste fino Gemma-4-26B-A4B-PrismData, creado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, especializado en tareas de datos, consultas y esquemas verificados por ejecucion: SQL sobre DuckDB, jq, expresiones regulares, JSON Schema Draft 2020-12, XPath, JMESPath, CSS3 y GraphQL.

El modelo resuelve un problema concreto: los modelos generalistas fallan de forma sistematica al generar consultas y expresiones tecnicas que deben ejecutarse contra motores reales, especialmente en dominios como XPath, JMESPath o GraphQL, donde el modelo base obtiene tasas de exito muy bajas. El ajuste fino eleva la tasa media de exito en ejecucion del 16,58 % al 68,83 % en un conjunto de 1.200 tareas, con una reduccion del 64,2 % en la longitud media de las respuestas.

Su relevancia actual radica en que ofrece una mejora sustancial en tareas de manipulacion de datos y consultas, con licencia Apache-2.0, en un unico archivo GGUF ejecutable localmente con Ollama, llama.cpp o LM Studio, sin necesidad de infraestructura de GPU de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | aproximadamente 4B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original no cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con arquitectura Mixture of Experts de 26B parametros totales y unos 4B activos por token. Sobre esa base se realizo un ajuste fino supervisado orientado a ocho dominios de datos y consultas, utilizando corpus sinteticos propios de flintglass: PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus.

Segun la model card, los datos se sintetizaron con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y cada ejemplo fue verificado mediante ejecucion contra motores deterministas reales (DuckDB, jq, re de Python, jsonschema Draft 2020-12, lxml, jmespath y graphql-core). La seleccion de checkpoint se hizo con un conjunto de validacion reservado, manteniendo el conjunto hard_test sin tocar durante el entrenamiento. No se detalla el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas SQL para DuckDB en escenarios OLAP con multiples bases de datos.
- Generacion de filtros jq para transformacion de JSON sobre multiples payloads.
- Generacion de expresiones regulares seguras frente a ReDoS, validadas en 12 casos.
- Generacion de esquemas JSON Schema Draft 2020-12 sobre 12 payloads.
- Generacion de expresiones XPath 1.0 sobre documentos DOM con lxml.
- Generacion de expresiones JMESPath sobre multiples payloads.
- Generacion de selectores CSS3 sobre documentos DOM.
- Generacion de consultas y esquemas GraphQL sobre multiples conjuntos de datos.
- Capacidades conversacionales heredadas del modelo base (etiqueta conversational en el Hub).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte de ejecucion local mediante llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de consultas analitico en DuckDB: el modelo produce SQL OLAP verificado por ejecucion, adecuado para pipelines de analitica de datos donde la consulta debe ejecutarse contra una base DuckDB real sin intervencion manual.
- Transformacion de JSON con jq en produccion: util para pipelines ETL donde se requiere filtrar y reestructurar payloads JSON; el modelo logra un 59,33 % de exito en ejecucion frente al 4,67 % del base, lo que reduce la tasa de reintentos.
- Validacion y generacion de JSON Schema Draft 2020-12: apropiado para APIs que necesitan esquemas de validacion generados automaticamente a partir de ejemplos de payload, con un 67,33 % de exito en ejecucion.
- Extraccion de datos de documentos XML con XPath: aplicable a procesos de scraping o integracion con sistemas legados que exponen datos en XML, donde el modelo supera al base en mas de 54 puntos porcentuales.
- Procesamiento de respuestas de API con JMESPath: util en integraciones con servicios cloud (AWS CLI, Azure CLI) que emplean JMESPath para filtrar respuestas; el modelo alcanza un 81,33 % de exito en ejecucion.
- Generacion de selectores CSS3 para automatizacion web: adecuado para tareas de scraping o testing de interfaz donde se necesitan selectores robustos sobre documentos DOM; el modelo obtiene un 74,67 % de exito.
- Generacion de consultas GraphQL: aplicable a clientes que necesitan construir queries o esquemas contra APIs GraphQL, con un 88,67 % de exito en ejecucion, el dominio con mejor rendimiento del modelo.
- Generacion de expresiones regulares seguras: util para validacion de entradas en formularios o pipelines de datos donde se requiere evitar patrones vulnerables a ReDoS; el modelo alcanza un 76 % de exito en ejecucion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 1.200 tareas held-out de hard_test (150 por dominio), evaluadas con ejecucion real contra motores deterministas, a temperatura 0,0 y en modo 1-shot:

| Dominio (motor de ejecucion) | Base google/gemma-4-26b-a4b-it | Gemma-4-26B-A4B-PrismData | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (DuckDB OLAP SQL) | 22,00 % | 42,00 % | +20,00 pts |
| PrismJQ (jq en vivo) | 4,67 % | 59,33 % | +54,66 pts |
| PrismRegex (regex segura ReDoS, 12 casos) | 14,67 % | 76,00 % | +61,33 pts |
| PrismJSONSchema (Draft 2020-12, 12 payloads) | 19,33 % | 67,33 % | +48,00 pts |
| PrismXPath (lxml XPath 1.0, 3 DOM) | 7,33 % | 61,33 % | +54,00 pts |
| PrismJMESPath (JMESPath en vivo, 3 payloads) | 6,00 % | 81,33 % | +75,33 pts |
| PrismCSS (CSS3 Selectors, 3 DOM) | 46,00 % | 74,67 % | +28,67 pts |
| PrismGraphQL (graphql-core, 3 datasets) | 12,67 % | 88,67 % | +76,00 pts |
| Media macro 8 dominios (n=1.200) | 16,58 % | 68,83 % | +52,25 pts |

Longitud media de salida: 370,3 tokens en el base frente a 132,5 tokens en el modelo ajustado (-64,2 %). No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 16,8 GB en disco (tamano del repositorio); se requiere al menos esa cantidad de memoria o VRAM para cargar los pesos, mas overhead de contexto KV.
- GPU recomendadas: por el tamano del archivo, se necesita una GPU con 24 GB de VRAM o mas (RTX 3090, RTX 4090, A5000, A6000) para cargar el modelo completo en Q4_K_M; en GPUs de 16 GB no cabe en una sola tarjeta.
- Cabe en GPU consumer: si, en RTX 3090 o RTX 4090 con 24 GB de VRAM, siempre que se reserve margen para el contexto. En GPUs de 8-12 GB no cabe sin offloading a CPU.
- Opciones de despliegue: Ollama (ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismData-GGUF:Q4_K_M), llama.cpp (llama-cli -hf ...), LM Studio, y en general cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de datos/consultas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismData-GGUF | 26B totales / ~4B activos (MoE) | no disponible | 68,83 % macro en 8 dominios (ejecucion verificada) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 26B totales / ~4B activos (MoE) | no disponible | 16,58 % macro en los mismos 8 dominios | Apache-2.0 | Hugging Face |
| openai/gpt-oss-120b | 120B (segun model card como profesor) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente en ingles; no se documenta soporte para otros idiomas.
- Los conjuntos de evaluacion comparten el estilo de prompt de los corpus de Flintglass; cargas empresariales fuera de distribucion con dialectos idiosincrasicos deben validarse con pruebas propias.
- La tasa de exito en ejecucion es del 68,83 % de media: aproximadamente un tercio de las generaciones fallan en ejecucion, por lo que en produccion es necesario validar y reintentar.
- El dominio con peor rendimiento es SQL sobre DuckDB (42,00 %), lo que limita su uso en consultas analiticas complejas sin supervision.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it puede tener condiciones adicionales que deben verificarse en su propia model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validacion independiente por parte de la comunidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en dominios generales ni longitud de contexto soportada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismData-GGUF
- Modelo original no cuantizado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismData
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Playground interactivo: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento (SQL DuckDB): https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Corpus de entrenamiento (jq): https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Corpus de entrenamiento (regex): https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Corpus de entrenamiento (JSON Schema): https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Corpus de entrenamiento (XPath): https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Corpus de entrenamiento (JMESPath): https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Corpus de entrenamiento (CSS): https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
- Corpus de entrenamiento (GraphQL): https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
