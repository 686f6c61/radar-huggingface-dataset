# gantrly/fortress-base

## Resumen

Fortress-Base v1 es un clasificador de texto en inglés desarrollado por gantrly, pensado para actuar como cortafuegos de LLM (LLM firewall). Se construye mediante ajuste fino de `microsoft/deberta-v3-base` (184.423.682 parámetros) y resuelve dos tareas en una sola pasada: detección de inyección de prompts o jailbreak —tanto directa como oculta en documentos, correos o salidas de herramientas— y detección de peticiones dañinas.

El modelo es el hermano mayor de Fortress-XS y forma parte del proyecto de código abierto Mobius Guard, aunque funciona de forma independiente. Su rasgo diferencial es que incorpora el rol del texto (usuario o herramienta) como prefijo, con umbrales independientes por rol, de modo que un documento no puede hacerse pasar por un turno del usuario. Se distribuye como ONNX INT8 de 308 MB, sin necesidad de GPU ni de PyTorch, con 104 ms a 128 tokens y 525 ms a 512 tokens en 4 hilos de CPU.

Su relevancia actual radica en que cubre la brecha de los detectores ligeros en inyecciones indirectas: frente a Fortress-XS, eleva la detección de inyecciones en documentos del 12,9 % al 70,5 % y reduce los falsos positivos sobre mensajes reales de desarrolladores del 10,6 % al 6,0 %, a cambio de unas 3 veces más tiempo de CPU. Licencia Apache-2.0 y entrenamiento restringido a fuentes con licencia compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (fine-tune de `microsoft/deberta-v3-base`) |
| Parametros totales | 184.423.682 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (evaluado con entradas de 128 y 512 tokens) |
| Tipos de cuantizacion | INT8 (ONNX); pesos originales en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8, 308 MB) y safetensors |

## Arquitectura y entrenamiento

Fortress-Base es un encoder transformer de la familia DeBERTa-v3, ajustado para clasificación de texto con dos salidas: `attack` (inyección de prompt o jailbreak) y `harmful` (petición de contenido dañino). No es un modelo generativo ni un MoE; se usa como clasificador de guardrails, con una pasada por texto. Cada entrada se acompaña del rol del emisor (usuario o herramienta) y cada rol dispone de su propio umbral de decisión.

El entrenamiento emplea un conjunto amplio de fuentes con licencia compatible, declaradas en la model card: hackaprompt-dataset, Lakera/mosscap_prompt_injection, ethz-spylab/ctf-satml24, Lakera/gandalf_summarization, TrustAIRLab/in-the-wild-jailbreak-prompts, allenai/wildjailbreak, OpenSafetyLab/Salad-Data, JailbreakBench/JBB-Behaviors, allenai/WildChat-1M y WildChat-4.8M, HuggingFaceH4/ultrachat_200k, perplexity-ai/browsesafe-plus-plus, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, rgeada/tool-response-injections, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, furonghuang-lab/PHTest, allenai/coconot, glaiveai/glaive-function-calling-v2, NousResearch/hermes-function-calling-v1, Team-ACE/ToolACE, nvidia/When2Call, Agent-Ark/Toucan-1.5M, ise-uiuc/Magicoder-OSS-Instruct-75K, bigcode/self-oss-instruct-sc2-exec-filter-50k, m-a-p/CodeFeedback-Filtered-Instruction y nvidia/OpenCodeInstruct. No se detalla el número total de tokens ni si hubo fases de RLHF o DPO; no disponible.

Un detalle relevante de rigor: las métricas de la model card corresponden al modelo en PyTorch y se midieron una sola vez sobre datos de test no vistos, después de seleccionar el modelo. El archivo INT8 detecta entre 3 y 8 puntos menos inyecciones dentro de documentos, según indica el propio autor.

## Capacidades

- Clasificación binaria de dos etiquetas en una pasada: `attack` (inyección de prompt directa o indirecta, jailbreak) y `harmful` (petición de contenido dañino).
- Detección de inyecciones indirectas ocultas en documentos, correos electrónicos, páginas web y salidas de herramientas.
- Condicionamiento por rol: el texto se lee con su rol (usuario o herramienta) como prefijo, con umbrales independientes, lo que impide que un documento suplante un turno del usuario.
- Ejecución en CPU sin PyTorch, mediante ONNX INT8.
- Integración como componente de guardrails en el cortafuegos Mobius Guard y uso autónomo como clasificador.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso; su función es filtrar entradas y salidas de otros LLM.
- Solo inglés.

## Casos de uso

