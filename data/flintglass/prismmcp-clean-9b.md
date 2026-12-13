# flintglass/PrismMCP-Clean-9B

## Resumen

PrismMCP-Clean-9B es un ajuste fino de Qwen/Qwen3.5-9B desarrollado por Flintglass Labs, especializado en la orquestación de servidores Model Context Protocol (MCP) en escenarios multi-turno. El modelo parte de los 8.953.803.264 parámetros del modelo base y se entrena mediante un LoRA de rango 64 aplicado a todas las capas lineales, fusionado posteriormente a BF16 limpio. Su propósito es mejorar la capacidad de un modelo de 9B para encadenar llamadas a herramientas, recuperarse de errores, despachar herramientas en paralelo y sintetizar JSON estructurado dentro de conversaciones agénticas.

La relevancia del modelo reside en su estrategia de procedencia de datos: se entrena exclusivamente con el corpus sintético flintglass/PrismMCP-Agent-Corpus (2.392 trayectorias MCP multi-turno) bajo licencia Apache-2.0, sin datos de terceros como Salesforce xLAM ni material con licencias no comerciales. Esto lo convierte en una opción atractiva para entornos de producción donde la trazabilidad de la licencia de los datos de entrenamiento es un requisito.

El modelo declara un incremento de 10,40 puntos porcentuales en la tasa de éxito multi-turno frente al base (57,69% frente a 47,29% sobre 1.144 pasos de test), con una reducción del 25,9% en tokens generados. Está disponible en safetensors BF16 y en cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) en un repositorio separado, lo que facilita su despliegue en entornos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-9B); ajuste LoRA r=64 all-linear fusionado a BF16 |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M, Q5_K_M, Q8_0 en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF disponible en flintglass/PrismMCP-Clean-9B-GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen/Qwen3.5-9B. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 64 en todas las capas lineales, que posteriormente se fusionó a pesos BF16 limpios. El entrenamiento se realizó exclusivamente sobre el split de entrenamiento de flintglass/PrismMCP-Agent-Corpus, compuesto por 2.392 trayectorias MCP multi-turno que cubren cadenas de herramientas multi-paso, recuperación de errores y reintentos, despacho paralelo de herramientas, síntesis de JSON estructurado y abstención o solicitud de aclaración. No se emplearon datasets de terceros ni datos con licencias restrictivas.

La selección del checkpoint se hizo estrictamente sobre el split de validación (512 pasos), eligiendo la época 3 con una tasa de acierto de validación del 50,00%. La evaluación compara base y modelo ajustado con decodificación greedy idéntica (temperature=0.0, max_tokens=384, enable_thinking=False) y verificación determinista mediante verify_tool_calls(). No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Orquestación multi-turno de servidores MCP con cadenas de herramientas de varios pasos.
- Function calling y tool use estructurado, con síntesis de JSON conforme a esquemas.
- Despacho paralelo de múltiples herramientas en un mismo turno.
- Recuperación de errores y reintentos ante fallos de llamadas a herramientas.
- Abstención y solicitud de aclaración cuando la petición es ambigua o falta información.
- Generación de texto conversacional en inglés.
- Modo de pensamiento desactivable (enable_thinking=False en la evaluación), según la model card.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.

## Casos de uso

- Orquestación de agentes MCP en producción: el modelo puede gestionar conversaciones multi-turno donde encadena llamadas a distintos servidores MCP, manteniendo el estado de la tarea y verificando resultados intermedios antes de continuar.
- Integración en asistentes de desarrollo: con soporte de function calling y síntesis de JSON, puede invocar herramientas de CI/CD, consultar repositorios o lanzar pipelines desde una interfaz conversacional.
- Automatización de atención al cliente con herramientas: el modelo puede decidir cuándo consultar un CRM, un sistema de tickets o una base de conocimiento, y abstenerse de responder cuando falta información, gracias a su capacidad de aclaración (97,71% en abstention_clarification).
- Despacho paralelo de consultas: en escenarios donde se requieren varios datos independientes (por ejemplo, precios, stock y envío), el modelo puede emitir llamadas paralelas, lo que reduce la latencia total de la interacción.
- Recuperación ante fallos de herramientas: en pipelines donde las APIs pueden devolver errores transitorios, el modelo está entrenado para reintentar o reformular la llamada (55,06% en error_recovery_retry frente al 43,07% del base).
- Despliegue en borde: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en hardware con recursos limitados, manteniendo el comportamiento agéntico para asistentes locales.
- Generación de payloads JSON para integraciones: la mejora de 14,56 puntos en structured_json_synthesis lo hace adecuado para tareas donde la salida debe validar contra un esquema estricto.

