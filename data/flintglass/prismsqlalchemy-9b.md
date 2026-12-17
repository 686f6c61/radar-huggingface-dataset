# flintglass/PrismSQLAlchemy-9B

## Resumen

PrismSQLAlchemy-9B es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es generar consultas ORM de SQLAlchemy 2.0 modernas, evitando la API obsoleta de la version 1.x (`session.query()`) y los bypass mediante `text()` con SQL crudo. El adaptador se entrena exclusivamente con el corpus sintetico PrismSQLAlchemy-Hard-Corpus, verificado mediante ejecucion dual contra bases de datos.

El modelo resulta relevante porque aborda una tarea muy concreta del desarrollo backend en Python (consultas ORM correctas y actualizadas) con una mejora medida de 65,60 puntos porcentuales sobre el modelo base en su propio benchmark de ejecucion (80,20 % frente a 14,60 % de Pass@1 en Both-DB SA2). Al ser un adaptador LoRA sobre un modelo de 9B, el coste de despliegue es bajo y la licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador (`adapter_model.safetensors`), no el modelo completo. Para inferencia local independiente se ofrece una version GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base de 9B; el adaptador LoRA es un subconjunto de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (flintglass/PrismSQLAlchemy-9B-GGUF); tipos concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (Low-Rank Adaptation) en formato PEFT sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parametros. El entrenamiento es SFT (supervised fine-tuning) exclusivamente sobre el dataset sintetico flintglass/PrismSQLAlchemy-Hard-Corpus, que contiene consultas ORM de SQLAlchemy 2.0 verificadas por ejecucion dual contra bases de datos, distribuidas en 14 dominios de entrenamiento.

