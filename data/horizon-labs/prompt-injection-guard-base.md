# Horizon-Labs/prompt-injection-guard-base

## Resumen

Prompt Injection Guard (base) es un clasificador de texto multilingue de 308 millones de parametros desarrollado por Horizon-Labs que detecta intentos de inyeccion de prompts y jailbreak, tanto en mensajes directos del usuario como en contenido no confiable que lee un agente de IA: correos, paginas web, documentos, fragmentos de RAG y salidas de herramientas o API. Esta construido sobre el backbone jhu-clsp/mmBERT-base, un transformer encoder de la familia ModernBERT, y se distribuye con licencia Apache-2.0 sin acceso restringido.

Su relevancia actual radica en que aborda la inyeccion indirecta, el vector de ataque mas expuesto en arquitecturas agenticas: el modelo se entreno con documentos realistas (45 tipos) en los que se insertaron instrucciones maliciosas junto a sus contrapartidas limpias, de modo que aprende a detectar instrucciones dirigidas al modelo y no simples palabras amenazantes. Reporta una tasa baja de falsos positivos en textos benignos de apariencia sospechosa: 97,3 % en NotInject y 99,4 % en OR-Bench-hard, y solo el 1,2 % de lineas de estado de herramientas marcadas frente al 47,0 % de la version v2.2.

El modelo cubre 20 idiomas, admite entradas de hasta 8k tokens con una funcion de ventana deslizante para documentos mas largos y se puede ejecutar en PyTorch, ONNX (fp32 e int8) y transformers.js, ademas de integrarse como escaner en LLM Guard con las etiquetas SAFE/INJECTION compatibles con protectai/deberta-v3-base-prompt-injection-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT, clasificacion de secuencias) |
| Parametros totales | 307.531.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana de entrenamiento/inferencia; soporta documentos mayores mediante ventanas solapadas) |
| Tipos de cuantizacion | ONNX int8 (embeddings cuantizados, ~mitad de tamano, mismas decisiones que fp32 segun el autor); ONNX fp32; pesos PyTorch/safetensors |
| Idiomas soportados | 20: en, de, fr, es, pt, it, nl, pl, ru, uk, tr, ar, hi, zh, ja, ko, vi, id, th (etiqueta "multilingual") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx, onnx/model_quantized.onnx), compatible con transformers.js |
| Tarea (pipeline) | text-classification (etiquetas SAFE=0, INJECTION=1) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 12,6 GB |
| Descargas / likes | 7.853 / 21 |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en un encoder Bidirectional ModernBERT multilingue (mmBERT-base de JHU CLSP) con 307,5 millones de parametros y una cabeza de clasificacion binaria. La ventana de contexto es de 8k tokens, y para documentos mas largos el autor recomienda una funcion de inferencia con ventanas solapadas (window=2048, stride=512) que toma el maximo de probabilidad de inyeccion sobre todas las ventanas.

El entrenamiento combino datos de inyeccion directa y de inyeccion indirecta en documentos realistas (45 tipos de documento con inyecciones plantadas y sus equivalentes limpios), junto a datos benignos de fineweb-edu y fineweb-2, conversaciones de oasst2 y aya_dataset y conjuntos especificos de seguridad: neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, microsoft/llmail-inject-challenge, hendzh/PromptShield, TrustAIRLab/in-the-wild-jailbreak-prompts, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, 3nesdeniz/agentic-prompt-injection-5k, rgeada/tool-response-injections y JailbreakV-28K/JailBreakV-28k. Los datos sinteticos de entrenamiento abarcan 30 idiomas.

No se han detallado en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion binaria de texto en SAFE / INJECTION orientada a deteccion de inyeccion de prompts y jailbreak.
- Deteccion de inyeccion directa en mensajes de usuario y de inyeccion indirecta en correos, paginas web, documentos, chunks de RAG y respuestas de herramientas o API.
- Deteccion de instrucciones ocultas en contenido, incluidas secuencias de escape ANSI (corregido en el tokenizador v2.2.2; v2.3 incluye la correccion).
- Entrada multilingue en 20 idiomas con datos sinteticos en 30 lenguas.
- Procesamiento de entradas largas (8k tokens) y de documentos arbitrariamente largos mediante ventanas solapadas.
- Integracion como guardrail mediante la API de LLM Guard (`PromptInjection` con MatchType.FULL) y compatibilidad de etiquetas con protectai/deberta-v3-base-prompt-injection-v2.
- Ejecucion multiplataforma: PyTorch, ONNX, transformers.js y text-embeddings-inference (endpoints compatibles).
- No genera texto ni razonamiento; es un clasificador puro que actua como filtro previo o posterior.

## Casos de uso

