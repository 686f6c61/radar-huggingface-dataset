# aliqaseef/ThinkingCap-Qwen4-35B-A3B-GSQ-RCO-Q3_K.gguf

## Resumen

ThinkingCap-Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por bottlecapai, con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token según el sufijo "A3B". Esta ficha corresponde a una cuantización GGUF de tipo Q3_K realizada por el usuario aliqaseef mediante la asignación GSQ-RCO, pensada para reducir la huella de memoria del modelo y facilitar su despliegue en hardware con VRAM limitada.

La cuantización se presenta como un build dividido en dos ficheros: el primero contiene 911 tensores principales (15,47 GiB, ~3,50 bpw) y el segundo almacena la tabla `per_layer_token_embd.weight` (PLE/N-gram) en Q8_0 con 20,28 GiB. El modelo base está publicado bajo licencia Apache 2.0, lo que permite uso comercial y modificación. Es relevante ahora porque demuestra una técnica de cuantización agresiva (Q3_K con imatrix) sobre un MoE grande, manteniendo la tabla de embeddings en mayor precisión para preservar calidad, y porque su naturaleza GGUF permite ejecutarlo en herramientas estándar como llama.cpp u Ollama.

No obstante, la información disponible es escasa: no se detallan benchmarks, idiomas soportados ni datos de entrenamiento, y el autor de la cuantización no ha publicado métricas de rendimiento. El modelo base, según su nombre, deriva de la familia Qwen4, pero no hay confirmación técnica en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de Qwen4 (no confirmado en detalle) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B (según sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K (GSQ-RCO, ~3,50 bpw) para tensores principales; Q8_0 para tabla PLE/N-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 2 ficheros: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token. La cuantización GGUF emplea la asignación GSQ-RCO Q3_K, generada con `llama-quantize --allow-requantize` (build b13171) y una matriz de importancia (imatrix) de `unsloth/Qwen4-35B-A3B-GGUF`. Los 911 tensores principales se ensamblaron desde tres publicaciones del mismo finetune (686 de un build Q4_K_S, 202 de un build Q8_0 y 23 de BF16), verificando coincidencia byte a byte en los tensores BF16 compartidos. La tabla `per_layer_token_embd.weight` (PLE/N-gram) se mantiene en Q8_0 para preservar precisión en los embeddings, lo que explica que el segundo fichero ocupe 20,28 GiB frente a los 15,47 GiB del primero.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de su arquitectura MoE. El autor de la cuantización indica explícitamente que no ha medido la tasa de decodificación ni la tasa de aciertos de caché de expertos, y que las cifras de recuperación citadas por DASLab corresponden a sus propios benchmarks sobre el modelo base, no a este build.

## Capacidades

- Generación de texto conversacional (el tag `conversational` está presente en el repositorio).
- Razonamiento y matemáticas: no confirmado explícitamente en la documentación disponible, aunque es esperable en un modelo de la familia Qwen4.
- Generación de código: no confirmado en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de inferencia estándar.

## Casos de uso

- Despliegue en hardware con VRAM limitada: al ocupar aproximadamente 35,75 GiB en dos ficheros GGUF (15,47 GiB + 20,28 GiB), el modelo puede ejecutarse en GPUs de 48 GB (A6000, L40S) o en configuraciones con offload parcial a CPU, algo inviable con el modelo en BF16 (más de 100 GB).
- Inferencia local con llama.cpp u Ollama: el formato GGUF y la división en dos ficheros permiten cargar el modelo en entornos de escritorio o servidores pequeños usando herramientas estándar del ecosistema.
- Servicio conversacional de bajo coste: el tag `conversational` y la arquitectura MoE con ~3B parámetros activos reducen el coste por token frente a modelos densos de tamaño similar, adecuado para chatbots de atención al cliente con presupuesto ajustado.
- Experimentación e investigación: útil para estudiar el impacto de cuantizaciones agresivas (Q3_K) en modelos MoE y comparar la calidad frente a builds Q4_K_S o Q8_0 del mismo finetune.
- Prototipado de pipelines de generación de texto: la compatibilidad con endpoints y el formato GGUF facilitan la integración en prototipos con vLLM (si soporta GGUF), llama.cpp o TGI.
- Evaluación de técnicas de cuantización con imatrix: el repositorio documenta el proceso de ensamblado desde múltiples builds, lo que sirve como referencia metodológica para otros desarrolladores.
- Fine-tuning posterior sobre el modelo cuantizado: aunque la cuantización limita el fine-tuning directo, el modelo base en BF16 está disponible bajo licencia Apache 2.0 para ajuste y posterior cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la cuantización indica explícitamente que no ha medido la tasa de decodificación ni la tasa de aciertos de caché de expertos, y que las cifras de recuperación citadas por DASLab corresponden a sus propios benchmarks sobre el modelo base, no a este build.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 35,75 GiB solo para los pesos (15,47 GiB + 20,28 GiB), más overhead de contexto KV-cache y buffers de ejecución; se recomienda al menos 40-48 GB de VRAM para carga completa.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 24 GB (RTX 3090/4090) no cabe completo y requeriría offload parcial a CPU, con la consiguiente penalización de latencia.
- Cabe en consumer GPU: no en su totalidad; solo con offload parcial o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si se importa el GGUF), y potencialmente vLLM o TGI si soportan GGUF con arquitectura MoE.
- Latencia y throughput estimados: no disponibles; el autor no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (Q3_K GSQ-RCO) | 56,38B (~3B activos) | no disponible | Apache 2.0 | GGUF (2 ficheros) | Cuantización agresiva con imatrix; tabla PLE en Q8_0 |
| ThinkingCap-Qwen4-35B-A3B (base BF16) | 56,38B (~3B activos) | no disponible | Apache 2.0 | Safetensors (presumible) | Modelo base sin cuantizar; mayor calidad, mayor VRAM |
| ThinkingCap-Qwen4-35B-A3B (Q4_K_S) | 56,38B (~3B activos) | no disponible | Apache 2.0 | GGUF | Build intermedio citado en el ensamblado; ~4 bpw |
| ThinkingCap-Qwen4-35B-A3B (Q8_0) | 56,38B (~3B activos) | no disponible | Apache 2.0 | GGUF | Build de mayor precisión citado en el ensamblado |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización Q3_K (~3,50 bpw) es agresiva y puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento y código; no hay benchmarks que cuantifiquen esta pérdida.
- La tabla de embeddings PLE/N-gram se mantiene en Q8_0 (20,28 GiB), lo que hace que el modelo ocupe más de lo esperado para un Q3_K y limita su despliegue en GPUs de 24 GB.
- No se han publicado mediciones de latencia, throughput ni tasa de aciertos de caché de expertos.
- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: no cuantificado; es esperable en modelos de lenguaje sin datos de evaluación.
- Idiomas soportados: no disponibles; no se puede garantizar un buen rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indiquen los cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un build reciente y sin validación comunitaria.
- La fecha de creación (2026-12-16) y el nombre "Qwen4" deben tratarse con cautela; no hay confirmación independiente de la existencia o características de esa familia en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aliqaseef/ThinkingCap-Qwen4-35B-A3B-GSQ-RCO-Q3_K.gguf
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Repositorio de cuantizaciones GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Imatrix utilizada: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF (fichero `imatrix_unsloth.gguf_file`)
