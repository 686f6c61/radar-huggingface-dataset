# flintglass/GPT-OSS-20B-PrismSQL-DuckDB-GGUF

## Resumen

`GPT-OSS-20B-PrismSQL-DuckDB-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/GPT-OSS-20B-PrismSQL-DuckDB`, un ajuste fino de `openai/gpt-oss-20b` especializado en generacion de SQL analitico sobre DuckDB. Lo publica el usuario de Hugging Face flintglass (Flintglass Labs) bajo licencia Apache-2.0 y esta pensado para ejecutarse en local con llama.cpp, Ollama y agentes de ingenieria de datos.

El modelo parte de una base de 20.914.757.184 parametros (aproximadamente 20,9 mil millones) y se ha entrenado sobre el dataset `flintglass/PrismSQL-DuckDB-Hard-Corpus`. El ajuste mejora de forma sustancial el rendimiento del modelo base en tareas de text-to-SQL sobre DuckDB: segun la model card, pasa de un 51,60% a un 65,60% en la metrica Both-DB Exec Pass@1 y reduce el numero medio de tokens generados en un 25,6%.

Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable en hardware de consumo para generar consultas SQL analiticas complejas, un caso de uso muy demandado en pipelines de datos y agentes que interactuan con bases de datos DuckDB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GPT-OSS-20B; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (14,72 GB), Q5_K_M (15,73 GB), Q8_0 (20,73 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `openai/gpt-oss-20b` (tipo de transformer, atencion, etc.), por lo que este dato debe considerarse no disponible en esta ficha. Lo que si se conoce es que el modelo parte de un checkpoint de aproximadamente 20,9 mil millones de parametros y ha sido ajustado mediante LoRA sobre el dataset `flintglass/PrismSQL-DuckDB-Hard-Corpus`, segun se desprende de la nota de evaluacion de la model card, que menciona que las metricas se midieron sobre el modelo fusionado en BF16 / LoRA.

El proceso de cuantizacion produce tres variantes GGUF (Q4_K_M, Q5_K_M y Q8_0) verificadas con `llama-cli`. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que las cuantizaciones GGUF se probaron con smoke tests en `llama-cli`, mientras que las metricas de benchmark corresponden al modelo BF16 fusionado.

## Capacidades

- Generacion de texto y, en particular, generacion de SQL analitico para DuckDB (text-to-SQL).
- Generacion de consultas SQL validas y ejecutables sobre esquemas de DuckDB, con enfasis en tareas consideradas "hard" (corpus `PrismSQL-DuckDB-Hard`).
- Capacidad conversacional (tag `conversational` en los metadatos del Hub).
- Integracion con herramientas locales: llama.cpp, Ollama y endpoints compatibles.
- Uso previsto en agentes de ingenieria de datos y pipelines de generacion de SQL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun el campo `language`.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de SQL analitico en local para DuckDB: el modelo puede recibir un esquema y una pregunta en lenguaje natural y devolver una consulta SQL ejecutable, lo que permite construir asistentes de datos que no dependen de APIs externas y que se ejecutan con llama.cpp u Ollama.
- Agentes de ingenieria de datos: integrado en un agente que inspecciona tablas de DuckDB y genera consultas de agregacion, ventanas o joins complejos para tareas de ETL y analitica exploratoria.
- Asistente de BI embebido: en una aplicacion de analitica que traduce preguntas de negocio a SQL sobre ficheros Parquet o bases DuckDB locales, aprovechando la licencia Apache-2.0 para uso comercial.
- Generacion de consultas en pipelines CI/CD de datos: validar o autogenerar consultas SQL en tests de transformacion, con la ventaja de que el modelo se ejecuta en la propia infraestructura sin enviar esquemas a terceros.
- Prototipado de chatbots de datos: el tag `conversational` y el formato GGUF permiten desplegar un asistente conversacional que responde preguntas sobre un dataset DuckDB en entornos de desarrollo.
- Evaluacion y benchmarking de text-to-SQL: el modelo y su corpus asociado (`PrismSQL-DuckDB-Hard-Corpus`) sirven como referencia para comparar estrategias de generacion de SQL en DuckDB.
- Despliegue en entornos con requisitos de privacidad: al ser un modelo local con pesos GGUF, encaja en escenarios donde los esquemas y datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados sobre `PrismSQL-DuckDB-Hard` (n = 500 tareas / 1.000 snapshots de DuckDB, evaluacion en BF16):

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| **GPT-OSS-20B-PrismSQL-DuckDB (BF16)** | **65,60%** (+14,00 pts) | **77,40%** | **89,40%** | **196,1** (-25,6%) |
| openai/gpt-oss-20b (base sin ajustar) | 51,60% | 62,20% | 75,40% | 263,6 |

Nota: las metricas se midieron sobre el modelo BF16 / LoRA fusionado; las cuantizaciones GGUF solo se verificaron con smoke tests en `llama-cli`, por lo que no hay datos de benchmark especificos para Q4_K_M, Q5_K_M o Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,7 GB para Q4_K_M, 15,7 GB para Q5_K_M y 20,7 GB para Q8_0, segun los tamanos de fichero indicados en la model card (mas overhead de contexto y KV cache).
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, encaja en GPUs con 24 GB o mas (por ejemplo, RTX 4090, A10, L4) para las cuantizaciones Q4_K_M y Q5_K_M, y en GPUs de 24 GB o superiores para Q8_0.
- Cabe en consumer GPU: Q4_K_M y Q5_K_M caben en GPUs de 16-24 GB; Q8_0 requiere al menos 24 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama y endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Both-DB Exec Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismSQL-DuckDB-GGUF (este modelo) | ~20,9 B | no disponible | 65,60% (BF16) | Apache-2.0 | GGUF en Hugging Face |
| openai/gpt-oss-20b (base sin ajustar) | ~20,9 B | no disponible | 51,60% | no disponible en la informacion | checkpoint base |
| Otros modelos text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion proporcionada es frente al modelo base `openai/gpt-oss-20b`, sobre el que el ajuste mejora +14,00 puntos en Both-DB Exec Pass@1, +15,20 puntos en Sample DB Exact y +14,00 puntos en Valid SQL Rate, con una reduccion del 25,6% en tokens medios generados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo de generacion de SQL, puede producir consultas sintacticamente validas pero semanticamente incorrectas; la metrica Valid SQL Rate del 89,40% implica que aproximadamente un 10,6% de las salidas no son SQL valido en el conjunto de evaluacion.
- Limitaciones de idioma: el modelo solo declara soporte de ingles (`language: en`), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto: no disponible; debe verificarse antes de usarlo con esquemas muy grandes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` del que deriva.
- Caveat de produccion: las metricas de benchmark corresponden al modelo BF16 fusionado, no a las cuantizaciones GGUF, que solo se probaron con smoke tests; el rendimiento real de Q4_K_M, Q5_K_M y Q8_0 puede diferir.
- El modelo esta especializado en DuckDB y SQL analitico; su uso fuera de ese dominio no esta validado por los datos disponibles.
- El repositorio tiene un tamano de 55,0 GB y, en el momento de la consulta, registra 0 descargas y 0 likes, por lo que no hay evidencia de adopcion ni de validacion comunitaria.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-DuckDB-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL-DuckDB
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo base original (referenciado en la model card): `openai/gpt-oss-20b` (sin URL directa en la informacion proporcionada)