## Benchmarks y rendimiento

Evaluación sobre el split de test de PrismMCP-Agent (469 trayectorias, 1.144 pasos multi-turno), decodificación greedy idéntica (temperature=0.0, max_tokens=384, enable_thinking=False):

| Modelo | Modo de evaluación | Aciertos / Total | Tasa de acierto | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.5-9B (base) | Greedy idéntico (max=384) | 541 / 1144 | 47,29% | 97,3 |
| flintglass/PrismMCP-Clean-9B | Greedy idéntico (max=384) | 660 / 1144 | 57,69% | 72,1 |
| Delta frente al base | — | +119 | +10,40 pts | -25,2 (-25,9%) |

Desglose por habilidad MCP (n = 1.144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean-9B | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 89,31% | 97,71% | +8,40 pts |
| error_recovery_retry | 267 | 43,07% | 55,06% | +11,99 pts |
| multi_step_tool_chain | 333 | 52,25% | 60,36% | +8,11 pts |
| parallel_tool_dispatch | 152 | 36,18% | 43,42% | +7,24 pts |
| structured_json_synthesis | 261 | 30,65% | 45,21% | +14,56 pts |

Referencias más grandes sin ajustar, evaluadas con la misma función verify_tool_calls() sobre n = 1.144:

| Modelo de referencia | Tasa de acierto | Tokens medios |
|---|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 50,35% (576/1144) | 94,3 |
| Qwen/Qwen3.8-27B (base) | 46,07% (527/1144) | 102,1 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,9 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para inferencia cómoda.
- VRAM estimada en GGUF Q8_0: en torno a 9,5-10 GB; Q5_K_M: en torno a 6,5-7 GB; Q4_K_M: en torno a 5,5-6 GB (estimaciones a partir del tamaño de parámetros, no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de alto throughput; RTX 4090 (24 GB) para BF16 en una sola tarjeta; RTX 3090/4080 para cuantizaciones GGUF.
- Compatibilidad con GPU de consumo: sí, especialmente con cuantizaciones GGUF Q4_K_M y Q5_K_M en tarjetas de 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors BF16 en servidor; el formato GGUF está publicado en repositorio separado.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismMCP-Clean-9B | ~8,95B | No disponible | MCP multi-turno, tool use | Apache-2.0 | Safetensors + GGUF |
| Qwen/Qwen3.5-9B (base) | ~8,95B | No disponible | Propósito general | Apache-2.0 | Safetensors |
| Qwen/Qwen3.6-35B-A3B | ~35B totales (MoE, A3B activos) | No disponible | Propósito general | No disponible | No disponible |
| Qwen/Qwen3.8-27B | ~27B | No disponible | Propósito general | No disponible | No disponible |

Frente al base, PrismMCP-Clean-9B mejora 10,40 puntos en la tarea específica de MCP multi-turno con menos tokens generados. Frente a los modelos de referencia más grandes sin ajustar (Qwen3.6-35B-A3B y Qwen3.8-27B), el modelo ajustado de 9B supera sus tasas de acierto en este benchmark concreto (57,69% frente a 50,35% y 46,07%), lo que sugiere que el ajuste específico compensa la diferencia de tamaño en esta tarea. No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para comparar en otras dimensiones.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El corpus de entrenamiento es 100% sintético y comparte la misma pipeline de generación que el test, por lo que los resultados pueden no transferirse íntegramente a distribuciones reales de herramientas MCP.
- La tasa de acierto absoluta en test es del 57,69%, lo que implica que aproximadamente 4 de cada 10 pasos multi-turno fallan; no es adecuado para flujos críticos sin supervisión o validación externa.
- Riesgo de alucinación en la generación de argumentos de herramientas y payloads JSON, especialmente fuera de los esquemas vistos en entrenamiento.
- La longitud de contexto no está documentada en la información disponible; no se debe asumir la ventana del modelo base sin verificación.
- Aunque la licencia es Apache-2.0, el uso comercial debe validar que el modelo base Qwen/Qwen3.5-9B mantiene esa misma licencia en la versión utilizada.
- El modelo no reporta métricas de sesgo; al ser un ajuste sobre un base general, puede heredar sesgos de Qwen3.5-9B.
- El modo thinking está desactivado en la evaluación; su comportamiento con enable_thinking=True no está caracterizado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismMCP-Clean-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Referencia Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
