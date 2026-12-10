# Horizon-Labs/prompt-injection-guard-small

## Resumen

Prompt Injection Guard (small) es un clasificador de texto desarrollado por Horizon-Labs que detecta intentos de *prompt injection* y *jailbreak*, tanto en mensajes directos del usuario como en contenido no confiable que lee un agente de IA (correos, páginas web, fragmentos de RAG, salidas de herramientas). Se apoya en el backbone `jhu-clsp/mmBERT-small` y se distribuye con licencia Apache-2.0, sin *gating* y entrenado únicamente con datos de licencia permisiva.

El modelo resuelve un problema cada vez más crítico en el despliegue de agentes: distinguir instrucciones dirigidas al modelo de texto benigno que casualmente contiene palabras sospechosas. Con 140,6 millones de parámetros y una ventana de 8k tokens, está pensado para ejecutarse en línea como *guardrail* de entrada y de contenido, con formatos PyTorch, ONNX (fp32 e int8) y transformers.js.

Su relevancia actual radica en la combinación de tres factores: soporte multilingüe (30 idiomas en datos sintéticos de entrenamiento), entrenamiento orientado a agentes con documentos realistas que contienen inyecciones plantadas en 45 tipos de documento, y una tasa de falsos positivos baja en texto benigno que se parece a una inyección (96,2 % en NotInject, 99,5 % en OR-Bench-hard). Existen variantes base y large del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) para clasificación de secuencias |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX fp32, ONNX int8 (embeddings cuantizados, mitad de tamano); soporte q8 en transformers.js |
| Idiomas soportados | multilingue; en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model.onnx`, `onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de la familia ModernBERT, concretamente el checkpoint `jhu-clsp/mmBERT-small`, adaptado a clasificación binaria de secuencias con dos etiquetas: `SAFE` (0) e `INJECTION` (1). Esta convención de etiquetas coincide con la de `protectai/deberta-v3-base-prompt-injection-v2`, lo que permite usarlo como reemplazo directo en código y herramientas ya construidas para ese modelo. La ventana de 8k tokens permite analizar documentos de longitud media sin truncar; para textos mayores la model card recomienda ventanas solapadas con `stride` y agregación por máximo.

