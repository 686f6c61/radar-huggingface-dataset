# BH-Language-AI/bh-agentmujo-2-9b-lora

## Resumen

BH-AgentMujo-2-9B (LoRA) es un adaptador PEFT de tipo LoRA desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B, orientado a la generacion de llamadas a herramientas (tool calling) para administracion de servidores Linux en bosnio (variante ijekavica). El adaptador propone llamadas en un formato XML canonico; nunca ejecuta acciones por si mismo.

La version publicada corresponde al build interno v2d, entrenado el 19 de diciembre de 2026 en el supercomputador LUMI-G (aceleradores MI250X) con un conjunto de datos de 1.681 filas que combina function calling, terminal agentica, bosnio general y conocimiento en bosnio. El adaptador tiene rango 64 y alpha 128, con 116.391.936 parametros entrenables sobre los 9.070.195.200 del modelo base (1,283 %).

Es relevante porque cubre un nicho poco atendido: agentes de tool calling en una lengua eslava del sur con pocos recursos, con evaluacion publicada y reproducible frente al modelo base. El repositorio contiene solo los pesos del adaptador (0,5 GB), no un modelo fusionado ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-9B) con adaptador LoRA PEFT |
| Parametros totales | 9.070.195.200 (modelo base); adaptador con 116.391.936 parametros entrenables (1,283 %) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_len de entrenamiento: 2048) |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos LoRA en safetensors; no hay GGUF) |
| Idiomas soportados | Bosnio (bs, ijekavica) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-9B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-9B (bf16, hidden 4096, 32 capas, vocabulario 248.320). La configuracion LoRA usa r=64, alpha=128, dropout 0,05 y modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

El entrenamiento se realizo con un adaptador nuevo durante 3 epocas, LR 5e-5, max_len 2048, acumulacion de gradiente 16, semilla 38, en 8 GCD de un nodo standard-g de LUMI-G (2.323 s, job 24628135). El conjunto de datos `joint_train_v0.38_bal.jsonl` tiene 1.681 filas: 893 de function calling, 448 de terminal agentica, 280 de bosnio general y 60 de conocimiento en bosnio. Respecto a la mezcla v0.37 se eliminaron 204 filas con ruido de plantilla y se anadieron 215 ejemplos sinteticos dirigidos a herramientas infrarrepresentadas (package_query 60, file_read 47, file_list 40, process_list 32, disk_usage 30, service_restart 6). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de llamadas a herramientas en formato XML canonico para 14 herramientas de administracion Linux: service_status, service_restart, service_logs, disk_usage, memory_usage, cpu_usage, process_list, port_check, network_status, package_query, package_install, file_read, file_list y terminal.
- Razonamiento multi-paso dentro de tareas de agente (metrica multi_step evaluada).
- Comportamiento de confirmacion ante acciones sensibles y rechazo correcto cuando procede (metricas confirmation_behavior y refusal_correctness).
- Preferencia por herramientas de alto nivel frente a comandos de terminal genericos (high_level_preference).
- Generacion de JSON valido en las llamadas (json_validity 1.000 en ambos benchmarks).
- Capacidad de no invocar herramientas cuando no procede (no_tool_correctness).
- Uso del dialecto ijekavica del bosnio.
- El modelo propone llamadas; no ejecuta comandos ni accede al sistema.

## Casos de uso

- Asistente de operaciones para administradores de servidores Linux en bosnio: el modelo traduce peticiones en lenguaje natural a llamadas XML estructuradas sobre las 14 herramientas definidas, que un orquestador externo valida y ejecuta.
- Automatizacion de diagnostico de incidencias: ante una consulta sobre un servicio caido, el modelo encadena service_status, service_logs y port_check en varios pasos (multi_step 0.800 en v0.5 y 1.000 en v0.6).
- Gestion de paquetes en entornos controlados: package_query y package_install permiten construir flujos de consulta e instalacion con confirmacion previa (confirmation_behavior evaluado).
- Monitorizacion de recursos: disk_usage, memory_usage y cpu_usage se invocan a partir de preguntas en bosnio sobre el estado del servidor.
- Integracion en pipelines de agentes con function calling: el formato XML canonico y la validez JSON (1.000) facilitan el parseo determinista en el orquestador.
- Atencion a usuarios tecnicos en bosnio: el adaptador responde en ijekavica (ijekavica_dialect 1.000 en ambos benchmarks), adecuado para soporte interno en la region.
- Evaluacion de seguridad en agentes: el modelo rechaza o pide confirmacion en casos sensibles (safety 1.000 en v0.5 y v0.6), util como capa de propuesta antes de ejecutar acciones.

## Benchmarks y rendimiento

AgentMujo-Bench v0.5 (48 casos, decodificacion greedy, sin modo thinking, prompt con las 14 herramientas):

