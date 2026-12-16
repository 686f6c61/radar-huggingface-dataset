# flintglass/Gemma-4-E4B-PrismSQLAlchemy

## Resumen

`flintglass/Gemma-4-E4B-PrismSQLAlchemy` es un adaptador LoRA PEFT de tipo SFT (supervised fine-tuning) construido sobre el modelo base `google/gemma-4-e4b-it`. Lo desarrolla el usuario flintglass y esta especializado en la generacion de consultas modernas de SQLAlchemy 2.0 (ORM de Python) para backends, incluyendo contextos de FastAPI. El adaptador se entrena exclusivamente sobre el corpus sintetico `flintglass/PrismSQLAlchemy-Hard-Corpus`, verificado mediante ejecucion dual contra bases de datos.

El modelo resuelve un problema muy concreto: los LLM generalistas producen con frecuencia codigo SQLAlchemy 1.x obsoleto (`session.query()`), recurren a SQL crudo con `text()` o generan consultas que fallan al ejecutarse. Este adaptador corrige ese sesgo y eleva la tasa de exito en tareas de generacion de ORM moderno desde el 15,80% del modelo base hasta el 78,00% en el benchmark propio del autor, con una reduccion del 41,6% en tokens generados.

Es relevante porque demuestra que un ajuste LoRA compacto (repo de 0,6 GB) sobre un modelo pequeno de 4B puede superar en una tarea vertical especializada a modelos frontera de decenas de veces mas parametros, siempre que el dataset de entrenamiento este verificado por ejecucion. La licencia es Apache-2.0 tanto para el adaptador como para el corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma-4-E4B-IT) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base E4B; adaptador LoRA de repo 0,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo; el autor publica una version GGUF en `flintglass/Gemma-4-E4B-PrismSQLAlchemy-GGUF` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) de ajuste supervisado sobre `google/gemma-4-e4b-it`. No se reentrena el modelo base: se anaden matrices de bajo rango sobre las capas del transformer para especializarlo en SQLAlchemy 2.0. El adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en `transformers`, o bien se usa la version GGUF ya fusionada para inferencia local con llama.cpp u Ollama.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismSQLAlchemy-Hard-Corpus`, un corpus 100% sintetico generado por un pipeline "execution-oracle" dual que emplea `google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b` para sintetizar consultas y verificarlas ejecutandolas contra dos bases de datos. El corpus cubre 14 dominios de entrenamiento y reserva dominios disjuntos para validacion y test. La seleccion de checkpoint se hizo por validacion (`validation.jsonl`, 300 tareas), eligiendo la epoca 2 con un Both-DB SA2 Pass@1 del 79,33%. No se documenta uso de RLHF ni DPO; el procedimiento es SFT puro sobre datos verificados por ejecucion.

## Capacidades

- Generacion de codigo Python especializado en SQLAlchemy 2.0 ORM (consultas, relaciones, sesiones, modelos declarativos).
- Rechazo explicito de patrones obsoletos: el entrenamiento penaliza `session.query()` (API 1.x) y los bypass con `text()`.
- Generacion de codigo para backends FastAPI con acceso a datos mediante ORM.
- Razonamiento de esquema: el modelo produce consultas que se ejecutan correctamente contra bases de datos de prueba y contra bases ocultas con casos limite.
- Capacidad conversacional y de generacion de texto heredada del modelo base Gemma-4-E4B-IT.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de consultas ORM en produccion: el modelo transforma descripciones en lenguaje natural o esquemas de tablas en codigo SQLAlchemy 2.0 ejecutable, reduciendo el fallo tipico de los LLM generalistas que emiten `session.query()` obsoleto.
- Migracion de codigo SQLAlchemy 1.x a 2.0: dado un fragmento legado, el modelo puede reescribirlo a la API moderna (`select()`, `Session.execute()`) gracias al entrenamiento contra el corpus que penaliza explicitamente la API antigua.
- Asistente de desarrollo en IDE o CI: integrado como paso de generacion de codigo en un pipeline que valida las consultas generadas ejecutandolas contra una base de datos de test, aprovechando que el modelo fue entrenado con verificacion por ejecucion.
- Endpoints FastAPI con acceso a datos: el modelo genera el codigo de repositorio o capa de acceso a datos para un endpoint, al estar el corpus etiquetado con el dominio `fastapi` y `backend`.
- Generacion de tests de integracion de ORM: el modelo puede producir consultas y aserciones para pruebas de acceso a datos, dado su conocimiento de patrones SQLAlchemy 2.0 verificados.
- Autocompletado especializado en editores: al ser un adaptador LoRA pequeno sobre un modelo 4B, puede desplegarse en local para sugerencias de codigo ORM con baja latencia y sin enviar codigo a la nube.
- Formacion y documentacion tecnica: generacion de ejemplos de consultas SQLAlchemy 2.0 para guias internas, con la ventaja de que las consultas han sido verificadas por ejecucion durante el entrenamiento.

## Benchmarks y rendimiento

Evaluacion sobre `PrismSQLAlchemy-Hard` (`hard_test`, n = 500 tareas, 1.000 ejecuciones SQLAlchemy 2.0 contra dos bases de datos, 4 dominios no vistos). Todos los modelos evaluados con `temperature=0.0` y `max_tokens=768`.

| Modelo | Both-DB SA2 Pass@1 | Sample Exact | Hidden Exact | SA2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismSQLAlchemy` (Ep 2) | 78,00% | 82,00% | 79,20% | 97,40% | 415,2 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 15,80% | 16,80% | 16,00% | 40,40% | 710,8 |
| `DeepSeek-V3.2` | 75,60% | 81,00% | 77,00% | 96,20% | 481,0 |
| `GPT-OSS-120B` | 63,60% | 68,60% | 64,60% | 85,20% | 551,6 |
| `Gemma-4-31B-IT` | 60,80% | 63,80% | 62,00% | 90,00% | 562,7 |
| `Qwen3.8-27B` | 51,20% | 54,00% | 52,00% | 71,20% | 570,1 |
| `Qwen3.6-35B-A3B` | 44,40% | 47,80% | 44,80% | 62,80% | 629,2 |

