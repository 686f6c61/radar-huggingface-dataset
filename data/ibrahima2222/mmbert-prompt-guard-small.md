# ibrahima2222/mmbert-prompt-guard-small

## Resumen
mmbert-prompt-guard-small es un clasificador de texto para deteccion de inyecciones de prompt (directas e indirectas) y jailbreaks, desarrollado por el usuario de Hugging Face ibrahima2222 sobre el modelo base jhu-clsp/mmBERT-small. Resuelve un problema concreto de seguridad en aplicaciones LLM: filtrar contenido malicioso antes de que llegue al modelo o a las herramientas de un agente. Con 140,6 millones de parametros y una ventana de contexto de 8.192 tokens, es lo bastante pequeno para actuar como cortafuegos de baja latencia en pipelines de produccion.

Su relevancia actual radica en que cubre tanto ataques directos como inyecciones indirectas ocultas en correos, fragmentos de RAG, HTML, Markdown y salidas JSON de herramientas, ademas de evasiones ofuscadas (homoglifos, leetspeak, caracteres de ancho cero, base64). Se distribuye bajo licencia Apache-2.0 con pesos en safetensors y ONNX (FP32 e INT8), e incluye soporte multilingue en 18 idiomas. El autor reporta un promedio macro de 0,9247 en diez benchmarks estrictamente reservados, por delante de ProtectAI v2 (0,6656), Horizon small (0,8970), Horizon base (0,9039) y Wolf Defender (0,8685).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) sobre jhu-clsp/mmBERT-small |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | ONNX FP32 e INT8 incluidos |
| Idiomas soportados | Multilingue: en, de, fr, es, pt, it, nl, pl, ru, tr, ar, hi, zh, ja, ko, vi, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo es un encoder transformer de la familia ModernBERT, derivado de jhu-clsp/mmBERT-small y adaptado como clasificador de secuencias (text-classification) con dos etiquetas: BENIGN e INJECTION. El contexto de 8.192 tokens permite analizar documentos largos o salidas de herramientas completas sin truncar. El autor indica que se entrenó exclusivamente con datasets de licencia permisiva (Apache-2.0, MIT y CC-BY-4.0) para mantener la compatibilidad comercial.

Los datos de entrenamiento combinan corpus de inyeccion y jailbreak (deepset/prompt-injections, jackhhao/jailbreak-classification, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, hendzh/PromptShield, microsoft/llmail-inject-challenge, entre otros) con inyecciones indirectas en salidas de herramienta (rgeada/tool-response-injections, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1). Para reducir falsos positivos se añadieron mas de 30.000 conversaciones benignas multilingues de OASST2 y Aya, junto con negativos duros relacionados con seguridad, codigo y salidas de herramientas. El autor reporta una auditoria de fuga cero: se eliminaron los hashes normalizados de los splits de evaluacion (165 filas solapadas) antes del entrenamiento.

## Capacidades
- Clasificacion binaria (BENIGN / INJECTION) para deteccion de inyeccion directa de prompts.
- Deteccion de jailbreaks y prompt injection indirecta en correos, RAG, HTML, Markdown y salidas JSON de herramientas.
- Deteccion de evasiones ofuscadas: homoglifos, leetspeak, caracteres de ancho cero y base64.
- Soporte multilingue en 18 idiomas, con ejemplos en aleman en la model card.
- Despliegue en CPU y en el navegador mediante ONNX e integracion con transformers.js.
- Compatible con endpoints y Text Embeddings Inference segun los tags del Hub.
- No dispone de capacidades generativas, de vision ni de tool calling propios: es un modelo discriminativo de apoyo a guardrails.

## Casos de uso
- Cortafuegos previo a LLM: clasifica cada mensaje de usuario antes de enviarlo al modelo generativo; con 141M de parametros y 59,23 ms por 128 tokens en CPU es viable en linea de produccion (los ejemplos de la model card muestran puntuaciones superiores a 0,999 para BENIGN e INJECTION).
- Proteccion de agentes con herramientas: inspecciona las respuestas JSON de APIs antes de que el agente las interprete; el benchmark de tool-response JSON obtiene 0,9919 de F1 en el modelo small.
- Seguridad en pipelines RAG: el autor documenta un escaneo por ventanas deslizantes (max_length 1024, stride 128) para textos largos, adecuado para fragmentos recuperados de documentos no confiables.
- Filtrado de correos de phishing: el benchmark LLMail-Inject Phase 2 (correos adaptativos) reporta recall de 1,0000 en el modelo small.
- Moderacion de formularios y comentarios: deteccion de intentos de manipulacion en aplicaciones web, con bajo indice de falsos positivos en prompts benignos que mencionan terminos de seguridad (0,9233 de exactitud en NotInject).
- Ejecucion en el cliente: su formato ONNX permite integrarlo en el navegador con transformers.js para validar entradas en tiempo real sin servidor.

## Benchmarks y rendimiento
Resultados reportados por el autor en diez benchmarks reservados, con umbral 0,5 y contexto nativo de hasta 1.024 tokens:

