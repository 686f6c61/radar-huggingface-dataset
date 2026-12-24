# flintglass/Gemma-4-E4B-PrismJMESPath

## Resumen

Gemma-4-E4B-PrismJMESPath es un adaptador LoRA PEFT de ajuste fino supervisado (SFT) sobre el modelo base google/gemma-4-e4b-it, desarrollado por el usuario flintglass. Su proposito es especializar al modelo en la generacion de consultas JMESPath correctas sobre payloads JSON propios de entornos Cloud y DevOps (AWS CLI, Azure CLI, Kubernetes), un nicho donde los modelos generalistas fallan con frecuencia.

El adaptador se entrena exclusivamente con el corpus sintetico flintglass/PrismJMESPath-Hard-Corpus, compuesto por consultas JMESPath verificadas mediante ejecucion real con la libreria Python jmespath sobre tres payloads por tarea (uno visible y dos ocultos con casos limite: valores nulos, claves opcionales ausentes, arrays vacios y valores frontera). El checkpoint publicado corresponde a la epoca 3, seleccionada por el mejor Pass@1 de validacion (75,33 % en 300 tareas).

Es relevante porque demuestra que un adaptador compacto (repo de 0,6 GB) sobre un modelo de 4B puede superar ampliamente a modelos frontera de decenas o cientos de miles de millones de parametros en una tarea estructurada concreta: 81,60 % de Pass@1 frente al 47,20 % de Gemma-4-31B-IT o el 40,80 % de DeepSeek-V3.2, con un 9,1 % menos de tokens medios generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer decoder-only (modelo base google/gemma-4-e4b-it) |
| Parametros totales | No disponible (el adaptador pesa 0,6 GB; los parametros del modelo base no se detallan en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo; el autor publica cuantizaciones GGUF en flintglass/Gemma-4-E4B-PrismJMESPath-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado con SFT sobre google/gemma-4-e4b-it. No se modifican los pesos del modelo base: el adaptador se carga con PeftModel.from_pretrained sobre el checkpoint original y puede fusionarse para inferencia local con llama.cpp u Ollama, tal como indica el autor en el enlace al repositorio GGUF.

Los datos de entrenamiento provienen integramente de flintglass/PrismJMESPath-Hard-Corpus, un corpus 100 % sintetico con consultas JMESPath verificadas por ejecucion (tres payloads por tarea, 1.500 ejecuciones JSON en la evaluacion de test) cubriendo 14 dominios de Cloud y DevOps. La generacion del corpus se realizo con un pipeline dual basado en jmespath como oraculo de ejecucion, usando google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Los splits de entrenamiento, validacion y test usan dominios Cloud/DevOps estrictamente disjuntos para evitar fuga de datos. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de consultas JMESPath sobre documentos JSON, orientadas a extraccion de campos, filtrado, proyecciones y transformaciones.
- Especializacion en payloads de herramientas Cloud y DevOps: AWS CLI, Azure CLI y Kubernetes, con tags asociados en la model card.
- Manejo robusto de casos limite: valores null, claves opcionales ausentes, arrays vacios y valores frontera, segun la evaluacion con payloads ocultos.
- Generacion de texto y modo conversacional (pipeline text-generation, tag conversational heredado del modelo base).
- Verificacion por ejecucion: las respuestas se evaluan ejecutando la consulta con la libreria Python jmespath, lo que implica que el modelo aprende sintaxis exacta y semantica de la libreria.
- Capacidades generales heredadas del modelo base google/gemma-4-e4b-it: no detalladas en la informacion proporcionada.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito en esta ficha.

## Casos de uso

- Extraccion de campos de salidas de AWS CLI en scripts de automatizacion: el modelo convierte descripciones en lenguaje natural ("obten el ARN de todas las instancias en ejecucion") en expresiones JMESPath ejecutables sobre JSON de `aws ec2 describe-instances`, reduciendo errores de sintaxis frente a modelos generalistas.
- Filtrado de manifiestos y salidas de Kubernetes: generar queries JMESPath sobre JSON de `kubectl get pods -o json` para listar pods por namespace, estado o etiqueta, con manejo correcto de arrays vacios y campos opcionales ausentes.
- Pipelines CI/CD de normalizacion de configuracion: transformar salidas JSON de Azure CLI (`az` commands) en subconjuntos limpios antes de validaciones o despliegues, aprovechando la verificacion por ejecucion del corpus de entrenamiento.
- Asistentes de documentacion interna para equipos DevOps: integrar el adaptador en una herramienta que sugiera expresiones JMESPath a partir de un ejemplo de payload y una pregunta del usuario, con un modelo de 4B que cabe en hardware modesto.
- Evaluacion comparativa de generacion de codigo de consulta: servir como referencia para medir el efecto del ajuste fino en tareas estructuradas frente al modelo base y a modelos frontera, replicando el banco PrismJMESPath-Hard.
- Agentes de automatizacion de consultas a APIs REST que devuelven JSON: usar la salida del modelo como filtro intermedio seguro antes de procesar respuestas voluminosas, reduciendo el tamano de datos enviados a etapas posteriores.
- Generacion de tests unitarios para expresiones JMESPath: el modelo puede producir consultas candidatas que luego se validan en CI con la libreria jmespath, encajando en un flujo ejecucion-en-bucle.

## Benchmarks y rendimiento

Evaluacion sobre el test set PrismJMESPath-Hard (`hard_test`, n = 500 tareas, 1.500 ejecuciones JSON, 4 dominios no vistos), temperatura 0,0 y max_tokens 256:

| Modelo | All-3-Payload Pass@1 | Sample Exact | Hidden-2 Exact | JMESPath valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismJMESPath (Ep. 3) | 81,60 % | 89,80 % | 81,80 % | 93,20 % | 56,0 |
| google/gemma-4-e4b-it (base sin ajustar) | 7,80 % | 9,40 % | 7,80 % | 17,40 % | 61,6 |
| google/gemma-4-31b-it | 47,20 % | 54,20 % | 47,40 % | 58,20 % | 64,5 |
| deepseek/deepseek-v3.2 | 40,80 % | 47,20 % | 40,80 % | 58,20 % | 54,0 |
| openai/gpt-oss-120b | 39,60 % | 46,20 % | 40,00 % | 44,60 % | 222,4 |
| qwen/qwen3.6-35b-a3b | 27,60 % | 32,40 % | 27,80 % | 58,80 % | 56,0 |
| qwen/qwen3.8-27b | 10,20 % | 11,80 % | 10,20 % | 34,80 % | 54,4 |

Notas: ganancia de +73,80 puntos porcentuales frente al modelo base. El checkpoint se selecciono sobre validation.jsonl (300 tareas) con 75,33 % de Pass@1. Los baselines frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,6 GB; para inferencia hay que cargar ademas el modelo base google/gemma-4-e4b-it. La VRAM necesaria para el base no consta en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del base (4B) es esperable que quepa en GPU consumer, pero el dato concreto no figura en la ficha del autor.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el base, segun el snippet de la model card), llama.cpp y Ollama con la version fusionada publicada en flintglass/Gemma-4-E4B-PrismJMESPath-GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible. Como referencia indirecta, el modelo genera una media de 56,0 tokens por tarea en la evaluacion, frente a 61,6 del base y 222,4 de GPT-OSS-120B.

