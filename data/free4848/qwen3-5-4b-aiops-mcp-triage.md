# free4848/qwen3.5-4b-aiops-mcp-triage

## Resumen

`free4848/qwen3.5-4b-aiops-mcp-triage` es un adaptador LoRA sobre el modelo base `Qwen/Qwen3.5-4B`, publicado por el usuario `free4848` y entrenado con la plataforma Adaption Labs AutoScientist para el Adaptive Intelligence Challenge. Su proposito es especializar un modelo de 4.000 millones de parametros en triaje de incidentes de AIOps e ITSM empresarial, transformando alertas ruidosas de produccion, tickets, avisos CVE o peticiones de cambio (CRQ) en una unica salida JSON estricta conforme al esquema Pydantic `IncidentTriageOutput`.

El adaptador cubre una tarea muy concreta: clasificar el incidente (`infrastructure`, `database`, `network`, `application`, `security_cve`, `change_request`), asignar severidad (`P1` a `P4`), resumir la causa raiz en una frase, emitir una llamada estructurada a una de las ocho herramientas FastMCP de diagnostico y remediacion, marcar si requiere aprobacion humana y anotar el siguiente paso operativo. Es relevante porque demuestra un patron de despliegue muy habitual en 2026: adaptadores pequenos y baratos sobre modelos abiertos de 4B para tareas de tool calling con salida estructurada en dominios de operaciones.

El repositorio se publica bajo licencia Apache 2.0 con la libreria PEFT y pesos en formato safetensors, aunque el tamano del repo figura como 0.0 GB y no hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (modelo base `Qwen/Qwen3.5-4B`) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT / LoRA adapter) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros. La model card indica que el entrenamiento se realizo en Adaption Labs AutoScientist con `training_method="instruction"` y `data_format="chat"`, completando 3.0 iteraciones. El dataset de entrenamiento consta de 1.200 filas curadas, con nombres de entidades disjuntas respecto al split de evaluacion de 200 filas, publicado en `free4848/aiops-itsm-mcp-triage-dataset`.

La progresion de perdida en la mejor iteracion fue de 0,8098 a 0,5859 en entrenamiento y de 0,6686 a 0,5725 en evaluacion. El AutoScientist Best Win Rate reportado es 0,5377. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal no es arquitectonica sino de formato: el adaptador fuerza una salida JSON unica conforme a un esquema Pydantic y una llamada a herramienta FastMCP con argumentos tipados, incluyendo un campo booleano `requires_human_approval` como puerta de seguridad para acciones destructivas.

## Capacidades

- Generacion de texto orientada a triaje de incidentes y tickets ITSM.
- Clasificacion en seis categorias de incidente y cuatro niveles de severidad (P1-P4).
- Produccion de salida JSON estricta conforme al esquema `IncidentTriageOutput`.
- Tool calling estructurado mediante FastMCP sobre ocho herramientas empresariales de diagnostico y remediacion.
- Sintesis de causa raiz en una frase tecnica concisa.
- Puerta de seguridad booleana (`requires_human_approval`) obligatoria para acciones que cambian estado, como reinicios de pods, playbooks Ansible de CVE o failover de replicas de base de datos.
- Generacion de una nota de siguiente accion operativa.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje automatico de alertas de produccion: el modelo recibe alertas ruidosas de monitorizacion y devuelve un JSON con categoria, severidad y causa raiz, lo que permite enrutar el incidente al equipo correcto sin intervencion humana en la primera fase.
- Integracion con sistemas ITSM: la salida JSON estricta encaja directamente en APIs de herramientas como ServiceNow o Jira Service Management, poblando campos de ticket y prioridad de forma consistente.
- Orquestacion de herramientas MCP en pipelines de remediacion: el campo `mcp_tool_call` con argumentos tipados permite que un orquestador ejecute la herramienta seleccionada (diagnostico o remediacion) de forma automatica.
- Gestion de avisos CVE y peticiones de cambio: el modelo distingue entre `security_cve` y `change_request`, y puede proponer playbooks Ansible de parcheo marcando `requires_human_approval=true`.
- Puerta de seguridad en operaciones destructivas: al forzar aprobacion humana para reinicios de pods o failovers de replicas, el adaptador actua como filtro previo en flujos de auto-remediacion.
- Asistente de guardia (on-call): el campo `next_action_note` ofrece al ingeniero de guardia un siguiente paso operativo concreto a partir del contexto del incidente.
- Evaluacion comparativa de adaptadores: el harness de evaluacion publicado en el repositorio de GitHub permite reproducir el entrenamiento y medir win rate frente a otros adaptadores de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento reportados son internos del entrenamiento:

| Metrica | Valor |
|---|---|
| AutoScientist Best Win Rate | 0,5377 |
| Train loss (inicio -> mejor iteracion) | 0,8098 -> 0,5859 |
| Eval loss (inicio -> mejor iteracion) | 0,6686 -> 0,5725 |
| Iteraciones completadas | 3,0 |
| Filas de entrenamiento | 1.200 |
| Filas de evaluacion (held-out) | 200 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 4B en bfloat16 se situa en torno a 8-10 GB, y en cuantizacion de 4 bits en torno a 3-4 GB, aunque estos valores son estimaciones generales y no figuran en la model card.
- GPU recomendadas: no especificadas por el autor. El ejemplo de inferencia usa `device_map="auto"` con `torch_dtype=torch.bfloat16`, lo que permite ejecucion en GPUs consumer de gama alta y en GPUs de datacenter.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 8 GB o mas de VRAM, aunque el autor no lo confirma.
- Opciones de despliegue: el ejemplo oficial usa Transformers + PEFT (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre safetensors, seria necesario fusionar el adaptador con el base o usar un servidor compatible con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en `Qwen/Qwen3.5-4B`, pero no se han publicado metricas que permitan compararlo con otros adaptadores de triaje AIOps.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| free4848/qwen3.5-4b-aiops-mcp-triage | 4B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado de forma explicita; el formato JSON estricto reduce la deriva de formato pero no garantiza la veracidad de la causa raiz ni de los argumentos de la herramienta.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el dataset de entrenamiento parece orientado a entidades y terminologia en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen/Qwen3.5-4B` de forma independiente.
- Caveat de produccion: el adaptador tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repositorio esta incompleto; debe verificarse antes de cualquier despliegue.
- El Win Rate de 0,5377 es una metrica interna del entrenador y no equivale a rendimiento en produccion; el split de evaluacion es pequeno (200 filas).
- La puerta `requires_human_approval` es una salvaguarda del prompt/esquema, no un mecanismo de seguridad a nivel de sistema; debe complementarse con controles en el orquestador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/free4848/qwen3.5-4b-aiops-mcp-triage
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/free4848/aiops-itsm-mcp-triage-dataset
- Codigo fuente y harness de evaluacion: https://github.com/mayurmohite4848/aiops-mcp-triage-4b
