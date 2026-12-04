# JMNI-Labs/Qwen4-35B-A3B-FLARE

## Resumen

Qwen4-35B-A3B-FLARE es un paquete de inferencia optimizado, no un modelo entrenado desde cero. Lo publica JMNI-Labs sobre el modelo base Qwen/Qwen4-35B-A3B (una arquitectura MoE híbrida de 35B parámetros totales con 3B activos, según la nomenclatura del ID) y sobre su variante cuantizada local-inference-lab/Qwen4-35B-A3B-NVFP4. El paquete empaqueta pesos, kernels y un drafter de decodificación especulativa para servir el modelo en GPUs Blackwell de consumo y de borde: una RTX 5090 (GB202, SM120, 32 GiB) y una DGX Spark (GB10, SM121, 121 GiB unificados).

La propuesta central es servir un modelo multimodal de 35B con contexto de 1M de tokens en hardware de una sola GPU. Para lograrlo, FLARE aplica cuantización NVFP4 a los expertos enrutados del MoE (W4A16 en decode, W4A4 en prefill), mantiene una tabla PLE (probablemente un embedding o tabla de expertos latentes) en FP8 E4M3 sin pérdida alojada en RAM del host (19,1 GiB), usa MXFP8 para las capas GDN/QSA, KV cache calibrada en FP8 y conserva en BF16 las partes sensibles (expertos compartidos, HyperConnections, lm_head y visión).

