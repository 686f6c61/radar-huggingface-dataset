# flintglass/PrismJSONSchema-9B

## Resumen

PrismJSONSchema-9B es un ajuste fino (LoRA SFT, r=64) de Qwen/Qwen3.5-9B desarrollado por flintglass, orientado especificamente a la generacion de salidas estructuradas conformes a JSON Schema (Draft 2020-12). El modelo esta entrenado exclusivamente sobre el corpus sintetico flintglass/PrismJSONSchema-Hard-Corpus, que cubre 14 dominios de entrenamiento con validacion de ejecucion, y se distribuye en BF16 bajo licencia Apache-2.0.

El problema que resuelve es la fiabilidad de la generacion de JSON valido frente a esquemas complejos: el modelo base sin ajustar obtiene un 6,40% de exito en la evaluacion All-12 Pass@1 sobre tareas dificiles, mientras que esta version alcanza un 78,80%, superando tambien a modelos mucho mayores como Gemma-4-31B-IT (70,60%) o DeepSeek-V3.2 (52,80%) en la misma prueba. Es relevante para pipelines de extraccion de datos, tool calling y agentes que requieren salidas verificables por un validador JSON Schema.

Con 8.953.803.264 parametros (~8,95B), arquitectura heredada de Qwen3.5-9B (transformer denso, familia qwen3_5_text), y un repo de 17,9 GB en BF16, el modelo esta pensado para despliegues de inferencia con validacion estricta de esquemas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5_text, base Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en flintglass/PrismJSONSchema-9B-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de ~8,95B parametros, y se ajusta mediante LoRA SFT con rango r=64. El entrenamiento se realiza exclusivamente sobre flintglass/PrismJSONSchema-Hard-Corpus, un corpus 100% sintetico de JSON Schema Draft 2020-12 verificado por ejecucion, repartido en 14 dominios de entrenamiento. El checkpoint seleccionado (Epoch 2) se eligio estrictamente sobre validation.jsonl (300 tareas, mejor All-12 Pass@1 de validacion del 70,33%).

La innovacion principal no esta en la arquitectura sino en el procedimiento de evaluacion y en la construccion del corpus: cada tarea se evalua con jsonschema.Draft202012Validator frente a 3 payloads validos visibles, 3 invalidos visibles, 3 casos limite validos ocultos y 3 payloads adversarios invalidos ocultos. El corpus fue sintetizado por un pipeline oraculo dual bajo Apache-2.0 (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b), con dominios estrictamente disjuntos entre splits. No se mencionan RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y salidas estructuradas conformes a JSON Schema Draft 2020-12.
- Generacion de payloads JSON validos e invalidos segun un esquema dado, con verificacion por validador estandar.
- Razonamiento sobre restricciones de esquema (tipos, campos requeridos, formatos, casos limite y adversarios).
- Capacidad de codigo y generacion de estructuras de datos (hereda las capacidades del base Qwen3.5-9B).
- Conversacional y text-generation segun pipeline_tag del Hub.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Multilingue: limitado a ingles segun el campo language.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos estructurados desde texto libre: el modelo genera JSON conforme a un esquema Draft 2020-12 dado, validable con jsonschema.Draft202012Validator, lo que permite integrarlo en pipelines de ingesta donde la salida debe pasar validacion estricta antes de persistirse.
- Tool calling y function calling en agentes: al producir argumentos JSON validos frente al esquema de cada herramienta, reduce los fallos de parseo en orquestadores que dependen de salidas estructuradas; su ventana de contexto exacta no esta documentada, por lo que conviene verificar el limite del base antes de usarlo con historiales largos.
- Generacion de fixtures y casos de prueba de API: el modelo puede producir payloads validos e invalidos (incluidos casos limite y adversarios) para esquemas de API, util en testing de validadores y contract testing.
- Rellenado de formularios y configuraciones: dado un esquema de configuracion o formulario, el modelo emite instancias JSON conformes, adecuado para asistentes que traducen lenguaje natural a configuracion estructurada.
- Validacion y reparacion de JSON: el modelo puede generar correcciones de payloads que no cumplen un esquema, apoyandose en su entrenamiento sobre casos invalidos visibles y ocultos.
- Pipelines de CI/CD para contratos de datos: integrado como paso de generacion de ejemplos conformes a esquemas versionados, permite validar cambios de contrato en integracion continua antes de desplegar.
- Asistentes de desarrollo para esquemas: ayuda a redactar instancias de ejemplo y casos de borde para esquemas JSON Schema complejos, con menor consumo de tokens (390,6 de media frente a 921,0 del base) que reduce coste y latencia en produccion.

