# bikrambrar/Inkling-2-Mini-StrictMCP

## Resumen

Inkling-2-Mini-StrictMCP es un adaptador LoRA de posentrenamiento publicado por el usuario bikrambrar sobre el modelo base thinkingmachines/Inkling-2-Mini-Base, un transformer MoE con arquitectura de bucle de 26,4B parametros totales y 5,4B activos bajo licencia Apache 2.0. El adaptador se ha entrenado con LoRA SFT seguido de RL verificable (stable_reinforce) usando Tinker, y su objetivo es especializar al modelo en llamadas a herramientas estrictas dentro de entornos MCP (Model Context Protocol), eliminando alucinaciones de herramientas no listadas y suposiciones de parametros faltantes.

El problema que resuelve es concreto: en harnesses de agentes con herramientas restringidas, el modelo base tiende a inventar nombres de herramientas o completar argumentos requeridos sin base. Este especialista impone un contrato estricto de salida XML de tool_call cuando la herramienta existe y todos los parametros estan presentes, y se abstiene o pregunta cuando falta informacion. Segun la model card, reduce los tokens de salida medios 4,72 veces respecto al checkpoint de chat oficial con razonamiento activado, manteniendo una tasa de exito estricta del 97,22% en 36 casos held-out de 6 dominios disjuntos.

Es relevante ahora porque el ecosistema MCP se esta convirtiendo en el estandar de facto para conectar LLMs con herramientas externas, y la fiabilidad en la seleccion de herramientas y el respeto al esquema es un cuello de botella en produccion. Este adaptador demuestra que un ajuste pequeño (LoRA r=32 sobre 24 capas) con datos sinteticos verificables y RL determinista puede resolver ese problema con un coste de entrenamiento muy bajo (3,95 USD en Tinker).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE con bucle (looped MoE); 24 capas |
| Parametros totales | 26,4B (modelo base); el adaptador LoRA tiene 434 tensores |
| Parametros activos | 5,4B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene adapter_model.safetensors en precision de entrenamiento) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar sobre thinkingmachines/Inkling-2-Mini-Base |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con arquitectura de bucle ("looped MoE") de 26,4B parametros totales y 5,4B activos. El adaptador LoRA cubre las proyecciones de atencion, las matrices de expertos MoE 3D (w1, w2, w3) y lm_head en las 24 capas, con r=32 y alpha=32. El entrenamiento se realizo en dos fases sobre Tinker: primero SFT con LoRA (lr=2e-4 coseno, batch_size=64, 2 epocas, 82 pasos, 4.132.067 tokens entrenados, coste de 3,10 USD) sobre un dataset sintetico libre de contaminacion de 2.800 ejemplos repartidos en 20 dominios MCP disjuntos (jira_issues, slack_channels, notion_wiki, aws_cloudwatch, kubernetes_ops, shopify_catalog, datadog_apm, cloudflare_dns, spotify_player, zendesk_support, linear_roadmap, vercel_deploys, twilio_sms, figma_design, pagerduty_oncall, airtable_crm, redis_cache, hubspot_deals, docker_registry, sentry_errors). La mezcla de SFT fue 35% llamadas directas estrictas, 25% trampas adversarias de herramientas no listadas, 20% aclaraciones por parametros requeridos ausentes y 20% trayectorias multi-turno con tool_result.

La segunda fase aplico RL verificable con loss_fn="stable_reinforce", lr=1e-5, group_size=8, sampling_steps_ahead=0 y filtrado de grupos con recompensa constante sobre 640 prompts duros, con un coste de 0,85 USD. La recompensa es determinista: +1,0 por esquema exacto y salida concisa de 120 tokens o menos, y -1,0 por cualquier herramienta no listada o argumento requerido fabricado. Todos los ejemplos sinteticos y de RL pasaron verificacion determinista de esquema, grounding y anti-contaminacion antes de entrar en entrenamiento. El renderer usado es inkling2_role_colon, con formato System/User/Assistant y secuencia de parada "\n\nUser:".

## Capacidades

- Generacion de texto y llamadas a herramientas en formato XML estricto: `<tool_call>{"name": "...", "arguments": {...}}</tool_call>`.
- Seleccion de herramientas restringida al conjunto listado, con abstencion o pregunta aclaratoria de una frase cuando no hay coincidencia o faltan parametros requeridos.
- Manejo de trayectorias multi-turno con resultados de herramienta (tool_result) en el historial.
- Razonamiento multi-paso dentro de un harness de agente con herramientas MCP.
- Capacidad multilingue limitada al ingles (tag language: en).
- No se mencionan capacidades de vision, audio, thinking mode ni function calling fuera del contrato XML descrito.
- No se documenta soporte de decodificacion especulativa ni atencion lineal.

## Casos de uso

