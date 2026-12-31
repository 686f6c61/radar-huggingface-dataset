# LogicBombaklot/llama.cpp-m2ultra-pimpq-kernel-patches

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un parche de código fuente y utilidades de compilación para `llama.cpp` orientados a optimizar la inferencia de los modelos DeepSeek-V4.1-Flash-1214-PIMP-Q-v6.4-RCO y Ling-3.3-Flash-PIMP-Q-RCO sobre Apple Silicon. Lo publica el usuario LogicBombaklot bajo licencia MIT y está pensado para el Mac Studio M2 Ultra con 192 GiB de memoria unificada y 60 núcleos de GPU, la máquina de referencia con la que se midieron los benchmarks.

El parche introduce kernels Metal personalizados (atención MLA, `kernel_mul_mm_id` con planificación M-split de 4 vías, indexador Lightning, conv1d KDA dividida en tiempo), rutas de atención dispersa CSA, decodificación especulativa DSpark/DFlash con muestreo por rechazo en `O(V+K)` y optimizaciones de caché de contexto largo. Sobre `llama.cpp` commit `6a72ead`, el autor reporta mejoras de hasta +56,6% en prefill de 81,9K tokens y +29% en agregado con DSpark para DeepSeek-V4.1-Flash.

Es relevante porque cuantiza el coste de ejecutar modelos MoE grandes con contexto muy largo en hardware Apple, un entorno donde las rutas Metal de llama.cpp aún carecen de muchas de estas optimizaciones; el parche es un diff único y sin conflictos, con scripts de compilación y lanzamiento portables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parche de kernels Metal y código de tiempo de ejecución sobre `ggml-org/llama.cpp` commit `6a72ead`; no contiene modelo |
| Parametros totales | No aplica (no contiene pesos del modelo) |
| Parametros activos | No aplica (no contiene pesos del modelo) |
| Longitud de contexto | Depende del modelo objetivo: soporte de `1M` de KV nativo en `f16` para Ling-3.3-Flash y caché `262K` en pruebas de DeepSeek-V4.1-Flash |
| Tipos de cuantizacion | Cuantizaciones del ecosistema llama.cpp; el parche menciona rutas optimizadas para `IQ2_XS`, `Q8_0`, `Q6_K` y `MXFP4` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica; distribución como `git diff` (`m2ultra_pimpq_llama_cpp.patch`) y scripts shell, sin binarios ni pesos |

## Arquitectura y entrenamiento

El artefacto es un conjunto de modificaciones a `ggml-metal`, `common/`, `src/models/` y `tools/server/` de `llama.cpp`. Las optimizaciones compartidas incluyen un kernel `kernel_flash_attn_ext_mla` con cabezas colapsadas `QM=16` mediante `simdgroup_matrix` (`dk=512, dv=512`), `has_sinks` sin sobrecoste, chunking split-KV en dos regímenes y rutas directas de filas dispersas (`kv_rows`, `spidx`). También un `kernel_mul_mm_id` con M-split de 4 vías, planificación expert-major (`GGML_METAL_MM_ID_SWIZZLE=1` por defecto), selección automática de tile `nr1=64`, fusión dual Gate+Up en `IQ2_XS` sin spill y ajuste de decodificación de `wo_a`/`wo_b` para `Q8_0`/`Q6_K`. El muestreo por rechazo pasa de un escaneo lineal `O(V×K)` a una tabla `thread_local`, ahorrando 7,0 ms/paso con `LLAMA_DSPARK_TOP_K=128` y vocabulario de 129.280 tokens.

En DeepSeek-V4.1-Flash se añaden fusiones de mezclas `mHC` (reducción de 4,53× con `n=6` y 5,6× en `pp512`, con precisión de `pp512` mejorada 500×), fusión sin copia `REPEAT+CONCAT` (elimina 38 copias intermedias en capas `CSA2`, 1,89× más rápido con `n=6`) y compartición de máscaras y `comp_k` entre capas (`comp_k` de 38 a 4, `kq_mask` de 38 a 8). En Ling-3.3-Flash (`bailingmoe3`) se integra el indexador CSA Lightning (`Ling-3.3-flash-CSA-Indexer.gguf` mediante `LLAMA_BAILING_CSA_INDEXER`, con `kpool=4` y `top_k=2048`), atención dispersa directa y conv1d causal KDA dividida en tiempo con tiles de 64 tokens (4,93× más rápida: de 180,6 a 36,7 ms). El parche activa además `swa_bound` para todos los drafters de ventana deslizante completa (`bailingmoe3` y `deepseek41`) y expone `draft_verif_steps`, `draft_ms` y `draft_inject_ms` en las métricas de `/v1/chat/completions`. No hay detalles de entrenamiento por tratarse de un parche de inferencia.

