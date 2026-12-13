# Coldstack/json-repair-v1-9b

## Resumen

`json-repair-v1-9b` es un adaptador LoRA en formato GGUF de 64,5 MB desarrollado por Coldstack para el modelo base `Qwen/Qwen3.5-9B`. Su proposito es especializar al modelo en una unica tarea: reparar payloads JSON malformados (truncados, envueltos en markdown, doblemente codificados o con sintaxis incorrecta) y devolverlos como JSON estricto conforme a RFC 8259 que valide contra un JSON Schema proporcionado por el usuario. El adaptador elimina por completo los preambulos conversacionales, los bloques de codigo markdown y los bucles de razonamiento que el modelo base tiende a generar por defecto.

El modelo se distribuye como una "ColdCartridge", un formato propietario de adaptador LoRA que se carga sobre el modelo base cuantizado `Qwen3.5-9B-Q4_K_M.gguf` mediante `llama-server`. Segun la model card, el adaptador ocupa 304 tensores con rango 16 y esta firmado con Ed25519. La relevancia practica del modelo reside en que convierte una tarea de post-procesado fragil (parsear y reparar JSON generado por LLM) en una llamada determinista de bajo coste que, segun las metricas del autor, iguala a modelos frontier como Claude Opus 5.5 y Sonnet 5.5 en validez de esquema.

