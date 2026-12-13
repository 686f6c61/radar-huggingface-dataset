# flintglass/PrismMCP-Clean-4B

## Resumen

PrismMCP-Clean-4B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B desarrollado por Flintglass Labs, especializado en la orquestación de servidores Model Context Protocol (MCP) en conversaciones multi-turno. El modelo parte de una base densa de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y se ha entrenado exclusivamente con el corpus sintético PrismMCP-Agent-Corpus, compuesto por 2.392 trayectorias multi-turno que cubren cadenas de herramientas, recuperación de errores, despacho paralelo de herramientas, síntesis de JSON estructurado y abstención/clarificación.

La relevancia de este modelo radica en su enfoque en la fiabilidad de las llamadas a herramientas (tool calling) en entornos de agentes. Según la model card, el ajuste mejora la tasa de acierto en pasos MCP multi-turno del 45,10% (base) al 56,99%, con una reducción del 28,4% en tokens generados, lo que lo hace atractivo para despliegues en el borde (edge) y entornos con restricciones de latencia y coste.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y cuantizaciones GGUF disponibles en un repositorio separado. Está orientado exclusivamente al idioma inglés y su pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos originales), GGUF Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parámetros. El ajuste se realizó mediante LoRA con rango r=64 aplicado a todas las capas lineales, cuyos adaptadores se fusionaron (merged) en pesos BF16 limpios. El entrenamiento utilizó exclusivamente el dataset flintglass/PrismMCP-Agent-Corpus, de origen 100% sintético y licencia Apache-2.0, sin datos de terceros como Salesforce xLAM ni datos con licencias no comerciales.

El corpus de entrenamiento contiene 2.392 trayectorias multi-turno de MCP que cubren cadenas de herramientas multi-paso, recuperación de errores y reintentos, despacho paralelo de herramientas, síntesis de JSON estructurado y abstención/clarificación. La selección del mejor checkpoint (época 3) se realizó estrictamente sobre el conjunto de validación (512 pasos, tasa de acierto del 49,02%). No se menciona el uso de RLHF o DPO en la información disponible; el ajuste parece ser exclusivamente supervisado (SFT) sobre trayectorias sintéticas.

## Capacidades

- Generación de texto conversacional multi-turno orientada a la orquestación de herramientas.
- Llamadas a funciones (function calling) y uso de herramientas en el marco del Model Context Protocol (MCP).
- Cadenas de herramientas multi-paso (multi-step tool chains) con planificación secuencial.
- Despacho paralelo de herramientas (parallel tool dispatch).
- Recuperación de errores y reintentos (error recovery and retry) ante fallos en llamadas a herramientas.
- Síntesis de JSON estructurado para respuestas y argumentos de herramientas.
- Abstención y clarificación: capacidad de pedir aclaración o abstenerse cuando la información es insuficiente.
- Modo de razonamiento desactivable (enable_thinking=False en las evaluaciones), con etiquetas think según la model card.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se mencionan capacidades de visión, audio ni otros modos.

## Casos de uso

- Orquestación de agentes MCP en producción: el modelo puede gestionar conversaciones multi-turno donde debe decidir qué herramienta invocar, en qué orden y con qué argumentos JSON, integrándose en un servidor MCP que exponga APIs o servicios. Su especialización en cadenas multi-paso lo hace adecuado para flujos de trabajo con dependencias entre herramientas.
- Automatización de atención al cliente con herramientas: puede gestionar diálogos donde el agente necesita consultar bases de datos, crear tickets o escalar casos, usando el despacho paralelo de herramientas para reducir latencia en consultas independientes.
- Pipelines de CI/CD con agentes: su capacidad de síntesis de JSON estructurado y recuperación de errores permite integrarlo en flujos donde el agente debe invocar comandos, interpretar fallos y reintentar con parámetros corregidos.
- Asistentes de borde (edge AI): con ~4,2 B de parámetros y cuantizaciones GGUF Q4_K_M/Q5_K_M/Q8_0, puede desplegarse en hardware con recursos limitados para tareas de agente local sin depender de la nube.
- Sistemas de consulta con abstención: su alta tasa en abstención/clarificación (96,95% en el conjunto de test) lo hace útil en escenarios donde es preferible pedir aclaración antes que alucinar una llamada a herramienta incorrecta.
- Enrutamiento y despacho de herramientas en asistentes de código: puede seleccionar y paralelizar llamadas a herramientas de análisis, ejecución de tests o búsqueda en repositorios, con salida JSON verificable mediante validadores deterministas.
- Prototipado de agentes con presupuesto de tokens ajustado: la reducción del 28,4% en tokens medios generados (de 101,3 a 72,5) frente a la base permite reducir costes en despliegues de alto volumen.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test PrismMCP-Agent (n = 1.144 pasos multi-turno MCP en 469 trayectorias), con decodificación greedy idéntica (temperature=0.0, max_tokens=384, enable_thinking=False):

