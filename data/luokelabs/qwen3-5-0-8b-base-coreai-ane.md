# luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE

## Resumen

Qwen3.5-0.8B-Base-CoreAI-ANE es una conversión del modelo base Qwen/Qwen3.5-0.8B-Base de Alibaba Qwen, compilada por Luoke Labs para ejecutarse en la Apple Neural Engine (ANE) mediante el framework Core AI en iOS 27 y macOS 27. El modelo original emplea una arquitectura híbrida con 18 capas Gated DeltaNet y 6 capas de atención completa, y esta versión la traduce a un runtime de "tree entries" con cuantización 4-bit GPTQ (esquema `lut4_gptq_aw_asym_mix128`) que empaqueta tokens confirmados y tokens de borrador especulativo en una sola pasada de la ANE.

La relevancia de esta ficha radica en que demuestra una vía práctica para ejecutar modelos de 0,8B en hardware móvil de Apple sin despertar la GPU, con mejoras medidas de hasta 2,5× en latencia y una reducción del 63% en energía por ítem frente a MLX Swift en GPU. Es un release de investigación, no integrado en productos en producción, orientado a limpieza de transcripciones de voz en dispositivo junto al modelo ASR complementario Qwen3-ASR-1.7B-CoreAI-ANE.

El modelo solo soporta chino e inglés, tiene licencia Apache 2.0 y un tamaño de repositorio de 0,9 GB. No se dispone de datos sobre el número exacto de parámetros activos ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated DeltaNet + 6 capas de atención completa (transformer híbrido con recurrencia) |
| Parámetros totales | 0,8B (según el nombre del modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (capacidad KV configurada en el manifest) |
| Tipos de cuantización | 4-bit GPTQ LUT (`lut4_gptq_aw_asym_mix128`); embeddings en FP16 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI `.aimodel` (chunks por capas) + `embed_tokens_fp16.npy` + `manifest.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B-Base usa una arquitectura híbrida que combina 18 capas Gated DeltaNet (un mecanismo recurrente lineal) con 6 capas de atención completa, lo que reduce el coste computacional y de memoria frente a un transformer denso equivalente. Luoke Labs compila esta arquitectura para la ANE mediante Core AI, dividiendo las 24 capas en tres chunks de 8 capas (`chunk_L00-07`, `chunk_L08-15`, `chunk_L16-23`) más una cabeza LM de 8 partes con vocabulario de 248.320 tokens. Cada chunk pesa 82 MB y la cabeza 122 MB.

La innovación técnica principal es el runtime de "tree entries" (`lut4_c3p`): cada entrada empaqueta `[K tokens confirmados + D tokens de exploración de borrador]` en una única pasada forward de la ANE, de modo que la confirmación enmascarada y la verificación especulativa del borrador ocurren en una sola llamada. Esto evita el overhead de dos pasadas con snapshot/restore de estado que exige la recurrencia DeltaNet en GPU. El manifest define parámetros numéricos específicos (`SILU/MLP_SILU: tanh`, `GDN_SQ: 16.0`, `GDN_SV: 64.0`) y una capacidad KV de 2048.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO. Tampoco se documenta el proceso de cuantización más allá del esquema GPTQ 4-bit mencionado.

## Capacidades

- Generación de texto en chino e inglés con ventana de contexto de 2048 tokens.
- Razonamiento y conversación multi-turno dentro del límite de contexto.
- Decodificación especulativa integrada mediante tree entries (`t2`, `t8`, `t12`, `t24`, `t32`) y prefill (`p64`).
- Limpieza de transcripciones de voz: corrección de autocorrecciones, muletillas, tartamudeos y números hablados a escritos (caso de uso principal evaluado).
- Ejecución en dispositivo en Apple Neural Engine (A17 Pro o superior en iOS 27; Apple Silicon en macOS 27).
- Cabeza LM particionada en 8 partes que devuelve logits y máximo por parte (`pm`) para que el argmax en CPU escanee solo 1/8 del vocabulario.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en esta versión.

## Casos de uso

- Limpieza de transcripciones de voz en dispositivo: el modelo se empareja con Qwen3-ASR-1.7B-CoreAI-ANE para corregir autocorrecciones, muletillas y tartamudeos en clips hablados en inglés. Con prefix cache de 386 tokens y draft especulativo alcanza 59–103 ms por clip en iPhone 17 Pro Max, lo que permite refresco en streaming a ~0,3 s.
- Dictado en tiempo real en apps iOS: la latencia final de 0,28 s en streaming end-to-end (ASR + limpieza) y el consumo de 5,62 W permiten integrar el pipeline en una app de dictado sin agotar la batería.
- Procesamiento por lotes en el dispositivo: con 852 ítems/min sostenidos durante 60 s y 0,48 J por ítem, es adecuado para limpiar lotes de transcripciones grabadas sin conexión.
- Prellenado de contexto cacheado: el entry `p64` permite cachear un prefijo de few-shot prompt (386 tokens en la evaluación) y reutilizarlo entre ítems, reduciendo el prefill a 19 ms.
- Prototipado de inferencia en ANE para investigación: los scripts de build, cuantización y benchmark están publicados, lo que permite reproducir y extender el enfoque a otros modelos híbridos.
- Aplicaciones macOS en Apple Silicon: en Mac mini M6 (32 GB) con draft + cache el modelo alcanza 56–94 ms, prácticamente a la par de la GPU (66–96 ms), útil para herramientas de escritorio que quieran evitar la GPU.
- Evaluación de paridad numérica en dispositivo: las entradas de árbol (`t2`, `t8`, `t12`, `t24`, `t32`, `p64`) cargan en A19 Pro con 100% de coincidencia de argmax y diferencia máxima de logits de 0,0474, lo que sirve como banco de pruebas de compiladores Core AI.

## Benchmarks y rendimiento

Resultados publicados en la model card para limpieza de transcripciones de voz (4 clips en inglés, prompt few-shot de 407 tokens con prefijo de 386 tokens cacheado, mediana de 9 ejecuciones, cuantización 4-bit emparejada contra MLX Swift 0.32.3 en GPU):

| Nivel de optimización | ANE (Core AI Tree) | GPU (MLX Swift 4-bit) | Ventaja ANE |
|---|---:|---:|---|
| Baseline: 1 token greedy, sin prefix cache | 214–269 ms | 292–322 ms | 16–27% más rápido |
| Solo draft de sufijo de transcripción | 171–217 ms | 281–316 ms | 31–40% más rápido |
| Solo prefix cache de 386 tokens | 101–156 ms | 121–191 ms | 17–19% más rápido |
| Draft + prefix cache | 59–103 ms | 126–175 ms | 1,7–2,5× más rápido |
| Prefill solo de transcripción cacheada | 19 ms | 38–43 ms | 2,0–2,2× más rápido |
| Referencia: Mac mini (M6, 32 GB), draft + cache | 56–94 ms | 66–96 ms | Paridad cercana |

Consumo y rendimiento sostenido en iPhone 17 Pro Max (A19 Pro, 12 GB, iOS 27.3.0, desenchufado, medido con `xcrun xctrace` Power Profiler):

| Carga de trabajo | ANE (este release) | GPU (MLX Swift 4-bit) | Diferencia |
|---|---:|---:|---|
| Throughput sostenido 60 s de limpieza 0.8B | 852 ítems/min | 356 ítems/min | 2,39× throughput |
| Energía neta por ítem (60 s) | 0,48 J (7,41 W teléfono completo) | 1,31 J (8,48 W) | −63% energía |
| `phys_footprint` de la app 0.8B aislada | 0,52 GB | 3,20 GB (MLX sin límite) | — |
| Streaming E2E (ASR + 0.8B, 24 clips / 151,5 s, refresco ~0,3 s) | 5,62 W / 40,0 J/clip / 0,28 s lag final | 8,39 W / 64,8 J/clip / 0,55 s lag final | −33% W, −38% J, 2× más rápido |

Paridad numérica en dispositivo (iPhone 17 Pro Max, A19 Pro): coincidencia de argmax del 100% en árboles multi-rama (`t2` 2/2, `t12` 12/12, `t24` 24/24, `t32` 32/32), cadena de commit continua de 22 pasos (22/22) y prefill `p64` (2/2); diferencia máxima absoluta de logits de 0,0474. Compilación inicial de todas las entradas: 88,1 s; carga en caliente desde caché de Core AI: 77,2 ms (entradas de producción `t2`, `t8`, `p64`).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo cuantizado ocupa aproximadamente 0,9 GB en disco; en ejecución, `phys_footprint` medido de 0,52 GB en iPhone 17 Pro Max (frente a 3,20 GB en MLX Swift sin límite).
- Hardware compatible: Apple Neural Engine en iOS 27 (A17 Pro o superior) o macOS 27 (Apple Silicon). Evaluado en iPhone 17 Pro Max (A19 Pro, 12 GB) y Mac mini M6 (32 GB).
- No cabe en GPU consumer NVIDIA: el formato `.aimodel` de Core AI es específico de la ANE de Apple; no se distribuyen pesos GGUF ni safetensors para vLLM, llama.cpp u Ollama.
- Despliegue: framework Core AI de Apple con el runtime Swift de referencia en `luokelabs/roundtable-demo`. En producción solo se cargan las entradas `t2`, `t8` y `p64`.
- Latencia: 59–103 ms por clip con draft + prefix cache en iPhone 17 Pro Max; 19 ms de prefill cacheado; 0,28 s de lag final en streaming E2E.
- Throughput: 852 ítems/min sostenidos durante 60 s en iPhone 17 Pro Max.
- Carga en caliente: 77,2 ms desde caché de Core AI; compilación inicial de 88,1 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base-CoreAI-ANE (este) | 0,8B | 2048 | Apple Neural Engine (iOS 27 / macOS 27) | Apache 2.0 | Hugging Face, release de investigación |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | GPU / CPU genéricos | Apache 2.0 | Hugging Face |
| Qwen3-ASR-1.7B-CoreAI-ANE | 1,7B | no disponible | Apple Neural Engine | no disponible | Hugging Face (modelo complementario ASR) |

No se dispone de datos de benchmarks del modelo base Qwen3.5-0.8B-Base ni de otros modelos comparables en la información proporcionada, por lo que no se puede establecer una comparativa de rendimiento más allá de la comparación ANE frente a GPU MLX incluida en la sección de benchmarks.

## Limitaciones y advertencias

- Release de investigación: no está integrado en productos en producción y no hay garantías de soporte ni de actualizaciones.
- Solo soporta chino e inglés; no se documenta cobertura de otros idiomas.
- Contexto limitado a 2048 tokens, insuficiente para tareas de razonamiento largo o documentos extensos.
- Dependencia estricta de iOS 27 o macOS 27 con Core AI y de hardware A17 Pro o superior; no es ejecutable en versiones anteriores ni en GPU NVIDIA.
- El formato `.aimodel` no es portable a otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- Riesgo de alucinación no evaluado en la información disponible; el modelo base es de tipo "Base", sin ajuste instructivo documentado, por lo que su comportamiento conversacional puede ser limitado.
- La cuantización 4-bit GPTQ introduce una diferencia máxima de logits de 0,0474 frente a la referencia, aceptable en la evaluación pero no idéntica al modelo en precisión completa.
- Sesgos conocidos del modelo base no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor indica que es un release de investigación sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/Qwen3.5-0.8B-Base-CoreAI-ANE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Scripts de build, cuantización y benchmark: https://github.com/luokelabs/qwen3.5-0.8b-ane
- Write-up y benchmarks completos (LN-0012): https://github.com/luokelabs/luoke-research
- Pesos ASR complementarios: https://huggingface.co/luokelabs/Qwen3-ASR-1.7B-CoreAI-ANE
- Runtime Swift Core AI de referencia: https://github.com/luokelabs/roundtable-demo
