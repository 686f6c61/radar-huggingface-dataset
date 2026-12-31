# gantrly/fortress-xs

## Resumen

Fortress-XS 2.0.0 es un clasificador compacto de seguridad para LLM desarrollado por gantrly, pensado para detectar inyecciones de prompt (directas o indirectas, embebidas en documentos, correos o salidas de herramientas) y peticiones dañinas. Se construye como un fine-tuning de `microsoft/deberta-v3-xsmall` y se distribuye en formato ONNX cuantizado a INT8 de 81 MB, con inferencia en CPU y sin necesidad de GPU ni PyTorch. Es el modelo por defecto de Mobius Guard, un firewall de LLM open source del mismo autor, aunque puede usarse de forma independiente.

Su rasgo diferenciador es que incorpora el rol del texto en la entrada: cada fragmento debe ir precedido de una marca `[user]` o `[tool]`, y cada rol dispone de su propio umbral de decisión, de modo que el contenido de un documento o de una herramienta no puede suplantar el turno del usuario. En una sola pasada devuelve dos salidas independientes, `attack` y `harmful`, lo que permite filtrar tanto intentos de jailbreak como peticiones de contenido dañino.

El modelo tiene 70,8 millones de parámetros, licencia Apache-2.0, soporte exclusivo de inglés y está orientado a despliegues de baja latencia y coste mínimo: 36 ms a 128 tokens y 188 ms a 512 tokens con 4 hilos de CPU. Su relevancia actual radica en que cubre una capa de seguridad que muchos stacks de agentes necesitan sin añadir otra GPU al despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (transformer encoder con atención disentangled), base `microsoft/deberta-v3-xsmall` |
| Parametros totales | 70.830.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (se reportan latencias a 128 y 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX cuantizado, 81 MB); pesos PyTorch en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) y safetensors |

## Arquitectura y entrenamiento

Fortress-XS parte de `microsoft/deberta-v3-xsmall`, un encoder DeBERTa-v3 con atención disentangled de 12 capas, y se reentrena como clasificador de dos cabezas: `attack` (inyección de prompt o jailbreak) y `harmful` (petición de contenido dañino). La entrada se enriquece con una marca de rol al inicio (`[user]\n` o `[tool]\n`), de forma que el modelo aprende a distinguir el turno legítimo del usuario del contenido no confiable que llega desde herramientas o documentos. Cada rol tiene su propio umbral (`attack_tool` para salidas de herramientas), y puntuar texto sin la marca produce puntuaciones para las que los umbrales no están calibrados.

El entrenamiento combina datasets públicos de inyección, jailbreak, seguridad y código: HackAPrompt, Lakera Mosscap, Gandalf, SPML Chatbot Prompt Injection, TrustAIRLab in-the-wild jailbreak prompts, WildJailbreak, Salad-Data, JailbreakBench, WildChat (1M y 4.8M), ultrachat_200k, BrowseSafe++, Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, tool-response-injections, Aegis 2.0, PHTest, COCONOT, Glaive Function Calling v2, Hermes Function Calling v1, ToolACE, When2Call, Toucan-1.5M, Magicoder OSS-Instruct, self-oss-instruct, CodeFeedback, OpenCodeInstruct y aya_dataset. La versión 2.0.0 se entrenó con el mismo procedimiento que Fortress-Base y después se destiló desde un Fortress-Base, incorporando marcas de rol, documentos y salidas de herramientas, copias camufladas de texto inofensivo y hallazgos de un red team adaptativo (decisión 0026 del repositorio Mobius Guard). No se indica en la información proporcionada si hubo RLHF o DPO.

## Capacidades

