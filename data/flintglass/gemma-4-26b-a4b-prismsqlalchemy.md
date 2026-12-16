# flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy` es un adaptador LoRA PEFT de ajuste supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, especializado en la generacion de consultas SQLAlchemy 2.0 para backends Python modernos (ORM, FastAPI, Pydantic). Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resuelve un problema muy concreto: que un LLM de proposito general produzca codigo SQLAlchemy 2.0 correcto y ejecutable contra bases de datos reales, evitando la API obsoleta `session.query()` de SQLAlchemy 1.x y los bypasses con `text()`. Para ello se entrena exclusivamente sobre un corpus sintetico verificado por ejecucion dual contra dos bases de datos (`flintglass/PrismSQLAlchemy-Hard-Corpus`), con 14 dominios de entrenamiento y 4 dominios no vistos en evaluacion.

La relevancia actual radica en que, segun la model card, el adaptador mejora al modelo base en +14,20 puntos porcentuales en Pass@1 de ejecucion dual (80,40% frente a 66,20%) y reduce el numero medio de tokens generados un 31,4% (421,5 frente a 614,0), lo que se traduce en menor latencia y coste en produccion. El repositorio ocupa 0,3 GB, coherente con un adaptador LoRA y no con los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada del base `google/gemma-4-26b-a4b-it` |
| Parametros totales | 26B (modelo base); el adaptador LoRA no anade parametros completos |
| Parametros activos | 4B (indicado por el sufijo A4B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (`flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF`); tipos concretos no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA PEFT entrenado mediante SFT sobre el modelo base `google/gemma-4-26b-a4b-it`, que es un transformer con arquitectura de mezcla de expertos de 26B parametros totales y 4B activos. El adaptador se carga con `peft.PeftModel.from_pretrained` sobre el base en `transformers`, o bien se usa la version fusionada en GGUF para inferencia local con `ollama` o `llama.cpp`.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismSQLAlchemy-Hard-Corpus`, un corpus 100% sintetico generado por un pipeline de oraculo de ejecucion dual con dos modelos (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). Las consultas SQLAlchemy 2.0 se verifican ejecutandolas contra dos bases de datos (una visible y otra oculta con casos limite), rechazando explicitamente la API 1.x `session.query()` y los bypasses con `text()`. El corpus cubre 14 dominios de entrenamiento y 4 dominios no vistos en evaluacion. El checkpoint seleccionado fue la epoca 1, elegida por mejor Pass@1 de validacion en ejecucion dual (86,00% sobre 300 tareas de `validation.jsonl`). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de codigo Python especializado en SQLAlchemy 2.0 (ORM, modelos declarativos, sesiones, relaciones, consultas tipadas).
- Generacion de consultas verificadas por ejecucion contra bases de datos reales (diseno dual-DB del corpus).
- Integracion con stack backend moderno: FastAPI, Pydantic v2 (ver el trio Flintglass PrismPydantic/PrismSQLAlchemy/PrismGraphQL).
- Razonamiento de un solo paso orientado a tarea de codigo; no se documenta modo thinking ni etiquetas think.
- Soporte de conversacion multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Generacion de consultas ORM en servicios FastAPI: el modelo produce codigo SQLAlchemy 2.0 listo para ejecutar en endpoints, con la API moderna (`select()`, `Session.execute()`) y sin `session.query()` deprecado, gracias al entrenamiento con rechazo explicito de la API 1.x.
- Migracion de codigo SQLAlchemy 1.x a 2.0: el adaptador puede reescribir consultas legacy al estilo 2.0, reduciendo el riesgo de introducir patrones deprecados en una base de codigo existente.
- Generacion de tests de integracion contra bases de datos: al estar entrenado con verificacion por ejecucion dual, el modelo tiende a producir consultas que se ejecutan correctamente tanto en la base de ejemplo como en casos limite ocultos (81,80% de Exact en base oculta).
- Asistente de copiloto en IDE para backend Python: el menor numero medio de tokens (421,5 frente a 614,0 del base) reduce latencia y coste por sugerencia en autocompletado de consultas ORM.
- Generacion de esquemas y modelos declarativos: el modelo puede producir clases `Base` con `Mapped[]` y `mapped_column()` para dominios backend, aprovechando los 14 dominios de entrenamiento.
- Pipelines de CI/CD con validacion de codigo generado: al ser un adaptador Apache-2.0 sobre un base MoE de 4B activos, se puede desplegar en infraestructura propia y validar cada consulta generada ejecutandola contra una base de pruebas antes de fusionarla.
- Prototipado de APIs CRUD: el modelo acelera la generacion de capas de acceso a datos para servicios nuevos, con menor riesgo de alucinacion en la API de SQLAlchemy que un LLM generalista.

## Benchmarks y rendimiento

Evaluacion sobre `PrismSQLAlchemy-Hard` (`hard_test`, n = 500 tareas / 1.000 ejecuciones SQLAlchemy 2.0, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=768`, en ejecucion aislada contra base visible y base oculta:

| Modelo | Both-DB SA2 Pass@1 | Sample Exact | Hidden Exact | SA2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy` (Ep 1) | 80,40% | 85,60% | 81,80% | 95,80% | 421,5 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 66,20% | 70,00% | 66,60% | 79,60% | 614,0 |
| `DeepSeek-V3.2` | 75,60% | 81,00% | 77,00% | 96,20% | 481,0 |
| `GPT-OSS-120B` | 63,60% | 68,60% | 64,60% | 85,20% | 551,6 |
| `Gemma-4-31B-IT` | 60,80% | 63,80% | 62,00% | 90,00% | 562,7 |
| `Qwen3.8-27B` | 51,20% | 54,00% | 52,00% | 71,20% | 570,1 |
| `Qwen3.6-35B-A3B` | 44,40% | 47,80% | 44,80% | 62,80% | 629,2 |

Nota de la model card: los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus, y todos los splits usan dominios backend disjuntos sintetizados por el mismo pipeline. El adaptador supera al base en +14,20 puntos y reduce tokens un 31,4%; `DeepSeek-V3.2` queda por debajo en Pass@1 pero con mayor SA2 Clean (96,20% frente a 95,80%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, un MoE de 26B totales y 4B activos suele requerir del orden de 16-20 GB en cuantizacion de 4 bits y 50-55 GB en FP16/BF16, pero estos numeros no estan confirmados en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; el repositorio GGUF sugiere despliegue en `ollama`/`llama.cpp`, lo que apunta a viabilidad en GPUs consumer con cuantizacion, pero sin datos oficiales.
- Opciones de despliegue: `transformers` + `peft` (adaptador LoRA sobre el base), `ollama` y `llama.cpp` mediante el repositorio GGUF hermano.
- Latencia y throughput estimados: no disponibles. La model card solo reporta el numero medio de tokens generados (421,5 frente a 614,0 del base), lo que implica una reduccion del 31,4% en coste de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB SA2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy` | 26B totales / 4B activos (MoE) | no disponible | 80,40% | Apache-2.0 | HF (adaptador + GGUF) |
| `google/gemma-4-26b-a4b-it` | 26B totales / 4B activos (MoE) | no disponible | 66,20% | no disponible en la ficha | HF |
| `DeepSeek-V3.2` | no disponible | no disponible | 75,60% | no disponible en la ficha | HF / API |
| `GPT-OSS-120B` | 120B | no disponible | 63,60% | no disponible en la ficha | HF |
| `Qwen3.8-27B` | 27B | no disponible | 51,20% | no disponible en la ficha | HF |

La comparativa se limita a los datos de la model card; no se dispone de contexto, licencia ni parametros de los baselines frontier en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste es exclusivamente sobre SQLAlchemy 2.0 en ingles; el rendimiento en otras tareas de codigo o en otros idiomas puede degradarse respecto al base.
- Riesgo de alucinacion en API: aunque el entrenamiento penaliza `session.query()` y `text()`, no hay garantia de que el modelo no los emita en dominios fuera de los 14 entrenados; conviene validar por ejecucion en produccion.
- Sesgos del corpus sintetico: el corpus es 100% sintetico y generado por dos modelos concretos (`gemma-4-26b-a4b-it` y `gpt-oss-120b`), por lo que puede heredar sus sesgos y patrones de estilo.
- Idioma: solo ingles segun la model card; no se documenta soporte multilingue.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar tareas de contexto largo.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base `google/gemma-4-26b-a4b-it` tiene su propia licencia que debe verificarse antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion.
- El checkpoint fue seleccionado por validacion en la epoca 1; no se documenta el efecto de epocas adicionales ni de otros hiperparametros.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy
- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQLAlchemy-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Corpus hermano PrismPydantic: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Corpus hermano PrismGraphQL: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
