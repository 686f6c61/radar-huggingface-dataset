# JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10

## Resumen

DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10 es un runtime core firmado y empaquetado por JMNI-Labs para el modelo base DeepSeek-V4.1-Flash-1214 (de DeepSeek) con un sidecar de steering (WARMIND-1214) integrado. No es un modelo entrenado desde cero, sino una exportación cuantizada y optimizada para inferencia en clústeres de 4× NVIDIA GB10 (DGX Spark / ASUS Ascent GX10, arquitectura SM121) con paralelismo tensorial TP=4 sobre RoCEv2 dual-rail ConnectX-7.

El artefacto resuelve un problema de despliegue: permite servir en un mismo clúster y en un mismo lote de decodificación dos modos seleccionables por petición HTTP. Con `steering_scale = 0.0` se obtiene el modelo base sin deriva (0.000000 de drift en top-3 logprobs), y con `steering_scale = 1.0` se activa el modo WARMIND-1214 con el sidecar de steering aplicado. El pipeline declarado es image-text-to-text, con cuantización MXFP4-CSF para expertos, cabeza draft NVFP4, cabeza Markov en FP8 y MLA en BF16, y una longitud de contexto declarada de 1.048.576 tokens.

Su relevancia es operativa: demuestra un perfil de servicio de 74,31 GiB por rango con caché KV de 37,2 millones de tokens, arranque en caliente de 24-28 s y throughput agregado de hasta 529 tok/s en decodificación sostenida con concurrencia 32. Todo el stack (Hyperflare, FlashInfer, recetas) está fijado a commits concretos y verificado con pruebas de memcheck y needle a 256K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLA (Multi-head Latent Attention), MoE con cuantización MXFP4-CSF en expertos, cabeza draft NVFP4 y cabeza Markov FP8 |
| Parametros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4-CSF (expertos), NVFP4 (cabeza draft), FP8 (cabeza Markov), BF16 (MLA) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `flare`) |
| Hardware objetivo | 4× NVIDIA GB10 (SM121), DGX Spark / ASUS Ascent GX10, RoCEv2 dual-rail CX7 |
| Paralelismo | TP=4 con row-shard-prefill, row-shard-attention y vocabulary-parallel-sampling |
| Decodificacion especulativa | MTP-only, 5 draft tokens, capacidad 192, presupuesto de grafo 80, verificación adaptativa alpha=1.0 |
| Concurrencia y prefill | max-concurrency 32, prefill-chunk-size 8192 |
| Huella GPU fija | 74,31 GiB por rango (478,4 MiB host mapeado, 133 grafos, 8.038 kernels) |
| Capacidad de cache KV | 37.224.448 tokens KV (31,0 GiB, 290.816 páginas, 8.805 slots de snapshot compartido) |
| Arranque en caliente | 24-28 s en 4 nodos |
| Tamano del repo | 522,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-V4.1-Flash-1214, un transformer con atención MLA (Multi-head Latent Attention) y capas MoE. Sobre ese modelo, JMNI-Labs aplica un proceso de cuantización y empaquetado específico para SM121: los expertos se comprimen con MXFP4-CSF (`--expert-scale-compression csf`), la cabeza draft de especulación usa NVFP4, la cabeza Markov usa FP8 y las capas MLA se mantienen en BF16. La decodificación especulativa es MTP-only (Multi-Token Prediction) con 5 tokens draft, capacidad de 192 tokens especulativos y un presupuesto de grafo de 80, con verificación adaptativa de alpha=1.0.