El resultado es un paquete de despliegue con contrato de precisión bit-exacto entre ambas ramas, arranque en frío de 8,8 s (RTX 5090) y 21,3 s (DGX Spark), y un drafter paralelo de 7 tokens por ronda (RadixArk DFlash2). Es relevante ahora porque demuestra que un MoE multimodal de 35B con ventana de 1M puede caber y rendir en una GPU de 32 GiB, un umbral que hasta hace poco requería múltiples aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas híbridas (30 GDN + 10 QSA), 4-stream HyperConnections, 256 expertos enrutados top-8 + experto compartido |
| Parametros totales | 35B (según nomenclatura del ID; el paquete no desglosa el recuento exacto) |
| Parametros activos | 3B (según nomenclatura A3B del ID) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, W4A16 decode / W4A4 prefill), MXFP8 (GDN/QSA), FP8 E4M3 (tabla PLE, en RAM), FP8 KV calibrada, BF16 (expertos compartidos, HyperConnections, lm_head, visión), NVFP4 en cabeza del drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados en formato propietario de Flare (repo de 45,5 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido con 40 capas que combinan dos tipos de atención/secuencia: 30 capas GDN y 10 capas QSA, con HyperConnections de 4 flujos. El MoE tiene 256 expertos enrutados con top-8 más un experto compartido. La variante NVFP4 de la que parte el paquete aplica cuantización de 4 bits a los expertos enrutados; FLARE la sirve con W4A16 en decode (activaciones de 16 bits) y W4A4 en prefill. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO; estos datos no aparecen en la model card.

La innovación técnica del paquete está en el sistema de serving, no en el entrenamiento. FLARE mantiene la tabla PLE en FP8 E4M3 sin pérdida en RAM del host (19,1 GiB, con gather de 5,25 µs y coste cero de VRAM), lo que libera memoria de GPU. Usa KV cache calibrada en FP8 con escalas k_scale/v_scale de ModelOpt y compresión KV sin pérdida en CPU (opción `--lossless-kv-compression cpu` en la rama RTX 5090). La decodificación especulativa la aporta el drafter RadixArk DFlash2, de 5 capas y atención de bloque no causal, que genera 7 tokens borrador por ronda con cuantización NVFP4 en su cabeza. Toda la pila se compila con torch.compile y autotuning (9.872 kernels afinados en SM121).

## Capacidades

- Generación de texto y razonamiento de propósito general, con modo de matemáticas verificado en las pruebas de calidad del autor.
- Comprensión de imágenes (pipeline image-text-to-text): la model card reporta PASS en la prueba de visión con concurrencia de 4 imágenes.
- Generación de código: los benchmarks incluyen tareas de coding y generación completa de juegos HTML5.
- Contexto largo real: needles recuperados al 100% hasta 344.633 tokens en las pruebas del autor.
- Decodificación especulativa integrada con 7 tokens por ronda mediante DFlash2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card solo menciona ausencia de salidas CJK en las pruebas, no un listado de idiomas.

## Casos de uso

- Asistente de código en local para una sola RTX 5090: el paquete rinde 368,8 tok/s a C1 en coding (realwork, T=1.0) y 980,1 tok/s a C4, suficiente para autocompletado y generación de funciones en un IDE sin depender de la nube.
- Análisis de documentos largos con imágenes: con 1M de contexto y visión, se puede ingerir un informe de cientos de páginas con figuras y hacer preguntas sobre tablas y gráficos; la prueba de needles al 100% hasta 344K respalda la recuperación en contextos extensos.
- Servicio de atención al cliente multi-turno: la rama gb202 sirve C16 con 6,18 GiB de KV viva (495.616 tokens) y caché de prefijos de 28 GiB en CPU, lo que permite mantener muchas conversaciones concurrentes con TTFT cálido de 0,00 s.
- Generación de juegos HTML5 y prototipos web: la prueba realwork reporta 376,9–402,4 tok/s (pico de 496) generando juegos completos, útil para herramientas de prototipado rápido.
- Despliegue en borde con DGX Spark: la rama gb10-tp1 mantiene 5.976.064 tokens de KV viva en 61,7 GiB y rinde 73,4 tok/s a C1, adecuado para un servidor de inferencia de oficina o laboratorio con 121 GiB unificados.
- Razonamiento matemático por lotes: con 501,4 tok/s en matemáticas a C1 (abbench) y 98,5% en GSM8K-200, sirve para evaluar o resolver problemas aritméticos y algebraicos en pipelines de datos.
- Prellenado de contextos grandes: 24.182 tok/s de prefill a 8k y 26.732 tok/s a 64k en la RTX 5090 permiten indexar o resumir corpus extensos con latencias de 0,34 s a 2,41 s.

## Benchmarks y rendimiento

Resultados publicados por el autor para la rama gb202-tp1 (RTX 5090 32 GiB):

| Prueba | Resultado |
|---|---|
| GSM8K-200 (greedy, T=0) | 197/200 (98,5%), 1.968,4 tok/s agregados |
| Sanity / Math / Hard / Xtalk | 30/30 (math 20/20, hard 10/10), 8/8 C8 sin fugas |
| Visión (multimodal) | PASS con C=4 |
| Needles de contexto largo (10/50/90%) | 15/15 (100%) hasta 344.633 tokens |
| LIL Bench decode C=1 / C=16, contexto 0 | 220,2 / 1.607,7 tok/s |
| LIL Bench decode C=16, contexto 8k | 1.612,8 tok/s |
| LIL Coding pico (C=1) | 399,8 mediana / 433,4 máximo tok/s |
| Prefill 8k / 32k / 64k | 24.182 / 26.240 / 26.732 tok/s |
| abbench C1 / C4 / C16 | 320,8 / 643,8 / 1.608,6 tok/s |

Resultados para la rama gb10-tp1 (DGX Spark GB10, 121 GiB unificados):

| Prueba | Resultado |
|---|---|
| KV cache viva | 5.976.064 tokens (61,7 GiB, 825 slots) |
| abbench C1 (math / json / code2 / code) | 73,4 (91,0 / 83,6 / 78,4 / 77,6) tok/s |
| abbench C4 | 144,4 tok/s |

No se han publicado comparaciones directas con otros modelos en la información disponible; las referencias del autor son frente a BF16 (99,0% en GSM8K-200) y a RadixArk NVFP4 (98,5%).

## Requisitos de hardware

- VRAM para inferencia en RTX 5090: 22,9 GiB de pesos en GPU (24,54 GiB cargados) más 6,18 GiB de KV viva a C16; la tabla PLE (19,1 GiB) reside en RAM del host, no en VRAM.
- VRAM para inferencia en DGX Spark: 46,05 GiB cargados (22,9 GiB de pesos + 19,1 GiB de PLE en RAM) sobre 121 GiB unificados.
- GPU soportadas: RTX 5090 (GB202, SM120, 32 GiB) y DGX Spark (GB10, SM121, 121 GiB). No se mencionan A100, H100 ni otras generaciones.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB, con la salvedad de que exige una compilación de Flare con soporte `FP8_E4M3_GLOBAL` para la tabla PLE.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare run`), con ramas `gb202-tp1` y `gb10-tp1`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frío de 8,8 s (RTX 5090) y 21,3 s (DGX Spark); prefill de 0,34 s a 8k y 2,41 s a 64k en RTX 5090; decode de 220,2 tok/s a C1 y 1.607,7 tok/s a C16 en RTX 5090; 73,4 tok/s a C1 en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-FLARE (este paquete) | 35B totales / 3B activos | 1M | Apache 2.0 | Paquete Flare para RTX 5090 y DGX Spark |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 (según el paquete) | Pesos originales en Hugging Face |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | Variante NVFP4 en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | drafter de 5 capas | no aplica | no disponible | Drafter de decodificación especulativa |

La comparación se limita a las variantes del mismo modelo base citadas en la información; no se dispone de datos de modelos competidores de otros autores para contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El paquete no es un modelo entrenado: reproduce el comportamiento de Qwen4-35B-A3B bajo cuantización; cualquier sesgo del modelo base se hereda sin mitigación documentada.
- Riesgo de alucinación: no se documenta ninguna evaluación específica de factualidad; las pruebas del autor se centran en matemáticas, needles y visión.
- La tabla PLE se conserva en FP8 E4M3 sin recuantizar a NVFP4, lo que obliga a usar una compilación de Flare con soporte `FP8_E4M3_GLOBAL`; un runtime estándar no servirá estos pesos.
- Dependencia total del runtime Flare: no hay pesos en safetensors ni GGUF, ni soporte para vLLM, llama.cpp u Ollama, lo que limita la portabilidad y la integración en pilas existentes.
- Hardware restringido a Blackwell (SM120/SM121); no hay datos de funcionamiento en A100, H100 ni GPUs anteriores.
- Idiomas soportados no documentados; la model card solo verifica ausencia de salidas CJK en las pruebas, no una lista de idiomas.
- Las cifras de rendimiento son del autor y no han sido replicadas de forma independiente; el repo tiene 0 descargas y 0 likes en el momento de la consulta.
- La firma de producción exige aceptar la clave del publicador JMNI-Labs (`--dangerously-accept-publisher`) en scripts headless, un paso que conviene auditar antes de automatizar.
- Licencia Apache 2.0 permite uso comercial, pero el paquete depende de componentes de terceros (ModelOpt, RadixArk DFlash2) cuyas licencias no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-FLARE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
