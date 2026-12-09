# ETME-TECH/EliasAI-7B-v3.2

## Resumen

EliasAI-7B-v3.2 es un modelo de lenguaje conversacional de 7.615.616.512 parámetros (7,6B) desarrollado por Elias Rickert bajo la marca ETME TECH. Se construye mediante fine-tuning sobre el modelo base Qwen/Qwen2.5-7B y está especializado en conversación en alemán, razonamiento y tool calling con soporte nativo del protocolo MCP (Model Context Protocol) y del formato de herramientas de OpenAI. Su publicación es del 8 de diciembre de 2026.

El modelo incorpora un modo de razonamiento interno previo a la respuesta mediante etiquetas think, que produce una reflexión breve en alemán antes de contestar. La versión v3.2 añade tool calling nativo con tokens especiales dedicados, grounding dinámico desde el system prompt, cálculo mental exacto (incluidas operaciones con horas) y un entrenamiento anti-bucle orientado a conversaciones largas.

Es relevante para desarrolladores que necesitan un asistente conversacional en alemán con integración de herramientas externas (matemáticas, búsqueda web, domótica, calendario) sin depender de modelos propietarios, y con licencia Apache 2.0 que permite uso comercial. Su tamaño de 7,6B lo hace desplegable en hardware de consumo con cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-7B) |
| Tipos de cuantizacion | GGUF Q8_0 (archivo incluido, 7,54 GB); otros niveles GGUF no confirmados |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso derivado de Qwen2.5-7B, sin modificaciones estructurales en la arquitectura base. La innovación se concentra en el pipeline de ajuste fino y en el entrenamiento conjunto de los embeddings y la cabeza de lenguaje (`embed_tokens` + `lm_head`) para calibrar los tokens especiales `<tool_call>`, `</tool_call>` y `<|im_end|>`, lo que habilita el tool calling nativo.

El entrenamiento se organiza en cuatro fases: una SFT base V7 con 10.758 diálogos; una SFT de conocimiento en dos etapas con replay V7 sobre 6.057 ejemplos; un entrenamiento DPO+RPO on-policy anti-bucle con 1.519 pares de preferencia (tres rondas, `rpo_alpha=0.55`); y un entrenamiento conjunto de tool calling y tokens especiales. El objetivo declarado del DPO+RPO es eliminar bucles de repetición, glitches de tokens, palabras inventadas y errores en cálculos de horas. El modo de razonamiento emplea etiquetas think previas a la respuesta.

## Capacidades

- Generación de texto conversacional en alemán con estilo directo y coloquial, evitando fórmulas rígidas de asistente.
- Razonamiento interno previo a la respuesta mediante etiquetas think.
- Tool calling nativo en formato MCP y OpenAI: detecta herramientas, rellena parámetros JSON y formula la respuesta final en alemán.
- Retención inteligente de herramientas: no invoca tools en conversación normal (smalltalk, aritmética simple, identidad) aunque estén activas.
- Grounding dinámico desde el system prompt: usa hechos, precios, horarios, códigos o roles definidos en el prompt como conocimiento propio, sin meta-referencias.
- Cálculo aritmético exacto, incluidas operaciones con horas y minutos.
- Comportamiento anti-bucle y autocorrección en conversaciones multi-turno largas.
- Capacidad multilingüe limitada: el modelo está entrenado y orientado al alemán.

## Casos de uso

- Atención al cliente en alemán: gestión de conversaciones multi-turno con grounding de datos concretos (precios, horarios, políticas) inyectados en el system prompt, sin que el modelo invente información ausente.
- Asistentes con integración MCP: conexión a servidores MCP para búsqueda web en vivo, estado de servidores, calendario o domótica, con relleno automático de parámetros JSON y respuesta natural en alemán.
- Automatización de domótica: interpretación de instrucciones en lenguaje natural ("pon la luz LED en azul al 60 por ciento") y traducción a llamadas de herramienta con parámetros estructurados.
- Cálculo y gestión horaria: resolución de operaciones aritméticas y de sumas de tiempo (por ejemplo, "14:45 + 50 minutos") mediante tool calling o cálculo directo, útil en agendas y planificadores.
- Chatbot de producto o marca con personalidad: conversación coloquial con tono definido, adecuada para asistentes de marca que requieren respuestas humanas y no robóticas.
- Despliegue local en `llama.cpp` / `llama-server`: inferencia en hardware de consumo con el GGUF Q8_0 incluido, para prototipos y entornos con requisitos de privacidad.
- Evaluación de pipelines de tool calling: banco de pruebas para validar la integración de herramientas MCP y OpenAI en aplicaciones propias.

## Benchmarks y rendimiento

Los únicos datos disponibles son benchmarks internos del autor, no comparables con estándares públicos (MMLU, HumanEval, GSM8K no reportados):

| Benchmark | Resultado |
|---|---|
| V7-Live-Benchmark (sin herramientas) | 14 / 14 (100 % en etiquetas think, contenido, estilo, pureza lingüística y parada EOS) |
| MCP-Tool-Calling-Benchmark (interno) | 8 / 8 |
| MCP-Tool-Calling-Benchmark (live end-to-end en `llama-server`) | 12 / 12 |
| Retención de herramientas en smalltalk | 5 / 5 |
| Tool leaks sin MCP (68 tests) | 0 / 68 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q8_0 ocupa 7,54 GB, por lo que la inferencia en Q8_0 requiere aproximadamente 8-9 GB de VRAM. En FP16 (pesos safetensors) se estiman unos 15-16 GB.
- GPU recomendadas: A100 o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 o Q8_0 con holgura; RTX 3090/4080 (16-24 GB) para Q8_0.
- Cabe en GPU de consumo: sí, en Q8_0 con tarjetas de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3070), y en FP16 con 16 GB o más.
- Opciones de despliegue: `llama.cpp` / `llama-server` (validado por el autor con tool calling end-to-end), Ollama, vLLM y TGI para pesos safetensors; el modelo está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| EliasAI-7B-v3.2 | 7,6B | No disponible | Alemán | Apache 2.0 | Fine-tune de Qwen2.5-7B con tool calling MCP y DPO+RPO |
| Qwen/Qwen2.5-7B | 7,6B | 32.768 tokens (estándar de la familia Qwen2.5) | Multilingüe | Apache 2.0 | Modelo base; contexto y benchmarks públicos |
| Modelos alemanes de 7B (por ejemplo, fine-tunes de Llama/Mistral) | 7-8B | Variable | Alemán | Variable | Alternativas de la misma categoría; datos concretos no disponibles |

La comparación con alternativas alemanas específicas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para alemán: el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: aunque el grounding desde el system prompt reduce invenciones, el modelo sigue siendo un LLM generativo y puede producir datos falsos fuera de ese contexto.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Los benchmarks reportados son internos y autoinformados por el autor (14/14, 12/12, 0/68), sin validación independiente ni comparación con estándares públicos.
- Longitud de contexto no especificada en la model card; conviene verificar la configuración heredada de Qwen2.5-7B antes de usarlo en producción con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantías; el autor no ofrece soporte ni SLA.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación de la comunidad.
- Dependencia de tokens especiales calibrados (`<tool_call>`, `</tool_call>`, `<|im_end|>`): el tool calling puede degradarse si se usa un tokenizador o plantilla de chat distinta a la prevista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ETME-TECH/EliasAI-7B-v3.2
- Sitio del autor (ETME TECH): https://etme.tech
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