## Benchmarks y rendimiento

Evaluacion sobre PrismJSONSchema-Hard (hard_test, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), temperature=0.0, max_tokens=1536, validador jsonschema.Draft202012Validator:

| Modelo | All-12 Exec Pass@1 | Visible-6 | Hidden-6 | Valid Schema | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJSONSchema-9B (Ep 2) | 78,80% | 87,60% | 82,20% | 96,20% | 390,6 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 6,40% | 7,60% | 7,80% | 13,40% | 921,0 |
| Gemma-4-31B-IT | 70,60% | 77,00% | 72,40% | 93,20% | 850,8 |
| Qwen3.8-27B | 55,20% | 59,60% | 57,20% | 69,40% | 881,7 |
| DeepSeek-V3.2 | 52,80% | 58,20% | 56,00% | 76,20% | 717,8 |
| Qwen3.6-35B-A3B | 31,40% | 36,40% | 33,40% | 53,20% | 964,7 |
| GPT-OSS-120B | 13,60% | 15,00% | 13,60% | 21,60% | 943,6 |

Nota del autor: todos los splits usan dominios estrictamente disjuntos sintetizados por el mismo pipeline oraculo dual Draft 2020-12 (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b); los baselines frontier se evaluaron zero-shot sin ajuste sobre este corpus. Mejor All-12 Pass@1 de validacion: 70,33% (300 tareas). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, ~17,9 GB de pesos (repo de 17,9 GB), por lo que requiere ~20-24 GB de VRAM en GPU para inferencia sin cuantizar; con GGUF cuantizado (disponible en flintglass/PrismJSONSchema-9B-GGUF) puede reducirse a rangos de 8-12 GB segun cuantizacion (valores estimados, no confirmados en la informacion).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 16 GB o menos solo con cuantizacion GGUF.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16; en GPUs de 12-16 GB con cuantizacion GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para las variantes GGUF; transformers para el repo safetensors. No se confirma compatibilidad explicita con cada framework en la informacion disponible.
- Latencia y throughput estimados: no disponible. El unico dato relacionado es el consumo medio de tokens (390,6 frente a 921,0 del base), que reduce coste y latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismJSONSchema-9B | ~8,95B | No disponible | 78,80% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | 6,40% | No disponible | Hugging Face |
| Gemma-4-31B-IT | ~31B | No disponible | 70,60% | No disponible | Hugging Face |
| Qwen3.8-27B | ~27B | No disponible | 55,20% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 52,80% | No disponible | No disponible |

La comparativa se limita a la tarea de generacion de JSON Schema evaluada en PrismJSONSchema-Hard; no hay datos de benchmarks generales para establecer comparaciones fuera de esta tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el corpus es 100% sintetico y generado por un pipeline oraculo dual, lo que puede introducir sesgos propios de los modelos generadores (gemma-4-26b-a4b-it y gpt-oss-120b).
- Riesgo de alucinacion: el modelo puede producir payloads que parecen validos pero incumplen restricciones no verificadas; se recomienda validar siempre con jsonschema.Draft202012Validator en produccion.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada y debe consultarse en la ficha del base Qwen3.5-9B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-9B, no disponible en la informacion, por posibles condiciones adicionales.
- Caveat de evaluacion: los resultados de 78,80% corresponden a un corpus sintetico con dominios disjuntos; el rendimiento en esquemas reales de produccion puede diferir.
- Especializacion estrecha: el ajuste esta orientado exclusivamente a JSON Schema Draft 2020-12; capacidades generales heredadas del base no estan re-evaluadas tras el SFT.
- Metricas del Hub: 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-15) y no cuenta aun con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJSONSchema-9B
- Repo GGUF: https://huggingface.co/flintglass/PrismJSONSchema-9B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
