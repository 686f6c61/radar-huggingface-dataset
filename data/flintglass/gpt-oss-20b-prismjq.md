# flintglass/GPT-OSS-20B-PrismJQ

## Resumen

GPT-OSS-20B-PrismJQ es un ajuste fino supervisado (SFT con LoRA, r=32) del modelo abierto `openai/gpt-oss-20b`, desarrollado por Flintglass Labs. El modelo está especializado en la generación de filtros `jq` correctos para transformaciones de JSON en contextos de DevOps y APIs, un nicho donde los modelos generalistas fallan con frecuencia por producir expresiones sintácticamente válidas pero semánticamente incorrectas. El entrenamiento se realizó exclusivamente sobre un corpus sintético propio, `flintglass/PrismJQ-Hard-Corpus`, con transformaciones verificadas por ejecución real de `jq-1.6` en 14 dominios de entrenamiento.

La propuesta de valor es concreta: el modelo base sin ajustar obtiene un 21,60 % de éxito en la métrica All-3 Execution Pass@1 sobre el conjunto de evaluación, mientras que este ajuste alcanza el 61,40 %, un incremento de 39,80 puntos. Además, reduce el consumo medio de tokens por respuesta un 74,4 % (de 311,6 a 79,7), lo que abarata la inferencia en pipelines automatizados.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio separado. Está pensado para su integración en herramientas de CLI, agentes de operaciones y sistemas de transformación de datos donde la corrección del filtro `jq` generado es crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `openai/gpt-oss-20b`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible (el alcance del recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repositorio; cuantizaciones GGUF en `flintglass/GPT-OSS-20B-PrismJQ-GGUF` (tipos concretos no disponibles) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` y aplica un ajuste fino supervisado mediante LoRA con rango 32, gestionado a traves de Tinker. No se modifica la arquitectura base; el ajuste se centra en alinear la generacion hacia expresiones `jq` concisas y ejecutables. El checkpoint publicado corresponde a la epoca 2, seleccionada estrictamente sobre `validation.jsonl` (300 tareas) por el mejor All-3 Pass@1 de validacion (62,67 %).

El corpus de entrenamiento, `flintglass/PrismJQ-Hard-Corpus`, es 100 % sintetico y fue generado por un pipeline oraculo de ejecucion `jq` basado en dos modelos con licencia Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). Cubre 14 dominios de DevOps y APIs, con las particiones de train, validacion y test estrictamente disjuntas a nivel de dominio. La evaluacion emplea ejecucion real de `jq -c` contra el payload de muestra visible y dos payloads JSON ocultos con casos limite, lo que penaliza soluciones que solo funcionan para la entrada mostrada. No se menciona en la informacion disponible el uso de RLHF o DPO, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de filtros `jq` para transformaciones de JSON, con verificacion por ejecucion en el proceso de evaluacion.
- Razonamiento orientado a tareas de transformacion de datos en dominios DevOps y APIs.
- Generacion de texto y conversacion (pipeline `text-generation`, etiqueta `conversational`).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: alta tasa de validez sintactica de `jq` (91,80 % frente a 36,40 % del base) y respuestas mucho mas cortas.

## Casos de uso

- Automatizacion de pipelines CI/CD: el modelo puede generar el filtro `jq` que extrae o reescribe campos de un JSON de configuracion o de un manifiesto, reduciendo el tiempo de escritura manual y la tasa de error en scripts de despliegue.
- Procesamiento de respuestas de API en produccion: dado un payload de ejemplo, el modelo produce un filtro para normalizar la salida antes de persistirla, con una tasa de validez sintactica del 91,80 % que reduce la necesidad de reintentos.
- Asistentes de CLI para operaciones: integrado en una herramienta de terminal, el modelo sugiere comandos `jq` a partir de una descripcion en lenguaje natural y un fragmento de JSON, con respuestas de menos de 80 tokens de media.
- Enriquecimiento de logs y eventos: transformacion de registros JSON estructurados para su ingestion en sistemas de observabilidad, aprovechando el entrenamiento en 14 dominios DevOps.
- Generacion de tests de transformacion: el modelo puede producir pares de filtro y salida esperada para validar pipelines de datos, dado su entrenamiento sobre ejecuciones verificadas.
- Migracion de esquemas JSON: reescritura de estructuras entre versiones de API mediante filtros `jq` generados y validados contra payloads de ejemplo.
- Educacion y documentacion tecnica: generacion de ejemplos de `jq` comentados para guias internas, con la ventaja de que las salidas son ejecutables en la mayoria de los casos.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJQ-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=384`, ejecucion real de `jq -c` contra el payload visible y dos payloads ocultos:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` valido | Tokens medios |
|---|---:|---:|---:|---:|
| GPT-OSS-20B-PrismJQ (Ep 2) | 61,40 % | 68,40 % | 91,80 % | 79,7 |
| openai/gpt-oss-20b (base sin ajustar) | 21,60 % | 26,80 % | 36,40 % | 311,6 |
| Qwen3.8-27B | 54,20 % | 60,80 % | 82,60 % | 82,9 |
| Gemma-4-31B-IT | 48,40 % | 54,80 % | 72,00 % | 120,9 |
| DeepSeek-V3.2 | 42,80 % | 50,60 % | 68,80 % | 80,1 |
| GPT-OSS-120B | 39,60 % | 45,20 % | 56,20 % | 298,9 |
| Qwen3.6-35B-A3B | 34,60 % | 42,40 % | 66,40 % | 108,8 |

Los baselines de modelos frontera se evaluaron zero-shot, sin ajuste sobre este corpus. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (42,8 GB) corresponde a pesos BF16 y no debe usarse para inferir el numero de parametros ni la VRAM exacta.
- GPU recomendadas: no disponibles en la informacion proporcionada; al tratarse de un modelo derivado de `gpt-oss-20b` en BF16, se requiere una GPU con memoria suficiente para pesos en precision completa o cuantizada, pero no se confirman modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada; las cuantizaciones GGUF publicadas en el repositorio aparte son la via habitual para este escenario, aunque no se detallan los niveles disponibles.
- Opciones de despliegue: el formato safetensors es compatible con frameworks de inferencia estandar (vLLM, TGI); las cuantizaciones GGUF permiten llama.cpp y Ollama. No se confirma compatibilidad explicita con cada uno en la informacion disponible.
- Latencia y throughput: no disponibles. Como referencia indirecta, el modelo genera respuestas de 79,7 tokens de media frente a 311,6 del base, lo que reduce el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Pass@1 (PrismJQ-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismJQ | no disponible | no disponible | 61,40 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| openai/gpt-oss-20b | no disponible | no disponible | 21,60 % | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 54,20 % | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 48,40 % | no disponible | no disponible |

La comparativa se limita a la metrica especifica del corpus de evaluacion; no hay datos de benchmarks generales que permitan una comparacion mas amplia.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a `jq` y JSON en dominios DevOps/APIs; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta validado.
- Corpus sintetico: el entrenamiento y la evaluacion proceden de un pipeline sintetico con modelos generadores concretos, lo que puede introducir sesgos de distribucion y limitar la generalizacion a JSON del mundo real fuera de los 14 dominios cubiertos.
- Alucinacion: pese a la alta tasa de `jq` valido (91,80 %), un 8,20 % de salidas no son ejecutables, y el exito completo en las tres ejecuciones es del 61,40 %, por lo que se requiere validacion en produccion.
- Licencia: Apache-2.0 permite uso comercial, pero se deben conservar los avisos de licencia y verificar las obligaciones heredadas del modelo base.
- Datos no verificados: el recuento de parametros no esta confirmado y no debe inferirse del tamano del repositorio; tampoco hay datos publicados de contexto, cuantizaciones concretas ni benchmarks estandar.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismJQ
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismJQ-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
