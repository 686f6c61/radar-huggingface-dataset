# aidendle94/Inkling-2-Small-Looped-DGX-Spark

## Resumen

Inkling-2-Small-Looped es un adaptador experimental de profundidad recurrente (recurrent depth) que se aplica sobre el modelo base thinkingmachines/Inkling-2-Small (594B parámetros, arquitectura MoE con 48 capas físicas). Lo desarrolla el usuario aidendle94 como una research preview que permite ejecutar el bloque Core de 12 capas (L30–L41) dos veces sobre las 48 capas físicas congeladas, obteniendo 60 capas efectivas de cómputo sin modificar un solo peso del modelo base. El adaptador entrenable ocupa 95,6 MB (23,90M parámetros en FP32, un 0,004% del backbone).

El problema que resuelve es doble: por un lado, aumentar la profundidad efectiva del modelo sin incrementar el coste de memoria KV (el truco Last-Loop KV mantiene el pool KV de 1.050.000 tokens en NVFP4 con 0% de crecimiento extra); por otro, ofrecer un stack de serving pre-shardeado y optimizado para 4× NVIDIA DGX Spark (GB10, 4× 128 GB de RAM unificada) con SGLang, decodificación especulativa MTP v2 y cabezas de confianza calibradas. El entrenamiento completo costó aproximadamente 48,50 USD.

Es relevante ahora porque demuestra que se puede ganar calidad (reducción del 13,66% en NLL de validación) con un adaptador minúsculo sobre un modelo enorme congelado, manteniendo velocidades de decodificación cercanas al stock (52,1–56,0 tok/s greedy) y compatibilidad total con clientes OpenAI/Ollama mediante alias de API. No obstante, es una preview experimental, no un checkpoint listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (recurrent depth, T=2 sobre bloque Core de 12 capas), 48 capas físicas, 8 bloques AttnRes de 6 capas |
| Parametros totales | 594B (modelo base); adaptador: 23,90M en FP32 (95,6 MB) |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el número de parámetros activos) |
| Longitud de contexto | 524.288 tokens (pool KV de 1.050.000 tokens en NVFP4) |
| Tipos de cuantizacion | NVFP4, MXFP8 (mencionados en el stack de serving) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (el badge menciona Apache 2.0 / MIT) |
| Formato de pesos | safetensors (repo de 788,8 GB con pesos pre-shardeados rank0/–rank3/ y checkpoint completo en full/) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small tiene 48 capas físicas MoE organizadas en 8 bloques AttnRes de 6 capas. El adaptador Looped particiona esas capas en tres zonas: un preludio congelado (L0–L29, 30 capas) que se ejecuta una sola vez, un bloque Core (L30–L41, 12 capas) que se ejecuta dos veces (T=2) gracias al adaptador, y un tramo final. El adaptador entrena 23,90M parámetros en FP32 que modulan la segunda pasada por el Core, logrando 60 capas efectivas de cómputo sobre 48 capas físicas de VRAM. La técnica Last-Loop KV sobrescribe in-place los slots KV físicos [30..41] en la primera pasada, aislando estados de convolución corta por pasada, lo que mantiene 0% de crecimiento de KV-cache.

El entrenamiento consistió en 3.790 trazas on-policy verificadas (9,46 USD) más un SFT looped de 1.000 pasos sobre 8× RTX 4090 (unos 39 USD), con un coste total de aproximadamente 48,50 USD. Se reporta una mejora del 13,66% en NLL de validación (0,23498 → 0,20288), con pico del 13,75% en el paso 900. A T=1 el modelo es bit-exacto respecto al stock (deriva 0,000000 en las 48 capas). Incluye un drafter MTP v2 de 5 capas alineado con carga plegada (0,00 ms), una cabeza de confianza calibrada y 7 kernels Triton fusionados en las costuras (2,96× más rápidos). El autor indica que este checkpoint captura un 60–70% del techo del adaptador y que quedan por delante iteraciones de SFT de mayor rango y RL sobre el loop.

## Capacidades

