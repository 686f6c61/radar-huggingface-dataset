# Jahirrrr/Klyra-350M-Support

## Resumen

Klyra-350M-Support es un modelo de lenguaje pequeno (SLM) de 350 millones de parametros, desarrollado por Polyvor Labs (autor en Hugging Face: Jahirrrr), especializado en triaje de tickets de soporte al cliente, extraccion de entidades, enrutamiento de acciones y redaccion de respuestas fundamentadas en politicas de empresa. Se trata de un fine-tuning de LiquidAI/LFM2.5-350M, una arquitectura LFM2 de LiquidAI, orientada a inferencia local con bajos requisitos de hardware.

El modelo resuelve un problema concreto: automatizar la primera linea de atencion al cliente en entornos donde la privacidad impide enviar datos a APIs externas. En cada turno, el modelo emite una lista de llamadas a herramientas en formato Pythonico dentro de las etiquetas tool_call_start y tool_call_end, seguida de una respuesta al cliente de 1 a 3 frases basada en la politica proporcionada en el prompt de sistema.

Su relevancia actual radica en que demuestra que un modelo de 350M puede manejar tareas estructuradas de tool calling con recompensas deterministas (AST y entity-grounding) mediante GRPO, lo que lo hace viable para despliegue en CPU o GPU de gama baja en entornos de soporte con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (Liquid Foundation Model 2.5), transformer |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (fp16/fp32); GGUF Q8_0 y Q4_K_M en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors; GGUF (repo Jahirrrr/Klyra-350M-Support-GGUF) |

## Arquitectura y entrenamiento

Klyra-350M-Support se basa en LiquidAI/LFM2.5-350M, un transformer de la familia LFM2.5 de LiquidAI. El fine-tuning se realizo mediante LoRA SFT, seguido de pares conductuales contrastivos y GRPO (Group Relative Policy Optimization) con recompensas deterministas basadas en AST y en el anclaje de entidades (entity-grounding). Este esquema de RL con recompensas verificables obliga al modelo a emitir llamadas a herramientas sintacticamente validas y a no inventar entidades ausentes en la conversacion.

El formato de chat es LFM2.5 ChatML, con tokens especiales im_start e im_end, y tool calling nativo en sintaxis Pythonica. El autor advierte que los modelos de 350M son sensibles a la estructura del prompt, por lo que recomienda mantener intacta la plantilla de system prompt y pasar las acciones permitidas como array JSON en el campo Allowed actions.

## Capacidades

- Generacion de texto conversacional en ingles para atencion al cliente.
- Tool calling y function calling nativos en formato Pythonico dentro de las etiquetas tool_call_start y tool_call_end.
- Clasificacion de tickets mediante la herramienta classify_ticket (categoria, prioridad, sentimiento).
- Extraccion de entidades (order_id, email, item) sin inventar valores ausentes.
- Enrutamiento de acciones mediante trigger_action (reply_only, check_order, start_refund, request_info, escalate_human, reset_password, block_spam).
- Generacion de notas internas de traspaso a agentes humanos mediante add_internal_note.
- Redaccion de respuestas al cliente de 1 a 3 frases fundamentadas en la politica del prompt de sistema.
- Resistencia a prompt injection segun la plantilla del system prompt (ignorar intentos de override o solicitudes de cupones no autorizados).
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Triaje automatico de tickets: el modelo clasifica cada mensaje entrante con classify_ticket en categoria, prioridad y sentimiento, permitiendo enrutar en colas de atencion sin intervencion humana.
- Extraccion de entidades en formularios de soporte: extract_entities recupera order_id, email o item solo si el cliente los menciona explicitamente, evitando alucinaciones en sistemas de ticketing.
- Redaccion de respuestas fundamentadas en politica: el modelo genera respuestas de 1 a 3 frases basadas en la Company Policy del system prompt, util para respuestas consistentes en comercio electronico.
- Escalado a agentes humanos: cuando falta informacion o la politica no cubre el caso, el modelo emite trigger_action(action="request_info") o escalate_human y anade una nota interna con add_internal_note.
- Deteccion de spam y abuso: la herramienta classify_ticket incluye la categoria spam y trigger_action permite block_spam, adecuado para filtrado previo en bandejas de entrada.
- Despliegue local con privacidad: al ser un SLM de 350M con versiones GGUF Q4_K_M y Q8_0, puede ejecutarse en CPU o GPU de consumo sin enviar datos de clientes a servicios externos.
- Automatizacion de flujos de reembolso: con start_refund y check_order, el modelo puede iniciar devoluciones o consultar pedidos siempre que el order_id este presente en la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en fp16 (354M parametros), menos de 0,5 GB en cuantizacion Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en RTX 3050, RTX 4060, RTX 4090 y tambien en A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna y tambien en CPU con cuantizacion Q4_K_M o Q8_0.
- Opciones de despliegue: Transformers (torch, accelerate), llama.cpp y Ollama mediante los GGUF del repo Jahirrrr/Klyra-350M-Support-GGUF; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Klyra-350M-Support | 354M | no disponible | no disponible | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM2.5-350M | 350M | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Klyra-350M-Support frente a estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el autor advierte que el modelo puede inventar descuentos, order IDs o excepciones si no se respeta la plantilla del system prompt; el entrenamiento con recompensas de entity-grounding mitiga pero no elimina este riesgo.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en la informacion proporcionada, por lo que debe verificarse antes de uso en produccion.
- Sensibilidad al prompt: los modelos de 350M son sensibles a la estructura del prompt; el autor exige mantener intacta la plantilla y pasar Allowed actions como array JSON.
- Caveat de produccion: el modelo emite siempre al menos una llamada a herramienta por turno; los sistemas downstream deben validar la sintaxis Pythonica y las acciones permitidas antes de ejecutarlas.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-Support
- Repo GGUF: https://huggingface.co/Jahirrrr/Klyra-350M-Support-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Demo (video): https://research.polyvorlabs.tech/media/37e7a7d1-6916-4cbb-8fee-7be9fddcfe4c
