# AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp

## Resumen

DeepSeek-V4.1-Flash-AX8860-llama.cpp es un paquete de artefactos de ejecución publicado por AXERA-TECH para desplegar el modelo DeepSeek-V4.1-Flash sobre cuatro aceleradores NPU AX8860 mediante una versión estática de `llama.cpp` con backend `ggml-axera` (AXCL 3.1.0). No contiene los pesos del modelo: el repositorio, de 0,3 GB, solo aloja binarios, un shell GGUF sin tensores de 5,1 MB para el tokenizador, kernels `.axmodel` compilados en modo Strict-AOT y scripts de arranque.

El modelo base es un transformer MoE de 40 capas con atención MLA, ventana deslizante SWA-128, atención dispersa CSA2, 384 expertos con paralelismo de expertos EP4 (96 expertos por chip, `top_k=6`) y mHC de 4 flujos. Los pesos oficiales en safetensors NVFP4 (476 GB) se descargan por separado y `ggml-axera` los desempaqueta en tiempo de carga a MXFP4/MXFP8 nativos de la NPU.

Su relevancia radica en que demuestra inferencia de un MoE de gran escala sobre hardware NPU de consumo profesional, con decodificación especulativa nativa (DSpark MTP de 3 capas más cabezal Markov de bajo rango y N-gram en CPU), servicio HTTP compatible con OpenAI y concurrencia de hasta 8 peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, SWA-128, atención dispersa CSA2 y mHC de 4 flujos (40 capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (384 expertos, `top_k=6`, EP4 con 96 expertos por chip) |
| Longitud de contexto | 4K por slot × 8 slots = 32K por defecto; validado a nivel de operador hasta 256K |
| Tipos de cuantizacion | NVFP4 (pesos upstream), MXFP4, MXFP8, BF16 (router y mHC) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors NVFP4 (upstream, no incluidos); GGUF shell sin tensores para tokenizador; `.axmodel` para kernels NPU |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina atención multi-cabeza latente (MLA) con ventana deslizante de 128 tokens y atención dispersa CSA2, sobre 40 capas. El bloque MoE tiene 384 expertos con `top_k=6` y se reparte con paralelismo de expertos EP4 (96 expertos por NPU). El bloque mHC opera con 4 flujos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica del paquete reside en la capa de ejecución: `ggml-axera` realiza un desempaquetado sin pérdida de los safetensors NVFP4 a MXFP4/MXFP8 nativos mediante `pread` con `mmap` cero y 12 hilos AVX2 con `PSHUFB`, con un arranque en frío de 152–167 s en 4 tarjetas. La decodificación especulativa combina el MTP DSpark nativo de 3 capas (`mtp.0/1/2`), un cabezal Markov bigrama de bajo rango AVX2 (`rank=256`, `TopK=1024`, 0,44 ms) y N-gram en CPU, con anchura de borrador adaptativa `K(C) = [5, 5, 3, 3]` y un `carry_pool` transaccional en hardware sin repetición. El AllReduce C2C nativo de 2 saltos entre las cuatro tarjetas suma 7,75 ms en las 40 capas.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento y matemáticas, con picos de decodificación especulativa en dominios matemáticos (42,6–43,9 tok/s a C=1).
- Atención de contexto largo validada a nivel de operador hasta 256K tokens (índice disperso C2F en dos fases, coste constante de 41,5 ms en 40 capas).
- Servicio HTTP compatible con OpenAI (`endpoints_compatible`), con SSE de extremo a extremo.
- Concurrencia multi-petición de 1 a 8 slots (`-np 1..8`) con KV unificado (`--kv-unified`).
- Decodificación especulativa sin pérdida integrada (DSpark MTP + Markov + N-gram).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Servicio de chat en producción sobre NPU: el paquete expone un servidor HTTP compatible con OpenAI con 8 slots de 4K tokens, adecuado para atender conversaciones multi-turno con reutilización de prefijo KV (TTFT de 0,15–0,35 s con 1,2K–1,6K tokens de prefijo en caché).
- Razonamiento matemático de alto rendimiento: con decodificación especulativa DSpark, el modelo alcanza 42,6–43,9 tok/s por usuario a C=1 en dominios de alta tasa de acierto, lo que lo hace viable para resolución de problemas paso a paso.
- Procesamiento de documentos largos en modo operador: la validación de C2F hasta 256K con coste de atención constante permite planificar pipelines de resumen o extracción sobre documentos extensos, aunque el servidor distribuido limita por defecto a 32K.
- Despliegue en entornos con restricciones de GPU: al ejecutarse sobre 4×AX8860 con 75 GiB por tarjeta en modo nativo, sirve como alternativa a clústeres de GPU para inferencia de MoE de gran escala.
- Evaluación comparativa de cuantizaciones: el paquete incluye un modo experimental MXFP4 (`PRECISION=mxfp4`) que permite medir el compromiso entre velocidad (hasta 83,9 tok/s agregados a C=8) y calidad en tareas de edición de código.
- Integración en pipelines de CI/CD para verificación de modelos: los binarios estáticos con commit fijado (`BIN_COMMIT`, `KERNELS_COMMIT`) y los ficheros `SHA256SUMS`/`WEIGHTS.md5` permiten reproducibilidad en despliegues automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento medidos por el autor sobre 4×AX8860 (LPDDR5X a 7496 Mbps, 959,49 GB/s agregados, 476 GB de pesos reales, decodificación greedy, SSE HTTP) son:

| Modo | Concurrencia | K(C) | Decode por usuario | Throughput agregado | TTFT medio | MBU end-to-end |
|---|---|---|---|---|---|---|
| Native | C=1 (4 dominios) | 5 | 27,26 tok/s | 27,26 tok/s | ~0,31 s | 62,2% |
| Native | C=1 (matemáticas, pico) | 5 | 42,63–43,88 tok/s | 42,6–43,9 tok/s | 0,308 s | 62,2% |
| Native | C=2 | 5 | 25,02 tok/s | 50,05 tok/s | 0,523 s | 63,9% |
| Native | C=4 | 3 | 15,25 tok/s | 60,98 tok/s | 0,988 s | 65,6% |
| Native | C=8 | 3 | 9,88 tok/s | 79,05 tok/s | 1,447 s | 68,8% |
| MXFP4 | C=1 (media / pico) | 5 | 33,30 / 50,50 tok/s | 33,3–50,5 tok/s | 0,285 s | 64,0% |
| MXFP4 | C=2 | 5 | 31,20 tok/s | 62,39 tok/s | 0,447 s | 68,4% |
| MXFP4 | C=4 | 3 | 15,55 tok/s | 62,19 tok/s | 0,780 s | 67,9% |
| MXFP4 | C=8 | 3 | 10,49 tok/s | 83,93 tok/s | 1,365 s | 72,3% |

Prefill de 2K–2,7K tokens en frío: 189–191 tok/s (T=32). Sin especulación, la velocidad base es de 12,78 tok/s (Native) y 15,90 tok/s (MXFP4) a C=1.

## Requisitos de hardware

- Aceleradores: 4×AX8860 por PCIe (120 GiB CMM por tarjeta; ocupación nativa en régimen estable ~75 GiB por tarjeta).
- Host: x86-64 Linux con AVX2+FMA y `glibc >= 2.38` (Ubuntu 24.04), RAM recomendada ≥ 64 GB.
- Software: AXCL 3.1.0 con firmware V0.13.0 (`libaxcl_engine.so`, `libaxcl_sys.so`, `libaxccl.so` en `/usr/local/axhelix/lib`, sobrescribible con `AXCL_LIB_DIR`).
- No cabe en GPU de consumo: los 476 GB de pesos NVFP4 requieren los 4 chips NPU, y no se documenta despliegue sobre GPU.
- Despliegue: binario estático `llama.cpp` con backend `ggml-axera`, servidor HTTP compatible con OpenAI y scripts de arranque incluidos en el repositorio.
- Latencia y throughput: ver tabla de benchmarks; arranque en frío de 152–167 s en las 4 tarjetas; AllReduce C2C de 7,75 ms en 40 capas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-AX8860-llama.cpp | no disponible (384 expertos, `top_k=6`) | 32K por defecto (hasta 256K validado a nivel de operador) | MIT | Repositorio de artefactos de ejecución; pesos upstream aparte |
| deepseek-ai/DeepSeek-V4.1-Flash | no disponible | no disponible | MIT | Pesos safetensors NVFP4 oficiales (476 GB) |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | no disponible | no disponible | MIT | Pesos NVFP4 oficiales para `ggml-axera` |

No se dispone de información sobre modelos alternativos de la misma categoría (mismo tamaño o tarea) en la documentación proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye los pesos: sin descargar los 476 GB de `nvidia/DeepSeek-V4.1-Flash-NVFP4` o `deepseek-ai/DeepSeek-V4.1-Flash` el paquete no es funcional.
- El modo experimental `PRECISION=mxfp4` aplica cuantización RTN sin calibración sobre atención densa y mHC, con riesgo de degradación repetida en reescritura de código (`CODE_EDIT`); el autor recomienda `PRECISION=native` para producción sin pérdida.
- La ventana de contexto del servidor distribuido está limitada por defecto a 4K por slot × 8 slots (32K); la programación C2F para contextos largos aún no está integrada en el servidor C++.
- El MBU medido sobreestima el rendimiento real en textos con sesgo de enrutamiento: el autor estima una desviación del 5%–10% respecto a la media uniforme.
- Idiomas soportados limitados a chino e inglés; no se documenta cobertura multilingüe adicional.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- Requiere hardware específico (4×AX8860) y AXCL 3.1.0; no es portable a GPU convencional según la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Repositorio: https://huggingface.co/AXERA-TECH/DeepSeek-V4.1-Flash-AX8860-llama.cpp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Pesos NVFP4 recomendados: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