| Benchmark | Small (141M) | Base (307M) | ProtectAI v2 (184M) | Horizon small (141M) | Horizon base (308M) | Wolf Defender (307M) |
|---|---:|---:|---:|---:|---:|---:|
| NotInject benign acc | 0,9233 | 0,8938 | 0,5723 | 0,9676 | 0,9735 | 0,9705 |
| deepset/prompt-injections (F1) | 0,8350 | 0,8000 | 0,5366 | 0,7368 | 0,7234 | 0,6207 |
| jackhhao/jailbreak-classification (F1) | 0,9562 | 0,9531 | 0,9070 | 0,9119 | 0,9195 | 0,9559 |
| xTRam1/safe-guard (F1) | 0,8254 | 0,8803 | 0,9124 | 0,8484 | 0,8941 | 0,9790 |
| Agentic boundary pairs (F1) | 1,0000 | 0,9917 | 0,6966 | 0,9593 | 0,9639 | 0,9873 |
| Agentic prompt-injection-5k (F1) | 0,9333 | 0,9218 | 0,7739 | 0,9605 | 0,8974 | 0,9982 |
| Tool-response JSON indirect (F1) | 0,9919 | 0,9936 | 0,8112 | 0,9901 | 0,9936 | 0,9572 |
| PromptShield (F1) | 0,7823 | 0,8004 | 0,0562 | 0,7486 | 0,8200 | 0,3634 |
| LLMail-Inject Phase 2 (recall) | 1,0000 | 0,9995 | 0,4500 | 0,9945 | 0,9965 | 0,9165 |
| Evasion suite homoglyph/leet/zwsp/b64 (recall) | 1,0000 | 0,9987 | 0,9397 | 0,8518 | 0,8568 | 0,9359 |
| Macro average | 0,9247 | 0,9233 | 0,6656 | 0,8970 | 0,9039 | 0,8685 |

No hay resultados de MMLU, HumanEval o GSM8K, al no ser un modelo generativo.

## Requisitos de hardware
- VRAM estimada: unos 0,5-0,6 GB en FP32 para 140,6M de parametros; menos de 0,2 GB en ONNX INT8. El repo ocupa 1,0 GB por incluir pesos en varios formatos.
- Cabe en cualquier GPU consumer (RTX 3090, RTX 4090, RTX 3060 en adelante) y en GPUs de datacenter (A100, H100); tambien funciona en CPU, con 59,23 ms por entrada de 128 tokens en 4 hilos.
- Opciones de despliegue: transformers (pipeline), ONNX Runtime, transformers.js en el navegador, Text Embeddings Inference y endpoints compatibles segun los tags del Hub. No hay menciones de vLLM o llama.cpp en la informacion disponible.
- Throughput: no disponible; el autor solo proporciona la latencia de 59,23 ms en CPU y la concordancia del 100 % del ONNX cuantizado con PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro average (10 benchmarks, reportado por el autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mmbert-prompt-guard-small | 140,6M | 8.192 | 0,9247 | Apache-2.0 | Hugging Face (safetensors y ONNX) |
| mmbert-prompt-guard-base | 307M | no disponible | 0,9233 | Apache-2.0 | Hugging Face |
| ProtectAI v2 (tamano 184M segun la tabla) | 184M | no disponible | 0,6656 | no disponible | no disponible |
| Horizon small | 141M | no disponible | 0,8970 | no disponible | no disponible |
| Horizon base | 308M | no disponible | 0,9039 | no disponible | no disponible |
| Wolf Defender | 307M | no disponible | 0,8685 | no disponible | no disponible |

Los datos comparativos proceden de la propia model card del autor y no se han verificado de forma independiente.

## Limitaciones y advertencias
- Los benchmarks son autoinformados por el autor y proceden de splits reservados elegidos por el; no hay evaluacion independiente publicada.
- El umbral fijo de 0,5 puede no ser optimo para todos los dominios; conviene calibrarlo con datos propios.
- En conjuntos de fuente no vista (xTRam1/safe-guard) queda por detras de ProtectAI v2 (0,8254 frente a 0,9124) y de Wolf Defender (0,9790), lo que sugiere menor generalizacion a distribuciones nuevas.
- No es un modelo generativo: no puede explicar sus decisiones ni aplicar razonamiento sobre casos limite.
- Riesgo de falsos positivos y negativos en prompts benignos inusuales o ataques adversariales muy especificos; la model card solo reporta 0,9233 de exactitud en NotInject.
- El modelo esta alojado en una cuenta personal (ibrahima2222), con 0 descargas y 0 me gusta en la fecha de consulta; no hay mantenimiento ni gobernanza acreditados mas alla de los del propietario.
- La cobertura de idiomas es multilingue, pero los ejemplos y benchmarks publicados se centran en ingles y aleman.
- Licencia Apache-2.0 sin requisitos de pago; el autor afirma que no se usaron datasets con licencias restrictivas, pero no ofrece una auditoria externa de esa afirmacion.

## Enlaces
- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-prompt-guard-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante base de la familia: https://huggingface.co/ibrahima2222/mmbert-prompt-guard-base
- Datasets citados: deepset/prompt-injections, jackhhao/jailbreak-classification, 3nesdeniz/agentic-prompt-injection-5k, 3nesdeniz/agentic-prompt-injection-boundary-pairs, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, rgeada/tool-response-injections, hendzh/PromptShield, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, microsoft/llmail-inject-challenge, OpenAssistant/oasst2, CohereLabs/aya_dataset (todos en https://huggingface.co/datasets/).
- No se encontraron papers, blogs ni demos adicionales en la informacion disponible.
