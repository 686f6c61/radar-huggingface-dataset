# flintglass/PrismSQLite-27B

## Resumen

PrismSQLite-27B es un adaptador LoRA (PEFT) publicado por el usuario flintglass que convierte el modelo denso Qwen/Qwen3.8-27B en un especialista en sistemas de bases de datos SQLite 3.40+. El adaptador se ha entrenado sobre el corpus sintetico flintglass/PrismSQLite-Hard-Corpus, en el que cada consulta y cada script DDL/DML/trigger se ha ejecutado en vivo contra una base de datos visible y otra oculta y adversarial.

El objetivo es resolver un problema muy concreto: la baja fiabilidad de los LLM genericos al escribir SQL dialectal de SQLite (FTS5, JSON1, funciones ventana, CTEs recursivas, tablas STRICT, UPSERT ... RETURNING y triggers) cuando el codigo debe ejecutarse sin errores. El modelo mejora el Pass@1 en la suite hard_test de 67,20% a 80,20% (+13,00 puntos) y reduce la longitud media de salida un 25,8%, segun los datos reportados en su model card.

Es relevante ahora porque demuestra un patron de especializacion de bajo coste (un adaptador de 0,7 GB sobre un modelo de 27.000 millones de parametros) con verificacion por ejecucion dual, y porque el autor publica el adaptador y un GGUF Q4_K_M independiente (15,59 GB) bajo licencia Apache-2.0. La ficha se basa en la informacion publicada del autor; el repositorio no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso (base: Qwen/Qwen3.8-27B) |
| Parametros totales | 27B (modelo base); tamano del repositorio del adaptador: 0,7 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en safetensors (PEFT); GGUF Q4_K_M publicado en repositorio separado (15,59 GB) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT / safetensors; GGUF Q4_K_M en flintglass/PrismSQLite-27B-GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3.8-27B (transformer denso de 27.000 millones de parametros), sobre el que se aplica un adaptador LoRA. El adaptador se ha entrenado exclusivamente con el dataset sintetico flintglass/PrismSQLite-Hard-Corpus, generado con google/gemma-4-26b-a4b-it (Apache-2.0). La seleccion de checkpoint se realizo estrictamente sobre el conjunto de validacion (best_epoch=1), y no se mencionan fases de RLHF ni DPO.

La innovacion tecnica principal es el metodo de verificacion del corpus y de la evaluacion: cada consulta, DDL, DML y trigger se ejecuta en vivo contra dos bases de datos SQLite 3.40+ aisladas, una visible y otra oculta y adversarial, con PRAGMA foreign_keys = ON. Se cubren FTS5, JSON1, funciones ventana, CTEs recursivas, tablas STRICT, UPSERT ... RETURNING y triggers. La suite hard_test reportada tiene n=500 y mide el porcentaje de ejecuciones validas en el par visible/oculto junto con la higiene del formato de salida.

## Capacidades

- Generacion de SQL dialectal de SQLite 3.40+: FTS5, JSON1, funciones ventana, CTEs recursivas, tablas STRICT, UPSERT ... RETURNING y triggers.
- Generacion de DDL, DML y scripts de triggers verificados por ejecucion.
- Razonamiento sobre esquemas de bases de datos y relaciones entre tablas (pistas inferidas del modo de evaluacion de la model card).
- Higiene de salida: la model card reporta un 100,0% en la metrica Hygiene, tanto en el modelo base como en el adaptado.
- Reduccion de verbosidad: 335,8 tokens de media frente a 452,8 del base.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Migracion a SQLite en aplicaciones de escritorio o moviles: el modelo genera DDL compatible con STRICT tables y triggers con PRAGMA foreign_keys = ON, y la validacion por ejecucion contra una base oculta reduce el riesgo de que el script falle en datos reales.
- Consultas analiticas con funciones ventana y CTEs recursivas: para informes sobre ficheros .sqlite locales donde no hay acceso a un motor de servidor; el Pass@1 reportado de 80,2% en el par visible/oculto es el dato a comparar con el base (67,2%).
- Integracion de busqueda de texto completo con FTS5: creacion de tablas virtuales, tokenizacion, rankings y triggers de sincronizacion, tareas donde el dialecto especifico de SQLite provoca errores frecuentes en modelos genericos.
- Automatizacion de informes con JSON1: extraccion y agregacion de documentos JSON almacenados en columnas de texto mediante json_extract, json_each y funciones de agregacion SQL.
- Generacion asistida de triggers y UPSERT ... RETURNING en pipelines de sincronizacion: el modelo emite scripts mas cortos (335,8 tokens frente a 452,8), lo que abarata la inferencia en lotes grandes de generacion de codigo SQL.
- Evaluacion interna de pipelines de texto a SQL: uso del adaptador como modelo de referencia especializado frente al que comparar modelos generalistas en una suite con verificacion por ejecucion dual visible/oculta.
- Prototipado rapido de esquemas y vistas en herramientas de analisis local: el adaptador se aplica sobre un base de 27B ya desplegado, sin necesidad de servir un segundo modelo completo, y existe un GGUF Q4_K_M para entornos con llama.cpp u Ollama.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre la suite hard_test (n=500), con ejecucion en SQLite 3.40+ contra base visible y base oculta:

| Modelo | All-SQLite Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismSQLite-27B (27B denso) | 80,20% | 100,0% | 81,8% | 80,2% | 335,8 |
| Qwen/Qwen3.8-27B (base identico) | 67,20% | 100,0% | 68,0% | 67,2% | 452,8 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 67,00% | 100,0% | 67,6% | 67,0% | 452,4 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 57,80% | 100,0% | 58,6% | 57,8% | 568,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 52,20% | 100,0% | 52,4% | 52,2% | 699,3 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 51,20% | 100,0% | 51,6% | 51,2% | 612,0 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 48,40% | 100,0% | 49,2% | 48,4% | 642,9 |

Resumen del cambio frente al base: +13,00 puntos de Pass@1, reduccion del 25,8% en tokens medios de salida y checkpoint seleccionado con criterio estricto de validacion (best_epoch=1). No hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia derivada del paquete entregado, el GGUF Q4_K_M ocupa 15,59 GB, por lo que ese artefacto necesita al menos unos 16 GB de memoria de pesos mas la cache KV; el adaptador PEFT (0,7 GB) se suma a la huella del base de 27B.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Ajuste en GPU de consumo: no confirmado por el autor; el Q4_K_M de 15,59 GB queda por encima de los 12 GB de una RTX 3060 12GB y entra, en principio, en tarjetas de 24 GB (RTX 3090, RTX 4090) y en GPUs de centro de datos con 40 GB o mas. Se trata de una estimacion propia basada en el tamano del fichero, no de un dato declarado.
- Opciones de despliegue: llama.cpp y Ollama mediante flintglass/PrismSQLite-27B-GGUF; el adaptador PEFT se sirve aplicado sobre el modelo base con bibliotecas que lo soporten, aunque el autor no detalla el runtime usado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en hard_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismSQLite-27B | 27B denso (adaptador LoRA) | No disponible | 80,20% | Apache-2.0 | HF (adaptador) + GGUF Q4_K_M |
| Qwen/Qwen3.8-27B | 27B denso | No disponible | 67,20% | No disponible en la ficha | HF (base) |
| Gemma-4-31B-IT | 31B | No disponible | 57,80% | No disponible en la ficha | HF |
| GPT-OSS-120B | No disponible | No disponible | 52,20% | No disponible en la ficha | HF |
| Qwen3.6-35B-A3B | 35B totales (MoE, 3B activos segun el nombre) | No disponible | 51,20% | No disponible en la ficha | HF |
| DeepSeek-V3.2 | No disponible | No disponible | 48,40% | No disponible en la ficha | HF |

Los resultados anteriores proceden de la evaluacion del propio autor, con la misma suite hard_test (n=500) y la misma verificacion por ejecucion dual; no se han contrastado de forma independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El entrenamiento proviene de un corpus sintetico generado con google/gemma-4-26b-a4b-it, por lo que puede heredar sesgos de ese generador.
- Riesgo de alucinacion: aunque las tareas del corpus se verifican por ejecucion, el codigo SQL generado en produccion debe ejecutarse igualmente en un entorno de pruebas antes de desplegarse; un 80,2% de Pass@1 implica que aproximadamente una de cada cinco tareas no supera la verificacion en el par visible/oculto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran en la model card; el aviso de la documentacion indica que las tareas son autocontenidas en memoria y no incluyen adjuntos en disco ni extensiones C cargables, por lo que el modelo no ha sido evaluado frente a esas variantes.
- Restricciones de licencia: el adaptador se publica como Apache-2.0 y el autor declara que el entrenamiento uso unicamente datos generados con un modelo Apache-2.0. No obstante, las condiciones de la licencia del modelo base Qwen/Qwen3.8-27B no se detallan en la informacion disponible y deben verificarse en su propia model card antes de uso comercial.
- Caveats de produccion: repositorio con 0 descargas y 0 likes y apenas 32 segundos entre creacion y ultima actualizacion; el autor no publica la longitud de contexto, los idiomas ni las especificaciones de entrenamiento del modelo base. Los resultados son autoevaluados y la evaluacion no emplea extensiones C ni ficheros en disco, lo que limita su traslado a esquemas reales complejos.

## Enlaces

- Modelo (adaptador PEFT): https://huggingface.co/flintglass/PrismSQLite-27B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismSQLite-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLite-Hard-Corpus
- Generador del corpus sintetico: google/gemma-4-26b-a4b-it (referenciado en la model card)
- Paper, blog, demo o repositorio de codigo: no disponibles en la informacion proporcionada.
