# flintglass/PrismMCP-Clean-35B-A3B

## Resumen

PrismMCP-Clean-35B-A3B es un modelo de lenguaje especializado en orquestación de servidores MCP (Model Context Protocol) en conversaciones multi-turno, desarrollado por Flintglass Labs. Se trata de un fine-tune del modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE (mixture of experts) con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la denominación A3B). El modelo está pensado para gestionar cadenas de llamadas a herramientas, recuperación de errores, despacho paralelo de herramientas y síntesis de JSON estructurado en entornos de agentes.

La relevancia de este modelo radica en su enfoque en la fiabilidad de las llamadas a herramientas en escenarios multi-turno, un aspecto crítico en la construcción de agentes autónomos que interactúan con servidores MCP. El entrenamiento se realizó exclusivamente con el corpus sintético PrismMCP-Agent-Corpus (100% Apache-2.0), sin datos de terceros como xLAM o datasets con licencias restrictivas. El modelo se distribuye con licencia Apache-2.0, lo que facilita su uso comercial, y está disponible en formato safetensors (BF16) además de cuantizaciones GGUF en un repositorio separado.

El modelo se publicó en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face, lo que indica que es una publicación reciente y de nicho. Su idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, base Qwen3.6 |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos completos); GGUF Q4_K_M, Q5_K_M, Q6_K en repositorio separado; LoRA en `lora/` |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, una arquitectura MoE con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones activos por token. El fine-tune se realizó mediante LoRA con rango r=32 sobre todas las capas lineales, y los pesos resultantes se fusionaron en BF16 limpio; adicionalmente se incluyen los pesos LoRA sin fusionar en el directorio `lora/`. El entrenamiento utilizó exclusivamente el dataset flintglass/PrismMCP-Agent-Corpus, compuesto por 2.392 trayectorias multi-turno de MCP y 5.807 pasos de asistente, cubriendo cadenas de herramientas multi-paso, recuperación de errores y reintentos, despacho paralelo de herramientas, síntesis de JSON estructurado y abstención o clarificación. No se emplearon datos de terceros (cero xLAM, cero CC BY 4.0, cero datos no comerciales).

La selección del checkpoint se realizó estrictamente sobre el conjunto de validación (512 pasos), eligiendo la época 2, donde la tasa de acierto pasó del 40,62% al 51,17%. La evaluación final se hizo sobre el conjunto de test (469 trayectorias, 1.144 pasos), disjunto de train y validation pero generado con el mismo pipeline sintético. Tanto el modelo base como el fine-tune se evaluaron con decodificación greedy idéntica (temperature=0.0, max_tokens=384, enable_thinking=False) y verificación determinista mediante `verify_tool_calls()`. No se mencionan innovaciones arquitectónicas adicionales más allá del fine-tune LoRA fusionado.

## Capacidades

- Orquestación multi-turno de servidores MCP: gestión de conversaciones con múltiples pasos de llamadas a herramientas.
- Cadenas de herramientas multi-paso (multi-step tool chains): secuenciación de llamadas dependientes.
- Recuperación de errores y reintentos (error recovery & retry): manejo de fallos en llamadas a herramientas.
- Despacho paralelo de herramientas (parallel tool dispatch): emisión de múltiples llamadas en un mismo turno.
- Síntesis de JSON estructurado (structured JSON synthesis): generación de salidas JSON conformes a esquemas.
- Abstención y clarificación (abstention/clarification): solicitud de aclaración ante ambigüedad en lugar de inventar llamadas.
- Soporte de tool calling / function calling integrado en el entrenamiento.
- Capacidad de agentes y razonamiento multi-paso orientado a la ejecución de herramientas.
- Multilingüe: limitado a inglés según la model card.

## Casos de uso

