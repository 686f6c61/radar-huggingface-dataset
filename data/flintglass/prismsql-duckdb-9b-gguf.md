# flintglass/PrismSQL-DuckDB-9B-GGUF

## Resumen

PrismSQL-DuckDB-9B-GGUF es la version cuantizada en formato GGUF de PrismSQL-DuckDB-9B, un modelo de lenguaje especializado en generacion de SQL analitico para DuckDB, desarrollado por Flintglass Labs. El modelo parte de una base Qwen3.5-9B afinada mediante LoRA sobre el corpus propio PrismSQL-DuckDB-Hard-Corpus, orientado a tareas de text-to-SQL sobre esquemas analiticos con multiples instantaneas de base de datos. Su proposito es resolver la traduccion de lenguaje natural a consultas DuckDB correctas y ejecutables en entornos de ingenieria de datos, donde la sintaxis analitica (funciones de ventana, agregaciones complejas, CTEs) difiere notablemente del SQL transaccional.

La relevancia de esta publicacion radica en que ofrece los pesos ya convertidos a GGUF para su ejecucion local con llama.cpp y Ollama, lo que permite desplegar un modelo de 8.953.803.264 parametros en hardware de consumo sin depender de infraestructura en la nube. El autor reporta una mejora de 10,20 puntos en la tasa de ejecucion Pass@1 sobre el modelo base sin afinar en su benchmark interno, ademas de una reduccion del 20% en tokens generados.

La licencia Apache-2.0 facilita su integracion en productos comerciales. No obstante, la informacion publicada es limitada: no se detallan la composicion exacta del dataset, el numero de tokens de entrenamiento ni resultados en benchmarks estandar como MMLU o HumanEval, y el modelo esta declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-9B, no detallada en la model card) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo base PrismSQL-DuckDB-9B es un transformer decoder-only de aproximadamente 8,95 mil millones de parametros construido sobre Qwen3.5-9B. El ajuste se realizo mediante LoRA sobre el corpus PrismSQL-DuckDB-Hard-Corpus, un dataset propio de Flintglass Labs orientado a tareas de generacion de SQL analitico para DuckDB. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; unicamente indica el uso de LoRA y la posterior fusion de los adaptadores en el modelo BF16 evaluado.

La innovacion principal es la especializacion en el dialecto DuckDB y en escenarios con multiples instantaneas de base de datos (el benchmark emplea 1.000 snapshots DuckDB sobre 500 tareas), lo que exige al modelo razonar sobre esquemas cambiantes y no solo sobre una unica definicion de tablas. La version GGUF se genera a partir del modelo fusionado y se valida con pruebas de humo mediante `llama-cli`, segun el autor.

## Capacidades

- Generacion de SQL para DuckDB: consultas analiticas con agregaciones, funciones de ventana, CTEs y subconsultas.
- Text-to-SQL a partir de descripciones en lenguaje natural e informacion de esquema.
- Razonamiento sobre esquemas con multiples instantaneas de base de datos (variaciones de tablas y columnas entre snapshots).
- Generacion de texto conversacional segun el pipeline declarado (text-generation, conversational).
- Formato GGUF compatible con llama.cpp y Ollama, lo que habilita inferencia local.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el benchmark evalua ejecucion directa de consultas.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistentes de analitica en herramientas de BI: el modelo traduce preguntas de negocio en consultas DuckDB ejecutables, lo que permite a analistas sin dominio de SQL obtener resultados sobre datos locales en formato Parquet o DuckDB.
- Ingenieria de datos en pipelines locales: integrado en scripts de Python o dbt-duckdb para generar transformaciones SQL a partir de especificaciones en lenguaje natural, reduciendo el trabajo manual de escritura de consultas analiticas.
- Validacion y correccion de consultas: dado un esquema y una consulta fallida, el modelo puede proponer una version corregida, aprovechando su entrenamiento sobre snapshots con esquemas variables.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M (5,29 GB) y Q5_K_M (6,05 GB) permiten ejecutar el modelo en portatiles con 8-16 GB de RAM mediante Ollama o llama.cpp.
- Prototipado de agentes de datos: servir como componente de generacion SQL dentro de un agente que consulta DuckDB en local, con la ventaja de no enviar datos sensibles a APIs externas.
- Educacion y formacion en SQL analitico: generar ejemplos de consultas DuckDB con funciones de ventana y CTEs para materiales docentes o entornos de practica.
- Automatizacion de informes ad hoc: generar consultas de agregacion sobre ficheros Parquet o bases DuckDB para producir metricas recurrentes sin intervencion manual.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark interno PrismSQL-DuckDB-Hard (n = 500 tareas, 1.000 snapshots DuckDB, evaluacion en BF16):

| Modelo | Both-DB Exec Pass@1 | Sample DB Exact | Valid SQL Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismSQL-DuckDB-9B (BF16) | 37,80% (+10,20 pts) | 60,20% | 53,20% | 198,1 (-20,0%) |
| Qwen/Qwen3.5-9B (base sin afinar) | 27,60% | 40,40% | 50,40% | 247,5 |

Nota: las metricas se midieron sobre el modelo BF16 fusionado; las cuantizaciones GGUF solo se validaron con pruebas de humo en `llama-cli`, por lo que no hay datos publicados de rendimiento para las versiones cuantizadas. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, BIRD, Spider) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (pesos mas overhead de contexto, aproximada):
  - Q4_K_M: 5,29 GB de pesos; ~6-7 GB en total.
  - Q5_K_M: 6,05 GB de pesos; ~7-8 GB en total.
  - Q8_0: 8,87 GB de pesos; ~10 GB en total.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090 pueden alojar las cuantizaciones Q4_K_M y Q5_K_M en VRAM; Q8_0 requiere al menos 10-12 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M (con contexto moderado) y 12 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; para esos motores habria que usar el modelo base en BF16/safetensors.
- Latencia y throughput: no disponibles. El autor solo indica que las cuantizaciones se probaron con `llama-cli` sin publicar metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-DuckDB-9B-GGUF | ~8,95 B | no disponible | Text-to-SQL para DuckDB | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | Modelo generalista base | no disponible en esta ficha | HF |
| Modelos text-to-SQL especializados (p. ej. variantes de CodeLlama o Qwen-Coder afinadas) | variable | variable | SQL generico (dialectos transaccionales) | variable | variable |

La comparacion directa con alternativas especializadas en DuckDB no esta disponible en la informacion proporcionada. El unico punto de referencia publicado es Qwen3.5-9B sin afinar, sobre el que PrismSQL mejora 10,20 puntos en Pass@1 y reduce un 20% los tokens generados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinacion: la tasa de SQL valido es del 53,20% y el Pass@1 de ejecucion del 37,80%, lo que implica que una proporcion significativa de consultas generadas puede ser invalida o no ejecutable; se requiere validacion y ejecucion supervisada en produccion.
- Limitaciones de idioma: solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado.
- Limitaciones de contexto: la longitud de contexto no se especifica; no se recomienda asumir ventanas largas sin verificacion empirica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B del que deriva.
- Caveat de cuantizacion: las metricas publicadas corresponden al modelo BF16; no hay datos de degradacion para Q4_K_M, Q5_K_M ni Q8_0.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el dataset de entrenamiento es propio y no auditado de forma independiente.
- Fecha de creacion del repositorio: 2026-12-14, segun los metadatos del Hub.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-DuckDB-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-DuckDB-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-DuckDB-Hard-Corpus
- Modelo de referencia Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
