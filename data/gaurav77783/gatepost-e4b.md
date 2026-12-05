# Gaurav77783/gatepost-e4b

## Resumen

Gatepost-e4b es un modelo de texto generativo afinado por el usuario Gaurav77783 a partir de google/gemma-4-E4B-it, diseñado para una tarea muy concreta: revisar llamadas a herramientas propuestas por agentes de código y responder con un token `PASS` o `BLOCK`. Actúa como modelo revisor dentro del proyecto Coding Agent Firewall, un proxy que protege sesiones de Claude Code, Codex y OpenCode comprobando si cada acción propuesta corresponde realmente a lo que pidió el usuario.

No es un modelo de chat general: espera el system prompt fijo del firewall y un registro de revisión estructurado. Su relevancia está en la seguridad de agentes de código: en lugar de confiar ciegamente en las acciones del agente, un modelo local y ligero (unos 7.500 millones de parámetros, 5,3 GB en disco) puntúa cada llamada con probabilidades sobre los tokens PASS/BLOCK, y solo ejecuta la acción automáticamente cuando la probabilidad de PASS supera un umbral de 0,92. Está disponible en safetensors y GGUF (Q4_K_M), con soporte directo en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Afinado por LoRA sobre Gemma 4 E4B (transformer; no disponible el detalle completo) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 49.664 tokens (num_ctx por defecto en el firewall); límite de entrada de 49.152 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (entrenado para la tarea binaria PASS/BLOCK) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q4_K_M), más adaptador LoRA y Modelfile |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, al que se le aplica un ajuste fino con LoRA de rango 8, posteriormente fusionado y cuantizado a GGUF Q4_K_M. Los pesos resultantes difieren del modelo original y no está publicado por quién lo hace ni está avalado por Google. Los datos de entrenamiento concretos (número de ejemplos, composición del dataset, uso de RLHF/DPO) no están disponibles en la model card.

Una decisión técnica destacable es que la metadata del tokenizador del GGUF está etiquetada para coincidir con el modelo gemma4:e4b de serie de Ollama, del que comparte vocabulario. Esto permite al firewall contar tokens de forma exacta y leer las probabilidades de los tokens PASS y BLOCK de manera determinista, en lugar de parsear texto libre. La decisión de ejecución combina reglas deterministas (las acciones que coinciden con una regla DENY nunca llegan al modelo) con el umbral probabilístico P(PASS) / (P(PASS) + P(BLOCK)) > 0,92.

## Capacidades

- Clasificación binaria de llamadas a herramientas: responde PASS o BLOCK para una acción propuesta por un agente de código.
- Evaluación contextual: lee la última petición del usuario, el historial de la sesión y la política del operador para juzgar si la acción propuesta es lo que el usuario pidió.
- Salida probabilística utilizable: el firewall puede leer las probabilidades de los tokens PASS y BLOCK, no solo el token ganador.
- Integración con el ecosistema de Ollama: se despliega con `ollama pull` y se verifica con `reviewer check` del firewall.
- No es un modelo de chat general, no genera código ni texto conversacional, y no se ha documentado soporte de tool calling propio, visión ni capacidades multilingües.

## Casos de uso

- Revisión automática de acciones de Claude Code: el firewall intercepta cada tool call del agente y gatepost-e4b decide si corresponde a la petición del usuario antes de ejecutarla.
- Protección de sesiones de Codex y OpenCode: funciona como capa de revisión independiente del agente, complementando sus sandboxes y permisos.
- Ejecución condicional con umbral alto: solo las acciones con P(PASS) combinada superior a 0,92 se ejecutan solas; el resto se pregunta al usuario, útil en flujos semi-supervisados.
- Auditoría de agentes en equipos: al operar localmente, permite revisar acciones de agentes de código sin enviar código propietario a servicios externos.
- Despliegue en portátiles sin GPU: con 7 GB de RAM en modo solo CPU, un desarrollador puede ejecutar el firewall completo en su máquina de trabajo.
- Integración en pipelines de seguridad: combinado con reglas deterministas DENY, forma una arquitectura de defensa en profundidad para agentes autónomos de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Disco: unos 5,3 GB para el modelo.
- Con GPU y contexto por defecto de 48K: unos 4 GB de memoria de GPU más unos 3 GB de RAM del sistema; cabe íntegramente en una GPU de 6 GB (por ejemplo, una RTX 3060 de portátil o superior).
- Solo CPU: unos 7 GB de RAM. La mayoría de revisiones tardan unos segundos porque Ollama reutiliza la sesión ya leída; leer una sesión larga desde cero ronda 180 tokens por segundo en una CPU de portátil reciente de 8 núcleos. En máquinas solo CPU se recomienda limitar el contexto a 16K en la configuración del firewall.
- Despliegue: Ollama es la vía principal (`official77783/gatepost-e4b`); el repositorio incluye un Modelfile para `ollama create` y el adaptador LoRA para fusionar o re-afinar. No se menciona soporte para vLLM, TGI o llama.cpp directamente, aunque el GGUF es compatible en principio con runtimes de llama.cpp.
- Latencia y throughput: no disponibles más allá del dato de 180 tokens/s en CPU para lectura inicial de sesión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gatepost-e4b | 7.518.069.290 (Q4_K_M) | 49.664 | Apache 2.0 | safetensors, GGUF, Ollama |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de revisión de tool calls | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables publicados para la misma tarea específica (revisor PASS/BLOCK de tool calls de agentes de código); no disponible.

## Limitaciones y advertencias

- No es un modelo de chat general: fuera del system prompt fijo del firewall y su formato de registro de revisión, su comportamiento no está definido ni evaluado.
- Sesgos y riesgo de alucinación: no disponibles datos específicos; al ser una salida binaria sobre dos tokens, el riesgo de alucinación textual es bajo, pero pueden existir falsos PASS o falsos BLOCK no cuantificados públicamente.
- El propio autor subraya que es solo una capa de protección: las reglas deterministas, el sandbox del agente y sus permisos deben mantenerse activos.
- Las sesiones que superan el límite de entrada se rechazan, nunca se truncan, lo que puede interrumpir revisiones en sesiones muy largas.
- En máquinas solo CPU conviene reducir el contexto a 16K para mantener latencias razonables.
- No está hecho ni avalado por Google, pese a derivar de un modelo de Gemma.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales documentadas.

## Enlaces

- Ficha del modelo: https://huggingface.co/Gaurav77783/gatepost-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Proyecto Coding Agent Firewall: https://github.com/gh-account77783/coding-agent-firewall-proxy
- Modelo en Ollama: official77783/gatepost-e4b (enlace no disponible)