## Comparativa con modelos similares

| Modelo | Tipo | Pass@1 All-3-Payload | Tokens medios | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-E4B-PrismJMESPath | LoRA sobre base 4B | 81,60 % | 56,0 | Apache-2.0 | HF (adaptador + GGUF) |
| Gemma-4-E4B-IT | Base sin ajustar | 7,80 % | 61,6 | No disponible en esta ficha | HF (google/gemma-4-e4b-it) |
| Gemma-4-31B-IT | Modelo generalista grande | 47,20 % | 64,5 | No disponible en esta ficha | HF (google/gemma-4-31b-it) |
| DeepSeek-V3.2 | MoE frontera | 40,80 % | 54,0 | No disponible en esta ficha | API/OpenRouter segun la model card |
| GPT-OSS-120B | Modelo abierto grande | 39,60 % | 222,4 | No disponible en esta ficha | HF (openai/gpt-oss-120b) |
| Qwen3.6-35B-A3B | MoE | 27,60 % | 56,0 | No disponible en esta ficha | HF (qwen/qwen3.6-35b-a3b) |

La comparativa es especifica de la tarea JMESPath sobre PrismJMESPath-Hard; no refleja el rendimiento general de los modelos. Los datos de parametros y contexto de los modelos Qwen y DeepSeek no figuran en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el fine-tune esta orientado a JMESPath sobre JSON Cloud/DevOps; su rendimiento fuera de este dominio, o en otras tareas generales, no esta evaluado y puede degradarse respecto al base.
- Todos los datos de entrenamiento son sinteticos y generados por un pipeline dual de modelos; el autor admite esta distribucion sintetica en la model card. Existe riesgo de sobreajuste al estilo de los payloads generados.
- Idioma: solo ingles segun el campo language. No se garantiza soporte multilingue para las consultas ni las descripciones en lenguaje natural.
- Riesgo de alucinacion de sintaxis JMESPath: aunque el 93,20 % de las salidas son JMESPath validas, un 6,80 % siguen siendo invalidas y requeriran verificacion con ejecucion.
- Los payloads de evaluacion cubren casos limite, pero el dominio de aplicacion practico (salidas reales de AWS CLI, Azure CLI y Kubernetes) puede presentar formas JSON no representadas en el corpus.
- Licencia Apache-2.0 declarada para el adaptador; las condiciones del modelo base google/gemma-4-e4b-it no se detallan en esta ficha y deben verificarse antes de uso comercial en produccion.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad ni mantenimiento observado.
- La evaluacion se realizo con temperatura 0,0; no hay datos sobre robustez con temperaturas mayores o sampling no determinista.
- No hay datos publicados de requisitos de contexto, VRAM ni benchmarks generales; cualquier despliegue en produccion debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJMESPath-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJMESPath-GGUF
- Suite PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Suite PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Suite PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
- Suite PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Modelo Gemma-4-31B-IT: https://huggingface.co/google/gemma-4-31b-it
- GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
- Qwen3.6-35B-A3B: https://huggingface.co/qwen/qwen3.6-35b-a3b