## Capacidades

- Optimización de prefill, decodificación y contexto largo sobre Metal en Apple Silicon para DeepSeek-V4.1-Flash-1214-PIMP-Q y Ling-3.3-Flash-PIMP-Q.
- Fusión de grafos para mezclas `mHC`, pre-normalización y operaciones `REPEAT+CONCAT`.
- Atención MLA con cabezas colapsadas y rutas de atención dispersa por filas (`kv_rows`, índice Lightning).
- Muestreo por rechazo probabilístico en `O(V+K)` manteniendo el muestreo exacto de Leviathan.
- Decodificación especulativa DSpark/DFlash con límite `LLAMA_DSPARK_TOP_K` y registro `LLAMA_DSPARK_CONF_LOG=1`.
- Compartición de máscaras y caché entre capas para prefill no gather, con limpieza en el límite de poda de prefijo.
- Caché híbrida de prompts y checkpoints para reutilización en turnos posteriores.
- Scripts de construcción y lanzamiento que aplican el parche sobre `6a72ead` y compilan `llama-server` y `llama-bench` en modo Release con shaders Metal incrustados.
- Soporte de `BACKBONE_BAILINGMOE3` en el runtime de decodificación especulativa.

## Casos de uso

- Servicio de inferencia local de contexto largo en Mac Studio: los scripts `launch_deepseek_v41_m2ultra.sh` y `launch_ling33_m2ultra.sh` arrancan `llama-server` con `-b`/`-ub` autoajustados y caché por checkpoints, útil para ejecutar el modelo objetivo sin depender de GPUs CUDA.
- Análisis de documentos extensos: con prefill de 81,9K a 611,1 t/s y 163,7K a 581,1 t/s en Ling-3.3-Flash, permite procesar contratos, informes o código con ventanas de hasta 1M de tokens y reutilización de cache en turnos posteriores (0,39 s de receso en RAM en el turno 2).
- Razonamiento conversacional de larga duración: la caché híbrida y la poda de prefijo reducen recomputación en sesiones multiplazo con KV de 262K en `f16`.
- Inferencia con decodificación especulativa en producción: el muestreo por rechazo en `O(V+K)` ahorra 7,0 ms por paso, lo que es apreciable en generación de texto con top-p alto y vocabulario de 129.280 tokens.
- Desarrollo y experimentación con llama.cpp en Apple Silicon: sirve como base de partida para medir kernels Metal, comparar configuraciones `MM_ID_SWIZZLE` y `nr1=64`, y evaluar fusiones de grafos.
- Integración en pipelines de agentes: las métricas de DSpark por petición (`draft_verif_steps`, `draft_ms`) permiten instrumentar latencias y detectar cuellos de botella en cargas de múltiples pasos.
- Evaluación de modelos MoE con atención dispersa: el indexador CSA y el soporte `bailingmoe3` permiten reproducir su despliegue en entornos sin GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en el sentido habitual (MMLU, HumanEval, GSM8K) en la información disponible. Los datos aportados son mediciones de rendimiento de inferencia sobre Mac Studio M2 Ultra con 192 GiB y 60 núcleos de GPU.

DeepSeek-V4.1-Flash-1214-PIMP-Q-v6.4-RCO (`temp=1.0, top_p=1.0, top_k=0`):

| Carga | Base | Con parche | Mejora |
|---|---|---|---|
| `llama-bench` `pp512` / `pp2048` | 303,1 / 330,9 t/s | 398,7 / 471,7 t/s | +31,6% / +42,5% |
| `llama-bench` `tg64` (`n=1`, sin draft) | 28,19 t/s | 32,18 t/s | +14,2% |
| DSpark 3 semillas (`agg` / `mean`) | 27,35 / 31,75 t/s (`greedy`) | 35,27 / 37,87 t/s (`prob k=128, n=5, p=0,45`) | +29,0% / +19,3% |
| Razonamiento `Core-5` aislado (`262K` KV `f16`) | 27,89 t/s de media (80%) | 34,41 t/s de media (100%; `C02` +58,6%) | +23,4% |
| Prefill texto real 81,9K (`-b 8192 -ub 8192`) | 390,2 t/s (210,0 s) | 611,1 t/s (134,1 s; 3/3 needles) | +56,6% |
| Prefill texto real 163,7K (`-b 8192 -ub 8192`) | — | 581,1 t/s (281,7 s; 3/3 needles) | receso de 0,39 s en RAM en turno 2 |

