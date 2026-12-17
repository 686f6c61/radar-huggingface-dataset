# flintglass/PrismProto-4B

## Resumen

PrismProto-4B es un adaptador LoRA de PEFT entrenado por flintglass sobre el modelo base Qwen/Qwen3.5-4B, especializado en la síntesis de esquemas Protocol Buffers (proto3) y contratos de API gRPC. El adaptador se entrenó mediante LoRA SFT sobre el corpus flintglass/PrismProto-Hard-Corpus (3.200 muestras de entrenamiento, 300 de validación y 500 de test ciego en dominios no vistos) y está verificado con el compilador real protoc (FileDescriptorSet), reglas de lint de Buf STANDARD/Google AIP y comprobaciones de seguridad en la evolución del wire format.

El modelo resuelve un problema muy concreto: la generación de ficheros .proto válidos sintácticamente y consistentes semánticamente (contratos RPC, estilo y compatibilidad hacia atrás en la evolución de mensajes), una tarea donde los modelos generalistas fallan con frecuencia. Con 4B parámetros en el modelo base y un adaptador de 0,4 GB, ofrece un rendimiento reported de 93,60% All-Pass@1 en el conjunto hard_test, frente al 9,60% del modelo base sin adaptar, lo que lo convierte en una alternativa ligera y desplegable en hardware consumer para pipelines de diseño de APIs.

La relevancia actual radica en que combina licencia Apache-2.0 íntegra (tanto el adaptador como el corpus), verificación automática con protoc real y una comparativa frente a modelos frontera mucho más grandes (DeepSeek-V3.2, Qwen3.8-27B, Gemma-4-31B-IT, GPT-OSS-120B) en la que el adaptador de 4B supera a todos ellos en la métrica principal All-Pass@1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) + adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptador LoRA de 0,4 GB en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF disponible en flintglass/PrismProto-4B-GGUF (llama.cpp / Ollama); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre el transformer Qwen/Qwen3.5-4B. El entrenamiento se realizó mediante LoRA SFT sobre el corpus flintglass/PrismProto-Hard-Corpus, compuesto por 3.200 muestras de entrenamiento, 300 de validación y 500 de test ciego (hard_test) en dominios de sistemas distribuidos estrictamente disjuntos respecto al entrenamiento. El checkpoint se seleccionó exclusivamente por rendimiento en validación (mejor epoch 2, con All-Pass@1 de 88,33% en validación).

La innovación técnica principal es el pipeline de verificación: tanto la generación del corpus como la evaluación utilizan un oráculo dual basado en protoc real y FileDescriptorSet, junto con reglas de lint de Buf STANDARD/Google AIP y comprobaciones de seguridad de evolución del wire format. El autor declara explícitamente que las particiones de entrenamiento y hard_test se sintetizaron con el mismo pipeline oráculo Apache-2.0 sobre dominios disjuntos. No se especifican en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de ficheros .proto (proto3) válidos sintácticamente, verificados con protoc real.
- Síntesis de contratos de API gRPC (definiciones de servicios y RPC).
- Cumplimiento de reglas de estilo Buf STANDARD y Google AIP.
- Comprobaciones de seguridad en la evolución del wire format (compatibilidad hacia atrás).
- Generación de texto y modo conversacional (pipeline text-generation).
- Especialización en dominios de sistemas distribuidos no vistos (evaluado en 500 casos hard_test).
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Diseño de APIs gRPC en pipelines de CI/CD: el adaptador genera ficheros .proto que se validan automáticamente con protoc y Buf lint antes de integrarse en el repositorio, reduciendo el ciclo de revisión manual de contratos de servicio.
- Migración y evolución de esquemas: gracias a las comprobaciones de wire safety, el modelo puede proponer cambios en mensajes proto3 que mantengan compatibilidad hacia atrás, un escenario crítico en sistemas distribuidos en producción.
- Generación de stubs y contratos para microservicios: a partir de una descripción de dominio, el modelo produce definiciones de servicio y mensajes listos para compilar con protoc, acelerando el arranque de nuevos servicios.
- Asistencia en revisiones de código de APIs: el modelo puede revisar ficheros .proto existentes y señalar incumplimientos de estilo Buf o riesgos de evolución del wire format.
- Documentación técnica de APIs: generación de contratos proto3 bien estructurados que sirven como fuente de verdad para documentación y clientes generados.
- Evaluación y benchmarking de pipelines de generación de código: el corpus hard_test y el oráculo protoc permiten medir de forma reproducible la calidad de generadores de esquemas en dominios no vistos.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 4B con versión GGUF, puede ejecutarse en GPU consumer o en Ollama para tareas de generación de proto3 en local.