- Orquestación de agentes MCP en producción: el modelo puede gestionar conversaciones multi-turno con servidores MCP, encadenando llamadas a herramientas y manteniendo el estado entre pasos, gracias a su entrenamiento específico en trayectorias de 2.392 ejemplos.
- Automatización de flujos con recuperación de errores: en pipelines donde las llamadas a APIs pueden fallar, el modelo aplica reintentos y recuperación (mejora de +10,11 puntos en `error_recovery_retry`), lo que lo hace adecuado para integraciones frágiles.
- Generación de payloads JSON para APIs: la capacidad de síntesis de JSON estructurado (+11,49 puntos) permite usarlo como capa de generación de cuerpos de petición conformes a esquemas en pasarelas de API.
- Despacho paralelo de herramientas en asistentes: para asistentes que deben consultar varias fuentes simultáneamente (por ejemplo, clima, calendario y correo), el modelo emite llamadas paralelas en un solo turno.
- Clarificación en atención al cliente automatizada: su capacidad de abstención y clarificación (97,71% de acierto) lo hace adecuado para sistemas que deben pedir aclaraciones en lugar de alucinar acciones cuando la petición es ambigua.
- Backend de agentes en entornos de desarrollo: integrable en pipelines de CI/CD o herramientas de desarrollo que expongan servidores MCP para tareas como consulta de repositorios, ejecución de tests o gestión de incidencias.
- Evaluación y benchmarking de orquestación MCP: sirve como referencia para comparar la fiabilidad de llamadas a herramientas en modelos MoE de tamaño medio.

## Benchmarks y rendimiento

Resultados verificados sobre el conjunto de test PrismMCP-Agent (n=1.144 pasos multi-turno MCP, 469 trayectorias), con decodificación greedy idéntica (temperature=0.0, max_tokens=384, enable_thinking=False).

| Modelo | Modo de evaluación | Aciertos / Total | Tasa de acierto | Tokens medios |
|---|---|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | Greedy idéntico (max=384) | 576 / 1144 | 50,35% | 94,3 |
| flintglass/PrismMCP-Clean-35B-A3B | Greedy idéntico (max=384) | 665 / 1144 | 58,13% | 73,9 |
| Delta vs base idéntico | — | +89 | +7,78 pts | -20,4 (-21,6%) |

Desglose por habilidad MCP (n=1.144):

| Habilidad MCP | Pasos | Base | PrismMCP-Clean | Delta |
|---|---:|---:|---:|---:|
| `abstention_clarification` | 131 | 90,08% | 97,71% | +7,63 pts |
| `error_recovery_retry` | 267 | 47,19% | 57,30% | +10,11 pts |
| `multi_step_tool_chain` | 333 | 53,75% | 59,16% | +5,41 pts |
| `parallel_tool_dispatch` | 152 | 40,13% | 42,76% | +2,63 pts |
| `structured_json_synthesis` | 261 | 35,25% | 46,74% | +11,49 pts |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 72 GB para los pesos (35.951.822.704 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- Cuantización GGUF Q4_K_M: aproximadamente 22-24 GB; Q5_K_M: aproximadamente 26-28 GB; Q6_K: aproximadamente 30-32 GB (estimaciones basadas en el tamaño de parámetros; no confirmadas en la model card).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16; para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) puede ser insuficiente para Q5/Q6 pero viable para Q4_K_M ajustada; se recomienda una GPU con 32 GB o más para mayor holgura.
- Cabe en GPU de consumo: Q4_K_M podría caber en una RTX 4090 de 24 GB con contexto corto, aunque el margen es ajustado; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16 (soporte de MoE Qwen3.6 no confirmado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismMCP-Clean-35B-A3B | 35,95B totales / ~3B activos | no disponible | Apache-2.0 | Orquestación MCP multi-turno | Hugging Face (safetensors, GGUF, LoRA) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | no disponible | Apache-2.0 | Modelo generalista MoE | Hugging Face |
| Alternativas de orquestación MCP de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros fine-tunes comparables de orquestación MCP en la documentación proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está validado y probablemente degrade la fiabilidad de las llamadas a herramientas.
- Sesgos: al entrenarse exclusivamente con datos sintéticos generados por un pipeline propio, puede heredar sesgos de ese generador y no reflejar la distribución real de servidores MCP en producción.
- Alucinación: aunque mejora la abstención (+7,63 pts), la tasa de acierto global es del 58,13%, lo que implica que aproximadamente 4 de cada 10 pasos fallan; no es adecuado para producción sin verificación determinista de las llamadas.
- Contexto: la longitud de contexto no está especificada en la información disponible, lo que impide garantizar conversaciones multi-turno largas.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B debe cumplir su propia licencia Apache-2.0 (compatible).
- Evaluación: los resultados provienen de un conjunto de test sintético disjunto pero generado con el mismo pipeline que train/validation; el rendimiento en tráfico real puede diferir.
- Madurez: 0 descargas y 0 likes en el momento de la ficha; sin validación comunitaria independiente.
- Cuantizaciones: las GGUF están en un repositorio separado y no se han verificado sus métricas de degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismMCP-Clean-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismMCP-Clean-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMCP-Agent-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
