# flintglass/PrismData-4B-GGUF

## Resumen

PrismData-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de PrismData-4B, un modelo de 4.205.751.296 parametros desarrollado por flintglass y afinado a partir del modelo base Qwen/Qwen3.5-4B. Su proposito es especializarse en ocho lenguajes de datos, consulta y esquema: SQL sobre DuckDB, jq, expresiones regulares, JSON Schema (Draft 2020-12), XPath 1.0, JMESPath, selectores CSS3 y GraphQL.

El modelo se entrena con verificacion de ejecucion en vivo contra motores deterministicos (DuckDB, jq, re de Python, jsonschema, lxml, jmespath y graphql-core), lo que permite medir la correccion de las salidas ejecutandolas realmente en lugar de comparar cadenas. Segun la model card, el macro de pass@1 sobre las ocho dominios pasa del 22,44 % en el modelo base al 59,50 % en la version afinada, con una reduccion del 31,6 % en la longitud media de salida.

Es relevante ahora porque ofrece una alternativa local, con licencia Apache-2.0 y ejecutable en Ollama, llama.cpp o LM Studio, para tareas de generacion de consultas y esquemas que habitualmente se delegan a modelos mucho mayores o a servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen/Qwen3.5-4B; arquitectura del base no detallada) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion disponible. El modelo parte de Qwen/Qwen3.5-4B y se ha afinado sobre ocho corpus sinteticos propios de flintglass, todos bajo licencia Apache-2.0: PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus.

Los datos se generaron con profesores tambien Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y cada ejemplo se valida ejecutandolo contra el motor correspondiente. La seleccion de checkpoint se hizo unicamente con el split de validacion, dejando el split hard_test sin tocar durante el entrenamiento. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de consultas SQL para DuckDB en escenarios OLAP con doble base de datos.
- Generacion de expresiones jq sobre cargas utiles multiples.
- Generacion de expresiones regulares seguras frente a ReDoS (evaluadas con 12 casos).
- Generacion y validacion de esquemas JSON Schema Draft 2020-12 (12 cargas utiles).
- Generacion de expresiones XPath 1.0 sobre arboles DOM (3 DOM por tarea).
- Generacion de expresiones JMESPath sobre 3 cargas utiles.
- Generacion de selectores CSS3 sobre 3 DOM.
- Generacion de consultas GraphQL sobre 3 conjuntos de datos.
- Verificacion de ejecucion en vivo como criterio de evaluacion y de seleccion de datos.
- Capacidad conversacional (etiqueta conversational en el Hub) y compatibilidad con endpoints.
- Soporte multilingue limitado al ingles (en).

No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento extendido.

## Casos de uso

- Generacion de consultas analiticas en DuckDB: el modelo produce SQL OLAP que se ejecuta directamente contra DuckDB, util en pipelines de analitica local donde se necesita pasar de una pregunta en lenguaje natural a una consulta ejecutable sin salir del entorno.
- Transformacion de JSON con jq: en procesos ETL o scripts de shell, el modelo puede generar filtros jq para reestructurar respuestas de API y ficheros de configuracion, reduciendo el tiempo de escribir expresiones complejas a mano.
- Validacion y creacion de esquemas JSON: para APIs y contratos de datos, el modelo genera esquemas Draft 2020-12 que se validan con jsonschema antes de publicarlos, lo que encaja en revisiones de contrato en CI.
- Extraccion de datos de documentos XML/HTML: con XPath 1.0 y selectores CSS3, el modelo sirve para generar expresiones de scraping o de extraccion sobre DOM ya parseados con lxml.
- Consultas GraphQL sobre conjuntos de datos: en integraciones con APIs GraphQL, el modelo ayuda a construir consultas correctas contra un esquema dado, validables con graphql-core.
- Limpieza y filtrado con expresiones regulares: el modelo genera regex pensadas para evitar ReDoS, adecuadas para validacion de campos en formularios o procesamiento de logs.
- Extraccion estructurada con JMESPath: en entornos donde se consultan respuestas JSON de AWS CLI o de APIs, el modelo produce expresiones JMESPath ejecutables.
- Asistente local de desarrollo de datos: al ejecutarse en Ollama o llama.cpp, puede integrarse en editores o terminales para sugerir consultas y esquemas sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Resultados de la model card sobre 1.600 tareas held-out de hard_test (200 por dominio), evaluadas 1-shot, temperature=0.0 y con verificacion de ejecucion en vivo:

| Dominio (motor de ejecucion) | Base Qwen/Qwen3.5-4B | PrismData-4B | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (DuckDB OLAP SQL) | 15,00 % | 33,00 % | +18,00 pts |
| PrismJQ (jq en vivo, 3 cargas utiles) | 12,50 % | 45,50 % | +33,00 pts |
| PrismRegex (regex segura ReDoS, 12 casos) | 34,00 % | 46,00 % | +12,00 pts |
| PrismJSONSchema (Draft 2020-12, 12 cargas utiles) | 23,00 % | 58,50 % | +35,50 pts |
| PrismXPath (lxml XPath 1.0, 3 DOM) | 15,00 % | 56,50 % | +41,50 pts |
| PrismJMESPath (JMESPath en vivo, 3 cargas utiles) | 0,00 % | 80,00 % | +80,00 pts |
| PrismCSS (CSS3 Selectors en vivo, 3 DOM) | 35,00 % | 72,50 % | +37,50 pts |
| PrismGraphQL (graphql-core en vivo, 3 datasets) | 45,00 % | 84,00 % | +39,00 pts |
| Macro de 8 dominios (n=1.600) | 22,44 % | 59,50 % | +37,06 pts |

Longitud media de salida: 180,1 tokens en el base frente a 123,2 tokens en PrismData-4B (-31,6 %). No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 2,7 GB, correspondiente a la cuantizacion Q4_K_M, por lo que el modelo cabe en GPUs consumer con al menos 4 GB de VRAM (con margen para el contexto).
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismData-4B-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf flintglass/PrismData-4B-GGUF:Q4_K_M`), LM Studio, y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia cuantitativa es el modelo base Qwen/Qwen3.5-4B, que sirve como linea base en la tabla de benchmarks anterior: PrismData-4B mejora el macro de 8 dominios en +37,06 puntos porcentuales respecto a ese base.

| Modelo | Parametros | Contexto | Rendimiento (macro 8 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismData-4B-GGUF | 4,2 B | no disponible | 59,50 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | 22,44 % | no disponible | Hugging Face |
| Otros modelos de datos/consulta | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado sobre corpus sinteticos en ingles, puede reflejar las distribuciones de esos datos.
- Riesgo de alucinacion: aunque las evaluaciones se verifican ejecutando las salidas, el modelo puede producir consultas o esquemas sintacticamente validos pero semanticamente incorrectos para esquemas o datos que no conozca.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles (en); la longitud de contexto no esta disponible. Las tareas fuera de los ocho dominios cubiertos no estan evaluadas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-4B, no detallada en la informacion disponible.
- Caveat de distribucion sintetica: la propia model card advierte de que los splits hard_test comparten el estilo de prompt de los corpus Flintglass, por lo que cargas empresariales fuera de distribucion con dialectos idiosincrasicos deben validarse con conjuntos de prueba propios.
- Caveat de cuantizacion: solo se publica Q4_K_M; no hay versiones de mayor o menor precision en este repo, lo que puede afectar a la exactitud en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismData-4B-GGUF
- Modelo base sin cuantizar: https://huggingface.co/flintglass/PrismData-4B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Playground interactivo: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus, https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