El componente diferencial es el sidecar de steering `warmind-1214-steering.safetensors` (668,1 KiB, SHA-256 `eef3a7cb1d606a58d311ce4ec611592b12ca3ad417dbf4ea783d009582c21b3f`), que se aplica únicamente cuando `steering_scale = 1.0`. El aislamiento de caché de prefijo está salteado por parámetro, de modo que las peticiones con distintos valores de steering no comparten prefijos cacheados. El paquete incluye firma Ed25519 del publicador JMNI-Labs (SHA-256 `db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La rebuild de 2026-12-15 (PR #540 de flashinfer) corrige un deadlock de mbarrier en `UnifiedPrefillMGKernel` bajo `swa32_pipe` en SM121 y fija el stack a `hyperflare-inference e0fb64c`, `hyperflare-recipes ae249fe0`, `flashinfer 5a4a83cd`, `torch 2.14.1+cu132` y `triton 3.8.0`.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado).
- Modo thinking habilitado en el benchmark de coding Tetris (max_tokens=16384).
- Decodificación especulativa MTP con verificación adaptativa para reducir latencia.
- Steering seleccionable por petición HTTP mediante `core_parameters.steering_scale` (0.0 = modelo base sin deriva, 1.0 = WARMIND-1214).
- Aislamiento de caché de prefijo salteado por parámetro para coexistencia de ambos modos en el mismo lote.
- Contexto largo verificado con needle a 256K (cold needle PASS con cached_tokens=0).
- Capacidad de generación de código evaluada con el benchmark Tetris Coding.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Servicio dual en producción con A/B de steering: el mismo clúster TP=4 atiende peticiones en modo stock y en modo WARMIND-1214 en el mismo lote de decodificación, permitiendo comparar comportamientos sin desplegar dos infraestructuras.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto y needle verificado a 256K, el modelo puede ingerir contratos, expedientes o bases de código completas en una sola pasada con TTFT de 20,67 s a 256K.
- Atención al cliente multi-turno con concurrencia alta: con max-concurrency 32 y 529 tok/s agregados a C=32 en contexto 0K, es adecuado para colas de conversaciones simultáneas con latencia predecible.
- Generación de código asistida: el benchmark Tetris Coding con thinking habilitado muestra 120,83 tok/s medianos por petición a C=1, útil para asistentes de código interactivos.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite tareas de descripción, extracción y razonamiento sobre pares imagen-texto.
- Evaluación de seguridad y alineamiento mediante steering: el sidecar permite activar y desactivar el comportamiento steerado por petición, facilitando estudios comparativos con drift cero verificado en modo base.
- Despliegue en infraestructura de borde con DGX Spark: el perfil de 74,31 GiB por rango y arranque de 24-28 s encaja en clústeres de 4 nodos GB10 con memoria unificada de 128 GB.

## Benchmarks y rendimiento

Cold prefill (4× GB10 TP=4, clúster en vivo, RoCEv2 dual-rail CX7, Engram en disco 1 GiB):

| Contexto | Prompt tokens | TTFT (s) | tok/s cliente | Notas |
|---|---:|---:|---:|---|
| 8K | 8.190 | 0,86 | 9.548 | LIL 0.9.1 scout integrado |
| 32K | 32.253 | 2,86 | 11.290 | 5/5 PASS (11.269-11.332) |
| 64K | 64.348 | 5,50 | 11.695 | 5/5 PASS (11.415-11.435) |
| 128K | 128.512 | 11,01 | 11.673 | 5/5 PASS (11.644-11.766) |
| 256K (needle) | 245.585 | 20,67 | 11.881 | Cold needle PASS (cached_tokens=0) |

Decodificación agregada sostenida (tok/s, temperature=1.0, duración 20 s):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 | C=32 |
|---|---:|---:|---:|---:|---:|---:|
| 0K | 76,0 | 115,3 | 174,0 | 261,7 | 363,2 | 529,2 |
| 8K | 75,1 | 112,2 | 167,7 | 254,5 | 373,0 | 545,1 |
| 64K | 72,7 | — | — | — | 360,1 | — |
| 128K | 74,5 | — | — | — | 371,0 | — |

Tetris Coding Benchmark (max_tokens=16384, thinking habilitado):

| Carga | tok/s por petición | tok/s agregado | Consistencia |
|---|---:|---:|---|
| C=1 (3 ejecuciones) | 120,83 mediana (121,75 pico, 117,83 mínimo) | 120,83 | stdev 2,05 tok/s |
| Wave 4 | No disponible (dato truncado en la información) | No disponible | No disponible |

Pruebas de verificación de la rebuild: PR #540 SM121 GPU test suite 44/44 PASS; compute-sanitizer memcheck 0 errores GPU (max_abs_diff=0,000122); warmind_verify.py --expect-duo 4/4 PASS con 0,000000 de drift; 9/9 prefills en frío alternando 0.0/1.0 en 32K/64K/128K hasta 12.595 tok/s a 128K; needle a 32K PASS a 11.502 tok/s y a 256K PASS a 12.169 tok/s.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 74,31 GiB por rango GPU (4 rangos en TP=4), más 478,4 MiB de host mapeado y 1 GiB de caché de filas Engram en disco.
- GPU recomendadas: 4× NVIDIA GB10 (SM121) en DGX Spark o ASUS Ascent GX10, con RoCEv2 dual-rail ConnectX-7 y tope de reloj 0-2350 MHz.
- Cabe en GPU de consumo (RTX 4090, etc.): no, el perfil está diseñado exclusivamente para el clúster GB10 SM121 de 4 nodos.
- Opciones de despliegue: runtime `flare` (Hyperflare / Flare de NVIDIA), con flags específicos de perfil (memory-limit=-4GiB, max-concurrency 32, mtp-draft-tokens 5, embedding-table-storage disk, etc.). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,86 s a 8K y 20,67 s a 256K; decodificación de 76 tok/s a C=1 y 529 tok/s agregados a C=32; arranque en caliente de 24-28 s en 4 nodos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10 (este) | No disponible | 1.048.576 | 529 tok/s agregados C=32; TTFT 20,67 s a 256K | MIT | Hugging Face, runtime flare TP=4 GB10 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| jcartu/WARMIND-1214-Steering-Sidecar | Sidecar de 668,1 KiB | No aplica | No aplica | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base y sidecar en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para 4× GB10 SM121 con TP=4; no es portable a otras GPU sin reexportación.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo (522,1 GB).
- No se documentan idiomas soportados ni evaluación multilingüe.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar calidad de forma independiente.
- El modo steering (`steering_scale = 1.0`) modifica el comportamiento del modelo; su efecto sobre seguridad y alucinación no está documentado.
- La rebuild de 2026-12-15 corrige un deadlock en SM121 bajo `swa32_pipe`; versiones anteriores del stack pueden presentar ese fallo.
- La licencia MIT del artefacto no garantiza que el modelo base DeepSeek-V4.1-Flash-1214 tenga la misma licencia; debe verificarse antes de uso comercial.
- El perfil de memoria depende de flags concretos (`--memory-limit=-4GiB`, Engram en disco de 1 GiB); omitirlos altera la huella y la capacidad de caché KV.
- El benchmark Tetris Coding está truncado en la información disponible (Wave 4 sin datos completos).
- No se documenta soporte de tool calling, agentes ni function calling, lo que limita su uso en pipelines agénticos sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1214-WARMIND-DUO-FLARE-GB10
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Sidecar de steering: https://huggingface.co/jcartu/WARMIND-1214-Steering-Sidecar
- Repositorio Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Pull request FlashInfer #540: https://github.com/local-inference-lab/flashinfer/pull/540
