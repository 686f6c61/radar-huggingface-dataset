# flintglass/PrismData-9B-GGUF

## Resumen

PrismData-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismData-9B, un modelo especializado de 9B parametros desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Su proposito es resolver tareas de generacion y validacion en ocho lenguajes de datos, consulta y esquema: SQL para DuckDB, jq, expresiones regulares, JSON Schema (Draft 2020-12), XPath 1.0, JMESPath, selectores CSS3 y GraphQL.

El modelo se entrena con verificacion por ejecucion en motores deterministas reales (DuckDB, jq, re de Python, jsonschema, lxml, jmespath, graphql-core), lo que permite medir el exito funcional de cada salida en lugar de aproximaciones por similitud textual. Segun la model card, la macro media de ejecucion pasa del 30,69% en el modelo base al 61,62% en PrismData-9B, con mejoras especialmente grandes en JMESPath (+76,50 puntos), JSON Schema (+58,00) y XPath (+32,50).

La relevancia actual radica en que ofrece un especialista local y con licencia Apache-2.0 que se puede ejecutar via Ollama, llama.cpp o LM Studio, cubriendo tareas de automatizacion de datos y pipelines que normalmente requieren modelos fronterizos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen/Qwen3.5-9B (detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aprox. 8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

PrismData-9B-GGUF es una compilacion cuantizada en Q4_K_M del modelo flintglass/PrismData-9B, que a su vez deriva de Qwen/Qwen3.5-9B. La model card no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de atencion lineal u otras innovaciones), por lo que estos datos quedan como no disponibles.

El entrenamiento se realizo sobre ocho corpus propios de flintglass, todos con licencia Apache-2.0 y sintetizados por profesores tambien Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b): PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus. La evaluacion es 100% por ejecucion en vivo contra motores deterministas, con protocolo identico entre base y modelo entrenado (1-shot, temperature=0.0, do_sample=False, mismos prompts y max_new_tokens). La seleccion de checkpoint se hizo solo sobre validacion, dejando intacto el conjunto hard_test. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineamiento, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de consultas SQL para DuckDB (OLAP, escenarios dual-DB).
- Generacion de expresiones jq sobre multiples payloads JSON.
- Generacion de expresiones regulares seguras frente a ReDoS (casos de 12 pruebas).
- Generacion de esquemas JSON Schema Draft 2020-12 sobre 12 payloads.
- Generacion de expresiones XPath 1.0 sobre arboles DOM con lxml.
- Generacion de expresiones JMESPath sobre multiples payloads.
- Generacion de selectores CSS3 sobre arboles DOM.
- Generacion de consultas GraphQL sobre multiples datasets con graphql-core.
- Salidas mas concisas: la longitud media de salida baja de 202,7 a 122,5 tokens (-39,6%).
- Soporte conversacional (tag conversational en el Hub).
- Compatibilidad con endpoints (endpoints_compatible en el Hub).
- Capacidad multilingue limitada al ingles (language: en).
- No se documentan tool calling, agentes multi-paso, modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de consultas analiticas en DuckDB: el modelo produce SQL para escenarios OLAP sobre datos tabulares, util en pipelines de analitica local donde se necesita SQL correcto sin depender de un LLM remoto.
- Transformacion de JSON con jq: en procesos ETL que manipulan respuestas de API o logs estructurados, el modelo genera filtros jq verificables contra payloads reales, reduciendo iteraciones manuales.
- Validacion de contratos de datos con JSON Schema: util para generar esquemas Draft 2020-12 a partir de payloads de ejemplo en APIs internas o pipelines de ingesta, donde la mejora de +58 puntos sobre el base es directamente aplicable.
- Extraccion de datos de documentos XML/HTML con XPath y CSS3: integrable en scrapers y pipelines de extraccion donde se necesita un selector robusto sobre DOM reales.
- Consultas sobre respuestas de API con JMESPath: en entornos cloud (por ejemplo, filtrado de salidas de CLI/API con sintaxis JMESPath), el modelo pasa del 4% al 80,5%, lo que lo hace viable para automatizacion de scripts.
- Generacion de consultas GraphQL: para construir queries contra esquemas conocidos en herramientas internas, backends BFF o pruebas de integracion, con una tasa de exito del 87% en el benchmark del autor.
- Generacion de expresiones regulares seguras: en validacion de entradas (formularios, logs, parsing), el modelo produce patrones ReDoS-safe, adecuado para servicios expuestos a entrada no confiable.
- Asistente local de desarrollo de datos: ejecutado via Ollama o llama.cpp en la maquina del desarrollador, sirve como autocompletado especializado para consultas y selectores sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.600 tareas held-out hard_test (200 por dominio), con verificacion por ejecucion en vivo y protocolo 1-shot, temperature=0.0.