Nota del autor: los baselines frontera se evaluaron zero-shot sin fine-tuning sobre este corpus, y todos los splits usan dominios de backend disjuntos sintetizados por el mismo pipeline Apache-2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador LoRA ocupa 0,6 GB en disco; el modelo base Gemma-4-E4B-IT en precision completa o cuantizada determina el consumo real.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; el modelo base es de 4B, lo que en principio permite inferencia en GPUs consumer con cuantizacion, pero no se confirma en la informacion.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre el base), y llama.cpp u Ollama mediante la version GGUF publicada en `flintglass/Gemma-4-E4B-PrismSQLAlchemy-GGUF`. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles. El benchmark reporta tokens medios generados (415,2 frente a 710,8 del base), lo que implica menor coste de generacion, pero no se publican latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Both-DB SA2 Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismSQLAlchemy` | Base E4B + LoRA | No disponible | 78,00% | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| `google/gemma-4-e4b-it` (base) | E4B | No disponible | 15,80% | No disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | No disponible | No disponible | 75,60% | No disponible en la informacion | OpenRouter (baseline zero-shot) |
| `Gemma-4-31B-IT` | 31B | No disponible | 60,80% | No disponible en la informacion | Hugging Face |

La comparativa muestra que el adaptador especializado de 4B supera en la tarea vertical a modelos frontera de 27B a 120B evaluados zero-shot, a costa de estar restringido a SQLAlchemy 2.0 en ingles.

## Limitaciones y advertencias

- Entrenado solo en ingles; no se garantiza calidad en otros idiomas.
- Especializacion estrecha: el modelo esta ajustado para SQLAlchemy 2.0 y puede degradar su rendimiento en tareas generales respecto al modelo base Gemma-4-E4B-IT.
- El corpus de entrenamiento es 100% sintetico y generado por el mismo pipeline que se usa para evaluar; los dominios de test son disjuntos, pero la distribucion sintetica puede no reflejar esquemas reales de produccion.
- Riesgo de alucinacion en nombres de tablas, columnas o relaciones no presentes en el esquema proporcionado; se recomienda validar las consultas generadas ejecutandolas contra una base de datos real.
- Los baselines frontera se evaluaron zero-shot sin fine-tuning, por lo que la comparacion no es equivalente a un ajuste de esos modelos sobre el mismo corpus.
- Longitud de contexto no documentada; no se puede garantizar el manejo de esquemas muy extensos.
- Licencia Apache-2.0 para el adaptador y el corpus, pero el uso comercial del modelo base Gemma-4-E4B-IT depende de los terminos de Google, no verificados en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLAlchemy
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQLAlchemy-Hard-Corpus
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQLAlchemy-GGUF
- Corpus hermano PrismPydantic: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
- Corpus hermano PrismGraphQL: https://huggingface.co/datasets/flintglass/PrismGraphQL-Hard-Corpus