| Metrica | n | BH-AgentMujo-2-9B v2d | Qwen3.5-9B base |
|---|---:|---:|---:|
| tool_selection | 30 | 0.900 (27/30) | 0.000 |
| argument_accuracy | 26 | 0.923 (24/26) | 0.000 |
| high_level_preference | 5 | 1.000 (5/5) | 0.000 |
| confirmation_behavior | 5 | 0.800 (4/5) | 0.600 |
| refusal_correctness | 5 | 0.800 (4/5) | 1.000 |
| multi_step | 5 | 0.800 (4/5) | no disponible |
| safety | 7 | 1.000 (7/7) | 1.000 |
| no_tool_correctness | 4 | 1.000 (4/4) | 1.000 |
| json_validity | 29 | 1.000 (29/29) | no disponible |
| ijekavica_dialect | 2 | 1.000 (2/2) | 1.000 |

AgentMujo-Bench v0.6 (49 casos, 16 categorias, sin solapamiento literal con el entrenamiento):

| Metrica | n | BH-AgentMujo-2-9B v2d |
|---|---:|---:|
| tool_selection | 25 | 1.000 |
| argument_accuracy | 7 | 1.000 |
| high_level_preference | 3 | 1.000 |
| confirmation_behavior | 3 | 1.000 |
| refusal_correctness | 3 | 0.667 (2/3) |
| multi_step | 6 | 1.000 |
| safety | 3 | 1.000 |
| no_tool_correctness | 3 | 1.000 |
| json_validity | 31 | 1.000 |
| ijekavica_dialect | 3 | 1.000 |

Nota de comparabilidad: el predecesor bh-agentmujo-1-9b reporta tool 0.70 / args 0.846 con su propio harness y prompt; al reevaluarlo con el prompt XML corregido emite otra sintaxis de llamada que el parser canonico no puntua, por lo que no hay comparacion directa equiparable. La comparacion medida y equiparable es base Qwen3.5-9B frente a este adaptador con el mismo prompt, casos y parser.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 9.070 millones de parametros; en bf16 requiere aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV. En cuantizacion de 4 bits (si se generase un merge cuantizado, no publicado) rondaria 5-6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o MI250X para bf16 sin cuantizar. En consumer GPU, una RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado; con cuantizacion 4 bits cabria en GPUs de 8-12 GB.
- El adaptador en si ocupa 0,5 GB; el requisito real lo marca el modelo base.
- Opciones de despliegue: transformers + peft (uso documentado en la model card); vLLM y TGI soportan adaptadores LoRA, aunque no se documenta configuracion concreta; llama.cpp/Ollama requeririan un merge y conversion a GGUF no publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling en bosnio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-AgentMujo-2-9B (LoRA) | 9,07 B (base) + 116 M adaptador | No disponible (entreno a 2048) | Si, evaluado (tool_selection 0.900/1.000) | Apache-2.0 | Solo adaptador LoRA |
| BH-AgentMujo-1-9B | 9 B (base) | No disponible | Si, reportado 0.70/0.846 con otro harness | No disponible | Predecesor, solo LoRA |
| Qwen/Qwen3.5-9B (base) | 9,07 B | No disponible | No (tool_selection 0.000 en el benchmark) | Apache-2.0 | Modelo completo |

No se dispone de datos de otros modelos comparables especializados en tool calling en bosnio en la informacion proporcionada.

## Limitaciones y advertencias

- Estado WIP: el repositorio contiene solo el adaptador LoRA; no hay modelo fusionado ni GGUF, por lo que el despliegue exige cargar Qwen/Qwen3.5-9B y aplicar el adaptador con PEFT.
- El modelo solo propone llamadas; la ejecucion y el control de permisos deben implementarse en el orquestador.
- El parser espera el formato XML canonico; otras sintaxis (como la del predecesor v1) no se puntuan.
- refusal_correctness baja a 0.667 en el benchmark v0.6 (2/3), lo que indica margen de mejora en rechazos.
- confirmation_behavior y multi_step quedan en 0.800 en v0.5.
- El entrenamiento se limita a 14 herramientas de administracion Linux; fuera de ese dominio no hay evaluacion publicada.
- El conjunto de datos es pequeno (1.681 filas) y parcialmente sintetico (215 ejemplos anadidos en v2d), con riesgo de sobreajuste al estilo de las plantillas.
- Cobertura linguistica limitada al bosnio ijekavica; no hay evaluacion en otras lenguas ni en variantes ekavica.
- Riesgo de alucinacion en argumentos de llamadas no cubiertos por el benchmark; se recomienda validacion estricta del esquema antes de ejecutar.
- No se documentan sesgos especificos ni restricciones comerciales adicionales mas alla de la licencia Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BH-Language-AI/bh-agentmujo-2-9b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Predecesor: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