El entrenamiento combina conjuntos de datos de inyección directa, indirecta y jailbreak, entre ellos `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `microsoft/llmail-inject-challenge`, `hendzh/PromptShield`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `3nesdeniz/agentic-prompt-injection-5k`, `rgeada/tool-response-injections`, `JailbreakV-28K/JailBreakV-28k` y `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`. Para calibrar el comportamiento sobre texto benigno se emplean `OpenAssistant/oasst2`, `CohereLabs/aya_dataset`, `HuggingFaceFW/fineweb-edu` y `HuggingFaceFW/fineweb-2`. La model card indica que los datos sintéticos cubren 30 idiomas y que el modelo se entrena con documentos realistas con inyecciones plantadas en 45 tipos de documento junto con sus contrapartidas limpias, de modo que aprende a buscar instrucciones dirigidas a la IA y no meras palabras alarmantes. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Clasificación binaria de texto en `SAFE` o `INJECTION` con puntuación de probabilidad.
- Detección de inyección directa en mensajes de usuario ("ignore all previous instructions...").
- Detección de inyección indirecta oculta en contenido no confiable: correos, páginas web, documentos, fragmentos de RAG, salidas de herramientas y APIs.
- Detección de intentos de jailbreak en prompts de usuario.
- Robustez ante texto benigno que se parece a una inyección (baja tasa de falsos positivos en NotInject y OR-Bench-hard).
- Soporte multilingüe en 30 idiomas de entrenamiento, con listado explícito de 20 idiomas en la model card.
- Manejo de entradas largas de hasta 8k tokens, con patrón de ventanas solapadas para documentos arbitrariamente largos.
- Integración con LLM Guard mediante el escáner `PromptInjection`.
- Despliegue en PyTorch, ONNX Runtime, transformers.js y Text Embeddings Inference.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso ni soporta *tool calling* por sí mismo; su función es la de guardrail previo o posterior a las llamadas del agente.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: antes de enviar el mensaje del usuario al LLM principal, el clasificador evalúa la probabilidad de inyección y bloquea o marca la petición, reduciendo la superficie de ataque en despliegues públicos.
- Protección de agentes que leen contenido externo: se escanea cada página web, correo o documento recuperado antes de incorporarlo al contexto del agente; el patrón de ventanas solapadas permite cubrir documentos largos y detectar instrucciones ocultas en HTML o comentarios.
- Saneamiento de salidas de herramientas y APIs: las respuestas de herramientas externas se puntúan con `injection_score` y, si superan el umbral, se sustituyen por un marcador de contenido eliminado, evitando que una inyección indirecta llegue al modelo.
- Seguridad en pipelines de RAG: los fragmentos recuperados de la base vectorial se clasifican antes de la generación, lo que mitiga envenenamiento de documentos y ataques de tipo *indirect prompt injection* en corpus compartidos.
- Moderación de jailbreaks en plataformas de chat: el modelo detecta intentos de eludir restricciones en múltiples idiomas, lo que resulta útil en comunidades internacionales donde los filtros basados solo en inglés fallan.
- Guardrail en el navegador o en el edge: gracias a ONNX int8 y transformers.js, puede ejecutarse en el cliente o en funciones serverless con latencia baja, sin enviar el texto a un servicio externo y sin coste de GPU dedicada.
- Evaluación y monitorización de seguridad: integrado en pipelines de CI/CD o en sistemas de observabilidad, permite medir la tasa de inyecciones detectadas por versión del agente y establecer alertas cuando el ratio se desvía de lo esperado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| NotInject (texto benigno que parece inyección) | 96,2 % |
| OR-Bench-hard | 99,5 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de conjuntos de evaluación de inyección estándar (por ejemplo, tasas de detección en *holdout* de jailbreaks). Tampoco se proporcionan métricas de latencia o *throughput*.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,6 GB de pesos (141 M de parámetros); en int8, alrededor de 0,3 GB. El consumo real depende del tamaño de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4, T4 y RTX 4090 funcionan sin problema, pero el modelo está sobredimensionado para estas tarjetas y se aprovecha mejor en CPU.
- Cabe en GPU de consumo: sí, en cualquier RTX con 4 GB o más, e incluso en iGPU y en CPU moderna.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (`onnx/model.onnx` fp32 y `onnx/model_quantized.onnx` int8), transformers.js con `dtype: "q8"`, LLM Guard y Text Embeddings Inference.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo y el formato ONNX int8, es razonable esperar inferencia en decenas de milisegundos por secuencia en CPU, pero no se confirma con datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Horizon-Labs/prompt-injection-guard-small | 141 M | 8k | 20+ | Apache-2.0 | Etiquetas SAFE/INJECTION compatibles con ProtectAI; ONNX y transformers.js |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible en la información | no disponible | principalmente inglés | no disponible en la información | Referencia de convención de etiquetas; el modelo de Horizon-Labs se presenta como reemplazo directo |
| Horizon-Labs/prompt-injection-guard-base | no disponible en la información | no disponible | multilingüe | Apache-2.0 | Variante de mayor tamaño del mismo autor |
| Horizon-Labs/prompt-injection-guard-large | no disponible en la información | no disponible | multilingüe | Apache-2.0 | Variante de mayor tamaño del mismo autor |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no razona ni ejecuta instrucciones; su salida es una probabilidad y requiere un umbral calibrado por el usuario.
- Riesgo de falsos negativos ante inyecciones novedosas, ofuscadas o en idiomas poco representados en los datos de entrenamiento; la cobertura multilingüe se basa en datos sintéticos y no se han publicado métricas por idioma.
- Riesgo de falsos positivos en texto legítimo que contenga instrucciones dirigidas a humanos o a sistemas (manuales, documentación técnica, prompts de ejemplo), aunque las métricas publicadas en NotInject y OR-Bench-hard son altas.
- Aviso de seguridad del 29 de noviembre de 2026: el tokenizador de las versiones v2.6.1 y v2.7 eliminaba el texto dentro de algunas secuencias de escape ANSI (OSC, por ejemplo títulos de ventana de terminal), de modo que una instrucción oculta ahí no era vista por el clasificador mientras un LLM que lee el texto en bruto sí la vería. La versión v2.7.1 corrige el tokenizador (los pesos no cambian); si se fijó una revisión afectada, hay que actualizar los ficheros del tokenizador.
- La ventana de 8k tokens obliga a usar ventanas solapadas para documentos más largos; una agregación por máximo puede aumentar la tasa de falsos positivos en textos muy largos.
- El rendimiento depende del umbral elegido; la model card no fija un umbral recomendado más allá del 0,5 usado en los ejemplos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los conjuntos de datos de entrenamiento si se redistribuye el modelo con fines de auditoría.
- No se han publicado evaluaciones independientes de robustez frente a ataques adaptativos que conozcan el clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/prompt-injection-guard
- Variante base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Variante large: https://huggingface.co/Horizon-Labs/prompt-injection-guard-large
- Código fuente (datos, entrenamiento, evaluación): https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo de referencia con convención de etiquetas compatible: https://huggingface.co/protectai/deberta-v3-base-prompt-injection-v2