- **Defensa de agentes que leen contenido externo**: antes de que un agente procese un correo, una pagina web o un documento, se pasa el texto por el clasificador; si la probabilidad de inyeccion supera el umbral, se bloquea o se aísla el contenido, mitigando ataques de prompt injection indirecta.
- **Proteccion de pipelines de RAG**: cada chunk recuperado de la base vectorial se analiza antes de incorporarlo al contexto del LLM, evitando que documentos contaminados introduzcan instrucciones maliciosas en la generacion.
- **Validacion de salidas de herramientas y API**: el modelo puede inspeccionar respuestas de herramientas (tool calling) antes de devolverlas al razonador, un escenario para el que fue entrenado con el dataset rgeada/tool-response-injections.
- **Escaneo de mensajes de usuario en chatbots de atencion al cliente**: se filtra el mensaje entrante con LLM Guard y MatchType.FULL para rechazar jailbreak o extraccion de system prompt sin bloquear consultas beneficas parecidas, gracias a su tasa de falsos positivos de 1,2 % en lineas de estado de herramientas.
- **Guardrail de entrada y salida en produccion**: se integra como pre-guard de la peticion del cliente y post-guard de las respuestas intermedias en una arquitectura multiagente, ejecutandose en ONNX int8 para reducir coste y latencia.
- **Ejecucion en el navegador**: mediante transformers.js y la demo publica de Spaces, se puede desplegar un filtro de inyeccion en aplicaciones web cliente sin servidor dedicado, util para chats con datos sensibles que no deben salir del dispositivo.
- **Moderacion en plataformas multilingues**: valida solicitudes en 20 idiomas (incluidos arabe, hindi, chino, japones y coreano) en comunidades de usuarios, reduciendo la dependencia de listas de palabras clave por idioma.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Benchmark | Metricas relevantes |
|---|---|
| NotInject | 97,3 % (tasa de falsos positivos baja en textos benignos de apariencia sospechosa) |
| OR-Bench-hard | 99,4 % |
| Lineas de estado de herramientas (held-out) | 1,2 % marcadas frente a 47,0 % en v2.2 |

No constan resultados publicados de MMLU, HumanEval o GSM8K por tratarse de un clasificador. No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM para fp32**: aproximadamente 1,3 GB para 307,5 millones de parametros (2 bytes por parametro fp16/bf16 serian ~0,6 GB; fp32 ~1,2 GB).
- **VRAM para ONNX int8**: alrededor de 0,4-0,5 GB con embeddings cuantizados (mitad de tamano que fp32, segun el autor).
- **GPU recomendadas**: inferencia ligera en cualquier GPU consumer (RTX 3060, 4070, 4090) sobradamente; para produccion a gran escala, A100, H100 o L4 son mas que suficientes y permiten alto batching.
- **CPU**: el modelo cabe en CPU moderna con ONNX int8 y ofrece latencias de decenas de milisegundos por peticion, adecuado para guardrails de baja tasa.
- **Consumo en consumer GPU**: si, cabe en cualquier GPU con 4 GB o mas, incluidas GPUs integradas via ONNX/transformers.js.
- **Opciones de despliegue**: transformers (PyTorch), ONNX Runtime, ONNX quantized, transformers.js, text-embeddings-inference, LLM Guard (llm-guard 0.3.16 comprobado por el autor).
- **Latencia y throughput estimados**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Horizon-Labs/prompt-injection-guard-base | 307,5 M | 8k | 20 | apache-2.0 | Enfocado en inyeccion directa e indirecta en agentes; bajo FPR declarado (97,3 % NotInject) |
| protectai/deberta-v3-base-prompt-injection-v2 | No disponible en la informacion | 512 | en (principalmente) | apache-2.0 | Misma convencion SAFE/INJECTION; el modelo de Horizon es un reemplazo directo |
| Horizon-Labs/prompt-injection-guard-small | No disponible (escala inferior) | No disponible | 20 | apache-2.0 | Version pequena del mismo proyecto |
| Horizon-Labs/prompt-injection-guard-large | No disponible (escala superior) | No disponible | 20 | apache-2.0 | Version grande del mismo proyecto |

## Limitaciones y advertencias

- **Tokenizador vulnerable en versiones antiguas**: la revision v2.2.1 eliminaba el texto dentro de algunas secuencias ANSI (OSC, como titulos de ventana) y no detectaba instrucciones ocultas alli; v2.2.2 corrige el tokenizador y v2.3 incluye la correccion. Si se fijo una revision afectada, hay que actualizar los archivos del tokenizador.
- **Bug de tokenizers**: con `tokenizers` 0.23.1 o 0.23.2, la funcion `injection_score` original no puntuaba la mayor parte de un texto de mas de 2.048 tokens sin avisar (issue tokenizers#2091); las versiones 0.22.2 y 0.23.3 son correctas y la funcion de la model card ya divide en ventanas.
- **No sustituye a un filtro de contenido general**: el modelo solo detecta inyeccion/jailbreak; no identifica otros problemas como toxicidad, PII o contenido inapropiado.
- **Riesgo de falsos positivos y negativos**: aunque el FPR reportado es bajo en los conjuntos evaluados, un umbral fijo de 0,5 puede rechazar entradas legitimas o dejar pasar ataques novedosos; conviene calibrar el umbral por aplicacion.
- **Alucinacion del clasificador**: puede declarar INJECTION en textos benignos que hablan sobre inyeccion (documentacion tecnica, tests de seguridad) o no detectar ataques de codificacion/obfuscacion avanzada no vistas en entrenamiento.
- **Cobertura idiomatica**: los datos sinteticos cubren 30 idiomas pero los idiomas declarados son 20; el rendimiento en idiomas fuera de esa lista es desconocido.
- **Contexto maximo**: 8k tokens en una sola ventana; documentos mas largos requieren el esquema de ventanas solapadas del autor y su latencia crece linealmente con la longitud.
- **Licencia**: Apache-2.0 permite uso comercial, pero no se ofrece garantia de seguridad absoluta frente a ataques adversarios; debe combinarse con otras defensas (aislamiento de herramientas, permisos minimos, revision de salidas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Demo en Spaces: https://huggingface.co/spaces/Horizon-Labs/prompt-injection-guard
- Variante small: https://huggingface.co/Horizon-Labs/prompt-injection-guard-small
- Variante large: https://huggingface.co/Horizon-Labs/prompt-injection-guard-large
- Codigo fuente, datos y evaluacion: https://github.com/horizon-ai-labs/agent-io-guards
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Issue relacionado con el bug de tokenizers: https://github.com/huggingface/tokenizers/issues/2091