El corpus se genero con un pipeline oraculo de ejecucion dual basado en dos modelos (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. Los splits de entrenamiento, validacion y test usan dominios backend estrictamente disjuntos. El checkpoint seleccionado (Epoca 2) se eligio unicamente sobre `validation.jsonl` (300 tareas), con un mejor Pass@1 Both-DB SA2 del 82,00 %. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de consultas ORM de SQLAlchemy 2.0 modernas, rechazando la API obsoleta 1.x (`session.query()`) y los bypass con `text()`.
- Generacion de codigo Python orientado a backend, con enfasis en ORM y acceso a datos.
- Capacidad de seguir instrucciones conversacionales (pipeline `text-generation`, tag `conversational`).
- Integracion con frameworks backend como FastAPI (segun los tags del repositorio).
- Razonamiento sobre esquemas de bases de datos y consultas verificables por ejecucion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion automatica de consultas ORM en proyectos Python: el modelo produce codigo SQLAlchemy 2.0 ejecutable y verificado, adecuado para asistentes de codigo integrados en IDE que sugieren consultas correctas sin API obsoleta.
- Migracion de codigo SQLAlchemy 1.x a 2.x: dado que el modelo rechaza explicitamente `session.query()` y `text()`, puede emplearse para reescribir consultas heredadas al estilo moderno con `select()` y sesiones tipadas.
- Asistencia en desarrollo de APIs con FastAPI: los tags del modelo incluyen FastAPI y backend, por lo que encaja en pipelines que generan endpoints con acceso a datos ORM.
- Generacion de tests de integracion de base de datos: el modelo puede producir consultas y codigo de verificacion ejecutable contra esquemas concretos.
- Automatizacion de tareas de backend en CI/CD: al generar codigo verificable por ejecucion, puede integrarse en flujos que validan consultas generadas antes de fusionar cambios.
- Formacion y documentacion tecnica: util para generar ejemplos de consultas SQLAlchemy 2.0 correctas en guias y tutoriales internos.
- Evaluacion comparativa de calidad ORM: el benchmark propio (PrismSQLAlchemy-Hard) permite medir regresiones al actualizar el modelo base o el adaptador.

## Benchmarks y rendimiento

Resultados publicados en el benchmark PrismSQLAlchemy-Hard (`hard_test`, n = 500 tareas, 1.000 ejecuciones SQLAlchemy 2.0, 4 dominios no vistos, temperatura 0,0, max_tokens 768):

| Modelo | Both-DB SA2 Pass@1 | Sample Exact | Hidden Exact | SA2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismSQLAlchemy-9B (Ep 2) | 80,20 % | 86,00 % | 81,60 % | 99,20 % | 346,2 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 14,60 % | 15,20 % | 14,80 % | 46,40 % | 611,4 |
| DeepSeek-V3.2 | 75,60 % | 81,00 % | 77,00 % | 96,20 % | 481,0 |
| GPT-OSS-120B | 63,60 % | 68,60 % | 64,60 % | 85,20 % | 551,6 |
| Gemma-4-31B-IT | 60,80 % | 63,80 % | 62,00 % | 90,00 % | 562,7 |
| Qwen3.8-27B | 51,20 % | 54,00 % | 52,00 % | 71,20 % | 570,1 |
| Qwen3.6-35B-A3B | 44,40 % | 47,80 % | 44,80 % | 62,80 % | 629,2 |

Nota del autor: todos los splits usan dominios backend estrictamente disjuntos sintetizados por el mismo pipeline oraculo de ejecucion dual. Los modelos frontier de OpenRouter se evaluaron zero-shot sin ajuste en este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador LoRA sobre un modelo base de 9B, los requisitos son los del modelo base. En precision completa (fp16/bf16) se estiman aproximadamente 18 GB de VRAM; en cuantizacion de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa y despliegue en produccion; RTX 4090 y RTX 3090 son suficientes con cuantizacion.
- Cabe en GPU de consumo: si, con cuantizacion GGUF (4-8 bits) en tarjetas de 8-16 GB de VRAM.
- Opciones de despliegue: PEFT + transformers para el adaptador LoRA; llama.cpp, Ollama y otros runtimes GGUF mediante el repositorio flintglass/PrismSQLAlchemy-9B-GGUF. No se documenta soporte explicito para vLLM o TGI, aunque el modelo base Qwen3.5-9B podria ser compatible.
- Latencia y throughput: no disponibles. El benchmark reporta una media de 346,2 tokens generados por tarea, un 43,4 % menos que el modelo base (611,4), lo que reduce el coste computacional por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB SA2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQLAlchemy-9B | 9B (base) + LoRA | No disponible | 80,20 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| DeepSeek-V3.2 | No disponible | No disponible | 75,60 % | No disponible | API (OpenRouter) |
| GPT-OSS-120B | 120B | No disponible | 63,60 % | No disponible | API (OpenRouter) |
| Gemma-4-31B-IT | 31B | No disponible | 60,80 % | No disponible | API (OpenRouter) |
| Qwen3.5-9B (base) | 9B | No disponible | 14,60 % | No disponible | Hugging Face |

La comparativa se limita al benchmark propio del autor; los modelos frontier se evaluaron zero-shot sin ajuste, por lo que la ventaja de PrismSQLAlchemy-9B refleja su especializacion en la tarea, no una superioridad general.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en SQLAlchemy 2.0 y backend Python; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- El corpus de entrenamiento es 100 % sintetico y generado por un pipeline automatizado, lo que puede introducir sesgos de distribucion respecto a codigo real de produccion.
- Idioma limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en esquemas de bases de datos o nombres de tablas no vistos durante el entrenamiento; conviene validar las consultas generadas mediante ejecucion antes de usarlas en produccion.
- La longitud de contexto no esta documentada en la informacion disponible; debe consultarse la ficha de Qwen/Qwen3.5-9B.
- El repositorio contiene solo el adaptador LoRA (0,5 GB); es necesario descargar el modelo base Qwen/Qwen3.5-9B para usarlo con PEFT, o bien el repositorio GGUF para inferencia independiente.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen3.5-9B, que no se detalla en la informacion proporcionada.
- Los resultados de benchmarks proceden del autor y se evaluan en su propio benchmark; no hay validacion independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismSQLAlchemy-9B
- Version GGUF: https://huggingface.co/flintglass/PrismSQLAlchemy-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Corpus relacionado PrismPydantic: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Corpus relacionado PrismGraphQL: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