Ling-3.3-Flash-PIMP-Q-RCO (`temp=1.0, top_p=0,95, top_k=20`, KV `f16` de 1M):

| Carga | Base | Con parche | Mejora |
|---|---|---|---|
| DSpark 3 semillas (`agg` / `mean`) | 31,43 / 34,27 t/s (`Q8_0 greedy`) | Sin dato completo en el extracto | — |
| Conv1d KDA causal (dividida en tiempo) | 180,6 ms | 36,7 ms | 4,93× |
| Prefill decay quadrático | — | Plano en ~255–262 t/s hasta 175K+ tokens | — |

## Requisitos de hardware

- Plataforma de referencia: Apple Mac Studio M2 Ultra, 192 GiB de memoria unificada, 60 núcleos de GPU.
- No requiere binarios ni pesos propios: hace falta descargar los pesos GGUF de DeepSeek-V4.1-Flash-1214-PIMP-Q y Ling-3.3-Flash-PIMP-Q por separado, además del archivo de índice `Ling-3.3-flash-CSA-Indexer.gguf` para Ling-3.3-Flash.
- El soporte de `262K` de KV en `f16` para DeepSeek y `1M` de KV en `f16` para Ling-3.3 implica un consumo de memoria unificada elevado; el autor solo reporta valores con 192 GiB.
- No se reportan mediciones en GPUs CUDA ni en Apple Silicon de menor tamaño.
- Despliegue mediante `llama.cpp` (`llama-server`, `llama-bench`), compilado con `build_m2ultra.sh` en Release con shaders Metal incrustados sobre el commit `6a72ead`.
- Variables de entorno relevantes: `GGML_METAL_MM_ID_SWIZZLE=1`, `LLAMA_DSPARK_TOP_K`, `LLAMA_DSPARK_CONF_LOG=1` y `LLAMA_BAILING_CSA_INDEXER`.
- Latencia y throughput: ver la tabla de benchmarks anterior (prefill de 581,1 t/s a 163,7K tokens, decodificación de 32,18 a 37,87 t/s según modo).

## Comparativa con modelos similares

No disponible. El artefacto es un parche de kernels para `llama.cpp` en Apple Silicon y no un modelo; no hay comparativas equivalentes publicadas en la información disponible.

## Limitaciones y advertencias

- Es un parche de código fuente: no incluye pesos, binarios precompilados ni modelos. Sin los GGUF objetivo no hace nada.
- Está anclado al commit `6a72ead` de `ggml-org/llama.cpp`; cambios posteriores en `ggml-metal`, `common/` o `src/models/` pueden romper la aplicación del diff.
- Las optimizaciones se validaron únicamente en M2 Ultra de 60 núcleos con 192 GiB; el rendimiento en otros chips Apple Silicon o configuraciones de memoria reducida no está medido en la información disponible.
- Los benchmarks se tomaron con configuraciones concretas (`temp=1.0`, `top_p`, `top_k`, `-b`/`-ub 8192`, `n=5`, `p=0,45`); no hay datos sobre otras combinaciones.
- El muestreo por rechazo en `O(V+K)` mantiene el algoritmo de Leviathan, pero cualquier discrepancia numérica en la tabla LUT frente al escaneo lineal no está documentada.
- Algunas rutas son opcionales (`LLAMA_DSPARK_TOP_K`, `LLAMA_DSPARK_CONF_LOG`, `LLAMA_BAILING_CSA_INDEXER`) y requieren activación manual; sin ellas se pierde parte de la ganancia.
- Licencia MIT: permite uso comercial del parche, pero las licencias de los pesos objetivo (DeepSeek y Ling) son independientes y no se aclaran en la información disponible.
- Repositorio sin descargas ni likes en el momento de la consulta y con una única actualización el mismo día de creación; sin revisión de terceros ni pruebas de estabilidad en producción.
- No hay datos de sesgo, alucinación ni cobertura de idiomas del parche, porque estas propiedades dependen del modelo cargado.

## Enlaces

- Hugging Face: https://huggingface.co/LogicBombaklot/llama.cpp-m2ultra-pimpq-kernel-patches
- Repositorio base: https://github.com/ggml-org/llama.cpp (commit `6a72ead`, PR `#34041`)