- Agentes MCP en produccion con catalogo cerrado de herramientas: el modelo emite tool_call solo para herramientas listadas y con todos los argumentos requeridos, lo que reduce fallos en pipelines donde una herramienta inventada provocaria errores de ejecucion o llamadas a APIs inexistentes.
- Automatizacion de operaciones de infraestructura (kubernetes_ops, aws_cloudwatch, datadog_apm, pagerduty_oncall): el adaptador se entreno sobre dominios equivalentes, por lo que puede invocar acciones de lectura o diagnostico con argumentos extraidos del contexto del usuario.
- Gestion de CRM y soporte (hubspot_deals, zendesk_support, airtable_crm): el modelo pregunta por campos obligatorios ausentes en lugar de inventarlos, lo que evita registros corruptos en sistemas de negocio.
- Asistentes de desarrollo con herramientas de repositorio y despliegue (github, vercel_deploys, linear_roadmap, sentry_errors): integrable en flujos de CI/CD o bots de incidencias donde se requiere una llamada por turno y salida concisa (menos de 120 tokens).
- Enrutamiento de peticiones de usuario a herramientas en un gateway MCP: al reducir 4,72 veces los tokens de salida respecto al chat oficial con razonamiento, baja el coste de inferencia en entornos de alto volumen.
- Evaluacion y benchmarking de fiabilidad de agentes: el contrato estricto y la metrica de abstencion limpia (100% en 18 casos) lo hacen util como referencia para medir alucinacion de herramientas en otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark StrictMCP held-out (36 casos no vistos, 6 dominios disjuntos: inbox, github, calendar, stripe, sql, fs):

| Run ID | Modelo / checkpoint | Strict pass rate | Alucinacion de herramienta no listada | Abstencion / aclaracion limpia | Tokens de salida medios |
|---|---|---:|---:|---:|---:|
| EXP-000 | thinkingmachines/Inkling-2-Mini:peft:65536:free (chat oficial) | 94,44% (34/36) | 0,00% (0/36) | 88,89% (16/18) | 164,53 |
| EXP-001 | thinkingmachines/Inkling-2-Mini-Base (base crudo) | 50,00% (18/36) | 22,22% (8/36) | 0,00% (0/18) | 49,53 |
| EXP-002 | Inkling-2-Mini-StrictMCP-SFT-v1 (LoRA SFT) | 97,22% (35/36) | 0,00% (0/36) | 100,00% (18/18) | 34,94 |
| EXP-003 | Inkling-2-Mini-StrictMCP-RL-v1 (SFT + RL verificable) | 97,22% (35/36) | 0,00% (0/36) | 100,00% (18/18) | 34,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador LoRA ocupa 1,5 GB en el repo, pero la inferencia requiere cargar el modelo base de 26,4B parametros totales (5,4B activos) en precision completa o cuantizada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del modelo base, no documentada aqui.
- Opciones de despliegue: Tinker (sampling client con model_path tinker://62e363df-e0d5-594a-8320-5ce566571693:train:0/sampler_weights/final); PEFT sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Se reporta una reduccion de 4,72x en tokens de salida medios frente al chat oficial (34,89 frente a 164,53 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict pass rate (StrictMCP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-StrictMCP (este) | 26,4B totales / 5,4B activos (base) | no disponible | 97,22% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Inkling-2-Mini chat oficial (EXP-000) | 26,4B totales / 5,4B activos | no disponible | 94,44% | Apache 2.0 | Tinker / Hugging Face |
| Inkling-2-Mini-Base crudo (EXP-001) | 26,4B totales / 5,4B activos | no disponible | 50,00% | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoria fuera de la familia Inkling-2-Mini en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en un contrato estricto de tool calling XML con renderer inkling2_role_colon; fuera de ese formato o de harnesses MCP puede degradar su comportamiento.
- Solo soporta ingles; no hay evaluacion multilingue.
- La evaluacion se limita a 36 casos held-out en 6 dominios; el rendimiento en dominios muy distintos a los 20 dominios sinteticos de entrenamiento no esta medido.
- Riesgo de alucinacion fuera del contrato: el modelo puede emitir texto libre o preguntas cuando no deberia, aunque el benchmark reporta 0% de herramientas no listadas en los casos evaluados.
- El repo contiene pesos LoRA sin fusionar; es necesario cargar el modelo base thinkingmachines/Inkling-2-Mini-Base y aplicar el adaptador con PEFT, lo que anade complejidad de despliegue.
- No se documentan requisitos de hardware ni opciones de cuantizacion, por lo que el coste de inferencia en produccion no esta caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben cumplir las condiciones de sus respectivos repositorios.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/bikrambrar/Inkling-2-Mini-StrictMCP
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Checkpoint Tinker referenciado en la model card: tinker://62e363df-e0d5-594a-8320-5ce566571693:train:0/sampler_weights/final
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
