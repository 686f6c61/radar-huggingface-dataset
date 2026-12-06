# flintglass/Gemma-4-31B-PrismAgent

## Resumen

Gemma-4-31B-PrismAgent es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-31b-it` desarrollado por Flintglass Labs, orientado especificamente a tool calling, function calling y flujos de agentes basados en MCP (Model Context Protocol). El modelo parte de la arquitectura densa de 31B parametros de Gemma 4 y se especializa mediante SFT con LoRA en la generacion de llamadas a herramientas nativas, sintesis de JSON estricto, ejecucion de SQL y razonamiento multi-paso con herramientas.

El problema que aborda es la brecha de rendimiento que presentan los modelos generalistas en tareas de agentes fuera de distribucion (OOD): cadenas de herramientas multi-paso, recuperacion de errores, abstoicion y despacho paralelo. Segun la model card, el ajuste mejora el macro promedio en cuatro suites de agentes de 73,43% a 79,15% sobre 5.377 tareas, con incrementos notables en `PrismMCP-Test` (+16,70 puntos) y reducciones de tokens de salida de hasta el 36%.

Es relevante por su licencia Apache-2.0 (heredada del modelo base), su soporte nativo del template de tool calling de Gemma 4 y la disponibilidad de cuantizaciones GGUF verificadas (Q4_K_M de 18 GB, Q5_K_M de 21 GB), lo que lo hace desplegable en hardware de consumo alto. El repositorio ocupa 35,0 GB en safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4, `Gemma4ForConditionalGeneration`) |
| Parametros totales | 31B (dense) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M (18 GB) y Q5_K_M (21 GB) verificados |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de 31B parametros de `google/gemma-4-31b-it`, con capacidad image-text-to-text (multimodal). El ajuste se realizo mediante SFT con LoRA en precision completa BF16 y DDP (Distributed Data Parallel), con rango `r=32`, `alpha=64` y tasa de aprendizaje `4e-5`, sin pasos NaN, y los adaptadores se fusionaron limpiamente en el modelo nativo `Gemma4ForConditionalGeneration`.

El dataset de entrenamiento es una mezcla propietaria denominada "Anti-Over-Abstention Multi-Turn Tool & MCP Mix", disenada para reducir la sobre-abstencion (el modelo pide aclaracion en exceso o evita llamar a herramientas) y mejorar la ejecucion de cadenas de herramientas. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset. El modelo conserva el template nativo de tool calling de Gemma 4 (`<|tool_call>call:...<tool_call|>`), lo que permite usarlo con `apply_chat_template` y el parametro `tools`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Tool calling y function calling nativo con el template de Gemma 4.
- Razonamiento multi-paso con cadenas de herramientas (`multi_step_tool_chain`).
- Sintesis de JSON estricto conforme a JSON-Schema.
- Generacion y ejecucion de SQL (evaluado sobre Live-SQLite).
- Recuperacion de errores y reintentos (`error_recovery_retry`).
- Abstoicion y peticion de aclaracion controladas (`abstention_clarification`).
- Despacho paralelo de herramientas (`parallel_tool_dispatch`).
- Soporte de flujos MCP (Model Context Protocol).
- Capacidades multimodales imagen-texto heredadas del modelo base.
- Capacidades multilingues (etiqueta `multilingual`, aunque el entrenamiento se declara en `en`).

## Casos de uso

- Agentes de atencion al cliente con herramientas: el modelo puede encadenar consultas de estado de pedido, devoluciones y escalado a humano mediante tool calling nativo, con una tasa de abstoicion del 97,71% en la suite de aclaracion, lo que reduce respuestas inventadas.
- Orquestacion de agentes MCP: integracion en servidores MCP para exponer herramientas de negocio (CRM, ERP, bases de datos) y despachar llamadas en paralelo, aprovechando la mejora de +4,61 puntos en `parallel_tool_dispatch`.
- Generacion de JSON estructurado en pipelines: sintesis de payloads conformes a JSON-Schema para APIs, con un 94,80% de exito y un 35% menos de tokens de salida, adecuado para integraciones de bajo coste.
- Automatizacion de consultas SQL: traduccion de lenguaje natural a SQL y ejecucion contra SQLite con validacion programatica, con un 83,50% de exito en ejecucion.
- Agentes de investigacion multi-paso: cadenas de busqueda, lectura y sintesis con recuperacion de errores, gracias a la mejora de +20,72 puntos en `multi_step_tool_chain`.
- Asistentes de codigo con herramientas: invocacion de funciones de compilacion, test y despliegue en pipelines de CI/CD mediante function calling.
- Despliegue en hardware de consumo: las cuantizaciones GGUF Q4_K_M (18 GB) y Q5_K_M (21 GB) permiten ejecucion local con llama.cpp u Ollama en GPUs de 24 GB.

## Benchmarks y rendimiento

Resultados declarados en la model card, evaluados en BF16 con `temperature=0`, template nativo de tool calling y verificadores programaticos (sin LLM-as-a-judge):

| Suite | Tareas | Base `gemma-4-31b-it` | PrismAgent | Delta |
|---|---:|---:|---:|---:|
| Macro promedio 4 suites | 5.377 | 73,43% | 79,15% | +5,72 pts |
| OOD `PrismMCP-Test` (5 skills) | 1.144 | 41,08% (79,1 tok) | 57,78% (51,0 tok) | +16,70 pts (-36% tok) |
| `BFCL Live` | 2.233 | 77,56% (62,4 tok) | 80,52% (39,8 tok) | +2,96 pts (-36% tok) |
| Live-SQLite Execution | 1.000 | 79,10% (37,1 tok) | 83,50% (30,2 tok) | +4,40 pts (-19% tok) |
| Strict JSON-Schema Synthesis | 1.000 | 96,00% (160,9 tok) | 94,80% (103,9 tok) | -1,20 pts (-35% tok) |

Desglose de `PrismMCP-Test`:

| Skill MCP | Base | PrismAgent | Delta |
|---|---:|---:|---:|
| `multi_step_tool_chain` | 41,44% | 62,16% | +20,72 pts |
| `structured_json_synthesis` | 24,90% | 44,83% | +19,93 pts |
| `abstention_clarification` | 77,86% | 97,71% | +19,85 pts |
| `error_recovery_retry` | 40,82% | 54,68% | +13,86 pts |
| `parallel_tool_dispatch` | 36,84% | 41,45% | +4,61 pts |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~62 GB en BF16 (31B parametros), ~18 GB en GGUF Q4_K_M, ~21 GB en GGUF Q5_K_M.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en modelos con 24 GB o mas usando cuantizacion GGUF Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (BF16), llama.cpp y Ollama (GGUF), vLLM y TGI (BF16, sujeto a soporte de la arquitectura Gemma 4).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-PrismAgent | 31B dense | no disponible | Tool calling, MCP, SQL, JSON | Apache-2.0 | HF (safetensors, GGUF) |
| `google/gemma-4-31b-it` (base) | 31B dense | no disponible | Proposito general multimodal | Apache-2.0 | HF |
| Alternativas de agentes de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar contra el modelo base. No se dispone de datos verificables de otros modelos de agentes de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se realizo sobre datos en ingles; el rendimiento multilingue en tool calling no esta evaluado y podria degradarse respecto al modelo base.
- Riesgo de alucinacion en la generacion de argumentos de herramientas y SQL, aunque el modelo esta entrenado para abstenerse y pedir aclaracion.
- El modelo prioriza la accion sobre la aclaracion (anti-over-abstention), lo que podria provocar llamadas a herramientas con informacion incompleta en dominios sensibles.
- La mejora en `parallel_tool_dispatch` es modesta (+4,61 puntos), por lo que el despacho paralelo sigue siendo un punto debil.
- El rendimiento en JSON estricto es ligeramente inferior al base (-1,20 puntos), aunque con menos tokens.
- La longitud de contexto no se especifica en la model card; conviene verificar la del modelo base antes de desplegar en produccion.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de Google.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- Los benchmarks son autoinformados por el autor; no se han replicado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismAgent
- GGUF verificado: https://huggingface.co/flintglass/Gemma-4-31B-PrismAgent-GGUF
- Coleccion Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
