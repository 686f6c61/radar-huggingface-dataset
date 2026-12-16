# flintglass/Gemma-4-E4B-PrismJMESPath

## Resumen

`flintglass/Gemma-4-E4B-PrismJMESPath` es un ajuste fino mediante LoRA SFT del modelo `google/gemma-4-e4b-it`, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Su proposito es especializar al modelo base en la generacion de expresiones JMESPath correctas para consulta y extraccion de datos sobre documentos JSON, con enfasis en contextos de Cloud y DevOps (AWS CLI, Azure CLI, Kubernetes).

El modelo se entrena exclusivamente sobre el corpus sintetico `flintglass/PrismJMESPath-Hard-Corpus`, compuesto por consultas JMESPath verificadas por ejecucion sobre tres payloads JSON en 14 dominios de Cloud y DevOps. El resultado es una mejora sustancial frente al modelo base en tareas de JMESPath: pasa de un 7,80% de acierto All-3-Payload Pass@1 a un 81,60% en el conjunto de evaluacion `hard_test` (500 tareas, 1.500 ejecuciones de payload).

Se distribuye en BF16 (el checkpoint principal) y existe una version cuantizada en GGUF publicada en el repositorio hermano `flintglass/Gemma-4-E4B-PrismJMESPath-GGUF`. El idioma de trabajo es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-e4b-it`; no se detallan aspectos internos en la informacion disponible) |
| Parametros totales | no disponible (el nombre indica variante E4B del modelo base, sin cifra explicita) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint principal; versiones GGUF en el repositorio `flintglass/Gemma-4-E4B-PrismJMESPath-GGUF` (niveles no especificados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16) y GGUF (repositorio cuantizado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA SFT sobre `google/gemma-4-e4b-it`. No se documenta en la informacion disponible la arquitectura interna detallada del modelo base (numero de capas, dimensiones, mecanismo de atencion ni si incorpora innovaciones como decodificacion especulativa o atencion lineal).

El entrenamiento utiliza exclusivamente el corpus sintetico `flintglass/PrismJMESPath-Hard-Corpus`, generado por un pipeline dual-model con oraculo de ejecucion `jmespath` bajo licencia Apache-2.0 (`google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`). El corpus contiene consultas JMESPath verificadas por ejecucion sobre tres payloads JSON en 14 dominios de Cloud y DevOps. El checkpoint seleccionado es la epoca 3, elegido estrictamente segun `validation.jsonl` (300 tareas, con mejor val All-3-Payload Pass@1 de 75,33%). No se informa de uso de RLHF ni DPO.

## Capacidades

- Generacion de expresiones JMESPath para consulta y extraccion de datos JSON.
- Especializacion en dominios Cloud y DevOps: AWS CLI, Azure CLI y Kubernetes, entre los 14 dominios de entrenamiento.
- Generacion de texto general heredada del modelo base `google/gemma-4-e4b-it`.
- Capacidad de producir expresiones validas verificables por ejecucion (93,20% de expresiones JMESPath validas en `hard_test`).
- Robustez frente a payloads con casos limite: valores nulos, claves o etiquetas opcionales ausentes, arrays vacios y valores frontera (segun la evaluacion sobre dos payloads ocultos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de consultas AWS CLI: el modelo genera filtros JMESPath para `--query` en comandos de AWS CLI, reduciendo el tiempo de construccion manual de expresiones sobre respuestas JSON de servicios como EC2, S3 o IAM.
- Filtrado de salidas de Azure CLI: integrado en scripts de operaciones que procesan respuestas JSON de Azure, el modelo produce expresiones JMESPath para extraer campos concretos de recursos desplegados.
- Extraccion de datos de `kubectl` en formato JSON: el modelo genera consultas JMESPath para obtener estado de pods, deployments o configmaps a partir de salidas JSON de Kubernetes, util en pipelines de observabilidad.
- Asistentes de desarrollo para DevOps: un asistente que, dada una pregunta en lenguaje natural sobre un JSON de infraestructura, devuelve la expresion JMESPath correspondiente, aprovechando el 81,60% de acierto All-3-Payload Pass@1 en el conjunto de evaluacion.
- Validacion y reparacion de consultas JMESPath: el modelo puede generar expresiones alternativas cuando una consulta falla, gracias a su entrenamiento con verificacion por ejecucion.
- Procesamiento de respuestas JSON en pipelines CI/CD: extraccion de campos de manifiestos o salidas de herramientas CLI dentro de flujos automatizados, con un consumo medio de 56,0 tokens por respuesta, adecuado para entornos de baja latencia.
- Generacion de expresiones sobre payloads con datos incompletos: su robustez en payloads con nulos, claves ausentes y arrays vacios (81,80% de acierto en los dos payloads ocultos) lo hace util en entornos reales donde las respuestas JSON no son uniformes.

## Benchmarks y rendimiento

Evaluacion sobre `PrismJMESPath-Hard` (`hard_test`, n = 500 tareas / 1.500 ejecuciones de payload JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=256`, verificada mediante ejecucion real de `jmespath` en Python:

