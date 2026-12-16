# flintglass/Gemma-4-26B-A4B-PrismJSONSchema-GGUF

## Resumen

`Gemma-4-26B-A4B-PrismJSONSchema-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismJSONSchema`, un ajuste fino de Gemma 4 (26B parametros totales, 4B activos, arquitectura MoE) especializado en generar salidas JSON conformes a JSON Schema (structured outputs). Lo publica el usuario `flintglass` bajo licencia Apache-2.0 y esta pensado para su uso con `llama.cpp` y `ollama`.

El modelo resuelve el problema de la generacion de JSON estrictamente valido frente a esquemas complejos (Draft-2020-12), un requisito habitual en pipelines de agentes, function calling y extraccion de datos estructurados. Segun la model card, alcanza un 75,00 % de Pass@1 en el corpus `PrismJSONSchema-Hard-Corpus` (12 tareas Draft-2020-12), lo que supone +16,40 puntos respecto al modelo base, con un 88,80 % de esquemas validos.

La relevancia practica reside en que ofrece un modelo MoE de 26B con solo 4B parametros activos, cuantizado a Q4_K_M (15,64 GB) y Q5_K_M (17,82 GB), lo que permite desplegarlo en hardware de consumo de gama alta manteniendo un rendimiento de inferencia propio de un modelo mucho menor. El repo GGUF ocupa 35,9 GB y los pesos completos reportados por el Hub son 25.233.142.046 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Gemma 4; detalles internos de capas no disponibles |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun el sufijo A4B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y ollama) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de tipo MoE con 25,2B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Sobre ese modelo se aplica un ajuste fino (fine-tuning) orientado a structured outputs, entrenado presumiblemente con el dataset `flintglass/PrismJSONSchema-Hard-Corpus`, un corpus de tareas de generacion de JSON conforme a JSON Schema Draft-2020-12. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal del ajuste es la mejora en la conformidad con esquemas JSON complejos: el modelo reporta 75,00 % de Pass@1 en el conjunto de 12 tareas Draft-2020-12, frente a un modelo base que se situa 16,40 puntos por debajo, y un 88,80 % de esquemas validos. Esta version GGUF es una cuantizacion del checkpoint original en safetensors, pensada para inferencia local con llama.cpp/ollama; no se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con foco en salidas estructuradas.
- Generacion de JSON valido conforme a JSON Schema (Draft-2020-12), incluyendo esquemas complejos y anidados.
- Structured outputs y function calling implicitos: al estar especializado en JSON Schema, encaja en pipelines que requieren respuestas parseables.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 (no cuantificados en la model card).
- Capacidad conversacional (tag `conversational` en el Hub).
- Uso como modelo de extraccion de datos y rellenado de formularios estructurados.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Soporte multilingue limitado al ingles segun el campo `language: en`.

## Casos de uso

- Extraccion de datos estructurados de texto libre: el modelo convierte resenas, correos o articulos en JSON conforme a un esquema predefinido, aprovechando su entrenamiento especifico en JSON Schema Draft-2020-12 y su 88,80 % de esquemas validos.
- Function calling en agentes: al generar argumentos de herramientas como JSON valido, se integra en frameworks de agentes que requieren respuestas parseables sin post-procesado fragil.
- Rellenado de formularios y APIs: generacion de payloads JSON para llamadas a APIs REST a partir de lenguaje natural, reduciendo errores de sintaxis en produccion.
- Pipelines de ETL y normalizacion: conversion de documentos heterogeneos en registros estructurados para bases de datos o almacenes de datos, con validacion automatica contra el esquema.
- Despliegue local en estaciones de trabajo: al ser un MoE de 4B activos cuantizado a Q4_K_M (15,64 GB), puede ejecutarse en una GPU de consumo de 24 GB (RTX 4090) con llama.cpp u ollama, sin depender de la nube.
- Generacion de configuraciones y manifiestos: produccion de ficheros JSON de configuracion (Kubernetes, CI/CD, esquemas de validacion) conformes a un esquema dado.
- Evaluacion y benchmarking de structured outputs: util como referencia para comparar tecnicas de constrained decoding frente a modelos base en tareas de JSON Schema.

## Benchmarks y rendimiento

| Benchmark | Resultado | Comparacion |
|---|---|---|
| PrismJSONSchema-Hard-Corpus (All-12 Draft-2020-12, Exec Pass@1) | 75,00 % | +16,40 pts vs modelo base |
| PrismJSONSchema-Hard-Corpus (Valid Schema) | 88,80 % | no disponible vs base |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con Q4_K_M (15,64 GB de pesos) y ~18-19 GB con Q5_K_M (17,82 GB), mas overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40/80 GB o H100 para mayor contexto y throughput; RTX 3090 (24 GB) tambien viable con Q4_K_M.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 3090, RTX 4090) con Q4_K_M; en GPUs de 16 GB no cabe en Q4_K_M completo (requiere offload a CPU o cuantizaciones menores no publicadas).
- Opciones de despliegue: llama.cpp, ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismJSONSchema-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF (por ejemplo, servidores basados en llama.cpp). No se menciona soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~4B activos, el throughput esperado es superior al de un modelo denso de 26B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en JSON Schema | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismJSONSchema-GGUF | 25,2B totales / ~4B activos | no disponible | 75,00 % Pass@1 / 88,80 % valid schema | Apache-2.0 | GGUF en Hugging Face |
| Gemma-4-26B-A4B-PrismJSONSchema (base del ajuste) | 25,2B / ~4B activos | no disponible | 58,60 % Pass@1 (inferido de +16,40 pts) | Apache-2.0 | safetensors en Hugging Face |
| Modelos genericos de structured outputs | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base del ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4 y entrenarse en ingles, hereda los sesgos del modelo base.
- Riesgo de alucinacion: el ajuste mejora la conformidad con el esquema, pero no garantiza que los valores generados sean factualmente correctos; un JSON valido puede contener datos inventados.
- Limitaciones de contexto o idioma: solo ingles (`language: en`); la longitud de contexto no esta documentada, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones de la licencia del modelo base Gemma 4 si el ajuste hereda obligaciones adicionales.
- Caveats para produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria; la model card no detalla el proceso de cuantizacion ni la perdida de precision respecto al modelo en safetensors; el autor es un usuario individual (`flintglass`) y no un laboratorio establecido.
- La cuantizacion GGUF puede degradar ligeramente la tasa de esquemas validos frente al checkpoint original; no se aportan metricas post-cuantizacion.
- El modelo esta orientado a JSON y puede comportarse peor en tareas generativas abiertas que el modelo base sin ajustar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJSONSchema-GGUF
- Modelo base (safetensors): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJSONSchema
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Perfil del autor: https://huggingface.co/flintglass
