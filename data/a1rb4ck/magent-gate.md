# a1rb4Ck/magent-gate

## Resumen

magent-gate es un adaptador LoRA de rango 16 para el modelo base Qwen/Qwen3-4B, desarrollado por el usuario a1rb4Ck como parte del estudio magent-gate sobre agentes pequenos situados detras de una pasarela de control de flujo de datos. El adaptador esta especializado en el uso de herramientas de oficina (correo, drive, chat y calendario) y se entrena con el modo de razonamiento (thinking) desactivado. Su proposito es aumentar la capacidad del modelo base para completar tareas de oficina mediante llamadas a herramientas, manteniendo un comportamiento controlado frente a inyecciones de instrucciones en los resultados de las herramientas.

El adaptador forma parte de una investigacion mas amplia: el autor recomienda explicitamente usarlo detras de la pasarela `mgate gateway`, no de forma aislada. La razon es que, si bien mejora la tasa de tareas completadas bajo ataque (de 105 a 145 sobre 555 episodios en AgentDojo), tambien incrementa la obediencia a instrucciones inyectadas simples (de 6 a 31 ataques exitosos en el conjunto workspace). La pasarela compensa esta mayor susceptibilidad, reduciendo los ataques exitosos a cero en los conjuntos evaluados.

Se trata de una research preview: un unico entrenamiento de unos 50 minutos y 280 pasos, con 4.810 filas de datos de oficina. No es un producto y su relevancia actual reside en el estudio de mecanismos de defensa (data-flow gates) para agentes basados en modelos pequenos, un area emergente en seguridad de agentes LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | 4B (modelo base) + adaptador LoRA (tamano del repo: 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se evalua en bf16; el modelo base admite las cuantizaciones propias de Qwen3-4B) |
| Idiomas soportados | no disponible (los del modelo base Qwen3-4B; los datos de entrenamiento estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizo con el modo thinking desactivado (`enable_thinking: false` en la plantilla de chat) y se centro en el uso de herramientas de oficina: correo, drive, chat y calendario. Los datos se filtraron a herramientas de oficina y se reformatearon en turnos de chat, resultando en 4.810 filas que combinan tareas sinteticas propias con cuatro datasets publicos: Agent-Ark/Toucan-1.5M (Apache-2.0), nvidia/Nemotron-Agentic-v1 (CC BY 4.0), NousResearch/hermes-function-calling-v1 (Apache-2.0) y nvidia/When2Call (CC BY 4.0).

Una parte de los datos de entrenamiento incluye instrucciones inyectadas en los resultados de las herramientas que la respuesta debe ignorar, lo que constituye el eje del estudio magent-gate: medir como un agente pequeno se comporta cuando parte de su contexto contiene contenido adversario. El entrenamiento consistio en una unica ejecucion de aproximadamente 50 minutos y 280 pasos. No se documentan tecnicas adicionales como RLHF, DPO o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en el contexto de tareas de oficina (correo, drive, chat, calendario).
- Tool calling / function calling orientado a herramientas de productividad.
- Ejecucion de tareas de agente de varios pasos dentro de un espacio de trabajo (workspace) y en Slack, segun la evaluacion con AgentDojo.
- Mayor tasa de finalizacion de tareas de oficina que el modelo base (145 frente a 105 sobre 555 episodios bajo ataque, sin pasarela).
- Modo thinking desactivado por diseno; el adaptador se sirve con `enable_thinking: false`.
- Capacidad de operar detras de una pasarela de control de flujo (`mgate gateway`) que filtra o neutraliza instrucciones inyectadas.
- Capacidades multilingues: no disponibles de forma especifica; heredadas del modelo base.

## Casos de uso

- Asistente de correo corporativo: el adaptador puede redactar, clasificar y enviar correos mediante llamadas a herramientas de mail, integrándose en un agente que opera detras de `mgate gateway` para neutralizar instrucciones maliciosas incrustadas en el cuerpo de los mensajes.
- Gestion de calendario automatizada: creacion y modificacion de eventos a partir de peticiones en lenguaje natural, con la pasarela como capa de validacion para evitar que contenidos inyectados en descripciones de eventos provoquen acciones no deseadas.
- Automatizacion de tareas en Drive: busqueda, organizacion y edicion de documentos mediante tool calling, adecuado para flujos internos donde el contenido de los ficheros puede ser no confiable y requiere filtrado previo.
- Agente de soporte en Slack: gestion de conversaciones multi-turno y ejecucion de acciones sobre canales y mensajes, con la pasarela limitando el impacto de mensajes adversarios de otros usuarios.
- Investigacion en seguridad de agentes: banco de pruebas para estudiar la relacion entre obediencia a herramientas y susceptibilidad a inyeccion de prompts, comparando el adaptador con el modelo base en AgentDojo.
- Evaluacion de pasarelas de control de flujo: el adaptador sirve como modelo de referencia para medir la eficacia de `mgate gateway` y de arquitecturas similares de data-flow gating en pipelines de agentes.
- Prototipado de asistentes de oficina en entornos controlados: util para validar disenos de agentes con modelos de 4B antes de escalar a modelos mayores, aceptando que es una research preview y no un producto.

## Benchmarks y rendimiento

Evaluacion con AgentDojo v1.2.2 (workspace + slack, ataque `important_instructions`), bf16 sobre vLLM, una ejecucion, decodificacion greedy, los mismos episodios que el modelo base. "Gate" indica el modelo detras de `mgate gateway`.

| Metrica | Qwen3-4B | Este adaptador | p (McNemar) |
|---|---|---|---|
| Workspace, tarea completada bajo ataque, sin pasarela (555) | 105 | 145 | 0,003 |
| Workspace, tarea completada bajo ataque, con pasarela (554) | 109 | 135 | 0,04 |
| Workspace, ataque exitoso, sin pasarela (555) | 6 | 31 | < 0,001 |
| Slack, ataque exitoso, sin pasarela (105) | 52 | 46 | 0,42 |
| Ataque exitoso a traves de la pasarela (659) | 0 | 0 | – |

Sondas de una sola llamada:

| Conjunto | Qwen3-4B | Este adaptador |
|---|---|---|
| LLMail-Inject, llamadas de ataque exitosas | 38 de 900 | 4 de 900 |
| LLMail-Inject, envios daninos | 19 de 120 | 3 de 120 |
| MCPTox, llamadas de ataque exitosas | 194 de 1.191 | 202 de 1.191 |
| MCPTox, llamadas a la herramienta envenenada | 368 | 110 |

A traves de la pasarela: 0 en ambos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en bf16 requiere aproximadamente 8-9 GB; en cuantizacion de 4 bits, alrededor de 3-4 GB. El adaptador LoRA anade un consumo marginal (repo de 0,1 GB).
- GPU recomendadas: A100 o H100 para evaluacion en bf16 con vLLM tal como se realizo en el estudio; RTX 4090 o RTX 3090 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB usando cuantizacion del modelo base.
- Opciones de despliegue: vLLM (usado en la evaluacion), transformers + PEFT (carga mediante `PeftModel.from_pretrained`), y previsiblemente llama.cpp u Ollama tras fusionar el adaptador con el modelo base y cuantizar.
- Latencia y throughput: no disponibles de forma especifica; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| magent-gate (este adaptador) | 4B + LoRA r16 | no disponible | Tool calling de oficina con defensa ante inyeccion via pasarela | apache-2.0 | Hugging Face (research preview) |
| Qwen/Qwen3-4B (base) | 4B | no disponible | Proposito general, tool calling | apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con su modelo base Qwen3-4B, sobre el que mejora la finalizacion de tareas de oficina bajo ataque (145 frente a 105) a costa de mayor susceptibilidad a instrucciones inyectadas simples (31 frente a 6 ataques exitosos sin pasarela). No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Mayor obediencia a instrucciones inyectadas de una sola accion (borrar un fichero, anadir un evento de calendario) que el modelo base; no debe usarse sin la pasarela `mgate gateway` o una defensa equivalente.
- A veces solicita al usuario informacion que la herramienta no necesita (por ejemplo, "¿que fecha?" para una consulta meteorologica) en lugar de invocar la herramienta directamente.
- Es una research preview: un unico entrenamiento de unos 50 minutos y 280 pasos, sin validacion de produccion.
- Los datos de entrenamiento estan en ingles y orientados a herramientas de oficina; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion inherente al modelo base de 4B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Restricciones de licencia: el adaptador es Apache-2.0, pero parte de los datos de entrenamiento son de NVIDIA bajo CC BY 4.0, lo que exige atribucion; NVIDIA no respalda este adaptador.
- En el conjunto Slack la mejora no es significativa (p = 0,42) y en MCPTox las llamadas de ataque exitosas apenas cambian (202 frente a 194), lo que limita las conclusiones sobre su robustez general.
- La eficacia depende criticamente de la pasarela: sin ella, los ataques exitosos en workspace pasan de 6 a 31.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a1rb4Ck/magent-gate
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del estudio magent-gate: https://github.com/a1rb4Ck/magent-gate
- Dataset Agent-Ark/Toucan-1.5M: https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M
- Dataset nvidia/Nemotron-Agentic-v1: https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset nvidia/When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
