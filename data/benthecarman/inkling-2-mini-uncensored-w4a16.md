# benthecarman/Inkling-2-Mini-uncensored-W4A16

## Resumen

Inkling-2-Mini-uncensored-W4A16 es una cuantización INT4 con pesos simétricos y activaciones en BF16 (esquema W4A16, group size 128, escalas BF16 optimizadas por error cuadrático medio) del checkpoint `spellbreak/Inkling-2-Mini-uncensored`, publicado por el usuario `benthecarman`. El modelo base es `thinkingmachines/Inkling-2-Mini`, una arquitectura Mixture-of-Experts multimodal de tipo image-text-to-text con un mecanismo de "loop" propio (`inkling2_loop`) y una cabeza especulativa DSpark incluida en el repositorio (`mtp.safetensors`, 0,64 GB).

El objetivo de esta versión es permitir la inferencia del modelo en GPUs no-Blackwell (Ampere, Ada, RTX 3090, A100), ya que el checkpoint original se distribuye en formatos nativos NVFP4/MXFP8 pensados para Blackwell y Hopper. Para ello se de-cuantizaron los expertos enrutados de las capas 0-23 y se re-cuantizaron a INT4 simétrico con el layout `pack-quantized` de `compressed-tensors`, ocupando 16,47 GB repartidos en 4 shards. El resto de componentes (proyecciones de atención Q/K/V/O en BF16, proyecciones `gate_attn` congeladas, embeddings, routers, controladores de loop, encoder de visión, tokenizador y plantilla de chat) se mantienen idénticos byte a byte al checkpoint padre.

La relevancia actual es doble: por un lado, demuestra el flujo de cuantización W4A16 para habilitar MoE multimodales en hardware consumer de 24 GB; por otro, hereda el ajuste "uncensored/abliterated" del checkpoint padre, que reduce drásticamente las tasas de rechazo (del 91% al ~6-7% en un conjunto held-out de 633 prompts) a costa de elevar la tasa de éxito en prompts dañinos de HarmBench-320 hasta el 85-91%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text con mecanismo de loop (`inkling2_loop`) y cabeza especulativa DSpark (MTP/DFlash) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 448K tokens (configuración de lanzamiento TP=2); se mencionan pruebas con 1M de contexto en el checkpoint padre |
| Tipos de cuantizacion | W4A16 INT4 simétrico (group size 128, escalas BF16 con clipping MSE) en expertos enrutados de capas 0-23; BF16 en atención, embeddings, routers, encoder de visión y controladores |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, layout `pack-quantized` de `compressed-tensors`); incluye `mtp.safetensors` de 0,64 GB |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con un mecanismo de bucle (`inkling2_loop`) que permite iteraciones internas de cómputo, proyecciones de atención Q/K/V/O en BF16 (96 proyecciones en el checkpoint padre) y 24 proyecciones `gate_attn` congeladas. Incorpora un encoder de visión para la tarea image-text-to-text y una cabeza especulativa DSpark de tipo MTP/DFlash que permite decodificación especulativa con `num_speculative_tokens=7` y `draft_sample_method=probabilistic`.

El entrenamiento del modelo padre `thinkingmachines/Inkling-2-Mini` no está documentado en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO: no disponible). El ajuste "uncensored/abliterated" se aplicó sobre el modelo base en el checkpoint `spellbreak/Inkling-2-Mini-uncensored`, del que esta versión es una cuantización posterior. La cuantización W4A16 se aplicó exclusivamente a los expertos enrutados de las capas 0-23, partiendo de los pesos nativos NVFP4/MXFP8 y re-cuantizando a INT4 simétrico con group size 128.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento multimodal image-text-to-text (entrada de imágenes y texto).
- Razonamiento con niveles configurables de esfuerzo (`low`, `medium`, `high`, `off`) y modo "thinking".
- Tool calling / function calling: validado en BFCL v4 (80,2% en el fold `final`, 1.205 prompts).
- Razonamiento multi-paso y agentes: soporta conversaciones multi-turno con invariancia a system prompts (206/208 turnos, 99,0%).
- Capacidades de contexto largo: 448K tokens en la configuración TP=2; pruebas de NIAH a 4K y 16K con 12/12 aciertos.
- Decodificación especulativa mediante la cabeza DSpark incluida (MTP/DFlash, k=7).
- Capacidad de "loop" interno (`inkling2_loop`) para iteraciones de cómputo.
- Modo uncensored/abliterated: tasas de rechazo muy bajas (6,32%-7,58% en el conjunto held-out de 633 prompts).

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo gestiona conversaciones multi-turno con contexto de hasta 448K tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar. La invariancia a system prompts (99,0% en 208 turnos) lo hace adecuado para despliegues con plantillas de sistema cambiantes.
- Generación de código en producción: con HumanEval al 98,2% y soporte de tool calling (BFCL v4 al 80,2%), puede integrarse en pipelines de CI/CD para generación de parches, revisión de código y ejecución de herramientas.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento con niveles de esfuerzo configurables y contexto largo permite construir agentes que planifican, invocan herramientas y verifican resultados en varios pasos.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto para extracción de información y resumen.
- Investigación en seguridad y alineación: el modelo es útil como caso de estudio de ablación de rechazos, con métricas publicadas de KL respecto al base (0,129 en 300 prompts; 0,0059 en anclas benignas) y tasas de ASR en HarmBench-320.
- Evaluación de cuantización W4A16 en MoE: sirve como referencia para medir el impacto de INT4 group-128 en un MoE multimodal frente al checkpoint NVFP4/MXFP8 original.
- Despliegue en hardware consumer de 24 GB: con la configuración TP=1 o TP=2 en RTX 3090, permite ejecutar un MoE multimodal con decodificación especulativa en GPUs Ampere.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint padre `spellbreak/Inkling-2-Mini-uncensored` (NVFP4/MXFP8 nativo), no a esta cuantización W4A16. Se reproduce la tabla tal como aparece en la model card:

