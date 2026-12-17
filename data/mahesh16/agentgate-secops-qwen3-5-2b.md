# mahesh16/agentgate-secops-qwen3.5-2b

## Resumen

AgentGate-SecOps es un ajuste fino completo (full SFT) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario mahesh16 para la Adaptive Intelligence Challenge (HackCulture x Adaption, diciembre de 2026). Se presenta como un "firewall de seguridad inline y zero-egress" de 2.213 millones de parametros, orientado a tareas de SecOps: deteccion de prompt injection, proteccion de agentes, seguridad en MCP (Model Context Protocol) y filtrado de contenido malicioso.

El modelo parte de la arquitectura de Qwen3.5-2B y ha sido entrenado mediante SFT completo (sin LoRA) sobre un conjunto de datos de 81.071 filas generadas con la plataforma Adaption, con foco exclusivo en ciberseguridad e IA de seguridad en ingles. La propuesta es relevante porque plantea un enfoque de seguridad "en el borde": un modelo pequeno que puede ejecutarse localmente como capa de inspeccion sin enviar datos a servicios externos, algo critico para despliegues de agentes autonomos.

No obstante, la model card es muy escueta en cuanto a especificaciones tecnicas (no detalla contexto, cuantizaciones ni licencia), y el unico dato de rendimiento publicado es una tasa de victoria del 73% frente al 27% del modelo base en un benchmark interno denominado AutoScientist Win Rate.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-2B; detalles de capas y atencion no disponibles) |
| Parametros totales | 2.213.241.664 (aproximadamente 2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3.5-2B base, un transformer de aproximadamente 2,2 mil millones de parametros. No se proporciona informacion adicional sobre el numero de capas, mecanismo de atencion, tipo de normalizacion ni si emplea tecnicas como GQA o atencion lineal; todos esos datos figuran como no disponibles en la model card.

El entrenamiento consistio en un full SFT (lora: false) con formato de chat y train_on_inputs: false, durante 1 epoca y mas de 600 pasos globales. La configuracion incluye learning rate 1e-5 con scheduler coseno, warmup de 0,1, min LR ratio de 0,1 y max_grad_norm de 0,5. El dataset se construyo en tres fases: 3.500 filas semilla generadas (calidad 9,5, grado A, diversidad 0,62), ampliadas a 29.463 filas y finalmente a 81.071 filas, con un 100% de contenido de tecnologia (ciberseguridad e IA de seguridad) en ingles. La perdida de entrenamiento bajo de aproximadamente 1,35 a 0,70-0,85, y la de validacion de 0,81 a 0,70 en cinco checkpoints de evaluacion. No se menciona el uso de RLHF o DPO, solo SFT supervisado.

## Capacidades

- Generacion de texto en ingles orientada a tareas de seguridad y SecOps.
- Clasificacion y filtrado de prompt injection y ataques de inyeccion de instrucciones.
- Actuacion como "agent firewall" inline: inspeccion de entradas y salidas en pipelines de agentes.
- Seguridad en MCP (Model Context Protocol): evaluacion de llamadas y permisos en herramientas expuestas a agentes.
- Soporte de conversacion multi-turno en formato chat (pipeline text-generation, conversational).
- Enfoque zero-egress: disenado para ejecutarse localmente sin enviar datos fuera del entorno.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento extendido; no disponibles en la informacion proporcionada.

## Casos de uso

- Firewall de prompt injection en agentes LLM: el modelo se coloca delante de un agente para clasificar cada mensaje entrante y bloquear intentos de inyeccion de instrucciones antes de que lleguen al modelo principal, aprovechando su entrenamiento especifico en prompt-injection.
- Proteccion de servidores MCP: inspeccion de las llamadas a herramientas expuestas via Model Context Protocol para detectar parametros maliciosos o intentos de escalada de permisos, dado su enfoque declarado en mcp-security.
- Filtrado de salidas en pipelines de SecOps: validacion de respuestas generadas por otros modelos antes de mostrarlas a operadores, evitando fugas de datos sensibles o contenido manipulador.
- Clasificacion de alertas y triaje de seguridad: uso como modelo ligero para etiquetar eventos o logs como benignos o sospechosos en flujos automatizados de SOC, gracias a su tamano reducido y despliegue local.
- Guardrail en entornos air-gapped: al ser un modelo de 2,2 B ejecutable localmente, encaja en infraestructuras sin salida a internet donde no se permite enviar trafico a APIs externas (zero-egress).
- Evaluacion de seguridad en entornos de desarrollo de agentes: integracion en pruebas de CI para detectar regresiones en la robustez frente a prompt injection cuando se actualizan prompts o herramientas de un agente.
- Moderacion de contenido en aplicaciones conversacionales en ingles: uso como capa adicional de moderacion en chats o asistentes, limitado al idioma ingles.

## Benchmarks y rendimiento

| Modelo | Tipo de entrenamiento | AutoScientist Win Rate |
|---|---|---|
| Qwen/Qwen3.5-2B (base) | Pretrained baseline | 27% |
| AgentGate-SecOps | Full SFT (Adaption AutoScientist) | 73% (+46 pp) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la tasa de victoria en el benchmark interno AutoScientist, sin detalle de su metodologia ni del conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de 2,2 B de parametros, en precision fp16 serian aproximadamente 4,4 GB de pesos mas overhead, y en cuantizacion de 8 bits o 4 bits (si se generan versiones GGUF, no publicadas) cabria en torno a 2-3 GB y 1,5-2 GB respectivamente.
- GPU recomendadas: no disponibles en la model card; por tamano, cualquier GPU consumer con 6-8 GB de VRAM o superior seria suficiente en fp16, y GPUs de datacenter (A100, H100) no serian necesarias.
- Cabe en GPU consumer: si, previsiblemente en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: no se documentan; el repo solo incluye safetensors, por lo que vLLM, TGI o transformers serian las vias directas, y llama.cpp/Ollama requeririan convertir los pesos a GGUF (no publicado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentGate-SecOps (Qwen3.5-2B SFT) | ~2,2 B | no disponible | 73% win rate (AutoScientist, interno) | no disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | ~2,2 B | no disponible | 27% win rate en el mismo benchmark interno | no disponible en esta ficha | Hugging Face |
| Alternativas de guardrails de seguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de la misma categoria (guardrails o clasificadores de seguridad de ~2 B); la unica comparacion documentada es frente a su propio modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- La licencia no esta especificada en la model card, por lo que no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de desplegar.
- El unico benchmark publicado es interno (AutoScientist Win Rate) sin metodologia detallada; no hay evaluaciones independientes de robustez frente a prompt injection.
- Riesgo de alucinacion y falsos positivos/negativos en la clasificacion de ataques: al ser un modelo de 2,2 B ajustado con SFT, puede sobrebloquear trafico legitimo o dejar pasar ataques novedosos.
- El dataset de entrenamiento es 100% sintetico/generado con Adaption (81.071 filas), lo que puede introducir sesgos de distribucion y limitar la generalizacion a ataques del mundo real.
- No se publican requisitos de hardware, contexto maximo ni cuantizaciones; el despliegue en produccion requeriria validacion propia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni mantenimiento posterior (creado y actualizado el mismo dia, 17 de diciembre de 2026).
- No se documenta soporte de tool calling ni de modo de razonamiento, por lo que no debe asumirse su uso como agente completo, sino como capa de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/mahesh16/agentgate-secops-qwen3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
