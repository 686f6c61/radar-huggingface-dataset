# flintglass/PrismData-9B

## Resumen

PrismData-9B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en ocho lenguajes de datos, consulta y esquema: SQL para DuckDB (OLAP), jq, expresiones regulares de Python, JSON Schema Draft 2020-12, XPath 1.0, JMESPath, selectores CSS3 y GraphQL. El objetivo es resolver un problema concreto: que un modelo local de 9B genere consultas y expresiones sintacticamente correctas y ejecutables en dominios donde los LLM generalistas fallan con frecuencia, como JSON Schema o JMESPath, donde el modelo base obtiene tasas de acierto muy bajas.

La propuesta diferencial es la verificacion por ejecucion: las 12.000 tareas de entrenamiento se validaron ejecutando cada salida contra motores deterministas reales (DuckDB, jq, re, jsonschema, lxml, jmespath, graphql-core). En la evaluacion held-out de 1.600 tareas, el macro promedio Pass@1 pasa del 30,69% del base al 61,62% del adaptador (+30,93 puntos), con reduccion simultanea de la longitud media de salida de 202,7 a 122,5 tokens.

Es relevante ahora porque ofrece una alternativa Apache-2.0, ligera y desplegable en local (con version GGUF publicada aparte) para tareas de generacion de consultas y esquemas que normalmente se delegan a APIs propietarias, sin sacrificar la trazabilidad de la licencia ni la verificacion objetiva del rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-9B) con adaptador LoRA (PEFT) |
| Parametros totales | 9B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio PEFT; existe version GGUF publicada en flintglass/PrismData-9B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El adaptador se distribuye en formato PEFT y pesa aproximadamente 0,5 GB en el repositorio, lo que confirma que se trata de pesos incrementales y no de un modelo completo. No se especifican en la informacion disponible el rango del LoRA, los modulos objetivo ni los hiperparametros de entrenamiento.

El entrenamiento se realizo sobre 12.000 tareas sintetizadas por profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), repartidas en ocho corpus especificos (PrismSQL-DuckDB-Hard-Corpus, PrismJQ-Hard-Corpus, PrismRegex-Hard-Corpus, PrismJSONSchema-Hard-Corpus, PrismXPath-Hard-Corpus, PrismJMESPath-Hard-Corpus, PrismCSS-Hard-Corpus y PrismGraphQL-Hard-Corpus). Cada ejemplo fue verificado ejecutandolo contra el motor correspondiente, de modo que el conjunto de entrenamiento contiene solo salidas funcionalmente validas. La seleccion del checkpoint se hizo con un split de validacion, dejando el hard_test intacto. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de consultas SQL para DuckDB orientadas a cargas OLAP (agregaciones, window functions, joins complejos).
- Generacion de filtros jq para transformar payloads JSON.
- Escritura de expresiones regulares de Python seguras frente a ReDoS.
- Generacion de esquemas JSON Schema Draft 2020-12 a partir de payloads de ejemplo.
- Generacion de expresiones XPath 1.0 sobre documentos XML/DOM.
- Generacion de expresiones JMESPath para consultas sobre JSON.
- Generacion de selectores CSS3 sobre arboles DOM.
- Generacion de consultas GraphQL sobre esquemas y datasets.
- Modo de evaluacion 1-shot con temperatura 0,0 (do_sample=False) documentado por el autor.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de consultas analiticas en pipelines de datos: el adaptador puede convertir preguntas en lenguaje natural o esquemas de tablas en SQL de DuckDB para motores OLAP locales, con una tasa de ejecucion correcta del 34,50% en el benchmark hard_test, util como asistente en notebooks y herramientas de BI.
- Validacion y generacion de contratos de API: a partir de payloads JSON de ejemplo, el modelo produce esquemas Draft 2020-12 con un 64,50% de Pass@1, adecuado para generar borradores de validacion en servicios REST antes de revision humana.
- Transformacion de respuestas JSON en integraciones: la generacion de filtros jq (42,00%) y JMESPath (80,50%) permite construir transformaciones en pipelines ETL o scripts de normalizacion de respuestas de APIs.
- Extraccion de datos de documentos XML y HTML: con XPath 1.0 (59,50%) y selectores CSS3 (70,00%) el modelo sirve para generar scrapers y reglas de extraccion sobre DOM, integrable en frameworks como lxml o BeautifulSoup.
- Construccion de clientes GraphQL: con un 87,00% de Pass@1 en el dominio GraphQL, el adaptador puede asistir en la generacion de queries y mutations contra esquemas graphql-core en herramientas internas.
- Saneamiento de entradas con expresiones regulares: la generacion de regex ReDoS-safe (55,00%) es aplicable a validacion de formularios, parsers de logs y reglas de extraccion en backend.
- Asistente local para analistas de datos: al ser un adaptador Apache-2.0 desplegable en local (con version GGUF para Ollama, llama.cpp o LM Studio), encaja en entornos con requisitos de privacidad donde no se pueden usar APIs externas.

