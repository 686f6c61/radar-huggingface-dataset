# flintglass/PrismSQL-DuckDB-4B-GGUF

## Resumen

PrismSQL-DuckDB-4B-GGUF es la distribucion en formato GGUF del modelo PrismSQL-DuckDB-4B, desarrollado por Flintglass Labs. Se trata de un modelo de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) especializado en la generacion de SQL analitico para DuckDB, es decir, un modelo text-to-SQL afinado especificamente para el motor de bases de datos analiticas DuckDB. Su proposito es convertir instrucciones en lenguaje natural en consultas SQL validas y ejecutables sobre esquemas DuckDB, una tarea especialmente relevante en pipelines de ingenieria de datos y agentes de analitica.

El modelo parte de una base no afinada de la familia Qwen3.5-4B, segun la comparativa publicada en la model card, y ha sido afinado mediante LoRA sobre el corpus propietario PrismSQL-DuckDB-Hard-Corpus. La version GGUF esta pensada para inferencia local con llama.cpp, Ollama y herramientas compatibles, lo que facilita su despliegue en entornos de desarrollo y data-engineering sin depender de infraestructura GPU de gran escala.

La relevancia de esta ficha radica en que el modelo declara mejoras sustanciales frente a su base sin afinar en la tarea text-to-SQL para DuckDB (37,80 % frente a 14,40 % en ejecucion pass@1 sobre ambas bases de datos), manteniendo un tamano compacto de 4B y una licencia Apache-2.0 permisiva para uso comercial. No obstante, la informacion disponible es limitada: no se detallan la arquitectura interna, el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5-4B, segun comparativa de la model card) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. La model card indica que PrismSQL-DuckDB-4B-GGUF es una cuantizacion GGUF del modelo base flintglass/PrismSQL-DuckDB-4B, y la tabla de benchmarks compara dicho modelo con Qwen/Qwen3.5-4B (Untuned Base), lo que sugiere que el modelo original parte de una base de la familia Qwen3.5-4B. No se confirma explicitamente la arquitectura (transformer denso, MoE, hibrida, etc.), por lo que se indica como no disponible.

En cuanto al entrenamiento, la model card menciona que las metricas de evaluacion se midieron sobre el modelo BF16 fusionado con LoRA, lo que implica que el ajuste se realizo mediante LoRA sobre el corpus flintglass/PrismSQL-DuckDB-Hard-Corpus. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF se valido con pruebas de humo mediante llama-cli, segun la model card.

## Capacidades

- Generacion de SQL para DuckDB: el modelo esta especializado en convertir instrucciones en lenguaje natural en consultas SQL analiticas ejecutables sobre esquemas DuckDB.
- Text-to-SQL de una sola consulta: genera consultas SQL completas a partir de descripciones de tareas, con una tasa de SQL valido del 55,80 % en el benchmark declarado.
- Razonamiento sobre esquemas: la evaluacion "Both-DB Exec Pass@1" sugiere capacidad de generar consultas correctas sobre dos bases de datos distintas en el mismo entorno de evaluacion.
- Generacion de texto conversacional: la etiqueta "conversational" y el pipeline text-generation indican uso en dialogos multi-turno, aunque no se detalla su calidad fuera del dominio SQL.
- Compatibilidad con tool calling: no se documenta explicitamente; no disponible.
- Soporte de agentes y razonamiento multi-paso: no se documenta explicitamente; la model card menciona su uso en "data-engineering agents", pero sin detalles tecnicos.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Generacion de SQL analitico en produccion: el modelo traduce preguntas de negocio en consultas DuckDB ejecutables, adecuado por su ajuste especifico al dialecto y su tasa de SQL valido declarada del 55,80 %.
- Asistentes de analitica para data engineers: integrado en un IDE o notebook, permite escribir consultas DuckDB a partir de descripciones en lenguaje natural, reduciendo el tiempo de iteracion sobre esquemas complejos.
- Agentes de data-engineering: la model card lo situa explicitamente en este escenario; puede formar parte de pipelines que generan y validan consultas sobre snapshots DuckDB.
- Despliegue local sin GPU de datacenter: las cuantizaciones Q4_K_M (2,55 GB) y Q5_K_M (2,88 GB) permiten ejecutarlo en portatiles y estaciones de trabajo con llama.cpp u Ollama.
- Prototipado de pipelines text-to-SQL: util para equipos que evaluan la viabilidad de interfaces en lenguaje natural sobre DuckDB antes de invertir en modelos mayores.
- Educacion y formacion en SQL: puede usarse como generador de ejemplos de consultas DuckDB a partir de enunciados, con la cautela de validar siempre la salida.
- Automatizacion de informes analiticos: generacion de consultas para dashboards o extracciones periodicas sobre datos almacenados en DuckDB, con supervision humana en produccion.

## Benchmarks y rendimiento

La model card publica resultados sobre el benchmark PrismSQL-DuckDB-Hard (n = 500 tareas, 1.000 snapshots DuckDB, evaluacion en BF16):

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismSQL-DuckDB-4B (BF16) | 37,80 % (+23,40 pts) | 53,20 % | 55,80 % | 197,0 (+11,6 %) |
| Qwen/Qwen3.5-4B (Untuned Base) | 14,40 % | 23,20 % | 42,20 % | 176,6 |

Nota: las metricas se midieron sobre el modelo BF16 fusionado con LoRA; las cuantizaciones GGUF solo se probaron con llama-cli y no se reportan resultados de benchmarks para ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB para Q4_K_M, 2,9 GB para Q5_K_M y 4,2 GB para Q8_0, mas el overhead de contexto y del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para Q4_K_M o Q5_K_M; para Q8_0 se recomienda 8 GB o mas. En datacenter, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores; tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF; la model card menciona endpoints_compatible en los tags.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-4B-GGUF | ~4,2 B | no disponible | 37,80 % Both-DB Exec Pass@1; 55,80 % SQL valido | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (Untuned Base) | ~4 B | no disponible | 14,40 % Both-DB Exec Pass@1; 42,20 % SQL valido | no disponible en esta ficha | Hugging Face |
| Otros modelos text-to-SQL de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion proporcionada es frente a Qwen/Qwen3.5-4B sin afinar. No se dispone de datos de otros modelos especializados en text-to-SQL para DuckDB en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar entrenado solo en ingles, puede rendir peor en otros idiomas.
- Riesgo de alucinacion: la tasa de SQL valido del 55,80 % implica que una parte significativa de las consultas generadas no es valida; ademas, una consulta valida puede ser semanticamente incorrecta, por lo que se recomienda validacion y ejecucion supervisada.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles y no se especifica la longitud de contexto; el rendimiento en esquemas muy grandes o consultas multi-turno largas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion; conviene revisar las condiciones del modelo base Qwen3.5-4B si se redistribuye.
- Caveats para produccion: las metricas se midieron en BF16 sobre el modelo fusionado con LoRA; las cuantizaciones GGUF solo se probaron con llama-cli, por lo que el rendimiento real en produccion con cuantizacion puede diferir. No se documentan latencia, throughput ni comportamiento en entornos concurrentes.
- Especializacion estrecha: el modelo esta orientado a DuckDB y SQL analitico; su utilidad fuera de ese dominio no esta avalada por benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQL-DuckDB-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-DuckDB-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo de referencia comparado: https://huggingface.co/Qwen/Qwen3.5-4B