## Benchmarks y rendimiento

Resultados en el conjunto hard_test (n = 500 dominios no vistos, greedy temp = 0.0), según la model card:

| Modelo | All-Pass@1 | protoc Valid | RPC Contract | Buf Style | Wire Safety | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| flintglass/PrismProto-4B (entrenado) | 93,60% | 97,40% | 95,00% | 97,20% | 95,80% | 817,9 |
| Qwen/Qwen3.5-4B (base) | 9,60% | 44,60% | 23,80% | 42,60% | 20,20% | 827,7 |
| DeepSeek-V3.2 | 86,60% | 93,80% | 88,20% | 92,60% | 93,20% | 707,4 |
| Qwen3.8-27B | 60,60% | 79,60% | 62,20% | 78,80% | 78,60% | 980,4 |
| Gemma-4-31B-IT | 54,40% | 98,40% | 54,60% | 98,00% | 98,00% | 738,9 |
| GPT-OSS-120B | 43,60% | 85,80% | 44,00% | 85,20% | 85,60% | 884,5 |
| Qwen3.6-35B-A3B | 17,80% | 76,20% | 19,00% | 71,00% | 73,80% | 1077,2 |

Nota de la model card: los baselines frontera se evaluaron zero-shot sin fine-tuning sobre este corpus, y las particiones de entrenamiento y hard_test se sintetizaron con el mismo pipeline oráculo sobre dominios disjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 4B, la huella depende de la cuantización elegida en la versión GGUF (no se detallan cuantizaciones concretas).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU consumer: previsiblemente sí, dado el tamaño de 4B y la existencia de versión GGUF para llama.cpp/Ollama, aunque no se confirman GPUs concretas.
- Opciones de despliegue: llama.cpp y Ollama mediante flintglass/PrismProto-4B-GGUF; el adaptador PEFT puede cargarse sobre Qwen/Qwen3.5-4B con la librería peft. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismProto-4B | 4B (base) + LoRA | No disponible | 93,60% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 9,60% | No disponible en la información | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 86,60% | No disponible en la información | OpenRouter |
| Qwen3.8-27B | 27B | No disponible | 60,60% | No disponible en la información | OpenRouter |
| Gemma-4-31B-IT | 31B | No disponible | 54,40% | No disponible en la información | OpenRouter |

La comparativa se limita a la tarea específica de síntesis de proto3/gRPC evaluada en el hard_test del autor; no se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo está especializado en proto3/gRPC; fuera de ese dominio su comportamiento no está caracterizado y el modelo base sin adaptar muestra un rendimiento muy bajo (9,60% All-Pass@1), por lo que no se recomienda su uso generalista.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, tanto en el adaptador como en el corpus según la model card.
- Caveat de evaluación: el autor declara que entrenamiento y hard_test se sintetizaron con el mismo pipeline oráculo sobre dominios disjuntos; los baselines frontera se evaluaron zero-shot sin fine-tuning, lo que condiciona la comparativa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-17, lo que indica un lanzamiento muy reciente sin validación externa conocida.
- No se especifican detalles de cuantizaciones GGUF concretas ni requisitos de hardware verificados.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismProto-4B
- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismProto-4B-GGUF
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/flintglass/PrismProto-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
