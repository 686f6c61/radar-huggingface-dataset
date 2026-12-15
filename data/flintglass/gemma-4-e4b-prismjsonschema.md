# flintglass/Gemma-4-E4B-PrismJSONSchema

## Resumen

`flintglass/Gemma-4-E4B-PrismJSONSchema` es un ajuste fino mediante LoRA SFT (r=64) del modelo `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass y distribuido en BF16 bajo licencia Apache-2.0. Su proposito es especializar un modelo pequeno en la generacion de salidas estructuradas conformes a JSON Schema (Draft 2020-12), una tarea critica en pipelines de integracion con APIs, agentes y validacion automatica de datos.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismJSONSchema-Hard-Corpus`, un corpus 100% sintetico y verificado por ejecucion que cubre 14 dominios de entrenamiento y tareas de validacion con payloads validos, invalidos, casos limite ocultos y adversarios. El modelo base pertenece a la familia Gemma 4 en su variante E4B (orientada a eficiencia), con contexto y arquitectura heredados del modelo original.

La relevancia practica del ajuste radica en que, segun la evaluacion del autor sobre 500 tareas y 6.000 payloads JSON, mejora al modelo base sin ajustar en 32,40 puntos porcentuales en la metrica All-12 Exec Pass@1 (de 42,80% a 75,20%) y reduce el numero medio de tokens generados un 54,6% (de 910,4 a 413,6), lo que se traduce en menor coste y latencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4 E4B, heredada de `google/gemma-4-e4b-it`) |
| Parametros totales | no disponible (el alcance del recuento de parametros sin verificar no permite inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en `flintglass/Gemma-4-E4B-PrismJSONSchema-GGUF` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y aplica un ajuste fino LoRA con rango r=64 (LoRA SFT) sobre el corpus `flintglass/PrismJSONSchema-Hard-Corpus`. El corpus es 100% sintetico y fue generado mediante un pipeline oraculo de doble modelo bajo licencia Apache-2.0 (`google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`) que produce esquemas JSON Schema Draft 2020-12 verificados por ejecucion. Los splits de entrenamiento, validacion y prueba usan dominios estrictamente disjuntos, con 14 dominios de entrenamiento y 4 dominios no vistos en el conjunto de prueba.

El checkpoint seleccionado es el de Epoch 3, elegido estrictamente sobre `validation.jsonl` (300 tareas) segun la mejor metrica val All-12 Pass@1 (59,67%). La evaluacion se realizo con `temperature=0.0` y `max_tokens=1536` usando `jsonschema.Draft202012Validator` contra 12 payloads por tarea: 3 validos visibles, 3 invalidos visibles, 3 casos limite validos ocultos y 3 invalidos adversarios ocultos. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Generacion de salidas estructuradas conformes a JSON Schema Draft 2020-12, verificadas por ejecucion con `jsonschema.Draft202012Validator`.
- Razonamiento sobre esquemas complejos: distincion entre payloads validos, invalidos y casos limite adversarios.
- Capacidad de validacion implicita: el modelo produce payloads que cumplen o violan el esquema segun se solicite, con una tasa de esquema valido del 91,40% en la evaluacion del autor.
- Reduccion de verbosidad: 413,6 tokens medios por tarea frente a 910,4 del modelo base, lo que implica respuestas mas concisas y deterministas.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada; la especializacion en JSON Schema es directamente aplicable a argumentos de funciones, pero no se documenta un modo de tool calling nativo.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles (`language: en`).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de payloads para APIs REST: el modelo produce cuerpos JSON que cumplen un esquema Draft 2020-12 dado, reduciendo errores de validacion en integraciones con servicios externos. Su tasa de esquema valido del 91,40% y su concision (413,6 tokens medios) lo hacen adecuado para entornos con latencia y coste sensibles.
- Validacion automatica de datos en pipelines ETL: dado un esquema y un payload, el modelo puede generar casos de prueba validos e invalidos para verificar que un validador se comporta como se espera, aprovechando su entrenamiento en payloads validos, invalidos y adversarios.
- Generacion de argumentos para function calling: aunque no se documenta un modo nativo de tool calling, la especializacion en JSON Schema permite usar el modelo para construir argumentos estructurados de funciones en agentes y orquestadores, con validacion posterior mediante `jsonschema`.
- Pruebas de contrato en CI/CD: el modelo puede generar fixtures JSON conformes a esquemas de contrato para tests de integracion, reduciendo el trabajo manual de mantener payloads de ejemplo actualizados cuando cambia el esquema.
- Extraccion estructurada de informacion: en tareas de extraccion de entidades o campos desde texto, el modelo puede emitir el resultado directamente como JSON conforme a un esquema predefinido, evitando post-procesado con expresiones regulares.
- Generacion de esquemas y ejemplos para documentacion tecnica: el modelo puede producir ejemplos de payloads validos e invalidos para documentar una API, con casos limite que ilustran restricciones del esquema.
- Evaluacion comparativa de validadores JSON Schema: el corpus de entrenamiento y la metodologia de evaluacion permiten reutilizar el modelo como generador de casos adversariales para comparar implementaciones de validadores Draft 2020-12.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJSONSchema-Hard` (`hard_test`, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1536`, validada con `jsonschema.Draft202012Validator`:

| Modelo | All-12 Exec Pass@1 | Visible-6 | Hidden-6 | Valid Schema | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismJSONSchema` (Ep 3) | 75,20% | 81,80% | 78,40% | 91,40% | 413,6 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 42,80% | 49,80% | 48,80% | 78,00% | 910,4 |
| `Gemma-4-31B-IT` | 70,60% | 77,00% | 72,40% | 93,20% | 850,8 |
| `Qwen3.8-27B` | 55,20% | 59,60% | 57,20% | 69,40% | 881,7 |
| `DeepSeek-V3.2` | 52,80% | 58,20% | 56,00% | 76,20% | 717,8 |
| `Qwen3.6-35B-A3B` | 31,40% | 36,40% | 33,40% | 53,20% | 964,7 |
| `GPT-OSS-120B` | 13,60% | 15,00% | 13,60% | 21,60% | 943,6 |

El ajuste mejora al modelo base en 32,40 puntos en All-12 Exec Pass@1 y reduce el numero medio de tokens un 54,6%. Los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus. La distribucion sintetica de todos los splits proviene del mismo pipeline oraculo, lo que debe tenerse en cuenta al interpretar la generalizacion fuera de ese dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo es de 15,9 GB en BF16, pero el alcance del recuento de parametros sin verificar impide inferir el tamano real de pesos y, por tanto, la VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; existe una version GGUF en `flintglass/Gemma-4-E4B-PrismJSONSchema-GGUF` que sugiere despliegue en hardware con menos VRAM, pero no se documentan requisitos concretos.
- Opciones de despliegue: el repo principal esta en safetensors (BF16) y existe una variante GGUF, lo que permite despliegue con llama.cpp u Ollama para la variante cuantizada; no se documentan configuraciones para vLLM o TGI.
- Latencia y throughput estimados: no disponibles. Como referencia indirecta, el modelo genera 413,6 tokens medios por tarea frente a 910,4 del base, lo que reduce el coste de generacion aproximadamente a la mitad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Exec Pass@1 | Avg Tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismJSONSchema` | no disponible (base E4B) | no disponible | 75,20% | 413,6 | apache-2.0 | Hugging Face (repo principal + GGUF) |
| `google/gemma-4-e4b-it` | no disponible (E4B) | no disponible | 42,80% | 910,4 | no disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 31B (segun nombre) | no disponible | 70,60% | 850,8 | no disponible en la informacion | Hugging Face |
| `Qwen3.8-27B` | 27B (segun nombre) | no disponible | 55,20% | 881,7 | no disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 52,80% | 717,8 | no disponible en la informacion | Hugging Face |

La comparativa se limita a la tarea de generacion de JSON Schema verificada por ejecucion. El ajuste supera al modelo base y a `Gemma-4-31B-IT` en All-12 Exec Pass@1 con menos de la mitad de tokens medios, aunque `Gemma-4-31B-IT` obtiene una tasa de esquema valido ligeramente superior (93,20% frente a 91,40%). Los datos de parametros y contexto de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada. Al estar entrenado solo en ingles y sobre un corpus sintetico, es previsible un sesgo hacia las distribuciones de ese corpus.
- Riesgo de alucinacion: el modelo puede generar payloads que parecen validos pero no cumplen el esquema; la evaluacion reporta un 91,40% de esquema valido, lo que implica que aproximadamente 1 de cada 12 salidas no cumple el esquema y debe validarse en produccion.
- Limitaciones de contexto o idioma: solo ingles (`language: en`); no se documenta la longitud de contexto, por lo que esquemas muy extensos o conversaciones largas pueden degradar el rendimiento.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; no obstante, el modelo base `google/gemma-4-e4b-it` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de generalizacion: todos los splits provienen del mismo pipeline oraculo sintetico con dominios disjuntos; el rendimiento fuera de ese dominio no esta garantizado y los baselines frontier se evaluaron zero-shot sin ajuste, por lo que la comparativa no es equivalente en esfuerzo de adaptacion.
- Caveat de despliegue: el repo principal es BF16 (15,9 GB) y no se documentan requisitos de VRAM; para entornos con recursos limitados debe usarse la variante GGUF.
- Caveat de tool calling: no se documenta soporte nativo de function calling; la integracion con agentes requiere validacion externa con `jsonschema`.
- Caveat de fecha: el repo fue creado y actualizado el 2026-12-15, con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJSONSchema
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJSONSchema-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Modelo comparado Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it (referenciado en la model card)
- Modelo comparado Qwen3.8-27B: https://huggingface.co/qwen/qwen3.8-27b (referenciado en la model card)
- Modelo comparado DeepSeek-V3.2: https://huggingface.co/deepseek/deepseek-v3.2 (referenciado en la model card)
- Modelo comparado Qwen3.6-35B-A3B: https://huggingface.co/qwen/qwen3.6-35b-a3b (referenciado en la model card)
- Modelo comparado GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b (referenciado en la model card)
