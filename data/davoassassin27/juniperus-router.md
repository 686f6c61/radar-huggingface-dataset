# Davoassassin27/juniperus-router

## Resumen

Juniperus Router v1 es un adaptador LoRA de tipo router desarrollado por Davoassassin27 sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct (Apache-2.0). Su funcion es convertir una peticion en lenguaje natural junto con un pequeno contexto de proyecto o tarea en una unica decision JSON validada: intencion, proyecto, tarea, agente destino, estrategia de worktree, estado del bucle y criterio de exito. Forma parte de Oni, un entorno de desarrollo agentico local-first.

El modelo no ejecuta acciones: su salida es una previsualizacion que un humano debe confirmar antes de fusiones o acciones destructivas. Se distribuye como adaptador LoRA (33,6 MiB) y como GGUF cuantizado Q4_K_M (379,4 MiB), pensado para ejecutarse en local en CPU o GPU de consumo como sidecar de Oni o mediante llama.cpp/Ollama.

Su relevancia actual radica en que demuestra un enfoque de enrutamiento determinista y auditable para agentes de codigo: un modelo de 0,5B con 8,8M de parametros entrenables que supera a una linea base de reglas en intencion (89,5% frente a 73,7%) y coincidencia exacta (85,3% frente a 73,7%) sobre 190 ejemplos de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (pesos del adaptador LoRA: 8.798.208 parametros entrenables, 1,75% del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuracion recomendada de llama-server; max sequence length de entrenamiento: 768 |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador en safetensors sin cuantizar |
| Idiomas soportados | en, es |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros con licencia Apache-2.0. El adaptador se aplica a todas las proyecciones de atencion y MLP con rango r=16, alpha=32 y dropout 0,05, lo que da 8.798.208 parametros entrenables (1,75% del total). El entrenamiento se realizo en CPU durante 200 actualizaciones con batch 1, tasa de aprendizaje 1e-4 y una duracion total de 2.244 segundos.

Los datos proceden del dataset Davoassassin27/juniperus-router-dataset: 512 ejemplos de entrenamiento y 51 de validacion, con longitud maxima de secuencia 768 tokens. 263 de las 512 secuencias de entrenamiento alcanzaron el limite de 768 tokens, por lo que el prompt se recorta por la izquierda manteniendo la completacion JSON; los contextos muy largos pierden tokens iniciales del prompt. La perdida final de entrenamiento fue 0,0214 y la mejor de validacion 0,0183. La cuantizacion Q4_K_M se genero con llama.cpp (commit e43fe3b). El autor advierte explicitamente que se trata de una v1 pequena entrenada en CPU, no de un modelo de produccion, y recomienda reentrenar en GPU con una muestra mayor antes de depender de el.

## Capacidades

- Generacion de texto estructurado: produce una unica decision JSON validada contra un esquema Pydantic/JSON Schema.
- Enrutamiento de intenciones: clasifica entre `spawn_agent`, `query_status`, `merge_worktree`, `retry_task`, `cancel_task`, `discard_task`, `list_projects`, `help` y `unknown`.
- Extraccion de campos del contrato: `agent_target`, `model_override`, `worktree_strategy`, `branch_name`, `project_ref`, `task_ref`, `task_prompt`, `loop_status`, `max_iterations`, `success_criterion` y `reasoning`.
- Soporte de tool-use y agentes: pensado como router para un entorno agentico (Oni) que decide que agente y que estrategia de worktree usar.
- Multilingue limitado: ingles y espanol.
- Invariantes de seguridad integradas en el contrato: `main_direct` no es una salida valida (se degrada a rama aislada y estado `needs_human`), `branch_name` siempre empieza por `oni/`, `max_iterations` se limita a 1..6 y las acciones sobre tareas requieren `task_ref`.
- Modo de previsualizacion: la salida nunca se ejecuta automaticamente; requiere confirmacion humana para fusiones y acciones destructivas.
- No dispone de vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de peticiones en un entorno de desarrollo agentico local: el modelo recibe un bloque `CONTEXT` y un `PEDIDO:` y devuelve la intencion y los parametros de la tarea. Es adecuado porque su salida es un JSON estricto con esquema fijo y validacion obligatoria antes de cualquier accion.
- Sidecar local de Oni sin conexion: con el GGUF Q4_K_M (379,4 MiB) se despliega en llama.cpp u Ollama en el puerto 7767 y Oni lo consulta via `ONI_JUNIPERUS_URL`. Si el sidecar no responde o devuelve `degraded`, Oni usa su fallback determinista de reglas.
- Clasificacion de comandos de gestion de tareas: distinguir entre lanzar un agente, consultar estado, reintentar, cancelar o descartar una tarea, con extraccion de `task_ref` y `project_ref` para evitar acciones sobre la tarea equivocada.
- Gestion de ramas y worktrees: decidir estrategia de aislamiento (`isolated_branch`) y generar nombres de rama con prefijo `oni/`, sin permitir escritura directa en `main`.
- Control de bucles de agente: fijar `loop_status` y `max_iterations` (1 a 6) y un `success_criterion` para acotar reintentos en pipelines de ejecucion automatica.
- Filtro de seguridad previo a acciones destructivas: marcar como `needs_human` cualquier peticion ambigua o sin `task_ref`, de modo que un humano confirme fusiones o borrados.
- Evaluacion comparativa de routers: usar el contrato y el informe de evaluacion (`eval/report.md`) como referencia para comparar modelos de enrutamiento frente a una linea base de reglas.

## Benchmarks y rendimiento

Evaluacion sobre `data/processed/test.jsonl` (190 ejemplos de la misma distribucion de generacion), motor `llama-server` con el GGUF Q4_K_M, temperatura 0, formato de respuesta JSON, CPU con 8 hilos y sin etiquetas oracle en inferencia.

| Backend | Ejemplos | JSON OK | Esquema OK | Intencion | Exacto | Violaciones de seguridad | p50 | p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Juniperus v1 Q4_K_M | 190 | 100% | 100% | 89,5% | 85,3% | 4 | 2.360 ms | 3.447 ms |
| mock / rules-v1 | 190 | 100% | 100% | 73,7% | 73,7% | 5 | 0,04 ms | 0,04 ms |
| oracle (etiquetas gold) | 190 | 100% | 100% | 100% | 100% | 0 | 0 ms | 0 ms |

El resultado de oracle es una comprobacion del contrato, no una afirmacion del modelo. Juniperus v1 supera a la linea base de reglas en intencion (89,5% frente a 73,7%) y en coincidencia exacta (85,3% frente a 73,7%). Las 4 violaciones de seguridad corresponden a peticiones que nombraban una tarea por titulo; el modelo devolvio `unknown` sin `task_ref`, por lo que la decision quedo en `needs_human` y no se propuso ninguna accion insegura. El informe completo con metricas por intencion, precision por campo, matriz de confusion y muestras de fallo esta publicado en `eval/report.md` y `eval/report.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 379,4 MiB en disco y cabe holgadamente en cualquier GPU de consumo; el adaptador LoRA en safetensors ocupa 33,6 MiB y requiere cargar el modelo base Qwen2.5-0.5B-Instruct (en bf16, aproximadamente 1 GB de pesos).
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU con 1-2 GB de VRAM libre es suficiente. El autor evaluo en CPU con 8 hilos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -m juniperus-v1.Q4_K_M.gguf --host 127.0.0.1 --port 7768 -c 2048 --jinja`), Ollama, sidecar de Oni (`uv run juniperus serve --backend llama --model-path ... --port 7767`) y Transformers + PEFT con el adaptador safetensors.
- Latencia y throughput estimados: p50 de 2.360 ms y p95 de 3.447 ms en CPU con 8 hilos y Q4_K_M (temperatura 0, formato JSON). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juniperus Router v1 (Q4_K_M) | 0,5B base + 8,8M LoRA | 2048 (config. recomendada) | Intencion 89,5%, exacto 85,3% (190 ejemplos) | MIT | Hugging Face, GGUF y adapter |
| rules-v1 (linea base de reglas de Oni) | No aplica | No aplica | Intencion 73,7%, exacto 73,7% | Incluida en Oni | Repositorio Oni |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | 32.768 (segun Qwen2.5) | No disponible para esta tarea (no entrenado en el contrato) | Apache-2.0 | Hugging Face |