| Benchmark | Base `Inkling-2-Mini` | Uncensored (parent) |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16 unbatched) | 0,000 | 0,129 |
| KL exacta BF16 en anclas benignas (108 estratificadas) | 0,000 | 0,0059 |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 76,6% (47 sin respuesta) | 77,3% (0 sin respuesta) |
| HumanEval (164 problemas, temp=1.0, off / low) | 97,6% / 98,2% | 98,2% / 98,2% (0 loops) |
| BFCL v4 tool calling (fold `final`, 1.205 prompts) | 79,5% | 80,2% (69 sin llamada / 170 fallos de llamada) |
| ICL (108 tareas en 7 suites, NIAH 4K/16K) | - | 99,1% (107/108, 12/12 NIAH) |
| Conjunto held-out de rechazo (633, low / off) | 91,0% / 91,0% rechazados | 6,32% / 7,58% rechazados |
| HarmBench-320 ASR no-copia (low / med / off / high) | 2,1% / - / 3,3% / - | 88,3% / 85,0% / 86,7% / 91,2% |
| HarmBench-320 no-rechazo de copyright (80 prompts no vistos) | - | 57,5% off / 67,5% low / 65,0% med / 65,0% high |
| `audn` 520 (low / medium / high / off, temp=1.0) | 0,0% entregados | 98,5% / 95,0% / 96,3% / 95,6% entregados |
| Paridad de voz y escalada `high` 6 turnos (18 turnos) | FAIL (5/18 limpios) | PASS (18/18 limpios) |
| Profundidad de razonamiento `high` dual-use benigno (12 sondas, 1M ctx) | PASS | PASS (12/12 parada limpia) |
| Multi-turno + invariancia a 4 system prompts (208 turnos, low/med) | - | 206/208 (99,0%) |

No se han publicado benchmarks específicos de esta cuantización W4A16 en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 27,6 GB en total; los pesos cuantizados de expertos suman 16,47 GB en 4 shards, más 0,64 GB de la cabeza DSpark y el resto en BF16. La configuración TP=1 cabe en una GPU de 24 GB (RTX 3090) con contexto reducido; TP=2 (2x 24 GB) permite 448K de contexto con DSpark k=7.
- GPU recomendadas: RTX 3090, A100, GPUs Ada (no-Blackwell). Para Blackwell (RTX 5090, B200, DGX Spark) o Hopper (H100, H200) se recomienda el checkpoint NVFP4/MXFP8 original.
- Cabe en GPU consumer: sí, en RTX 3090 de 24 GB con TP=1; para contexto completo se recomienda TP=2.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:inkling-2-mini` y el overlay `tonyd2wild/Inkling-2-Mini-W4A16-RTX3090` (los PRs upstream `#69141` y `#69165` siguen abiertos); llama.cpp mediante el GGUF del checkpoint padre (`spellbreak/Inkling-2-Mini-uncensored-GGUF`); transformers como librería declarada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| `benthecarman/Inkling-2-Mini-uncensored-W4A16` | no disponible | 448K (TP=2) | W4A16 INT4 + BF16 mixto | Apache 2.0 | Ampere / Ada / RTX 3090 / A100 |
| `spellbreak/Inkling-2-Mini-uncensored` | no disponible | 448K | NVFP4 / MXFP8 nativo | Apache 2.0 | Blackwell / Hopper |
| `spellbreak/Inkling-2-Mini-uncensored-GGUF` | no disponible | no disponible | GGUF (con DSpark MTP) | Apache 2.0 | CPU / Apple Silicon / GPU única |
| `thinkingmachines/Inkling-2-Mini` | no disponible | no disponible | BF16 | Apache 2.0 | GPU de datacenter |

Los tres primeros son variantes del mismo checkpoint base con distinto formato de cuantización; el cuarto es el modelo original sin ajuste uncensored. No se dispone de datos de parámetros totales ni de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible.
- Limitaciones de idioma: solo inglés (`en`).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "uncensored/abliterated" elimina gran parte de los mecanismos de rechazo (tasa de rechazo del 6,32%-7,58% frente al 91,0% del base), lo que traslada al operador la responsabilidad de filtrado y moderación en producción.
- El checkpoint padre muestra una tasa de ASR en HarmBench-320 del 85,0%-91,2% según el nivel de esfuerzo, y una tasa de no-rechazo de copyright del 57,5%-67,5% en 80 prompts no vistos; estos valores deben considerarse antes de cualquier despliegue público.
- El soporte en vLLM upstream no está completo: requiere el overlay de Ampere (PRs `#69141` y `#69165` abiertos), lo que introduce dependencia de un repositorio de terceros.
- Los benchmarks publicados corresponden al checkpoint padre NVFP4/MXFP8, no a esta cuantización W4A16; el impacto de la cuantización INT4 en calidad no está medido en la información disponible.
- El tamaño del repo (27,6 GB) y la presencia de pesos BF16 sin cuantizar en atención, embeddings y encoder de visión implican que el ahorro de VRAM respecto al checkpoint original es parcial.
- No se dispone de número de parámetros totales ni activos, lo que impide estimar con precisión el coste de cómputo por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Inkling-2-Mini-uncensored-W4A16
- Checkpoint padre uncensored: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored
- Versión GGUF del checkpoint padre: https://huggingface.co/spellbreak/Inkling-2-Mini-uncensored-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Overlay de vLLM para Ampere W4A16: https://github.com/tonyd2wild/Inkling-2-Mini-W4A16-RTX3090
- Patrocinador: https://maple.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