| Dominio (motor de ejecucion) | Base Qwen/Qwen3.5-9B | PrismData-9B | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP dual-DB) | 27,50% | 34,50% | +7,00 pts |
| PrismJQ (jq sobre 3 payloads) | 18,00% | 42,00% | +24,00 pts |
| PrismRegex (12 casos ReDoS-safe) | 43,00% | 55,00% | +12,00 pts |
| PrismJSONSchema (12 payloads Draft 2020-12) | 6,50% | 64,50% | +58,00 pts |
| PrismXPath (3 DOM con lxml XPath 1.0) | 27,00% | 59,50% | +32,50 pts |
| PrismJMESPath (3 payloads JMESPath) | 4,00% | 80,50% | +76,50 pts |
| PrismCSS (3 DOM con CSS3 Selectors) | 58,00% | 70,00% | +12,00 pts |
| PrismGraphQL (3 datasets con graphql-core) | 61,50% | 87,00% | +25,50 pts |
| Media macro 8 dominios (n=1.600) | 30,69% | 61,62% | +30,93 pts |

La model card tambien reporta una reduccion de la longitud media de salida de 202,7 a 122,5 tokens (-39,6%). No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M en un modelo de 8,95B parametros: del orden de 5 a 6 GB de pesos mas overhead de contexto y KV cache; el valor exacto no esta publicado en la informacion disponible.
- GPU recomendadas: no disponibles de forma explicita en la model card; por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 y superiores) y en GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Despliegue: Ollama (`ollama run hf.co/flintglass/PrismData-9B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismData-9B-GGUF:Q4_K_M`) y LM Studio, segun la model card. No se mencionan otras opciones como vLLM o TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismData-9B-GGUF | 8,95B | no disponible | 8 dominios de datos/consulta/esquema | Apache-2.0 | GGUF (Ollama, llama.cpp, LM Studio) |
| Qwen/Qwen3.5-9B (base) | 9B aprox. | no disponible | proposito general | no disponible en la informacion | Hugging Face |
| Modelos fronterizos zero-shot | no disponible | no disponible | proposito general | propietarios | APIs cerradas |

La model card menciona una columna "Top Frontier Zero-Shot (n=500)" pero no incluye valores numericos en la informacion proporcionada. No se dispone de datos comparativos con otros especialistas de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles, el rendimiento fuera de ese idioma no esta garantizado.
- Riesgo de alucinacion: aunque la evaluacion es por ejecucion, el modelo puede generar consultas sintacticamente validas pero semanticamente incorrectas frente a esquemas o datos concretos; conviene validar en produccion.
- Limitacion de distribucion: los conjuntos hard_test comparten el estilo de prompt de los corpus de Flintglass; cargas empresariales fuera de distribucion con dialectos idiosincrasicos deben validarse con suites propias.
- Cobertura de dominio: el modelo esta especializado en ocho lenguajes concretos; no se reporta rendimiento en tareas generales de razonamiento, codigo generico o matematicas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- Caveat de cuantizacion: la version publicada es Q4_K_M; no se informa de la degradacion respecto al modelo sin cuantizar en la informacion disponible.
- Idiomas: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismData-9B-GGUF
- Modelo base del proyecto: https://huggingface.co/flintglass/PrismData-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Playground interactivo: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento (Hugging Face): flintglass/PrismSQL-DuckDB-Hard-Corpus, flintglass/PrismJQ-Hard-Corpus, flintglass/PrismRegex-Hard-Corpus, flintglass/PrismJSONSchema-Hard-Corpus, flintglass/PrismXPath-Hard-Corpus, flintglass/PrismJMESPath-Hard-Corpus, flintglass/PrismCSS-Hard-Corpus, flintglass/PrismGraphQL-Hard-Corpus