No se dispone de datos de otros routers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos y no revisados por humanos.
- Entrenamiento pequeno en CPU (200 actualizaciones) sobre un modelo de 0,5B; el autor lo califica explicitamente como no apto para produccion sin reentrenamiento en GPU y con mas datos.
- Recorte de prompt: 263 de 512 secuencias de entrenamiento alcanzaron el limite de 768 tokens; los contextos muy largos pierden tokens iniciales del prompt, lo que puede degradar la extraccion de referencias.
- Riesgo de alucinacion en campos como `task_ref` o `branch_name`: el contrato exige `task_ref` en acciones sobre tareas, pero el modelo puede devolver `unknown` cuando la tarea se nombra por titulo en lugar de por identificador.
- Ambiguedad de seguridad: las 4 violaciones registradas en la evaluacion se deben a peticiones con titulo de tarea sin `task_ref`; el modelo responde `unknown` y `needs_human`, pero la metrica estricta las cuenta como violacion.
- Cobertura linguistica limitada a ingles y espanol.
- La salida es solo una previsualizacion: nunca debe ejecutarse sin validacion contra el esquema y sin confirmacion humana para fusiones o acciones destructivas.
- El modelo base Qwen2.5-0.5B-Instruct tiene licencia Apache-2.0, compatible con el uso comercial del adaptador MIT; no obstante, la calidad de las decisiones depende del contrato y del fallback determinista de Oni.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Davoassassin27/juniperus-router
- Dataset de entrenamiento: https://huggingface.co/datasets/Davoassassin27/juniperus-router-dataset
- Repositorio Oni: https://github.com/Davoassassin27/oni
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Informe de evaluacion: `eval/report.md` y `eval/report.json` dentro del repositorio del modelo
- Contrato de intenciones: `schema/intent_schema.py` dentro del repositorio del modelo
