# flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismSQL-DuckDB-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB`, un ajuste fino de `google/gemma-4-26b-a4b-it` especializado en generacion de SQL analitico para DuckDB. Lo publica Flintglass Labs bajo licencia Apache-2.0 y esta pensado para ejecutarse en local con `llama.cpp`, Ollama y agentes de ingenieria de datos.

El modelo parte de una arquitectura Gemma 4 de tipo MoE con 26B parametros totales y aproximadamente 4B activos (de ahi la nomenclatura A4B), lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. El ajuste se realizo sobre el corpus `flintglass/PrismSQL-DuckDB-Hard-Corpus`, orientado a tareas de text-to-SQL sobre instantaneas reales de DuckDB.

Su relevancia actual radica en que ofrece una alternativa local y con licencia permisiva para generar consultas SQL analiticas complejas, un nicho donde la mayoria de modelos generalistas tienen un rendimiento limitado y donde el despliegue en la nube puede no ser viable por requisitos de privacidad o coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma 4, variante A4B) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de Google en su variante MoE `26B-A4B`, con 25.233.142.046 parametros totales segun los metadatos del Hub. La naturaleza MoE implica que solo una fraccion de los expertos se activa por token, lo que explica que el modelo pueda ejecutarse en hardware de consumo a pesar de su tamano total.

El ajuste se realizo sobre el dataset `flintglass/PrismSQL-DuckDB-Hard-Corpus`, un corpus de tareas text-to-SQL evaluadas contra instantaneas de DuckDB. La model card indica que la evaluacion se hizo sobre el modelo fusionado en BF16 con adaptadores LoRA, y que las cuantizaciones GGUF se probaron de forma basica con `llama-cli`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal del ajuste es la especializacion en SQL analitico para DuckDB, un dialecto con funciones y sintaxis propias (por ejemplo, soporte nativo para series temporales, listas y estructuras) que los modelos generalistas suelen manejar con errores frecuentes.

## Capacidades

- Generacion de consultas SQL para DuckDB, incluyendo SQL analitico complejo (agregaciones, window functions, CTEs, funciones especificas de DuckDB).
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Soporte de conversaciones multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion local mediante `llama.cpp` y Ollama.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de SQL analitico en local para DuckDB: el modelo puede traducir preguntas en lenguaje natural a consultas DuckDB ejecutables, lo que permite a equipos de datos trabajar con ficheros Parquet o bases locales sin enviar datos a la nube.
- Asistentes de ingenieria de datos integrados en notebooks: al ejecutarse con Ollama o `llama.cpp`, puede incrustarse en entornos como Jupyter para generar y refinar consultas sobre tablas cargadas en DuckDB.
- Pipelines ETL con generacion de transformaciones SQL: el modelo puede producir consultas de agregacion, join y ventana a partir de descripciones de negocio, reduciendo el tiempo de escritura manual en procesos de transformacion.
- Automatizacion de informes sobre instantaneas de bases de datos: con 26B parametros totales y ~4B activos, es viable ejecutarlo en una estacion de trabajo para generar consultas de reporting sobre snapshots historicos.
- Prototipado de agentes text-to-SQL: su compatibilidad con `llama.cpp` y Ollama permite montar agentes que iteran sobre esquemas y corrigen consultas fallidas sin depender de APIs externas.
- Evaluacion de esquemas y documentacion: el modelo puede generar consultas de exploracion (por ejemplo, `DESCRIBE`, `PRAGMA table_info` o consultas de perfilado) para documentar tablas de un almacen DuckDB.
- Formacion y benchmarking interno: al estar bajo Apache-2.0, puede usarse como referencia en comparativas internas de calidad text-to-SQL frente a modelos generalistas.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al modelo fusionado en BF16 (no a las cuantizaciones GGUF, que solo se probaron con `llama-cli`). La evaluacion se realizo sobre `PrismSQL-DuckDB-Hard` con `n = 500` tareas y 1.000 instantaneas de DuckDB:

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| `Gemma-4-26B-A4B-PrismSQL-DuckDB` (BF16) | 47,60% (+2,40 pts) | 67,60% | 63,60% | 232,3 (-1,1%) |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 45,20% | 62,20% | 60,20% | 235,0 |

El ajuste mejora la tasa de ejecucion correcta en +2,40 puntos y el porcentaje de SQL valido en +3,40 puntos, con una ligera reduccion del numero medio de tokens generados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para la cuantizacion Q4_K_M (15,64 GB de pesos) y unos 18-19 GB para Q5_K_M (17,82 GB), anadiendo overhead de contexto y KV cache.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para mayor contexto o mayor concurrencia. En GPUs de 16 GB (por ejemplo, RTX 4080 o A4000) solo cabria Q4_K_M con contexto reducido o descarga parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y, con limitaciones de contexto, en GPUs de 16-20 GB.
- Opciones de despliegue: `llama.cpp` (via `llama-cli` o servidor), Ollama, y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B activos, el throughput por token deberia ser sensiblemente superior al de un modelo denso de 26B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB-GGUF` | ~26B totales (MoE, ~4B activos) | no disponible | 47,60% Both-DB Exec Pass@1 en PrismSQL-DuckDB-Hard | Apache-2.0 | GGUF en Hugging Face |
| `google/gemma-4-26b-a4b-it` | ~26B totales (MoE) | no disponible | 45,20% Both-DB Exec Pass@1 en el mismo benchmark | Gemma (terminos propios) | Hugging Face |
| `flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB` (BF16) | ~26B totales (MoE) | no disponible | 47,60% Both-DB Exec Pass@1 | Apache-2.0 | Safetensors en Hugging Face |

No se dispone de comparativas con otros modelos especializados en text-to-SQL para DuckDB en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente en ingles; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- La evaluacion de las cuantizaciones GGUF es limitada: la model card indica que solo se hicieron pruebas basicas con `llama-cli`, por lo que la calidad real de Q4_K_M y Q5_K_M frente al BF16 no esta cuantificada.
- Existe riesgo de alucinacion en esquemas y nombres de columnas, especialmente en bases de datos con muchas tablas o con nomenclatura poco convencional; conviene validar las consultas generadas antes de ejecutarlas en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma tiene sus propios terminos de uso que deben revisarse por separado.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso con esquemas extensos o conversaciones largas.
- El modelo esta especializado en DuckDB; su rendimiento en otros dialectos SQL (PostgreSQL, MySQL, T-SQL) no esta documentado y probablemente sea inferior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y sin validacion comunitaria amplia.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB-GGUF
- Modelo base (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-DuckDB
- Dataset de entrenamiento/evaluacion: `flintglass/PrismSQL-DuckDB-Hard-Corpus`
- Modelo original de Google: `google/gemma-4-26b-a4b-it`
