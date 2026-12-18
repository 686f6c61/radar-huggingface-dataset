# flintglass/Gemma-4-E4B-PrismData-GGUF

## Resumen

Gemma-4-E4B-PrismData-GGUF es una version cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/Gemma-4-E4B-PrismData, un ajuste fino de google/gemma-4-e4b-it especializado en ocho lenguajes de datos, consulta y esquema: SQL sobre DuckDB, jq, expresiones regulares, JSON Schema (Draft 2020-12), XPath 1.0, JMESPath, selectores CSS3 y GraphQL. El modelo lo publica el usuario flintglass y se distribuye bajo licencia Apache-2.0. El repositorio pesa 5,3 GB y los metadatos del Hub indican 7.463.013.674 parametros.

El problema que aborda es la generacion fiable de expresiones ejecutables en dominios donde el modelo base falla con frecuencia, especialmente jq, JMESPath, XPath y JSON Schema. Segun la model card, el ajuste eleva la tasa de exito de ejecucion (pass@1) en los ocho dominios de un 34,00 % a un 60,31 % de media, con una reduccion del 37,5 % en la longitud de salida, evaluado contra motores reales (DuckDB, jq, Python re, jsonschema, lxml, jmespath y graphql-core).

Su relevancia practica radica en que ofrece un modelo pequeno (etiquetado E4B), ejecutable en local con Ollama, llama.cpp o LM Studio, con mejoras verificadas por ejecucion real en tareas de ingenieria de datos y automatizacion de APIs, y con trazabilidad completa de licencias Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura base de Gemma 4 E4B; detalles especificos no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (la model card no confirma si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y aplica un ajuste fino supervisado sobre ocho corpus sinteticos propios del autor, todos bajo licencia Apache-2.0: PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus. Segun la model card, los datos se generaron con profesores tambien Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y cada ejemplo se verifico mediante ejecucion contra el motor correspondiente.

La seleccion de checkpoint se realizo exclusivamente con el split de validacion, dejando intacto el conjunto hard_test de 1.600 tareas (200 por dominio). No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el enfoque de verificacion por ejecucion: las respuestas se validan contra motores deterministas reales (DuckDB, jq, re, jsonschema Draft 2020-12, lxml, jmespath, graphql-core), lo que reduce salidas sintacticamente plausibles pero incorrectas.

## Capacidades

- Generacion de consultas SQL para DuckDB en escenarios OLAP con doble base de datos.
- Generacion de filtros jq sobre cargas JSON de tres niveles.
- Escritura de expresiones regulares seguras frente a ReDoS (evaluadas con 12 casos).
- Construccion de esquemas JSON Schema Draft 2020-12 a partir de 12 cargas de ejemplo.
- Generacion de expresiones XPath 1.0 sobre documentos con tres DOM.
- Generacion de expresiones JMESPath sobre tres cargas JSON.
- Generacion de selectores CSS3 sobre tres DOM.
- Generacion de consultas GraphQL sobre tres conjuntos de datos.
- Capacidad conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Ingenieria de datos y analitica: el modelo genera consultas SQL para DuckDB con una tasa de exito del 41,00 % frente al 25,50 % del base, util para asistir a analistas en la construccion de consultas OLAP sobre tablas con esquemas complejos.
- Automatizacion de pipelines ETL con jq: con un 46,50 % de exito en ejecucion real frente al 9,00 % del base, es adecuado para transformar y filtrar JSON en scripts de procesamiento de datos donde la sintaxis de jq es propensa a errores.
- Validacion de APIs y contratos de datos: la generacion de JSON Schema Draft 2020-12 con un 58,50 % de exito permite integrar el modelo en herramientas que derivan esquemas de validacion a partir de respuestas de ejemplo.
- Scraping y extraccion de datos web: las tasas del 54,00 % en XPath y del 70,50 % en selectores CSS3 lo hacen util para generar localizadores sobre paginas HTML en tareas de extraccion y automatizacion de navegadores.
- Enriquecimiento de respuestas GraphQL: con un 82,50 % de exito en consultas GraphQL, puede asistir en la redaccion de queries para clientes de API y en la migracion de consultas entre versiones de esquema.
- Procesamiento de eventos y logs: la generacion de expresiones JMESPath (78,50 % de exito) y de regex seguras frente a ReDoS (51,00 %) lo hace aplicable a filtrado de registros y deteccion de patrones en sistemas de observabilidad.
- Despliegue local en entornos sin conectividad: al distribuirse como GGUF Q4_K_M, puede ejecutarse en estaciones de trabajo mediante Ollama o llama.cpp, sin enviar datos de consulta a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con ejecucion real contra motores deterministas, 1-shot, temperature=0.0 y n=200 por dominio (n=1.600 total):

| Dominio y motor de ejecucion | Base google/gemma-4-e4b-it | Gemma-4-E4B-PrismData | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (SQL OLAP DuckDB) | 25,50 % | 41,00 % | +15,50 pts |
| PrismJQ (jq en vivo, 3 cargas) | 9,00 % | 46,50 % | +37,50 pts |
| PrismRegex (regex segura frente a ReDoS, 12 casos) | 47,00 % | 51,00 % | +4,00 pts |
| PrismJSONSchema (Draft 2020-12, 12 cargas) | 36,50 % | 58,50 % | +22,00 pts |
| PrismXPath (XPath 1.0 sobre 3 DOM) | 33,00 % | 54,00 % | +21,00 pts |
| PrismJMESPath (JMESPath en vivo, 3 cargas) | 10,00 % | 78,50 % | +68,50 pts |
| PrismCSS (CSS3 sobre 3 DOM) | 54,50 % | 70,50 % | +16,00 pts |
| PrismGraphQL (graphql-core, 3 conjuntos) | 56,50 % | 82,50 % | +26,00 pts |
| Media macro de 8 dominios (n=1.600) | 34,00 % | 60,31 % | +26,31 pts |

La model card tambien indica una reduccion de la longitud media de salida de 213,4 a 133,4 tokens (-37,5 %). No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 5,3 GB en Q4_K_M, por lo que se necesita aproximadamente 5-6 GB de VRAM o memoria unificada para cargar los pesos, mas el espacio de la ventana de contexto.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM, como RTX 3060 12 GB, RTX 4070, RTX 4090; en entornos de servidor, A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (ollama run hf.co/flintglass/Gemma-4-E4B-PrismData-GGUF:Q4_K_M), llama.cpp (llama-cli -hf flintglass/Gemma-4-E4B-PrismData-GGUF:Q4_K_M) y LM Studio, segun la model card. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismData-GGUF | 7.463.013.674 | no disponible | 60,31 % macro en 8 dominios (ejecucion real) | Apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-e4b-it (base) | no disponible | no disponible | 34,00 % macro en los mismos 8 dominios | Apache-2.0 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a su modelo base, google/gemma-4-e4b-it, con una mejora de 26,31 puntos porcentuales en la media macro. No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Gemma 4 E4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: aunque las salidas se verifican por ejecucion durante el entrenamiento, el 39,69 % de las tareas del hard_test siguen fallando, por lo que las consultas generadas deben validarse antes de usarse en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (en) y no se especifica la longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveat de distribucion sintetica: la model card advierte que los conjuntos hard_test comparten el estilo de prompt de los corpus Flintglass; cargas empresariales fuera de distribucion con dialectos idiosincrasicos deben validarse con pruebas propias.
- Cuantizacion unica: solo se publica Q4_K_M, lo que introduce perdida de precision frente a pesos de mayor bitwidth; no hay variantes Q8_0, F16 ni BF16 en este repositorio.
- Sin datos de contexto ni de arquitectura detallada: no se puede planificar el uso en tareas que requieran ventanas largas sin verificar el limite real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismData-GGUF
- Modelo base no cuantizado: https://huggingface.co/flintglass/Gemma-4-E4B-PrismData
- Modelo base original: https://huggingface.co/google/gemma-4-e4b-it
- Playground interactivo: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento: flintglass/PrismSQL-DuckDB-Hard-Corpus, flintglass/PrismJQ-Hard-Corpus, flintglass/PrismRegex-Hard-Corpus, flintglass/PrismJSONSchema-Hard-Corpus, flintglass/PrismXPath-Hard-Corpus, flintglass/PrismJMESPath-Hard-Corpus, flintglass/PrismCSS-Hard-Corpus y flintglass/PrismGraphQL-Hard-Corpus (todos en Hugging Face)