| Modelo | Modo de evaluacion | Aciertos / Total | Tasa de acierto | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | Greedy identico (max=384) | 516 / 1144 | 45,10% | 101,3 |
| flintglass/PrismMCP-Clean-4B | Greedy identico (max=384) | 652 / 1144 | 56,99% | 72,5 |
| Delta vs base identica | — | +136 | +11,89 pts | -28,8 (-28,4%) |

Desglose por habilidad MCP (n = 1.144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean-4B | Delta |
|---|---:|---:|---:|---:|
| abstention_clarification | 131 | 85,50% | 96,95% | +11,45 pts |
| error_recovery_retry | 267 | 43,45% | 54,68% | +11,23 pts |
| multi_step_tool_chain | 333 | 49,25% | 57,66% | +8,41 pts |
| parallel_tool_dispatch | 152 | 36,18% | 42,11% | +5,93 pts |
| structured_json_synthesis | 261 | 26,44% | 47,13% | +20,69 pts |

Referencias más grandes sin ajustar (misma verificación verify_tool_calls() sobre n = 1.144):

| Modelo de referencia | Tasa de acierto | Tokens medios |
|---|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 50,35% (576/1144) | 94,3 |
| Qwen/Qwen3.8-27B (base) | 46,07% (527/1144) | 102,1 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos (4,2 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 10-12 GB para contexto moderado.
- VRAM estimada con cuantización GGUF: Q8_0 ~4,5 GB; Q5_K_M ~3 GB; Q4_K_M ~2,5 GB (estimaciones según el tamaño de parámetros; no publicadas en la model card).
- GPU recomendadas: A100, H100 o L40S para despliegues de producción en BF16; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16 o GGUF.
- Cabe en GPU de consumo: sí, especialmente con cuantizaciones GGUF Q4_K_M/Q5_K_M en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en BF16; el repo GGUF está disponible en flintglass/PrismMCP-Clean-4B-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MCP (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismMCP-Clean-4B | ~4,2 B | No disponible | 56,99% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4,2 B | No disponible | 45,10% | Apache-2.0 (según base) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | ~35 B (MoE) | No disponible | 50,35% | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27 B | No disponible | 46,07% | No disponible | Hugging Face |

La comparativa se limita a los datos publicados en la model card; no se dispone de información sobre otros modelos especializados en MCP con los que contrastar.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El conjunto de evaluación es sintético y comparte el mismo pipeline de generación que el de entrenamiento, aunque sea disjunto; los resultados pueden no generalizar a tráfico real de MCP.
- La tasa de acierto global en test es del 56,99%, lo que implica que aproximadamente 4 de cada 10 pasos multi-turno fallan; no es adecuado para flujos críticos sin validación determinista y reintentos.
- El rendimiento en despacho paralelo de herramientas es bajo (42,11%), lo que limita su uso en escenarios con alta concurrencia de llamadas.
- Riesgo de alucinación en argumentos de herramientas y en la selección de herramientas inexistentes; se recomienda validar las llamadas con un verificador como verify_tool_calls().
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse para cumplir con sus propios términos.
- No se dispone de información sobre sesgos específicos, longitud de contexto ni latencia; estos datos deben validarse en el entorno de despliegue.
- El modelo no incluye capacidades de visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismMCP-Clean-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
