# flintglass/PrismSQL-DuckDB-35B-A3B-GGUF

## Resumen

PrismSQL-DuckDB-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo flintglass/PrismSQL-DuckDB-35B-A3B, un modelo especializado en generacion de SQL para DuckDB y consultas analiticas, desarrollado por Flintglass Labs. El modelo base parte de una arquitectura MoE (Mixture of Experts) de 35.505.251.456 parametros totales, con aproximadamente 3B parametros activos segun la nomenclatura A3B, y ha sido afinado sobre el corpus propietario flintglass/PrismSQL-DuckDB-Hard-Corpus para tareas de text-to-SQL en entornos de DuckDB.

La relevancia de esta publicacion radica en que ofrece cuantizaciones listas para ejecucion local en llama.cpp y Ollama, con dos variantes disponibles (Q4_K_M de 20,22 GB y Q6_K de 27,20 GB), lo que permite desplegar un modelo de 35B en hardware de consumo o en estaciones de trabajo con GPU de gama alta sin necesidad de infraestructura de servidor. El modelo esta orientado a agentes de ingenieria de datos y generacion de SQL analitico, un nicho donde el ajuste fino sobre un dominio concreto marca una diferencia notable frente a modelos generalistas.

La ficha se centra en la version GGUF, aunque los datos de evaluacion publicados corresponden al modelo base en BF16; las cuantizaciones GGUF solo fueron verificadas con pruebas de humo mediante llama-cli, segun indica la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun nomenclatura A3B del modelo base |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (20,22 GB), Q6_K (27,20 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35.505.251.456 parametros totales, del que se derivan las cuantizaciones GGUF. La nomenclatura 35B-A3B indica que, de los 35B parametros totales, aproximadamente 3B estarian activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. La model card no detalla el numero de expertos, el mecanismo de enrutamiento ni la configuracion de atencion.

El ajuste se realizo sobre el corpus flintglass/PrismSQL-DuckDB-Hard-Corpus, un dataset orientado a tareas dificiles de generacion de SQL para DuckDB. La model card menciona que el modelo evaluado es un modelo LoRA fusionado en BF16, lo que indica que el ajuste se llevo a cabo mediante LoRA y posteriormente se fusiono con los pesos base. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Las cuantizaciones GGUF se generaron a partir del modelo fusionado y se validaron con pruebas de humo en llama-cli.

## Capacidades

- Generacion de SQL para DuckDB, orientada a consultas analiticas y tareas text-to-SQL.
- Razonamiento sobre esquemas de bases de datos y generacion de consultas validas sintacticamente.
- Capacidad de generar SQL valido en un 94,40% de los casos segun la evaluacion publicada en el benchmark PrismSQL-DuckDB-Hard.
- Soporte conversacional (tag conversational en los metadatos del Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de consultas analiticas en DuckDB: el modelo traduce preguntas en lenguaje natural a SQL valido para DuckDB, con una tasa de SQL valido del 94,40% en el benchmark publicado, lo que reduce la necesidad de correccion manual en pipelines de analitica.
- Asistentes de ingenieria de datos: integrado en agentes que construyen o modifican consultas sobre esquemas de DuckDB, aprovechando el ajuste fino sobre el corpus Hard-Corpus para tareas de mayor dificultad.
- Automatizacion de informes y cuadros de mando: generacion de consultas SQL a partir de preguntas de negocio para alimentar herramientas de BI conectadas a DuckDB.
- Migracion y validacion de consultas: el modelo puede generar SQL equivalente o corregir consultas existentes en entornos DuckDB, con la ventaja de su especializacion frente a modelos generalistas.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (20,22 GB) y Q6_K (27,20 GB) permiten ejecutar el modelo en llama.cpp u Ollama en equipos con GPU de gama alta o incluso en CPU con suficiente RAM, sin depender de servicios en la nube.
- Prototipado de agentes text-to-SQL: el modelo puede servir como componente de generacion de SQL en agentes que iteran sobre esquemas y snapshots de DuckDB, dado su entrenamiento sobre 1.000 snapshots en la evaluacion publicada.
- Educacion y formacion en SQL analitico: generacion de consultas de ejemplo y explicaciones sobre DuckDB en entornos controlados y locales.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion sobre el benchmark PrismSQL-DuckDB-Hard (n = 500 tareas, 1.000 snapshots de DuckDB, evaluacion en BF16). Los datos corresponden al modelo base fusionado en BF16, no a las cuantizaciones GGUF, que solo fueron verificadas con pruebas de humo en llama-cli.

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismSQL-DuckDB-35B-A3B (BF16) | 70,00% (+18,60 pts) | 79,60% | 94,40% | 205,2 (-20,2%) |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | 51,40% | 59,40% | 85,20% | 257,3 |

El ajuste fino supone una mejora de 18,60 puntos porcentuales en Both-DB Exec Pass@1 frente al modelo base sin ajustar, con una reduccion del 20,2% en el numero medio de tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,22 GB para la cuantizacion Q4_K_M y 27,20 GB para Q6_K, segun los tamanos de fichero publicados; el modelo base en BF16 requiere aproximadamente 71 GB (35.505.251.456 parametros a 16 bits).
- GPU recomendadas: para Q4_K_M, GPU con 24 GB de VRAM (por ejemplo, RTX 4090, RTX 3090) o superiores como A100 y H100; para Q6_K, se recomienda GPU con 32 GB o mas (A100 40GB, H100, RTX 5090 si se dispone de ella).
- Cabe en GPU de consumo: si, la cuantizacion Q4_K_M cabe en GPUs de 24 GB como la RTX 4090 o la RTX 3090; la Q6_K requiere GPUs de gama profesional o de 32 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el modelo base esta disponible en BF16 para despliegues con vLLM u otros servidores si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponible; la model card no publica datos de latencia ni throughput para las cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-35B-A3B-GGUF | 35.505.251.456 totales (MoE, ~3B activos) | no disponible | 70,00% Both-DB Exec Pass@1 (BF16) | Apache-2.0 | GGUF en Hugging Face (Q4_K_M, Q6_K) |
| Qwen/Qwen3.6-35B-A3B (base sin ajustar) | ~35B (MoE) | no disponible | 51,40% Both-DB Exec Pass@1 | no disponible | no disponible en la informacion proporcionada |

La informacion proporcionada solo permite comparar con el modelo base sin ajustar Qwen/Qwen3.6-35B-A3B, que sirve como referencia del efecto del ajuste fino. No se dispone de datos de otros modelos especializados en text-to-SQL para DuckDB en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado en DuckDB y SQL analitico; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) o en tareas generales de generacion de texto no esta documentado y previsiblemente sera inferior.
- Unico idioma declarado: ingles. El rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion: como todo modelo generativo de SQL, puede producir consultas sintacticamente validas pero semanticamente incorrectas o referenciar tablas y columnas inexistentes; se recomienda validacion contra el esquema real antes de ejecutar en produccion.
- Los datos de benchmark publicados corresponden al modelo base en BF16; las cuantizaciones GGUF solo se verificaron con pruebas de humo en llama-cli, por lo que el rendimiento real de las versiones cuantizadas puede diferir.
- La cuantizacion Q4_K_M introduce perdida de precision frente a BF16; en tareas sensibles a la exactitud sintactica conviene evaluar Q6_K o el modelo base.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial; la licencia Apache-2.0 permite uso comercial con atribucion y aviso de licencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una publicacion muy reciente y sin validacion comunitaria amplia.
- No se especifica la longitud de contexto soportada, dato critico para integrar el modelo en pipelines con esquemas extensos.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-35B-A3B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-35B-A3B
- Dataset de ajuste: flintglass/PrismSQL-DuckDB-Hard-Corpus (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
