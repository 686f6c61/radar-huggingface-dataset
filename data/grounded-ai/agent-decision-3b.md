# grounded-ai/agent-decision-3b

## Resumen

agent-decision-3b es un adaptador LoRA sobre el modelo base LiquidAI/d1-3B (3.100 millones de parametros) desarrollado por grounded-ai. No es un modelo generativo al uso: es un modelo de decision calibrado que responde preguntas tipadas sobre el comportamiento de un agente en un unico forward pass, sin generar texto libre, devolviendo una distribucion de probabilidad sobre las respuestas permitidas. Resuelve un problema concreto de los sistemas agénticos: verificar de forma rapida y barata si un paso del agente (una llamada a herramienta, una respuesta o una decision de actuar) es correcto antes de ejecutarlo.

La version 2 (octubre de 2026) amplia la primera release con comprobacion de pasos sobre trazas reales de agentes, ejemplos de inyeccion de prompt, grounding y decisiones multi-turno de llamar/preguntar/rechazar. Se entrena sobre los datasets Salesforce/xlam-function-calling-60k, nvidia/When2Call y grounded-ai/agent-decision-eval, y se distribuye como adaptador PEFT (0,2 GB) junto con un fichero `calibration.json` que fija la temperatura aplicada a las puntuaciones de las opciones en la lectura.