- Generación de texto y razonamiento con profundidad efectiva incrementada (60 capas de cómputo sobre 48 físicas).
- Procesamiento de imagen y texto (pipeline image-text-to-text; el modelo base es multimodal).
- Razonamiento matemático: GSM8K greedy reportado en 96,0% (288/300), idéntico al stock.
- Decodificación especulativa con drafter MTP v2 alineado de 5 capas y cabeza de confianza calibrada.
- Serving compatible con API OpenAI/Ollama mediante alias (inkling-2-small-looped con inkling-2-small aliasado por defecto).
- Contexto largo: 524.288 tokens con pool KV de 1.050.000 tokens en NVFP4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada (benchmarks agénticos en progreso).
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en profundidad recurrente: el adaptador permite experimentar con test-time compute (T=2) sobre un modelo congelado de 594B sin reentrenar el backbone, ideal para estudiar el trade-off entre profundidad efectiva y coste de serving.
- Despliegue en clústeres DGX Spark: el stack pre-shardeado en 4 nodos GB10 con SGLang permite servir un modelo de 594B en hardware de 4× 128 GB de RAM unificada con velocidades de 52–56 tok/s greedy, adecuado para laboratorios con este hardware.
- Procesamiento de documentos largos con visión: la ventana de 524.288 tokens y el pipeline image-text-to-text permiten analizar informes, PDFs escaneados o imágenes de alta resolución junto a texto extenso en una sola pasada.
- Evaluación comparativa stock vs looped: al incluir tanto el checkpoint completo sin modificar (full/) como el adaptador, se puede medir el impacto de la profundidad recurrente en tareas downstream (GSM8K, código) con el mismo stack de serving.
- Serving compatible con clientes existentes: el alias inkling-2-small permite sustituir el modelo stock por la variante looped en aplicaciones que ya usan la API OpenAI u Ollama sin cambiar el código cliente.
- Prototipado de decodificación especulativa: el drafter MTP v2 y la cabeza de confianza calibrada sirven como referencia para implementar speculative decoding en otros modelos MoE con SGLang.
- Investigación en eficiencia de memoria KV: la técnica Last-Loop KV (0% de crecimiento con T=2) es un caso de estudio para diseñar arquitecturas recurrentes que no disparen el coste de caché en contextos largos.

## Benchmarks y rendimiento

| Benchmark | Inkling-2-Small-Looped (T=2) | Stock (T=1) | Notas |
|---|---|---|---|
| Validation NLL | 0,20288 | 0,23498 | Mejora del -13,66% (pico -13,75% en paso 900) |
| GSM8K (greedy) | 96,0% (288/300) | 96,0% (288/300) | p=1.000, idéntico al stock |
| Deriva a T=1 | 0,000000 | — | Bit-exacto en las 48 capas |
| Throughput greedy | 52,1–56,0 tok/s | no disponible | 60,1–64,0 ms/step, pico 57,2 tok/s a τ=0,50 |
| Throughput BS=4 | 80–100,9 tok/s | no disponible | — |
| Throughput a contexto 394K | 35–67,2 tok/s | no disponible | Contexto activo |
| LiveCodeBench / suites agénticas | en progreso | — | No publicados |

## Requisitos de hardware

- VRAM/RAM estimada: el stack de referencia usa 4× NVIDIA DGX Spark (GB10) con 4× 128 GB de RAM unificada (512 GB totales). El repo pesa 788,8 GB, por lo que se necesita almacenamiento considerable para los pesos pre-shardeados.
- GPU recomendadas: 4× DGX Spark (GB10) para el stack de serving oficial; el entrenamiento del adaptador se hizo sobre 8× RTX 4090.
- ¿Cabe en consumer GPU? El adaptador (95,6 MB) sí, pero el modelo base de 594B no cabe en una sola GPU consumer; requiere el clúster de 4 nodos o sharding equivalente.
- Opciones de despliegue: SGLang (imagen Docker experimental-1.10, aidendle94/sparkrun-sglang-inkling2-gb10); compatible con clientes OpenAI y Ollama vía alias.
- Latencia y throughput: 60,1–64,0 ms/step greedy (52,1–56,0 tok/s), 80–100,9 tok/s a BS=4, 35–67,2 tok/s a 394K de contexto activo. Kernels Triton fusionados 2,96× más rápidos en las costuras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Small-Looped (este) | 594B + 23,9M adaptador | 524.288 | Apache 2.0 | Hugging Face, preview experimental | T=2 recurrente, 0% crecimiento KV |
| thinkingmachines/Inkling-2-Small (stock) | 594B | no disponible | no disponible | Hugging Face | Modelo base congelado, T=1 |
| Alternativas de profundidad recurrente | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables directos en la información proporcionada |

## Limitaciones y advertencias

- Es una research preview experimental: el propio autor indica que captura solo un 60–70% del techo del adaptador y que faltan iteraciones de SFT de mayor rango y RL sobre el loop.
- Los benchmarks downstream (LiveCodeBench, suites agénticas) están en progreso y no publicados; no hay evidencia de rendimiento en tareas de código o agentes.
- El stack de serving depende de una imagen Docker de desarrollo (SGLang experimental-1.10), lo que implica riesgo de inestabilidad y falta de soporte a largo plazo.
- Requiere hardware muy específico (4× DGX Spark GB10) para el rendimiento reportado; el despliegue en otras configuraciones no está documentado.
- No se especifican los idiomas soportados ni el número de parámetros activos del MoE, lo que dificulta evaluar el coste real de inferencia.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo o toxicidad en la información disponible.
- La licencia se declara como Apache 2.0, pero el badge menciona "Apache 2.0 / MIT"; conviene verificar los términos exactos antes de uso comercial.
- El tamaño del repo (788,8 GB) y la necesidad de sharding manual (rank0/–rank3/) añaden complejidad operativa.
- No hay métricas de latencia para hardware distinto al clúster de 4× DGX Spark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidendle94/Inkling-2-Small-Looped-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Consola de investigación: https://aidenle.com/research
- Imagen Docker de serving: https://hub.docker.com/r/aidendle94/sparkrun-sglang-inkling2-gb10
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
