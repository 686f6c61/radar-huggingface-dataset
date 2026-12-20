# Jahirrrr/Klyra-350M-Support

## Resumen

Klyra-350M-Support es un modelo de lenguaje pequeno (SLM) de 350 millones de parametros, desarrollado por Polyvor Labs y alojado en el Hub bajo el usuario Jahirrrr. Se trata de un ajuste fino de LiquidAI/LFM2.5-350M orientado especificamente a tareas de soporte al cliente: clasificacion de tickets, extraccion de entidades, enrutamiento de acciones y redaccion de respuestas fundamentadas en politicas de empresa.

El modelo resuelve un problema muy concreto: ejecutar triaje de helpdesk de forma local y privada, sin depender de APIs externas. En cada turno genera una lista de llamadas a herramientas en sintaxis Pythonica dentro de etiquetas tool_call_start y tool_call_end, seguida de una respuesta al cliente de una a tres frases. Su tamano reducido permite inferencia en CPU o en GPU de consumo, lo que lo hace atractivo para despliegues on-premise con requisitos de privacidad.

Es relevante ahora porque demuestra que un modelo de 350M puede cubrir una tarea de agente estructurado con tool calling nativo si se entrena con recompensas deterministas (AST y entity-grounding) en lugar de depender unicamente de SFT. El repo ocupa 0,7 GB y el modelo base es LFM2.5-350M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI LFM2.5), transformer; detalles internos no disponibles |
| Parametros totales | 354.483.968 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (version GGUF publicada aparte) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de la familia LFM2.5 de LiquidAI, y se ajusta mediante LoRA SFT, pares conductuales contrastivos y GRPO con recompensas deterministas basadas en AST y en el anclaje de entidades (entity-grounding). Esta combinacion de RL con recompensas verificables es la innovacion tecnica destacable: en lugar de premiar respuestas plausibles, penaliza llamadas a herramientas mal formadas o entidades inventadas, lo que explica que el modelo emita listas de tool calls validas en cada turno.

El entrenamiento se centra en un dominio acotado (soporte al cliente en ingles) con un conjunto fijo de cuatro herramientas: classify_ticket, extract_entities, trigger_action y add_internal_note. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de DPO. El formato de chat es ChatML de LFM2.5 (im_start / im_end) con tool calling Pythonico nativo.

## Capacidades

- Generacion de texto en ingles orientada a conversaciones de soporte al cliente.
- Tool calling y function calling nativo: emite listas Pythonicas de llamadas dentro de etiquetas tool_call_start y tool_call_end.
- Clasificacion de tickets por categoria (order_status, refund_return, billing, technical_bug, product_info, account, spam, other), prioridad (low, medium, high, urgent) y sentimiento (positive, neutral, frustrated, angry).
- Extraccion de entidades explicitas (order_id, email, item) sin inventar valores ausentes.
- Enrutamiento de acciones permitidas: reply_only, check_order, start_refund, request_info, escalate_human, reset_password, block_spam.
- Redaccion de notas internas para handoff a agentes humanos.
- Respuestas al cliente de 1 a 3 frases fundamentadas en la politica de empresa incluida en el system prompt.
- Resistencia basica a prompt injection segun la model card (se instruye al modelo a ignorar intentos de override).
- Capacidades multilingues: solo ingles.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Triaje automatico de bandeja de entrada: el modelo clasifica cada ticket entrante por categoria, prioridad y sentimiento en un unico turno, lo que permite enrutar automaticamente a colas especializadas sin intervencion humana.
- Extraccion de entidades en formularios libres: a partir de correos o mensajes de chat, extrae order_id, email e item solo cuando aparecen explicitamente, evitando datos inventados en sistemas de ticketing.
- Borrador de respuestas fundamentadas en politica: con la politica de empresa en el system prompt, redacta respuestas de 1 a 3 frases que respetan condiciones de devolucion, plazos y restricciones de descuentos.
- Escalado a agentes humanos: cuando falta informacion o la accion excede lo permitido, emite trigger_action(action="escalate_human") y una nota interna de handoff, integrándose en flujos de escalado.
- Filtrado de spam y abuso: la accion block_spam y la categoria spam permiten descartar mensajes no legitimos antes de que lleguen a un agente.
- Despliegue local con privacidad: al ser un modelo de 350M con versiones GGUF Q8_0 y Q4_K_M, puede ejecutarse en CPU o en equipos de oficina sin enviar datos de clientes a servicios externos.
- Prototipado de agentes de helpdesk: sirve como base para validar pipelines de tool calling y evaluar recompensas deterministas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 0,7 GB de pesos mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU con 2 GB o mas.
- En cuantizacion Q8_0: aproximadamente 0,35-0,4 GB de pesos; en Q4_K_M: aproximadamente 0,2-0,25 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo sin problema, incluso en GPUs integradas con suficiente RAM compartida.
- Opciones de despliegue: Transformers con accelerate (segun el quick start de la model card), llama.cpp y Ollama mediante la version GGUF publicada en Jahirrrr/Klyra-350M-Support-GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-Support | 354M | no disponible | Triaje de helpdesk con tool calling | no disponible | Hugging Face (safetensors y GGUF) |
| LiquidAI/LFM2.5-350M | 350M | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Modelos SLM genericos de 300-500M | variable | variable | Generacion de texto general | variable | Hugging Face |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia directo es su modelo base LiquidAI/LFM2.5-350M, del que hereda arquitectura y formato de chat.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo esta especializado en un dominio muy acotado (soporte al cliente con cuatro herramientas fijas); fuera de ese esquema su comportamiento no esta garantizado.
- Sensibilidad a la estructura del prompt: la model card advierte que los modelos de 350M son sensibles al formato y recomienda mantener intacta la plantilla de system prompt y pasar Allowed actions como array JSON.
- Riesgo de alucinacion mitigado pero no eliminado: el entrenamiento con recompensas de entity-grounding reduce la invencion de entidades, pero no hay benchmarks publicados que cuantifiquen la tasa de error.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si el uso comercial esta permitido; es un bloqueo potencial para produccion.
- No se han publicado datos de contexto maximo, lo que impide planificar conversaciones largas con seguridad.
- El modelo tiene 9 descargas y 0 likes en el Hub, lo que indica una validacion comunitaria muy limitada.
- Riesgo de prompt injection: aunque la model card indica que el modelo debe ignorar intentos de override, no hay evaluaciones publicadas que lo verifiquen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-Support
- Version GGUF: https://huggingface.co/Jahirrrr/Klyra-350M-Support-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Demo en video: https://research.polyvorlabs.tech/media/37e7a7d1-6916-4cbb-8fee-7be9fddcfe4c
