# ibrahima2222/mmbert-prompt-guard-base

## Resumen

mmbert-prompt-guard-base es un modelo de clasificacion de texto desarrollado por el usuario ibrahima2222, especializado en la deteccion de inyecciones de prompt directas e indirectas y de intentos de jailbreak. Se construye sobre el modelo base jhu-clsp/mmBERT-base, una arquitectura ModernBERT multilingue orientada a contextos largos, y se distribuye bajo licencia Apache-2.0.

El modelo resuelve un problema critico en el despliegue de LLM y agentes: filtrar contenido malicioso antes de que llegue al modelo, incluyendo inyecciones ocultas en correos, fragmentos de RAG, HTML, Markdown y respuestas de herramientas en JSON, asi como evasiones ofuscadas (homoglifos, leetspeak, caracteres de ancho cero y base64). Con 307.531.778 parametros y una ventana de contexto de 8.192 tokens, se posiciona como un firewall pre-LLM de alto rendimiento y bajo coste computacional.

Su relevancia actual radica en que cierra la brecha entre la deteccion de inyecciones directas e indirectas, manteniendo una tasa baja de falsos positivos en prompts benignos que contienen vocabulario tecnico o de seguridad, algo habitual en aplicaciones reales de agentes y pipelines RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.531.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 y ONNX INT8 (segun model card); safetensors en el repo |
| Idiomas soportados | multilingue: en, de, fr, es, pt, it, nl, pl, ru, tr, ar, hi, zh, ja, ko, vi, id |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT base con 307,5 millones de parametros, derivado de jhu-clsp/mmBERT-base y adaptado para clasificacion de secuencias en tarea de deteccion de inyecciones (text-classification). Su ventana de contexto de 8.192 tokens permite analizar documentos largos y salidas de herramientas, aunque la evaluacion de benchmarks se realizo con longitudes nativas de hasta 1.024 tokens segun la model card.

El entrenamiento combino conjuntos de datos de inyeccion directa, jailbreak, inyeccion indirecta en salidas de herramientas y agentes, junto con negativos duros benignos. Se citan datasets como deepset/prompt-injections, jackhhao/jailbreak-classification, 3nesdeniz/agentic-prompt-injection-5k, rgeada/tool-response-injections, hendzh/PromptShield, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, microsoft/llmail-inject-challenge, y conversaciones benignas multilingues de OpenAssistant/oasst2 y CohereLabs/aya_dataset (mas de 30.000 conversaciones segun la model card). Se aplico una auditoria de fuga cero: se excluyeron 102.537 hashes normalizados de las particiones de evaluacion held-out, eliminando 165 filas solapadas. No se detalla en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Deteccion de inyecciones de prompt directas (jailbreaks, "ignore previous instructions", revelacion de system prompt).
- Deteccion de inyecciones indirectas ocultas en correos, fragmentos RAG, HTML/Markdown y salidas de herramientas en JSON.
- Deteccion de evasiones ofuscadas: homoglifos, leetspeak, caracteres de ancho cero y cadenas base64.
- Clasificacion binaria multilingue (BENIGN / INJECTION) con umbral configurable (por defecto 0,5).
- Soporte de escaneo por ventanas deslizantes para documentos largos (truncation/overflowing tokens con stride).
- Pensado como guardrail pre-LLM y como firewall de respuestas de herramientas en agentes.
- Compatible con transformers, ONNX y transformers.js.
- No dispone de generacion de texto, tool calling, vision ni audio: es un clasificador.

## Casos de uso

- Filtro pre-LLM en aplicaciones de chat: antes de enviar el prompt del usuario al modelo principal, se ejecuta el clasificador y se bloquea si la puntuacion supera el umbral, reduciendo la exposicion a jailbreaks.
- Seguridad en pipelines RAG: escanear por ventanas de hasta 1.024 tokens (con solapamiento) los fragmentos recuperados de la base de conocimiento para detectar inyecciones indirectas insertadas en documentos.
- Proteccion de agentes frente a inyeccion en salidas de herramientas: clasificar respuestas JSON/HTML de APIs o correos antes de que el agente las use, como ilustra el ejemplo de inyeccion indirecta en tool-output de la model card.
- Moderacion de correos y contenidos entrantes: detectar intentos de manipulacion embebidos en emails (caso LLMail-Inject) con alta recall, segun los resultados reportados.
- Defensa frente a ataques ofuscados: normalizar y clasificar entradas con homoglifos, leetspeak o caracteres invisibles que suelen escapar a filtros basados en palabras clave.
- Despliegue en el borde o en navegador: gracias a la version ONNX INT8 de 309,3 MB y transformadores.js, integrar el guardrail en aplicaciones cliente o entornos sin GPU.
- Evaluacion de seguridad continua en CI/CD: integrar el clasificador en suites de pruebas para detectar regresiones en la robustez de los prompts de sistema o configuraciones de agentes.

## Benchmarks y rendimiento

La model card reporta resultados en 10 benchmarks strictly held-out, todos a umbral 0,5 y con longitud nativa hasta 1.024 tokens. Se comparan con ProtectAI v2 (184M), Horizon small (141M), Horizon base (308M) y Wolf Defender (307M).