| Modelo | All-3-Payload Pass@1 | Sample Exact | Hidden-2 Exact | Valid JMESPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-E4B-PrismJMESPath` (Ep 3) | 81,60% | 89,80% | 81,80% | 93,20% | 56,0 |
| `google/gemma-4-e4b-it` (base sin ajustar) | 7,80% | 9,40% | 7,80% | 17,40% | 61,6 |
| `Gemma-4-31B-IT` | 47,20% | 54,20% | 47,40% | 58,20% | 64,5 |
| `DeepSeek-V3.2` | 40,80% | 47,20% | 40,80% | 58,20% | 54,0 |
| `GPT-OSS-120B` | 39,60% | 46,20% | 40,00% | 44,60% | 222,4 |
| `Qwen3.6-35B-A3B` | 27,60% | 32,40% | 27,80% | 58,80% | 56,0 |
| `Qwen3.8-27B` | 10,20% | 11,80% | 10,20% | 34,80% | 54,4 |

Los modelos frontera de OpenRouter se evaluaron en modo zero-shot sin ajuste fino sobre el corpus. La seleccion del checkpoint (epoca 3) se realizo sobre `validation.jsonl` con un mejor val All-3-Payload Pass@1 de 75,33%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de una variante E4B en BF16, la huella de pesos se situa en el orden de varios GB, pero no se proporciona cifra concreta en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; la existencia de una version GGUF sugiere despliegue en equipos con GPU de consumo mediante llama.cpp u Ollama, pero no se detallan niveles de cuantizacion ni requisitos concretos.
- Opciones de despliegue: el formato safetensors permite despliegue con frameworks estandar de Hugging Face (vLLM, TGI); el repositorio GGUF permite llama.cpp u Ollama. No se especifican configuraciones concretas en la informacion disponible.
- Latencia y throughput: no disponible. El dato de Avg Tokens (56,0 en la evaluacion) indica respuestas cortas, pero no se informa de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3-Payload Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flintglass/Gemma-4-E4B-PrismJMESPath` | no disponible (variante E4B) | no disponible | 81,60% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| `google/gemma-4-e4b-it` (base) | no disponible (variante E4B) | no disponible | 7,80% | no disponible en la informacion | Hugging Face |
| `Gemma-4-31B-IT` | 31B (segun nombre) | no disponible | 47,20% | no disponible en la informacion | Hugging Face |
| `DeepSeek-V3.2` | no disponible | no disponible | 40,80% | no disponible en la informacion | OpenRouter |
| `GPT-OSS-120B` | 120B (segun nombre) | no disponible | 39,60% | no disponible en la informacion | OpenRouter |

La comparativa se limita a la tarea JMESPath evaluada en `PrismJMESPath-Hard`; no se dispone de datos de contexto, parametros exactos ni licencias de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar expresiones JMESPath sintacticamente validas pero semanticamente incorrectas; en la evaluacion, el 6,80% de las expresiones generadas no son JMESPath validas y el 18,20% no supera los payloads ocultos con casos limite.
- Limitaciones de contexto o idioma: el modelo esta orientado al ingles; no se documenta soporte multilingue ni longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; el modelo base `google/gemma-4-e4b-it` puede tener condiciones adicionales no detalladas en la informacion disponible.
- Caveat de distribucion sintetica: todos los splits provienen de dominios Cloud/DevOps disjuntos sintetizados por el mismo pipeline dual-model con oraculo de ejecucion; el rendimiento en dominios reales fuera de esa distribucion no esta verificado.
- Caveat de evaluacion: los modelos frontera de la comparativa se evaluaron zero-shot sin ajuste fino sobre el corpus, por lo que la comparacion no es completamente equivalente en esfuerzo de adaptacion.
- Uso en produccion: no se han publicado datos de latencia, throughput ni requisitos de hardware; conviene validar el comportamiento en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath
- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Suite Flintglass Prism: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus · https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
