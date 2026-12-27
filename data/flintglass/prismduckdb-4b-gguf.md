# flintglass/PrismDuckDB-4B-GGUF

## Resumen

PrismDuckDB-4B-GGUF es la version cuantizada en formato GGUF (Q4_K_M) de `flintglass/PrismDuckDB-4B`, un ajuste fino de tipo LoRA sobre Qwen/Qwen3.5-4B especializado en SQL analitico para DuckDB. Lo desarrolla el usuario de Hugging Face `flintglass` (serie Wave 54) y esta orientado a tareas de analitica y data engineering: generacion de consultas DuckDB verificadas, con enfasis en casos dificiles como NULLs, empates exactos, joins sin coincidencia, marcas temporales en frontera y claves duplicadas.

El problema que aborda es la baja fiabilidad de los modelos generalistas de 4B al generar SQL analitico correcto en DuckDB: el modelo base obtiene un 9,60% de Pass@1 en el conjunto hard_test, mientras que el ajuste lo eleva al 34,80%, con una tasa de ejecucion limpia del 76,2%. El repo ocupa 2,7 GB y contiene un unico archivo GGUF Q4_K_M de 2,55 GB, con 4.205.751.296 parametros en los pesos y licencia Apache-2.0.

Su relevancia radica en que permite ejecutar localmente, con `llama.cpp` u Ollama y en hardware de consumo, un especialista de SQL analitico cuyo rendimiento declarado se situa en el rango de modelos mucho mayores (33-37% de Pass@1 en el mismo benchmark, frente a modelos de 27B a 120B). El modelo se publica bajo los mismos terminos permisivos que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B; no disponible el detalle arquitectonico del base |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B como base y se obtiene mediante un adaptador PEFT LoRA (publicado en `flintglass/PrismDuckDB-4B`) cuyo resultado se exporta a GGUF con cuantizacion Q4_K_M. El ajuste se realizo exclusivamente sobre el dataset sintetico `flintglass/PrismDuckDB-Hard-Corpus`, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test reservado (hard_test).

Cada consulta del corpus se verifico en ejecucion contra la version oficial de DuckDB sobre bases semilla visibles y sobre bases ocultas adversariales que introducen NULLs, empates exactos, joins sin coincidencia, marcas temporales en frontera y claves duplicadas. La seleccion de checkpoint se hizo solo con el conjunto de validacion (best_epoch=2). El corpus se sintetizo con `google/gemma-4-26b-a4b-it` y se valido en vivo con DuckDB; no se describe el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de SQL analitico para DuckDB, incluyendo construcciones avanzadas como ASOF JOIN y QUALIFY.
- Resolucion de consultas sobre esquemas en memoria con casos limite: NULLs, empates exactos, joins sin coincidencia, marcas temporales en frontera y claves duplicadas.
- Razonamiento multi-paso limitado al dominio SQL, con salida optimizada en longitud (reduccion del 20,1% en tokens medios de salida frente al base).
- Ejecucion verificada en DuckDB: el modelo esta entrenado para producir consultas ejcutables en ese motor, verificadas en el corpus.
- Conversacional (etiqueta `conversational` declarada por el autor) y compatible con endpoints del Hub.
- Tool calling, function calling, agentes, vision, audio y modo thinking: no disponibles o no declarados en la informacion proporcionada.

## Casos de uso

- Generacion asistida de SQL en editores y cuadernos: el modelo produce consultas DuckDB para analitica sobre datos cargados en memoria, con una tasa de ejecucion limpia declarada del 76,2% que reduce el trabajo de correccion manual.
- Agente de datos local integrado en una CLI o extension de notebook: como el modelo se distribuye en GGUF Q4_K_M (2,55 GB), puede embeberse en herramientas de escritorio que traducen preguntas en lenguaje natural a consultas analiticas sin depender de APIs externas.
- Automatizacion de informes periodicos: generacion de consultas con QUALIFY y ventanas para calcular atribucion de conversiones, cohortes o metricas por cliente sobre tablas cargadas con DuckDB.
- Validacion de pipelines de data engineering: el modelo puede proponer consultas de control de calidad (deteccion de duplicados, comparacion de agregados con ties) y servir de primera pasada antes de revision humana.
- Motor de sugerencias para plataformas de BI que usan DuckDB como backend analitico: el modelo genera SQL a partir de describpciones de metricas y corrige consultas fallidas mediante reintentos, delegando la ejecucion al motor real.
- Docencia y formacion en SQL: ejemplos de consultas avanzadas (ASOF JOIN, QUALIFY) explicadas y generadas de forma reproducible, con un sesgo hacia patrones analiticos correctos frente a filtracciones comunes del base.
- Benchmarking propio de especialistas SQL: el modelo sirve como referencia para evaluar otros ajustes de 4B en el mismo corpus sintetico con la misma metodologia de evaluacion.

## Benchmarks y rendimiento

Resultados declarados en el conjunto hard_test (n=500), con el modelo base identico evaluado en las mismas condiciones:

