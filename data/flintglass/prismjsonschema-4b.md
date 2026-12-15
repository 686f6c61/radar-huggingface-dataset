# flintglass/PrismJSONSchema-4B

## Resumen

`flintglass/PrismJSONSchema-4B` es un ajuste fino mediante LoRA SFT (rango 64) del modelo base `Qwen/Qwen3.5-4B`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su proposito es especializarse en generacion de salidas estructuradas conformes a JSON Schema (Draft 2020-12), asi como en validacion y correccion de cargas JSON frente a esquemas complejos.

El modelo se entrena exclusivamente sobre `flintglass/PrismJSONSchema-Hard-Corpus`, un corpus 100% sintetico y verificado por ejecucion que cubre 14 dominios de entrenamiento. Con 4.205.751.296 parametros y un tamano de repositorio de 8,4 GB en BF16, la propuesta es relevante porque demuestra que un modelo de ~4B puede superar a modelos frontera mucho mas grandes en tareas de generacion conforme a esquema cuando se especializa con datos verificados por ejecucion, reduciendo ademas el numero medio de tokens generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, segun tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); versiones GGUF en `flintglass/PrismJSONSchema-4B-GGUF` |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` y se ajusta mediante LoRA SFT con rango 64. El entrenamiento utiliza unicamente el corpus sintetico `flintglass/PrismJSONSchema-Hard-Corpus`, generado por un pipeline oraculo dual (con `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) que valida cada ejemplo contra `jsonschema.Draft202012Validator`. El corpus abarca 14 dominios de entrenamiento y las particiones de evaluacion usan dominios estrictamente disjuntos.

El checkpoint seleccionado corresponde a la epoca 2, elegido estrictamente sobre `validation.jsonl` (300 tareas) con un mejor All-12 Pass@1 del 71,00%. No se mencionan tecnicas adicionales como RLHF, DPO, decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y salidas estructuradas conformes a JSON Schema Draft 2020-12.
- Validacion y correccion de cargas JSON frente a esquemas, incluyendo casos limite y cargas adversarias.
- Generacion de codigo relacionado con esquemas y validacion (tag `code`).
- Conversacion multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: especializacion en structured outputs y validacion; no se mencionan modos de razonamiento, vision ni audio.

## Casos de uso

- Generacion de respuestas de API conformes a esquema: el modelo produce cargas JSON que cumplen un JSON Schema dado, util para endpoints que exigen contratos estrictos y donde la validacion en servidor debe pasar sin reintentos.
- Rellenado de formularios y extraccion estructurada: a partir de texto libre, generar objetos JSON validos contra un esquema predefinido, reduciendo la necesidad de post-procesado y reparacion manual.
- Validacion y reparacion de JSON en pipelines de datos: dado un esquema y una carga invalida, el modelo puede identificar y corregir errores, aprovechando su entrenamiento en cargas adversarias y casos limite.
- Integracion en pipelines de CI/CD para contratos de datos: generar y verificar fixtures JSON conformes a esquemas Draft 2020-12 antes de desplegar cambios en APIs o servicios.
- Herramientas de desarrollo para pruebas de esquemas: sintetizar cargas validas e invalidas para suites de test, reduciendo el trabajo manual de construir casos limite.
- Asistentes de configuracion: generar ficheros de configuracion JSON validados contra esquemas de aplicaciones, con menor riesgo de errores de sintaxis o de tipo.
- Reduccion de coste en inferencia estructurada: al generar menos tokens medios (391,9 frente a 823,1 del base) manteniendo mayor tasa de exito, es adecuado para entornos con latencia y coste sensibles.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJSONSchema-Hard` (`hard_test`, n = 500 tareas / 6.000 cargas JSON, 4 dominios no vistos), con `temperature=0.0`, `max_tokens=1536` y validacion mediante `jsonschema.Draft202012Validator`. Cada tarea incluye 3 cargas validas visibles, 3 invalidas visibles, 3 validas ocultas de caso limite y 3 invalidas ocultas adversarias.

| Modelo | All-12 Exec Pass@1 | Visible-6 | Hidden-6 | Valid Schema | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismJSONSchema-4B` (Ep 2) | 78,00% | 86,00% | 81,20% | 95,80% | 391,9 |
| `Qwen/Qwen3.5-4B` (base sin ajustar) | 23,40% | 29,80% | 27,80% | 59,60% | 823,1 |
| `Gemma-4-31B-IT` | 70,60% | 77,00% | 72,40% | 93,20% | 850,8 |
| `Qwen3.8-27B` | 55,20% | 59,60% | 57,20% | 69,40% | 881,7 |
| `DeepSeek-V3.2` | 52,80% | 58,20% | 56,00% | 76,20% | 717,8 |
| `Qwen3.6-35B-A3B` | 31,40% | 36,40% | 33,40% | 53,20% | 964,7 |
| `GPT-OSS-120B` | 13,60% | 15,00% | 13,60% | 21,60% | 943,6 |

Nota: los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus. El checkpoint del modelo ajustado se selecciono sobre `validation.jsonl` (300 tareas, mejor All-12 Pass@1 del 71,00%).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 12-16 GB para contexto moderado.
- GPU recomendadas: A100, H100, L40S o similares para produccion; RTX 4090 (24 GB) es adecuada para BF16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090 y en tarjetas de 16 GB o superiores en BF16; con cuantizacion GGUF puede ejecutarse en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (via repositorio GGUF `flintglass/PrismJSONSchema-4B-GGUF`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el dato de tokens medios generados (391,9) sugiere menor coste de decodificacion frente al base (823,1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/PrismJSONSchema-4B` | 4,2B | no disponible | 78,00% | Apache-2.0 | Hugging Face (repo principal y GGUF) |
| `Qwen/Qwen3.5-4B` (base) | ~4B | no disponible | 23,40% | Apache-2.0 (segun base) | Hugging Face |
| `Gemma-4-31B-IT` | 31B | no disponible | 70,60% | no disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B | no disponible | 55,20% | no disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 52,80% | no disponible en la informacion | API/Hugging Face |

La comparativa se limita a la tarea especifica de generacion conforme a esquema; los modelos frontera no se ajustaron sobre el corpus.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento es 100% sintetico, lo que puede introducir sesgos de distribucion del pipeline oraculo.
- Riesgo de alucinacion: persiste en la generacion de texto libre; la especializacion es en salidas estructuradas, no en veracidad factual.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de la licencia; el modelo base es tambien Apache-2.0 segun la model card.
- Caveats para produccion: el corpus y las particiones de evaluacion son sinteticos y generados por el mismo pipeline; el rendimiento en dominios reales no vistos puede diferir. La evaluacion usa `temperature=0.0`, por lo que el comportamiento con muestreo no esta documentado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJSONSchema-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismJSONSchema-4B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