La propuesta de valor es concreta: cero coste por llamada, latencia de 1,89 s en una RTX 3090 y un 37 % menos de tokens de salida que Opus 5.5, manteniendo un 100 % de validez RFC 8259 y de esquema estricto en el conjunto de evaluacion de 40 tareas del autor. Todo el material de evaluacion (prompts, grader determinista y salidas crudas) esta publicado en el repositorio para permitir la reproduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre transformer decoder-only `Qwen/Qwen3.5-9B` |
| Parametros totales | 32.243.712 (adaptador); modelo base 9B (no disponible el desglose exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF; adaptador en GGUF, modelo base en Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (`json-repair-v1-9b.adapter.gguf`, 64.508.320 bytes, 304 tensores) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base `Qwen/Qwen3.5-9B`, un transformer decoder-only. El adaptador se serializa en GGUF y se carga junto al modelo base cuantizado Q4_K_M en `llama-server`, sin necesidad de flags especiales ni system prompt. El bundle firmado (`json-repair-v1-9b.cold.tar.gz`, 58.585.131 bytes) incluye firma Ed25519 y pasa un escaneo de seguridad estatico (`cold-cartridge scan`) con estado CLEAN y cero hallazgos.

El entrenamiento se realizo sobre un corpus de referencia de 300 ejemplos (`train_corpus_300.jsonl.gz`) orientado a reparacion de JSON y coercion de esquema. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. La innovacion tecnica principal no esta en la arquitectura sino en el objetivo de entrenamiento: suprimir el modo de razonamiento del modelo base (que en configuracion por defecto genera 12.743 palabras de "thinking" y falla el 100 % de las tareas) y forzar salida JSON directa y sin preambulo. El adaptador se evalua con un grader determinista de 7 puertas en Python, sin juez LLM.

## Capacidades

- Reparacion de JSON malformado: corrige truncamientos, comillas sin escapar, comas finales, sintaxis tipo Python (True/False/None) y payloads doblemente codificados.
- Coercion de tipos contra JSON Schema: convierte tipos (string a numero, numero a string, etc.) para satisfacer el esquema estricto.
- Eliminacion de ruido: retira bloques markdown, preambulos conversacionales y texto envolvente alrededor del JSON.
- Mapeo de claves: reconcilia nombres de campo del payload de entrada con los del esquema destino.
- Cero invencion de valores: no inventa campos ni valores ausentes (97,5 % en el conjunto de evaluacion del autor).
- Supresion de bucles de razonamiento: cero palabras de "thinking" en las 40 tareas evaluadas.
- Salida estricta RFC 8259: JSON valido sin fences ni texto adicional.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles, segun la informacion disponible.

## Casos de uso

- Reparacion de salidas de LLM en pipelines de extraccion: cuando un modelo generativo devuelve JSON truncado o envuelto en markdown, este adaptador lo normaliza antes de pasarlo al parser downstream, evitando excepciones en produccion.
- Validacion y coercion contra esquema en ingestion de datos: dado un payload externo que no cumple el JSON Schema esperado, el modelo lo reescribe con los tipos correctos y las claves mapeadas.
- Recuperacion de streams truncados: en respuestas por streaming que se cortan a mitad de objeto, el adaptador reconstruye el JSON completo a partir del fragmento disponible (5/7 en la categoria `truncated_stream_recovery`).
- Limpieza de datos legados: normalizacion de registros almacenados con sintaxis tipo Python o doble codificacion a JSON estricto antes de cargarlos en una base de datos o API.
- Preprocesado en agentes y orquestadores: insercion como paso de saneamiento entre la salida de un LLM y una llamada a herramienta que exige JSON valido, con coste cero por llamada.
- Servicio de reparacion self-hosted: despliegue en `llama-server` sobre una RTX 3090 para ofrecer un endpoint interno de reparacion de JSON con latencia de ~1,9 s y sin dependencia de APIs externas.
- Evaluacion y test de contratos de API: generacion de payloads conformes a esquema para pruebas de integracion a partir de entradas corruptas.

## Benchmarks y rendimiento

Resultados del autor sobre 40 tareas de reparacion de JSON no vistas, con grader determinista de 7 puertas:

| Modelo y modo | 7 puertas | JSON RFC 8259 valido | Esquema estricto valido | Cero invencion | Tokens salida | Latencia |
|---|---:|---:|---:|---:|---:|---:|
| `json-repair-v1-9b` (default, sys vacio) | 38/40 (95,0 %) | 40/40 (100 %) | 40/40 (100 %) | 39/40 (97,5 %) | 155,6 | 1,89 s |
| `json-repair-v1-9b` (`--reasoning off`) | 36/40 (90,0 %) | 40/40 (100 %) | 39/40 (97,5 %) | 38/40 (95,0 %) | 152,5 | 1,86 s |
| `claude-opus-5-5` | 39/40 (97,5 %) | 40/40 (100 %) | 40/40 (100 %) | 39/40 (97,5 %) | 248,1 | 2,50 s |
| `claude-sonnet-5-5` | 39/40 (97,5 %) | 40/40 (100 %) | 40/40 (100 %) | 39/40 (97,5 %) | 227,7 | 2,16 s |
| `Qwen3.5-9B` stock (`--reasoning off`) | 29/40 (72,5 %) | 40/40 (100 %) | 33/40 (82,5 %) | 32/40 (80,0 %) | 239,6 | no disponible |
| `Qwen3.5-9B` stock (default, sys vacio) | 0/40 (0,0 %) | 0/40 (0,0 %) | 0/40 (0,0 %) | 0/40 (0,0 %) | 768,0 | no disponible |

Desglose por categoria (7 puertas):

| Categoria | Adaptador | Opus/Sonnet 5.5 | Qwen stock (`--reasoning off`) |
|---|---:|---:|---:|
| `truncated_stream_recovery` | 5/7 (71,4 %) | 6/7 (85,7 %) | 1/7 (14,3 %) |
| `nested_arrays_and_escaped_text` | 6/6 (100 %) | 6/6 (100 %) | 3/6 (50,0 %) |
| `strict_schema_type_coercion` | 7/7 (100 %) | 7/7 (100 %) | 6/7 (85,7 %) |
| `key_mapping_and_zero_invention` | 6/6 (100 %) | 6/6 (100 %) | 5/6 (83,3 %) |
| `syntax_soup_and_pythonisms` | 7/7 (100 %) | 7/7 (100 %) | 7/7 (100 %) |
| `markdown_chatter_and_double_encoded` | 7/7 (100 %) | 7/7 (100 %) | 7/7 (100 %) |

## Requisitos de hardware

- VRAM estimada: el adaptador anade 64,5 MB sobre el modelo base; el grueso corresponde a `Qwen3.5-9B-Q4_K_M.gguf`, que requiere aproximadamente 6-7 GB en Q4_K_M (estimacion segun tamano del modelo base; no confirmada en la model card).
- GPU recomendadas: el autor reporta latencia en RTX 3090 (1,89 s). Cabe en GPUs consumer con 8 GB o mas en cuantizacion Q4_K_M; para mayor margen se recomienda 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090).
- Cabe en GPU consumer: si, en RTX 3090 y previsiblemente en cualquier GPU con 8 GB o mas en Q4_K_M.
- Opciones de despliegue: `llama-server` (llama.cpp) con el loader `cold-cartridge` del repositorio `ColdStack-dev/coldstack`; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 1,89 s de media por tarea en RTX 3090 con 155,6 tokens de salida de media; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | 7 puertas (40 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `json-repair-v1-9b` | 9B base + LoRA 64,5 MB | no disponible | 38/40 (95,0 %) | Apache-2.0 | Hugging Face (GGUF) |
| `claude-opus-5-5` | no disponible | no disponible | 39/40 (97,5 %) | propietaria | API de Anthropic |
| `claude-sonnet-5-5` | no disponible | no disponible | 39/40 (97,5 %) | propietaria | API de Anthropic |
| `Qwen3.5-9B` stock | 9B | no disponible | 29/40 (72,5 %) con `--reasoning off` | no disponible | Hugging Face |

## Limitaciones y advertencias

- El conjunto de evaluacion es de 40 tareas y fue disenado por el propio autor; los resultados no han sido replicados de forma independiente.
- La peor categoria es `truncated_stream_recovery` (5/7, 71,4 %), por debajo de Opus y Sonnet 5.5 (6/7); la recuperacion de streams cortados no es fiable al 100 %.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni numero de tokens; no disponible.
- Riesgo de alucinacion de valores: aunque declara 97,5 % de cero invencion, un 2,5 % de las tareas genero valores no presentes en la entrada.
- Dependencia del formato propietario ColdCartridge y del loader `coldstack`; no es un adaptador PEFT estandar cargable directamente en transformers.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen/Qwen3.5-9B` antes de desplegar en produccion.
- El adaptador esta atado a una version concreta del modelo base (`base_sha256` fijado); cambios en el base pueden romper la compatibilidad.
- No soporta tool calling, agentes ni vision; su alcance es exclusivamente la reparacion de JSON.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/json-repair-v1-9b
- Homepage: https://coldstack.dev
- Repositorio del loader: https://github.com/ColdStack-dev/coldstack
- Conjunto de evaluacion: `eval_prompts_40.jsonl` (en el repositorio de Hugging Face)
- Grader determinista: `eval_json_repair.py` (en el repositorio de Hugging Face)
- Corpus de entrenamiento: `train_corpus_300.jsonl.gz` (en el repositorio de Hugging Face)
- Salidas crudas: `raw_outputs_stranger_on_t0.jsonl.gz`, `raw_outputs_stock_compat_off.jsonl.gz`, `raw_outputs_claude_opus_5_5.jsonl.gz`, `raw_outputs_claude_sonnet_5_5.jsonl.gz` (en el repositorio de Hugging Face)
