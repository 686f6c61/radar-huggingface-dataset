# flintglass/Gemma-4-26B-A4B-PrismPydantic

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismPydantic` es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base `google/gemma-4-26b-a4b-it`, desarrollado por el usuario flintglass. Su objetivo es especializar al modelo en la generacion de modelos de datos y validadores de Pydantic v2 modernos, con enfasis en salidas estructuradas verificables mediante ejecucion real de codigo Python.

El adaptador se entrena exclusivamente sobre el corpus sintetico `flintglass/PrismPydantic-Hard-Corpus`, que cubre 14 dominios de entrenamiento y datos verificados por ejecucion. El modelo base es un Gemma 4 de 26B parametros totales con arquitectura MoE (A4B indica aproximadamente 4B parametros activos), lo que permite un equilibrio entre capacidad y coste de inferencia.

Es relevante porque aborda un problema muy concreto en produccion: la generacion fiable de esquemas Pydantic v2 y validadores que deben pasar pruebas de ejecucion estrictas, rechazando sintaxis obsoleta de Pydantic v1. El adaptador mejora al modelo base en +4,20 puntos en la metrica All-12 v2 Pass@1 (91,20 % frente a 87,00 %) y reduce el numero medio de tokens generados un 7,1 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4) |
| Parametros totales | 26B (modelo base) |
| Parametros activos | ~4B (indicado por el sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (`flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF`); cuantizaciones concretas no disponibles |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA: `adapter_model.safetensors`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA entrenado sobre `google/gemma-4-26b-a4b-it`, un transformer con mezcla de expertos (MoE) de 26B parametros totales y aproximadamente 4B activos. El adaptador se entrena mediante SFT sobre el corpus sintetico `flintglass/PrismPydantic-Hard-Corpus`, generado por un pipeline dual-model con oraculo de ejecucion de Pydantic v2 (los modelos generadores son `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`, ambos bajo Apache-2.0).

El corpus cubre 14 dominios de entrenamiento con conjuntos disjuntos entre splits. La evaluacion se realiza en un conjunto `hard_test` de 500 tareas y 6.000 payloads JSON, con 4 dominios no vistos, comprobando 3 payloads validos visibles, 3 invalidos visibles, 3 casos limite validos ocultos y 3 invalidos adversarios ocultos por tarea, rechazando sintaxis Pydantic v1 obsoleta. El checkpoint seleccionado (epoca 2) se eligio estrictamente por validacion (`validation.jsonl`, 300 tareas, mejor val All-12 v2 Pass@1 de 75,33 %). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de modelos de datos Pydantic v2 (`BaseModel`, campos tipados, validadores).
- Generacion de validadores y logica de validacion ejecutable en Python.
- Salidas estructuradas verificables por ejecucion (structured outputs).
- Integracion con FastAPI y APIs Python modernas (segun los tags del repositorio).
- Razonamiento sobre casos limite y payloads adversarios en esquemas de datos.
- Generacion de codigo Python orientado a validacion de datos.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de esquemas Pydantic v2 en APIs FastAPI: el modelo produce modelos de datos y validadores listos para ejecutar, lo que reduce el tiempo de escritura manual de contratos de entrada y salida en servicios REST.
- Validacion de payloads en pipelines de datos: dado un esquema y una muestra JSON, el modelo genera validadores que aceptan casos validos y rechazan payloads invalidos, util en procesos ETL y controles de calidad.
- Migracion de codigo Pydantic v1 a v2: el adaptador rechaza sintaxis obsoleta de v1, por lo que puede asistir en la reescritura de modelos y validadores heredados hacia la API v2.
- Generacion de tests de validacion: el modelo puede producir casos validos, invalidos y casos limite para cubrir un modelo Pydantic concreto, acelerando la creacion de baterias de pruebas.
- Asistencia en IDE o copiloto de codigo especializado: integrado como adaptador LoRA sobre el modelo base, puede ofrecer autocompletado y generacion de modelos Pydantic en editores y entornos de desarrollo.
- Normalizacion de datos de entrada en backends: en servicios que reciben JSON heterogeneo, el modelo genera capas de validacion y coercion tipada antes de persistir en base de datos.
- Generacion de documentacion de contratos de datos: a partir de un modelo Pydantic, el modelo puede derivar descripciones y esquemas JSON equivalentes para documentacion de API.

## Benchmarks y rendimiento

Evaluacion en `PrismPydantic-Hard` (`hard_test`, n = 500 tareas / 6.000 payloads JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=1024`:

| Modelo | All-12 v2 Pass@1 | Visible-6 | Hidden-6 | v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismPydantic` (Ep 2) | 91,20 % | 96,20 % | 92,00 % | 99,80 % | 477,0 |
| `google/gemma-4-26b-a4b-it` (base sin ajustar) | 87,00 % | 89,20 % | 88,00 % | 97,20 % | 513,5 |
| `Qwen3.8-27B` | 87,40 % | 91,40 % | 90,20 % | 98,00 % | 503,2 |
| `Gemma-4-31B-IT` | 86,40 % | 90,00 % | 87,40 % | 98,20 % | 506,1 |
| `DeepSeek-V3.2` | 71,40 % | 78,80 % | 75,40 % | 92,00 % | 492,0 |
| `GPT-OSS-120B` | 50,00 % | 56,20 % | 53,20 % | 70,40 % | 580,6 |
| `Qwen3.6-35B-A3B` | 43,40 % | 51,80 % | 48,00 % | 61,00 % | 533,3 |

Nota del autor: los splits usan dominios de software/API estrictamente disjuntos, sintetizados por el mismo pipeline dual-model con oraculo de ejecucion Pydantic v2. Los baselines frontier de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo base de 26B parametros totales con ~4B activos, el requisito depende del modelo base y de la cuantizacion empleada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el repositorio GGUF separado sugiere que existe una via de despliegue en entornos con memoria limitada, pero no se detallan requisitos.
- Opciones de despliegue: PEFT + Transformers para el adaptador LoRA; `ollama` y `llama.cpp` para la version GGUF standalone segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 v2 Pass@1 (PrismPydantic-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-26B-A4B-PrismPydantic` | 26B totales / ~4B activos (base) | no disponible | 91,20 % | Apache-2.0 | Hugging Face (adaptador LoRA y GGUF) |
| `google/gemma-4-26b-a4b-it` (base) | 26B totales / ~4B activos | no disponible | 87,00 % | Apache-2.0 (segun repo) | Hugging Face |
| `Qwen3.8-27B` | 27B | no disponible | 87,40 % | no disponible | Hugging Face |
| `Gemma-4-31B-IT` | 31B | no disponible | 86,40 % | no disponible | Hugging Face |

La comparativa se limita a la tarea especifica de generacion de modelos Pydantic v2 evaluada por el autor; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se declara soporte multilingue.
- El corpus de entrenamiento es 100 % sintetico y generado por un pipeline dual-model, lo que puede introducir sesgos de distribucion hacia los dominios sintetizados y no reflejar la diversidad de codigo real.
- Riesgo de alucinacion en la generacion de validadores o esquemas fuera de los 14 dominios de entrenamiento; el rendimiento en dominios no vistos se degrada (Hidden-6: 92,00 % frente a Visible-6: 96,20 %).
- El adaptador requiere cargar el modelo base `google/gemma-4-26b-a4b-it` para su uso con PEFT; no es un modelo autonomo.
- Para despliegue local con `ollama` o `llama.cpp` es necesario usar el repositorio GGUF separado.
- La licencia Apache-2.0 se declara en el repositorio; conviene verificar las condiciones de la licencia del modelo base antes de uso comercial en produccion.
- El modelo esta especializado en Pydantic v2 y rechaza sintaxis v1; no es adecuado para tareas generales de generacion de codigo fuera de ese dominio sin validacion adicional.
- No se dispone de informacion sobre longitud de contexto, requisitos de hardware ni latencia, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPydantic
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Corpus relacionado PrismExtract: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Corpus relacionado PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