## Benchmarks y rendimiento

Evaluacion 1-shot, temperatura 0,0, sobre 1.600 tareas held-out de hard_test (200 por dominio), con verificacion por ejecucion real:

| Dominio (motor de ejecucion) | Base Qwen/Qwen3.5-9B | PrismData-9B | Ganancia |
|---|---:|---:|---:|
| PrismSQL-DuckDB (DuckDB OLAP SQL) | 27,50% | 34,50% | +7,00 pts |
| PrismJQ (jq) | 18,00% | 42,00% | +24,00 pts |
| PrismRegex (re, 12 casos ReDoS-safe) | 43,00% | 55,00% | +12,00 pts |
| PrismJSONSchema (Draft 2020-12) | 6,50% | 64,50% | +58,00 pts |
| PrismXPath (lxml XPath 1.0) | 27,00% | 59,50% | +32,50 pts |
| PrismJMESPath (jmespath) | 4,00% | 80,50% | +76,50 pts |
| PrismCSS (CSS3 selectors) | 58,00% | 70,00% | +12,00 pts |
| PrismGraphQL (graphql-core) | 61,50% | 87,00% | +25,50 pts |
| Macro promedio 8 dominios (n=1.600) | 30,69% | 61,62% | +30,93 pts |

Metricas adicionales reportadas por el autor: longitud media de salida de 202,7 tokens en el base frente a 122,5 tokens en el adaptador (-39,6%). No se publican resultados comparativos con modelos frontera en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo completo (base 9B + adaptador LoRA): aproximadamente 18-20 GB en bfloat16, unos 10-12 GB en cuantizacion de 8 bits y 6-7 GB en cuantizacion de 4 bits (estimaciones orientativas; el autor no publica cifras).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 para inferencia en bfloat16 sin cuantizar; RTX 3090/4080 o GPUs con 8-12 GB para versiones cuantizadas.
- Cabe en GPU de consumo: si, con cuantizacion de 4 u 8 bits (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090). La version GGUF publicada aparte esta pensada para este escenario.
- Opciones de despliegue: PEFT + Transformers (uso documentado por el autor); GGUF para llama.cpp, Ollama y LM Studio; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismData-9B | 9B (LoRA sobre Qwen3.5-9B) | No disponible | 8 dominios de datos/consulta/esquema | Apache-2.0 | HF (PEFT y GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Generalista | No disponible en la informacion | HF |
| Modelos frontera zero-shot | No disponible | No disponible | Generalista | Propietaria o variable | APIs |

El autor no publica comparativas detalladas con modelos frontera en la informacion disponible; la tabla de resultados menciona una columna "Top Frontier Zero-Shot (n=500)" pero sin valores. No se dispone de datos para comparar con otros especialistas en generacion de consultas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un adaptador entrenado sobre corpus sinteticos en ingles, puede heredar sesgos del modelo base y de los profesores utilizados.
- Riesgo de alucinacion: el modelo puede generar consultas o esquemas sintacticamente plausibles pero semanticamente incorrectas; el propio autor recomienda validar en conjuntos de prueba propios para cargas empresariales fuera de distribucion.
- Limitaciones de contexto e idioma: solo ingles; no se especifica la longitud de contexto soportada. Las tareas estan disenadas para prompts de tipo Flintglass, por lo que dominios empresariales con dialectos idiosincrasicos pueden degradar el rendimiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado antes de produccion.
- Caveats para produccion: las tasas de acierto por dominio oscilan entre el 34,50% (SQL DuckDB) y el 87,00% (GraphQL); los dominios con menor rendimiento requieren revision humana o validacion automatica. El adaptador requiere cargar el modelo base completo, por lo que el coste de despliegue es el de un 9B, no el de un adaptador de 0,5 GB. La evaluacion es 1-shot y a temperatura 0; el comportamiento en modo few-shot o con muestreo no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/flintglass/PrismData-9B
- Version GGUF: https://huggingface.co/flintglass/PrismData-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Playground interactivo: https://huggingface.co/spaces/flintglass/PrismDev-Oracle-Playground
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Corpus de entrenamiento: flintglass/PrismSQL-DuckDB-Hard-Corpus, flintglass/PrismJQ-Hard-Corpus, flintglass/PrismRegex-Hard-Corpus, flintglass/PrismJSONSchema-Hard-Corpus, flintglass/PrismXPath-Hard-Corpus, flintglass/PrismJMESPath-Hard-Corpus, flintglass/PrismCSS-Hard-Corpus, flintglass/PrismGraphQL-Hard-Corpus (todos en Hugging Face)