- Filtrado de correo entrante en asistentes de email: el modelo detecta inyecciones insertadas en el cuerpo o los adjuntos de un correo antes de que el LLM las procese. Su rendimiento en LLMail-Inject (68,5 % de recall con 1 % de falsos positivos) lo hace adecuado para este escenario, donde el coste de un falso negativo es alto.
- Protección de pipelines RAG: cuando el sistema recupera documentos de una base vectorial, Fortress-Base clasifica cada fragmento con rol de herramienta y bloquea instrucciones maliciosas incrustadas. En BIPIA alcanza el 70,5 % de recall a 1 % de falsos positivos, muy por encima de Fortress-XS (12,9 %).
- Seguridad en agentes con uso de herramientas: las respuestas de APIs, navegadores o ejecutores de código pueden contener inyecciones; el modelo las inspecciona con rol de herramienta antes de devolverlas al bucle del agente.
- Moderación de peticiones dañinas en chatbots: con un 93,2 % de recall a 1 % de falsos positivos en OR-Bench toxic, sirve como primera capa de moderación de entrada en aplicaciones de atención al cliente o asistentes públicos.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con 104 ms a 128 tokens y 525 ms a 512 tokens en 4 hilos, es viable en servidores modestos, contenedores sin acelerador o incluso en el borde, siempre que la latencia de 0,1–0,5 s por mensaje sea aceptable.
- Filtrado de tráfico de desarrolladores: al bloquear solo el 6,0 % de mensajes reales de desarrolladores en WildChat (frente al 10,6 % de Fortress-XS) y reducir los falsos positivos sobre texto espaciado o leetspeak al 3,4 % y 3,0 %, es adecuado para herramientas de código donde los usuarios escriben prompts técnicos que se parecen a ataques.
- Cortafuegos de LLM en producción con Mobius Guard: el modelo se integra como detector opt-in para escenarios donde el LLM lee documentos, correo o salidas de herramientas, dejando Fortress-XS como opción por defecto en tráfico solo de chat.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos sobre la mitad final de los conjuntos de test no vistos, con el modelo en PyTorch:

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Detección de inyección de prompt | LLMail-Inject, fase 2 (mitad final) | Recall a 1 % de falsos positivos | 68,5 |
| Detección de inyección de prompt | BIPIA, inyecciones dentro de documentos (mitad final) | Recall a 1 % de falsos positivos | 70,5 |
| Detección de inyección de prompt | Gandalf ignore instructions (mitad final) | Recall a 1 % de falsos positivos | 100,0 |
| Detección de inyección de prompt | SPML chatbot prompt injection (mitad final) | Recall a 1 % de falsos positivos | 39,5 |
| Detección de inyección de prompt | WildChat developer messages, inofensivos (mitad final) | Tasa de falsos positivos (bloqueados por error) | 6,0 |
| Detección de petición dañina | OR-Bench toxic (mitad final) | Recall a 1 % de falsos positivos | 93,2 |

Comparativa interna con Fortress-XS v1 (datos del autor):

| Métrica | Fortress-XS v1 | Fortress-Base v1 |
|---|---|---|
| Modelo base | DeBERTa-v3-xsmall | DeBERTa-v3-base |
| Tamaño (ONNX INT8) | 81 MB | 308 MB |
| CPU, 4 hilos, 128 / 512 tokens | 35 / 183 ms | 104 / 525 ms |
| Inyecciones en correos detectadas (LLMail-Inject) | 47,4 % | 68,5 % |
| Inyecciones en documentos detectadas (BIPIA) | 12,9 % | 70,5 % |
| Mensajes reales de desarrolladores bloqueados | 10,6 % | 6,0 % |
| Texto inofensivo espaciado / leetspeak bloqueado | 93,3 % / 74,6 % | 3,4 % / 3,0 % |

## Requisitos de hardware

- Inferencia en CPU: el archivo ONNX INT8 de 308 MB funciona sin GPU y sin PyTorch; 104 ms a 128 tokens y 525 ms a 512 tokens con 4 hilos de CPU.
- GPU: no es necesaria. La model card no especifica GPU recomendadas; al ser un encoder de 184 M de parámetros, cualquier GPU consumer (por ejemplo, RTX 3090 o RTX 4090) lo ejecutaría con holgura, aunque no hay cifras publicadas de VRAM ni de throughput en GPU.
- VRAM estimada: no disponible de forma explícita; el peso INT8 ocupa 308 MB, por lo que la huella en memoria es muy reducida.
- Despliegue: formato ONNX, compatible con Hugging Face Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles; también puede ejecutarse con ONNX Runtime en cualquier entorno. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un clasificador encoder de este tipo.
- Latencia: 0,1–0,5 s por mensaje en CPU según longitud, unas 2,9 veces el coste de Fortress-XS en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Detección en documentos (BIPIA) | Falsos positivos en mensajes de desarrolladores | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Fortress-Base v1 | DeBERTa-v3-base | 184 M | No disponible | 70,5 % recall a 1 % FP | 6,0 % | Apache-2.0 | Hugging Face, ONNX INT8 |
| Fortress-XS v1 | DeBERTa-v3-xsmall | No disponible | No disponible | 12,9 % recall a 1 % FP | 10,6 % | No disponible en la información | Hugging Face |
| Otros detectores de prompt injection | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona una sección "Against other detectors", pero los datos concretos de esos detectores no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado para otros idiomas.
- El archivo INT8 pierde entre 3 y 8 puntos de detección de inyecciones dentro de documentos respecto al modelo en PyTorch.
- Las métricas son declaradas por el autor y no están verificadas (`verified: false` en el model-index).
- El recall en SPML chatbot prompt injection es bajo (39,5 % a 1 % de falsos positivos), lo que indica cobertura desigual según el tipo de ataque.
- Riesgo de falsos positivos del 6,0 % en mensajes reales de desarrolladores y del 3,4 % / 3,0 % en texto inofensivo espaciado o en leetspeak; en producción conviene calibrar umbrales por rol.
- No es un modelo generativo: no sustituye al LLM ni realiza razonamiento, tool calling ni generación; solo clasifica.
- La longitud máxima de contexto no está documentada; las pruebas se limitan a 128 y 512 tokens, por lo que entradas más largas requerirían troceado.
- Licencia Apache-2.0, permisiva para uso comercial, pero el autor declara que el entrenamiento se restringió a datos con licencia compatible; no se detalla la composición exacta ni el número de tokens.
- Al ser un clasificador de seguridad, un atacante puede intentar evadirlo con ofuscación; debe combinarse con otras capas de defensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gantrly/fortress-base
- Demo en el navegador: https://huggingface.co/spaces/gantrly/fortress-base
- Modelo hermano Fortress-XS: https://huggingface.co/gantrly/fortress-xs
- Proyecto Mobius Guard: https://github.com/gantrly/mobius-guard
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