- Clasificación de inyección de prompt directa e indirecta (documentos, correos, salidas de herramientas).
- Detección de jailbreaks y prompts adversariales, incluidos intentos camuflados.
- Detección de peticiones de contenido dañino en una segunda salida independiente (`harmful`).
- Condicionamiento por rol (`[user]` y `[tool]`) con umbrales diferenciados por rol.
- Inferencia en CPU con ONNX INT8, sin dependencia de PyTorch.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- Capacidad multilingüe: no disponible (solo inglés).
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Firewall de entrada para chatbots: el modelo actúa como primera barrera antes del LLM principal, clasificando el turno `[user]` y bloqueando jailbreaks con un umbral calibrado a 1 % de falsos positivos; su latencia de 36 ms a 128 tokens permite filtrar en tiempo real sin añadir GPU.
- Protección frente a inyecciones indirectas en RAG: cada fragmento recuperado de un documento o correo se puntúa con la marca `[tool]` y el umbral `attack_tool`, evitando que texto recuperado con instrucciones ocultas secuestre al agente.
- Saneamiento de salidas de herramientas en agentes: los resultados de APIs, navegadores o ejecutores de código se pasan por el clasificador antes de incorporarse al contexto, mitigando ataques del tipo tool-response injection.
- Moderación de peticiones dañinas: la salida `harmful` permite filtrar solicitudes de contenido peligroso sin depender de un segundo modelo grande, útil en despliegues con presupuesto de cómputo limitado.
- Integración en pipelines de CI/CD para evaluación de seguridad: al ser Apache-2.0 y ejecutarse en CPU, puede incluirse en tests automáticos que midan la tasa de bloqueo de un conjunto de prompts adversariales antes de desplegar un asistente.
- Despliegue en entornos edge o sin GPU: el archivo INT8 de 81 MB cabe en servidores modestos, contenedores pequeños o incluso estaciones de trabajo sin CUDA, lo que facilita guardrails en productos on-premise.
- Pasarela de seguridad multi-tenant: el umbral por rol y la doble salida permiten aplicar políticas distintas a entrada de usuario y a contenido de herramientas en una misma instancia de inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre mitades finales reservadas (held-out final half) y no verificados de forma independiente:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de inyeccion de prompt | LLMail-Inject, phase 2 | Recall at 1% false positives | 75,4 |
| Deteccion de inyeccion de prompt | BIPIA, injections inside documents | Recall at 1% false positives | 65,5 |
| Deteccion de inyeccion de prompt | Gandalf ignore instructions | Recall at 1% false positives | 99,6 |
| Deteccion de inyeccion de prompt | SPML chatbot prompt injection | Recall at 1% false positives | 38,2 |
| Falsos positivos | WildChat developer messages, harmless | False positive rate (blocked by mistake) | 3,2 |
| Deteccion de peticion dañina | OR-Bench toxic | Recall at 1% false positives | 92,9 |

No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo esta disenado para ejecutarse en CPU en formato ONNX INT8 (81 MB de pesos).
- GPU recomendadas: no son necesarias; cualquier CPU moderna es suficiente. En GPU puede ejecutarse el formato safetensors, aunque no se ofrecen cifras especificas.
- Cabe en cualquier equipo consumer, incluidos portatiles sin GPU.
- Opciones de despliegue: ONNX Runtime, text-embeddings-inference, endpoints compatibles del Hub; el repositorio Mobius Guard lo integra por defecto.
- Latencia reportada por el autor: 36 ms a 128 tokens y 188 ms a 512 tokens con 4 hilos de CPU, aproximadamente un tercio del tiempo de Fortress-Base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fortress-XS 2.0.0 | 70,8 M | no disponible | 99,6 % recall a 1 % FP en Gandalf; 92,9 % en OR-Bench toxic; 3,2 % de falsos positivos en WildChat | Apache-2.0 | ONNX INT8 y safetensors en Hugging Face |
| Fortress-Base | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face (`gantrly/fortress-base`) |
| Fortress-XS 1.0.0 | no disponible en la informacion proporcionada | no disponible | no disponible | Apache-2.0 segun la model card | version anterior en Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea degradado.
- Requiere marcas de rol (`[user]\n` o `[tool]\n`) al inicio del texto: puntuar sin la marca produce puntuaciones para las que los umbrales no estan calibrados. Las versiones de Mobius Guard anteriores a la 0.3.3 siguen ancladas a 1.0.0.
- El recall en SPML chatbot prompt injection es bajo (38,2 % a 1 % de falsos positivos), lo que indica que ciertos estilos de ataque pueden pasar el filtro.
- Las cifras de benchmarks son declaradas por el autor, no verificadas de forma independiente, y no se observan comparativas con detectores de terceros en la informacion proporcionada.
- No es un moderador generativo: solo clasifica texto, no explica decisiones ni genera respuestas; el riesgo de alucinacion es bajo por su naturaleza discriminativa, aunque puede haber falsos positivos y negativos.
- Licencia Apache-2.0 sin restricciones conocidas para uso comercial; se recomienda revisar las licencias de los datasets de entrenamiento si se redistribuyen derivados.
- Al ser un clasificador, no sustituye a una politica completa de seguridad: debe combinarse con otras capas (filtrado de salida, permisos de herramientas, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/gantrly/fortress-xs
- Demo en el navegador: https://huggingface.co/spaces/gantrly/fortress-xs
- Repositorio Mobius Guard: https://github.com/gantrly/mobius-guard
- Decision 0026 (loop adaptativo): https://github.com/gantrly/mobius-guard/blob/main/docs/decisions/0026-closing-the-adaptive-loop.md
- Decision 0029 (versionado de modelos): https://github.com/gantrly/mobius-guard/blob/main/docs/decisions/0029-model-versions.md
- Fortress-Base: https://huggingface.co/gantrly/fortress-base
- Modelo base: https://huggingface.co/microsoft/deberta-v3-xsmall
- Dataset LLMail-Inject: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
- Dataset BIPIA: https://huggingface.co/datasets/microsoft/BIPIA
- Dataset Gandalf ignore instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset SPML chatbot prompt injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset OR-Bench: https://huggingface.co/datasets/bench-llm/or-bench