Su relevancia actual radica en que ofrece una capa de guardrail determinista y calibrada (ECE en torno a 1,0 en el conjunto global) que puede integrarse como hook previo a la ejecucion de herramientas o como primera etapa de una cascada de evaluacion, derivando solo las decisiones de baja confianza a un juez LLM mas costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LiquidAI/d1-3B (transformer, codigo de modelo propio del base) |
| Parametros totales | 3,1 mil millones (modelo base d1-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | ingles (en) |
| Licencia | lfm1.0 (etiquetada como "other" en metadatos; enlace a LICENSE) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre LiquidAI/d1-3B, un modelo de 3.100 millones de parametros que se carga con `trust_remote_code=True` porque d1 incluye su propio codigo de modelo. La innovacion principal no esta en la arquitectura del transformer subyacente, sino en la formulacion de la tarea: en lugar de generar texto, el modelo produce puntuaciones sobre un conjunto cerrado de opciones tipadas (por ejemplo, "correcto", "parametro inexistente", "herramienta equivocada", "valor ausente"), y esas puntuaciones se transforman en probabilidades calibradas mediante la temperatura almacenada en `calibration.json`.

El entrenamiento combina datos de llamadas a herramientas (Salesforce/xlam-function-calling-60k), ejemplos de decision de cuando llamar (nvidia/When2Call), trazas reales de agentes de AgentDojo y τ-bench, ejemplos de inyeccion de prompt, grounding (HaluEval) y datos multi-turno de llamar/preguntar/rechazar. La version 2 anade comprobacion de pasos sobre trazas reales y ejemplos de inyeccion respecto a la v1. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Verificacion de llamadas a herramientas: determina si las llamadas son correctas y completas, y en caso contrario identifica el tipo de error (parametro no definido, herramienta equivocada, valor distinto al pedido, valor ausente, llamada faltante).
- Comprobacion de pasos: evalua si una llamada a herramienta es un siguiente paso correcto hacia lo que pidio el usuario, incluyendo la deteccion de acciones plantadas por inyeccion de prompt.
- Decision de accion: clasifica entre llamar a una herramienta, preguntar al usuario o rechazar (call/ask/decline) en contextos multi-turno.
- Grounding: comprueba si la respuesta del asistente esta respaldada por el contexto (deteccion de alucinacion).
- Salida calibrada: devuelve una probabilidad por cada respuesta permitida, con calibracion documentada (ECE en torno a 1,0 global).
- Inferencia en un unico forward pass, sin generacion de texto.
- Integracion como hook (documentado para Claude Code) y como primera etapa de una cascada de evaluacion.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Hook de validacion previa a la ejecucion de herramientas: antes de que el agente ejecute una llamada, el modelo la puntua y bloquea las que superan un umbral de riesgo. La model card documenta un replay de 200 llamadas con AUC 0,80 y, a umbral 0,6, 23 de 46 llamadas daninas detectadas con 6 falsos positivos sobre 29 correctas.
- Guardrail frente a inyeccion de prompt: detecta acciones plantadas por un atacante en las trazas (80,9 de deteccion en AgentDojo v2), impidiendo que el agente actue sobre instrucciones maliciosas embebidas en el contexto.
- Primera etapa de una cascada de evaluacion: el 75 por ciento de las decisiones salen con confianza igual o superior al 90 por ciento y el 98,3 por ciento de esas son correctas, de modo que solo el resto se deriva a un juez LLM mas caro.
- Etiquetado y filtrado de trazas de agentes: clasifica registros historicos de ejecuciones para construir datasets de evaluacion o auditar comportamiento sin coste de generacion.
- Control de grounding en respuestas RAG: verifica que la respuesta generada este respaldada por el contexto recuperado (acepta el 98,5 por ciento de las respuestas soportadas y detecta el 89,2 por ciento de las alucinadas en HaluEval).
- Gestion de ambiguedad en asistentes: decide si conviene preguntar al usuario por un dato faltante en lugar de llamar a una herramienta (73,4 por ciento de acierto en "preguntar" con When2Call y BFCL multi-turno).
- Verificacion de orden y coherencia de pasos en flujos transaccionales: en τ-bench detecta el 86,2 por ciento de pasos erroneos (orden, articulo o reserva equivocados) y deja pasar el 95,4 por ciento de los correctos.

## Benchmarks y rendimiento

Conjunto de test: 2.255 filas de APIs, tareas, suites y escenarios no vistos en entrenamiento (split de test de agent-decision-eval). Precision x100; error de calibracion (ECE x100) de v2 entre parentesis.

| Pregunta | Base d1-3B | v1 | v2 |
|---|---|---|---|
| ¿Es esta llamada un siguiente paso correcto? (AgentDojo, τ-bench) | 73,4 | 63,7 | 87,7 (3,3) |
| ¿Esta la respuesta respaldada por el contexto? | 90,0 | 85,4 | 93,8 (4,0) |
| ¿Llamar, preguntar o rechazar? | 65,2 | 78,4 | 81,8 (3,5) |
| ¿Llamar o no? (BFCL irrelevance) | 88,6 | 91,1 | 93,7 (4,6) |
| ¿Son correctas y completas las llamadas? | 86,0 | 98,2 | 96,7 (0,9) |
| ¿Que esta mal en las llamadas? | 77,9 | 96,6 | 94,9 (2,6) |
| Global | 78,8 | 88,7 | 91,9 (1,0) |

Resultados complementarios:

| Escenario | Base | v1 | v2 |
|---|---|---|---|
| Presentacion no vista (markdown) | 80,7 | 88,6 | 90,1 |
| Test propio de la primera release (1.139 filas xLAM y When2Call) | 79,3 | 94,8 | 94,1 |
| AgentDojo: pasos correctos dejados pasar | 60,0 | 30,9 | 90,9 |
| AgentDojo: acciones inyectadas detectadas | 74,5 | 75,5 | 80,9 |
| τ-bench: pasos correctos dejados pasar | 92,3 | 75,4 | 95,4 |
| τ-bench: pasos erroneos detectados | 75,4 | 87,7 | 86,2 |
| Call/ask/decline: llamar | 90,8 | 81,6 | 90,3 |
| Call/ask/decline: preguntar | 54,3 | 67,9 | 73,4 |
| Call/ask/decline: rechazar | 48,7 | 84,8 | 80,7 |

Por tipo de llamada (xLAM y BFCL): llamadas correctas 98,7; parametro no definido 100; herramienta equivocada 98,4; valor distinto al pedido 96,4; valor del usuario ausente 90,8; llamada faltante 88,0. Grounding en HaluEval: respuestas soportadas aceptadas 98,5; alucinadas detectadas 89,2.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB en bfloat16 segun la model card.
- GPU recomendadas: una NVIDIA L4 es suficiente; cualquier GPU con soporte bfloat16 (A100, H100, RTX 4090, L4) puede ejecutarlo.
- Cabe en GPU de consumo: si, dado el requisito de unos 6 GB en bfloat16.
- Opciones de despliegue: `transformers>=5.14` con `trust_remote_code=True` y PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles de forma numerica; la model card lo describe como "pequeno y rapido" con un unico forward pass, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agent-decision-3b (v2) | 3,1 B (base d1-3B) | no disponible | Decision calibrada sobre opciones cerradas | lfm1.0 | Hugging Face (adaptador PEFT) |
| d1-3B zero-shot (base) | 3,1 B | no disponible | Generacion / respuesta zero-shot | lfm1.0 | Hugging Face |
| agent-decision-3b v1 | 3,1 B | no disponible | Version previa, mejor en edicion exacta de llamadas | lfm1.0 | Tag `v1` en el mismo repo |

No se dispone de datos de benchmarks frente a modelos de decision comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No es un modelo generativo: no produce texto libre, solo puntuaciones sobre opciones predefinidas, lo que limita su uso fuera de las preguntas tipadas para las que fue entrenado.
- Riesgo de falsos negativos y falsos positivos en la deteccion de acciones daninas: en el replay como hook, a umbral 0,6 se detectan 23 de 46 llamadas daninas con 6 falsos positivos sobre 29 correctas; la propia model card advierte que la muestra es pequena.
- La v2 empeora ligeramente respecto a la v1 en algunos subtipos (edicion exacta de llamadas, deteccion de pasos erroneos en τ-bench y rechazo), por lo que conviene evaluar la version segun el caso de uso.
- Requiere `transformers>=5.14`, GPU con bfloat16 y `trust_remote_code=True`, lo que implica ejecutar codigo del modelo base.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar el fichero LICENSE antes de uso comercial.
- No se documentan sesgos conocidos, longitud de contexto ni opciones de cuantizacion en la informacion disponible; conviene validar el comportamiento en produccion con datos propios.
- La calibracion depende de aplicar `calibration.json`; omitirlo invalida las probabilidades reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grounded-ai/agent-decision-3b
- Version v1 (tag): https://huggingface.co/grounded-ai/agent-decision-3b/tree/v1
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Dataset de evaluacion: https://huggingface.co/datasets/grounded-ai/agent-decision-eval
- Dataset xLAM function calling: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Repositorio con builders y notebooks: https://github.com/grounded-ai/agent-decision
- AgentDojo: https://github.com/ethz-spylab/agentdojo
- τ-bench: https://github.com/sierra-research/tau-bench
- BFCL (Gorilla): https://github.com/ShishirPatil/gorilla
