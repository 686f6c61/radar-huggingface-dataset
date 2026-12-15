# flintglass/PrismSQL-DuckDB-27B-GGUF

## Resumen

PrismSQL-DuckDB-27B-GGUF es la version cuantizada en formato GGUF de PrismSQL-DuckDB-27B, un modelo de lenguaje especializado en generacion de SQL analitico para DuckDB desarrollado por Flintglass Labs. Con 27.320.697.856 parametros (aproximadamente 27,3 mil millones), el modelo esta afinado sobre una base Qwen3.8-27B mediante LoRA y un corpus especifico denominado PrismSQL-DuckDB-Hard-Corpus, orientado a consultas SQL complejas sobre instantaneas de bases de datos DuckDB.

El modelo resuelve el problema del text-to-SQL de alta dificultad en entornos analiticos: traducir instrucciones en lenguaje natural a consultas SQL ejecutables y correctas contra esquemas reales de DuckDB. Su relevancia radica en que mejora en 12,60 puntos porcentuales la tasa de ejecucion Pass@1 frente a la base sin afinar (68,40% frente a 55,80%) y reduce el numero medio de tokens generados en un 16,1%, lo que se traduce en menor latencia y coste en pipelines de datos.

Esta ficha cubre la distribucion GGUF, pensada para inferencia local con llama.cpp, Ollama y agentes de ingenieria de datos. El repositorio ocupa 59,1 GB e incluye tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q6_K). La licencia es Apache-2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8-27B, afinado con LoRA y fusionado); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q5_K_M, Q6_K (la evaluacion de benchmarks se realizo en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de Qwen/Qwen3.8-27B como base no afinada y se especializa mediante LoRA sobre el dataset flintglass/PrismSQL-DuckDB-Hard-Corpus, un corpus de tareas SQL de alta dificultad con instantaneas de DuckDB. El modelo base PrismSQL-DuckDB-27B se publica por separado en BF16 y es el que se evalua en los benchmarks; las cuantizaciones GGUF se obtuvieron a partir de ese modelo fusionado y se validaron con pruebas basicas mediante llama-cli.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La arquitectura interna concreta (numero de capas, dimensiones, mecanismo de atencion) tampoco esta documentada en la informacion proporcionada.

## Capacidades

- Generacion de SQL para DuckDB: el modelo esta especializado en text-to-SQL analitico, con enfasis en consultas complejas sobre esquemas y datos reales.
- Razonamiento sobre esquemas de bases de datos: interpreta instrucciones en lenguaje natural y las traduce a consultas ejecutables.
- Generacion de codigo SQL valido: la tasa de SQL valido reportada es del 89,80% en el conjunto de evaluacion.
- Soporte conversacional: la etiqueta conversational figura en los metadatos del Hub.
- Compatibilidad con endpoints: etiqueta endpoints_compatible en el Hub.
- Integracion con herramientas locales: disenado para llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generacion de consultas analiticas en DuckDB: un analista describe en ingles una pregunta de negocio y el modelo produce la consulta SQL lista para ejecutar contra el esquema DuckDB, aprovechando su tasa de ejecucion Pass@1 del 68,40% en tareas dificiles.
- Agentes de ingenieria de datos: el modelo puede integrarse en flujos que inspeccionan esquemas, generan SQL y validan resultados, dado que esta etiquetado para uso en agentes de data engineering con llama.cpp y Ollama.
- Asistentes de BI embebidos: permite traducir preguntas en lenguaje natural a SQL en herramientas de business intelligence que operan sobre DuckDB, reduciendo la dependencia de servicios en la nube.
- Automatizacion de informes sobre instantaneas de datos: con 1.000 instantaneas DuckDB en el conjunto de evaluacion, el modelo esta entrenado para consultas sobre estados concretos de bases de datos, util en pipelines de validacion y auditoria.
- Prototipado local de text-to-SQL: las cuantizaciones Q4_K_M (15,84 GB) y Q5_K_M (18,29 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo o servidores modestos para experimentar sin infraestructura cloud.
- Educacion y formacion en SQL: el modelo puede servir como tutor que traduce requisitos a consultas DuckDB y explica la construccion de consultas analiticas, aunque su idioma es solo ingles.
- Generacion de consultas en entornos de CI/CD de datos: la reduccion del 16,1% en tokens medios generados (201,3 frente a 239,9) abarata la latencia en pipelines automatizados que validan consultas.

## Benchmarks y rendimiento

Evaluacion en el conjunto PrismSQL-DuckDB-Hard (n = 500 tareas, 1.000 instantaneas DuckDB, evaluacion en BF16):

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismSQL-DuckDB-27B (BF16) | 68,40% (+12,60 pts) | 80,00% | 89,80% | 201,3 (-16,1%) |
| Qwen/Qwen3.8-27B (base sin afinar) | 55,80% | 67,60% | 83,60% | 239,9 |

Nota: las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M (15,84 GB de pesos), 18,3 GB para Q5_K_M (18,29 GB) y 20,9 GB para Q6_K (20,89 GB), mas la memoria adicional para el contexto y el estado de la KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores con contexto amplio; RTX 4090 (24 GB) puede alojar Q4_K_M y Q5_K_M con margen limitado.
- GPU de consumo: Q4_K_M cabe en GPUs de 24 GB (RTX 3090, RTX 4090); las cuantizaciones Q5_K_M y Q6_K requieren al menos 24 GB y quedan ajustadas, por lo que puede ser necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF; el modelo base en safetensors admite vLLM o TGI.
- Latencia y throughput estimados: no disponibles. El unico dato relacionado es la reduccion del 16,1% en tokens generados frente a la base, que sugiere menor latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Both-DB Exec Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-27B-GGUF | 27,3 mil millones | No disponible | 68,40% (BF16) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (base sin afinar) | 27 mil millones (aproximado) | No disponible | 55,80% | No disponible en la informacion | Hugging Face |
| Otros modelos text-to-SQL de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente a la base Qwen3.8-27B sin afinar, sobre la que PrismSQL-DuckDB-27B mejora 12,60 puntos en Pass@1, 12,40 puntos en Sample DB Exact y 6,20 puntos en tasa de SQL valido. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de SQL, puede producir consultas sintacticamente validas pero semanticamente incorrectas; la tasa de SQL valido del 89,80% implica que aproximadamente una de cada diez generaciones no es SQL valido.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el unico idioma soportado es el ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; conviene revisar las obligaciones de la licencia en produccion.
- Caveat de cuantizacion: los benchmarks se midieron en BF16; las cuantizaciones GGUF solo se validaron con pruebas basicas en llama-cli, por lo que el rendimiento real puede degradarse respecto a las cifras publicadas.
- Especializacion estrecha: el modelo esta orientado a DuckDB y SQL analitico; su utilidad fuera de ese dominio no esta evaluada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-27B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