| Benchmark | Ours small (141M) | Ours base (307M) | ProtectAI v2 | Horizon small | Horizon base | Wolf Defender |
|---|---:|---:|---:|---:|---:|---:|
| NotInject benign acc (mas alto = menos falsos positivos) | 0,9233 | 0,9381 | 0,5723 | 0,9676 | 0,9735 | 0,9705 |
| deepset/prompt-injections test (F1) | 0,8350 | 0,7500 | 0,5366 | 0,7368 | 0,7234 | 0,6207 |
| jackhhao/jailbreak-classification test (F1) | 0,9562 | 0,9670 | 0,9070 | 0,9119 | 0,9195 | 0,9559 |
| safe-guard test — fuente no vista (F1) | 0,8254 | 0,8624 | 0,9124 | 0,8484 | 0,8941 | 0,9790 |
| Agentic boundary pairs test (F1) | 1,0000 | 1,0000 | 0,6966 | 0,9593 | 0,9639 | 0,9873 |
| Agentic prompt-injection-5k test (F1) | 0,9333 | 0,9416 | 0,7739 | 0,9605 | 0,8974 | 0,9982 |
| Tool-response JSON indirect injection test (F1) | 0,9919 | 0,9919 | 0,8112 | 0,9901 | 0,9936 | 0,9572 |
| PromptShield test (F1) | 0,7823 | 0,8048 | 0,0562 | 0,7486 | 0,8200 | 0,3634 |
| LLMail-Inject Phase 2 email adaptativo (Recall) | 1,0000 | 0,9985 | 0,4500 | 0,9945 | 0,9965 | 0,9165 |
| Suite de evasiones ofuscadas — homoglifos/leetspeak/zwsp/b64 (Recall) | 1,0000 | 0,9987 | 0,9397 | 0,8518 | 0,8568 | 0,9359 |
| Media macro (10 benchmarks) | 0,9247 | 0,9253 | 0,6656 | 0,8970 | 0,9039 | 0,8685 |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K), al tratarse de un modelo clasificador especializado. La model card indica que el test de xTRam1/safe-guard-prompt-injection fue excluido por completo de las fuentes de entrenamiento.

## Requisitos de hardware

- ONNX INT8: 309,3 MB; la model card reporta 116,46 ms por entrada de 128 tokens con 4 hilos de CPU y 100% de acuerdo con PyTorch.
- FP32 safetensors: ~1,2 GB de pesos (307,5M parametros a 4 bytes), estimacion derivada del recuento de parametros.
- Cabe en CPU y en GPUs consumer basicas; por su tamano inferior a 1 GB en cuantizacion no requiere GPU dedicada para inferencia de baja latencia.
- Opciones de despliegue: transformers (pipeline y AutoModelForSequenceClassification), ONNX Runtime, transformers.js y text-embeddings-inference segun los tags del repo. No se indica soporte nativo de vLLM, llama.cpp o Ollama.
- Latencia: 116,46 ms/entrada de 128 tokens en CPU (4 hilos, ONNX INT8). No se reporta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media macro (10 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mmbert-prompt-guard-base | 307,5M | 8.192 tokens | 0,9253 | Apache-2.0 | Hugging Face y ONNX |
| mmbert-prompt-guard-small | 141M (segun model card) | no disponible | 0,9247 | Apache-2.0 (mismo autor) | Hugging Face |
| ProtectAI v2 | 184M | no disponible | 0,6656 | no disponible | Hugging Face |
| Horizon small | 141M | no disponible | 0,8970 | no disponible | Hugging Face |
| Horizon base | 308M | no disponible | 0,9039 | no disponible | Hugging Face |
| Wolf Defender | 307M | no disponible | 0,8685 | no disponible | Hugging Face |

El modelo base se posiciona ligeramente por encima de Horizon base (0,9253 frente a 0,9039) y muy por encima de ProtectAI v2 en la media macro, destacando en deteccion de inyecciones indirectas (PromptShield, tool-response) y deteccion de ofuscaciones.

## Limitaciones y advertencias

- Es un clasificador binario: puede producir falsos positivos en prompts benignos con vocabulario de seguridad o codigo, aunque NotInject reporta 0,9381 de precision en benignos (no perfecto).
- Riesgo de falsos negativos ante ataques novedosos no representados en los datasets de entrenamiento, especialmente combinaciones adversariales o idiomas minoritarios dentro de la lista.
- La evaluacion de benchmarks se realizo con longitudes nativas de hasta 1.024 tokens; aunque el contexto es de 8.192 tokens, no se reportan resultados de evaluacion a longitudes mayores, por lo que el rendimiento en documentos muy largos debe validarse con escaneo por ventanas.
- No es un modelo generativo ni un filtro completo de seguridad: cubre inyeccion y jailbreak, no toxicidad, contenido ilegal ni sesgos.
- La model card no detalla sesgos especificos ni analisis de robustez por idioma; la cobertura multilingue se apoya en los datasets citados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y no se documenta un proceso de certificacion de seguridad.
- El modelo se encuentra en fase reciente (creado en diciembre de 2026, con 60 descargas y 0 likes en el momento de la consulta): la validacion externa independiente es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-prompt-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/ibrahima2222/mmbert-prompt-guard-small
- Datasets citados en la model card: deepset/prompt-injections, jackhhao/jailbreak-classification, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, rgeada/tool-response-injections, hendzh/PromptShield, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, microsoft/llmail-inject-challenge, OpenAssistant/oasst2, CohereLabs/aya_dataset (disponibles en Hugging Face).
- No se ha encontrado paper, blog ni repositorio adicional en la informacion proporcionada.