| Modelo | All-DuckDB Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT | 37,40% | 78,4% | 54,2% | 37,4% | 586,5 |
| PrismDuckDB-4B | 34,80% | 76,2% | 46,8% | 34,8% | 462,7 |
| GPT-OSS-120B | 33,80% | 69,8% | 48,4% | 33,8% | 1855,2 |
| DeepSeek-V3.2 | 33,20% | 72,2% | 45,6% | 33,2% | 502,5 |
| Qwen3.8-27B | 32,20% | 75,2% | 49,8% | 32,2% | 573,6 |
| Qwen3.6-35B-A3B | 28,20% | 64,2% | 40,2% | 28,2% | 696,6 |
| Base Qwen/Qwen3.5-4B | 9,60% | 36,6% | 15,6% | 9,6% | 579,3 |

Mejoras del ajuste frente al base: +25,20 puntos en Pass@1, tasa de ejecucion limpia de 36,6% a 76,2% y reduccion del 20,1% en tokens de salida. No se han publicados resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 2,55 GB; con la cache KV de contexto completo y overhead de ejecucion se puede asumir un rango de ~3-4 GB, aunque el dato exacto segun contexto no esta disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la cuantizacion Q4_K_M; modelos como RTX 3060, RTX 4060, RTX 4090 o GPUs de datacenter (A100, H100) son validos, aunque esta cuantizacion esta pensada para consumo.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM con Q4_K_M; en CPU puede ejecutarse mediante llama.cpp aunque no se han publicado tasas de tokens por segundo.
- Opciones de despliegue: llama.cpp (con `llama-cli -hf flintglass/PrismDuckDB-4B-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/flintglass/PrismDuckDB-4B-GGUF:Q4_K_M`), y otros backends compatibles con GGUF (TGI o vLLM requeririan, en su caso, otros formatos no incluidos en este repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 DuckDB (hard_test) | Exec Rate | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismDuckDB-4B-GGUF | 4,2B | 34,80% | 76,2% | Apache-2.0 | GGUF Q4_K_M, llama.cpp y Ollama |
| Base Qwen/Qwen3.5-4B | ~4B | 9,60% | 36,6% | no disponible en esta informacion | no disponible |
| Gemma-4-31B-IT | 31B | 37,40% | 78,4% | no disponible en esta informacion | no disponible |
| DeepSeek-V3.2 | no disponible | 33,20% | 72,2% | no disponible en esta informacion | no disponible |
| Qwen3.8-27B | 27B | 32,20% | 75,2% | no disponible en esta informacion | no disponible |

La comparativa se basa en los resultados declarados por el autor para el benchmark hard_test de corpus sintetico. Los modelos comparados son de escala muy superior (27B a 120B segun el caso) y no estan especializados en DuckDB; el modelo de 4,2B se situa por encima de GPT-OSS-120B, DeepSeek-V3.2 y Qwen3.8-27B en ese benchmark, con menos tokens medios de salida. Longitudes de contexto y datos de licencias de los comparadores no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta ajustado exclusivamente para SQL analitico de DuckDB; fuera de ese dominio su rendimiento no tiene garantias y no se han publicado evaluaciones genericas.
- Distribucion sintetica: los benchmarks se basan en esquemas analiticos en memoria; el I/O externo (S3, Parquet) y las extensiones de DuckDB quedan fuera de la distribucion evaluada, por lo que el rendimiento en esos escenarios puede degradarse.
- Riesgo de alucinacion: incluso en el dominio objetivo, un 23,8% de las consultas no ejecutan limpiamente y un 65,2% no superan el test completo, por lo que es imprescindible validar las consultas en un DuckDB real antes de usarlas.
- Idiomas: no se declara la cobertura linguistica; el corpus es sintetico y orientado a SQL, sin garantias de calidad en conversacion general o en idiomas distintos del de entrenamiento.
- Sesgos: no disponibles; el corpus sintetico se genero con Gemma-4-26B-A4B-IT y puede heredar los sesgos de ese generador en la formulacion de esquemas y consultas.
- Licencia: Apache-2.0 permite uso comercial, pero deben respetarse tambien los terminos del modelo base Qwen/Qwen3.5-4B, cuyos datos de licencia no se detallan en la informacion proporcionada.
- Adopcion: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-27, por lo que no existe validacion independiente de los resultados declarados por el autor.
- Contexto y formato: no se publica la longitud de contexto soportada; las tareas con esquemas muy extensos pueden superarla y truncar la salida.

## Enlaces

- [Repositorio Hugging Face (GGUF)](https://huggingface.co/flintglass/PrismDuckDB-4B-GGUF)
- [Adaptador PEFT LoRA fuente](https://huggingface.co/flintglass/PrismDuckDB-4B)
- [Dataset de entrenamiento](https://huggingface.co/datasets/flintglass/PrismDuckDB-Hard-Corpus)
- [Modelo base Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Ollama](https://ollama.com)
- [DuckDB](https://duckdb.org)
