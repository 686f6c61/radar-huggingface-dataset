# Levier-IA/Qwen4-35B-A3B-XENO-v7e4

## Resumen

Qwen4-35B-A3B-XENO-v7e4 es una redistribución del modelo base Qwen/Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales, ~3B activos) publicada por Levier-IA. No es un fine-tune: es una recompresión sin pérdida (bit-exact) del checkpoint BF16 original a un formato propietario denominado XNT1 en su variante mode 3 (v7e4), con codificación de rango de 4 flujos intercalados y fallback raw para bloques incompresibles.

El interés de esta ficha es logístico más que algorítmico: el repo ocupa 75,45 GB frente a los 113,65 GB del BF16 original (66,39%), sin ningún fichero .safetensors en disco, y declara 0 discrepancias SHA-256 sobre 1.466 tensores y 3.468.182 bloques. El autor reporta 38,59 GB/s de decodificación en kernel CUDA sm_121 (Blackwell, DGX Spark GB10) y serving con contexto de 512K tokens.

La relevancia práctica es acotada: el modelo solo se puede servir con el stack XNT1 del autor (libxeno_xnt_cuda_v3 / xeno_v2 + tensorfold), por lo que no es un artefacto desplegable en vLLM, llama.cpp u Ollama. Para el resto de usuarios, el modelo útil es el Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`, derivado de Qwen/Qwen4-35B-A3B) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 512K tokens (configuración de serving certificada: 524.288 ctx) |
| Tipos de cuantizacion | No cuantizado: BF16 puro recomprimido sin pérdida en XNT1 mode 3 (v7e4) |
| Idiomas soportados | en, fr, zh |
| Licencia | apache-2.0 |
| Formato de pesos | XNT1 (`mode 3` v7e4, 4-stream range coding; `mode 2` raw fallback); 0 ficheros `.safetensors` en disco, 33 ficheros `.safetensors.xnt` |

Datos adicionales del repositorio: tamaño 75.451.673.985 B (75,45 GB), 1.466 tensores, 978 tensores BF16, 3.468.182 bloques; `config.json` sin `quantization_config`; creado el 2026-12-21, 0 descargas y 1 like en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. Esta release no modifica pesos ni añade entrenamiento: el autor declara que cada tensor conserva su digest SHA-256 BF16 original en la cabecera JSON de XNT1, verificado con 0/1.466 discrepancias tanto en CUDA sm_121 como en CPU ARMv9.2 NEON (`xeno_v2`).

La innovación técnica está en la capa de compresión, no en el modelo: codificación de rango de 4 flujos intercalados (mode 3, v7e4) frente al mode 1 (v7e) de un solo flujo de la release previa `ichibanm/Qwen4-35B-A3B-XENO`. El cambio afecta a 3.468.128 bloques y añade solo +73,56 MB (+0,0976%) sobre 75,45 GB, a cambio de 2,89× más rendimiento en el kernel GPU (13,36 → 38,59 GB/s) y 1,40× en CPU optimizada (4,17 → 5,82 GB/s). El kernel `cuda_v3` reporta 0 B de stack, 0 B de spill, 40 registros y 4.608 B de memoria compartida SoA; el pico por shard es de 40,26 GB/s (shard 23).

No se dispone de información sobre datos de entrenamiento, composición del dataset, RLHF/DPO ni sobre el proceso de entrenamiento del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas; no se detallan en la model card de esta release).
- Capacidades multilingües limitadas a inglés, francés y chino según los metadatos de idioma; el autor reporta una prueba en vivo de `/v1/chat/completions` en francés con resultado PASS.
- Serving con contexto largo: configuración certificada con 524.288 tokens, `PARALLEL=8`, `DECODE_GRAPH=1` y pool KV de 47,4 GiB tras reserva de 2,0 GiB (8.717 páginas / 31,55 GiB).
- Evaluación de calidad declarada por el autor: 7/7 en `quality_check.py` y 20/21 en `hard_quality_eval.py` (math 6/6, code 4/5, logic 3/3, struct 3/3, longctx 1/1, prose_sampled 3/3; medias dist2=0,970, dist3=0,997).
- Hot-swap en vivo de un banco Sidecar GPU de 4 slots (verificado con `alpha=0.0`).
- No se documentan en esta ficha capacidades de tool calling, function calling, agentes, visión ni audio; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue en DGX Spark GB10 con presupuesto de disco ajustado: el formato XNT1 reduce el checkpoint de 113,65 GB a 75,45 GB y permite arranque en frío en 40,3 s cargados (40,77 s wall), frente a 57,6 s del BF16 sin comprimir y 458,3 s del decodificador Zig NEON en CPU.
- Serving de contexto largo (512K) en un único nodo: con `PARALLEL=8` y el pool KV configurado, el modelo sostiene 448,75 tok/s agregados en x8 con TTFT de 191,5 ms y TPOT de 17,15 ms, adecuado para análisis de documentos extensos o repositorios completos.
- Evaluación de pipelines de compresión sin pérdida: el repositorio sirve como caso de estudio reproducible de recompresión bit-exact con verificación SHA-256 sobre 1.466 tensores y métricas de kernel (PTXAS, throughput por shard).
- Investigación en decodificación acelerada en Blackwell: los datos de `cuda_v3` en sm_121 (38,59 GB/s de kernel, 2,654 GB/s en wall incluyendo mmap H2D/D2H) permiten comparar el coste real de la compresión frente al ancho de banda efectivo.
- Servicio multilingüe en inglés, francés y chino: el endpoint `/v1/chat/completions` está verificado en francés y el modelo base cubre los tres idiomas declarados.
- Benchmarking de serving con `bench_openai.py`: útil para comparar configuraciones de contexto (512K frente a 262K) y concurrencia (x1 a x8) en hardware GB10.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son de rendimiento del decodificador XNT1 y del serving en DGX Spark GB10:

| Decoder | Formato | Tiempo total | Throughput | Aceleración vs CPU stock |
|---|---|---:|---:|---:|
| CPU stock (`libxeno_stock.so`) | mode 1 original | 35,693 s | 3,184 GB/s | 1,00× |
| CPU opt (`xeno_v2`, ARMv9.2 NEON) | mode 1 original | 27,267 s | 4,168 GB/s | 1,31× |
| CPU opt (`xeno_v2`, ARMv9.2 NEON) | mode 3 (v7e4) | 19,517 s | 5,823 GB/s | 1,83× |
| `cuda_v3` kernel (sm_121) | mode 1 original | 8,504 s | 13,364 GB/s | 4,20× |
| `cuda_v3` kernel (sm_121) | mode 3 (v7e4) | 2,945 s | 38,586 GB/s | 12,12× |
| `cuda_v3` wall (mmap H2D + D2H) | mode 1 original | 48,456 s | 2,345 GB/s | — |
| `cuda_v3` wall (mmap H2D + D2H) | mode 3 (v7e4) | 42,823 s | 2,654 GB/s | — |

Throughput de serving con 512K de contexto (`bench_openai.py`, comparado con baseline de 262K):

| Concurrencia | Throughput | Baseline 262K | TTFT | TPOT |
|---|---:|---:|---:|---:|
| x1 | 73,96 tok/s | 83,09 tok/s | 42,5 ms | 13,41 ms |
| x2 | 142,64 tok/s | 174,69 tok/s | 61,6 ms | 13,83 ms |
| x4 | 256,84 tok/s | 327,87 tok/s | 109,5 ms | 15,21 ms |
| x8 | 448,75 tok/s | 427,54 tok/s | 191,5 ms | 17,15 ms |

## Requisitos de hardware

- VRAM: el modelo se sirve en 37,84 GiB en la configuración certificada (DGX Spark GB10), con 47,4 GiB libres de pool KV tras reserva de 2,0 GiB.
- GPU recomendada: NVIDIA DGX Spark GB10 (Blackwell, sm_121). El kernel `cuda_v3` está compilado específicamente para sm_121; no se documenta soporte para otras arquitecturas CUDA.
- RAM de sistema: 72,63 GiB disponibles en estado estacionario, 75 MiB de memoria compartida y 0 B de swap; la tabla n-gram PLE permanece en NVMe mediante `pread` diferido.
- Almacenamiento: 75,45 GB para el checkpoint XNT1; no se requieren ficheros `.safetensors` en disco.
- Despliegue: exclusivamente mediante el stack del autor (`libxeno_xnt_cuda_v3.so` / `xeno_v2` + `tensorfold:levier-xeno-v1`), con despliegue en un comando desde el repositorio GitHub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: kernel de decodificación a 38,586 GB/s (pico 40,26 GB/s); wall con mmap H2D/D2H a 2,654 GB/s; serving de 73,96 a 448,75 tok/s según concurrencia; arranque en frío de 40,3 s cargados.
- Nota de configuración: en GB10, `zero_copy=1` (`cudaHostRegisterMapped`) evita L1/L2 y cae a 0,16 GB/s; el autor usa `zero_copy=0` con staging acotado con `cudaMalloc`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / compresión | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-XENO-v7e4 (esta release) | 35B totales / 3B activos | 512K | XNT1 mode 3 (v7e4), 75,45 GB (66,39%) | 38,59 GB/s kernel sm_121; 448,75 tok/s x8 | apache-2.0 | Solo stack XNT1 del autor |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible en esta ficha | BF16 safetensors, 113,65 GB | Arranque en frío 57,6 s en GB10 | apache-2.0 | Estándar (safetensors) |
| ichibanm/Qwen4-35B-A3B-XENO | 35B totales / 3B activos | no disponible | XNT1 mode 1 (v7e), 75,38 GB (66,33%) | 13,36 GB/s kernel; 4,17 GB/s CPU opt | apache-2.0 | Solo stack XNT1 del autor |

La ventaja de v7e4 sobre la release previa de ichibanm es de 2,89× en kernel GPU y 1,40× en CPU optimizada, con un coste de +73,56 MB. Frente al BF16 sin comprimir, el ahorro de disco es de 38,2 GB y el arranque en frío es 1,43× más rápido.

## Limitaciones y advertencias

- Dependencia total del stack propietario XNT1: sin `libxeno_xnt_cuda_v3.so` o `xeno_v2` y sin `tensorfold`, el checkpoint no es utilizable; no hay ficheros `.safetensors` en el repositorio.
- El kernel CUDA está compilado para sm_121 (Blackwell GB10); no se documenta compatibilidad con A100, H100 ni RTX 4090.
- El rendimiento de serving con 512K de contexto es inferior al baseline de 262K en concurrencias x1 (73,96 frente a 83,09 tok/s), x2 (142,64 frente a 174,69) y x4 (256,84 frente a 327,87); solo en x8 mejora un 5,0%.
- Idiomas limitados a inglés, francés y chino; no hay datos de cobertura para español.
- No se publican benchmarks de calidad estándar (MMLU, HumanEval, GSM8K); las únicas métricas de calidad son las del autor (20/21 en `hard_quality_eval.py`), no comparables con terceros.
- Riesgo de alucinación y sesgos: no evaluados en la documentación proporcionada; deben asumirse los del modelo base Qwen4-35B-A3B.
- Licencia Apache 2.0: permite uso comercial, pero la cadena de dependencias del decodificador XNT1 no está cubierta por esa licencia y debe verificarse por separado.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: madurez y soporte comunitario muy limitados.
- El fallback `mode 2` (raw) solo cubre 54 bloques de 3.468.182; cualquier corrupción del flujo de codificación de rango afectaría al resto sin recuperación parcial documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Levier-IA/Qwen4-35B-A3B-XENO-v7e4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release previa XENO mode 1: https://huggingface.co/ichibanm/Qwen4-35B-A3B-XENO
- Repositorio de despliegue DGX Spark: https://github.com/Levier-IA/Qwen4-35B-XENO-DGX-Spark
