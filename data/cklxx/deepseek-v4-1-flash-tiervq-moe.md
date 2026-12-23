# cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE

## Resumen

DeepSeek-V4.1-Flash-TierVQ-MoE es un paquete de compresion para el modelo DeepSeek-V4.1-Flash (552B parametros, 278,5 GiB en MXFP4) publicado por el usuario cklxx. No es un modelo entrenado desde cero, sino un conjunto de artefactos que permiten ejecutar el modelo base en mucha menos memoria: expertos "frios" cuantizados a 1,00 bit mediante cuantizacion vectorial Hadamard 8D (TierVQ) y una capa de overrides destilados por auto-destilacion offline.

El objetivo es claro: el checkpoint nativo en MXFP4 no cabe en 2x96 GB de VRAM (provoca OOM), y este pack reduce el uso a 102-111 GiB totales, es decir, 57,5-61,7 GiB por GPU en 2xH20 o 30,6-32,6 GiB por GPU en 4xH20 (-57% a -60% de VRAM). Se distribuye en dos variantes, `k64_v3` (recomendada, 111 GiB) y `k48_v3` (102 GiB), cada una con 64 o 48 expertos "calientes" en MXFP4 y 320 o 336 expertos "frios" en 1 bit.

Es relevante para desarrolladores e investigadores que quieran servir un MoE de 552B en hardware modesto (2xH20 o 4xH20) sin sacrificar demasiada calidad: segun la model card, `k64_v3` mantiene MMLU-500 en 76,80% y Wiki PPL en 3,286, con velocidades de decodificacion de hasta 488,8 tok/s en coding con 4xH20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre DeepSeek-V4.1-Flash; compresion TierVQ con cuantizacion vectorial Hadamard 8D para expertos frios |
| Parametros totales | 552B (modelo base DeepSeek-V4.1-Flash) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion de benchmark con `--max-seq 16384`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | MXFP4 (expertos calientes), 1,00-bit Hadamard 8D-VQ (expertos frios), MXFP8 (shared experts y `attn.wo_b`), BF16 (`ffn.gate.weight`, `ffn_norm`, `norm`), F32 (`hc_ffn_*`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario (cold experts, codebook, hot_order, gate_bias_delta) + `override.safetensors` (3,25 GB, 481 tensores) + `meta.json` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash, un transformer MoE de 552B parametros. El pack TierVQ-MoE no reentrena el modelo: aplica una tecnica de compresion en dos niveles. Los expertos "calientes" (64 en `k64_v3`, 48 en `k48_v3`) se mantienen en su cuantizacion nativa MXFP4, mientras que los expertos "frios" (320 o 336 respectivamente) se comprimen a 1,00 bit mediante cuantizacion vectorial sobre un codebook gaussiano 8D universal de 2 KB, con una transformada de Hadamard aplicada antes de la cuantizacion. Cada experto frio ocupa 4,70 MB.

La seleccion de que expertos son calientes y cuales frios se hace mediante un ordenamiento exacto multi-dominio (`hot_order.bin`) que minimiza el error de reconstruccion. Ademas, se incluye un `override.safetensors` con `shared_experts.w1/w2/w3` destilados por auto-destilacion offline en 4 dominios, `attn.wo_b` plegable, un router con precision-aware (`ffn.gate.weight` en BF16) y `hc_ffn_*` en F32. Las `cold_gammas` destiladas por experto se pliegan offline en `w2_s`. El resultado son cero bytes extra de VRAM y cero FLOPs extra en tiempo de ejecucion.

El motor de inferencia es `ummInfer` (rama `feat/tiervq-moe-backend`), con un PR nativo en C++/CUDA para SM90. El diseno es 100% estatico, sin LRU, sin NVMe y sin asignaciones dinamicas en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento en profundidad (la model card reporta benchmarks de razonamiento en chino con `DSpark`).
- Generacion de codigo: la model card reporta 488,8 tok/s en tareas de coding con 4xH20 y `DSpark k=5`.
- Razonamiento multi-paso y modo de pensamiento extendido (los benchmarks de "ZH Reasoning" sugieren soporte de cadenas de razonamiento largas).
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base probablemente soporta multiples idiomas, pero no se detalla).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de un MoE de 552B en 2xH20: el pack `k48_v3` permite cargar el modelo en 102 GiB totales (57,5 GiB/GPU) con 76,4 GiB de KV libre, algo imposible con el checkpoint nativo MXFP4 que hace OOM en 2x96 GB. Adecuado para equipos con 2 GPUs H20 que quieran servir el modelo sin comprar mas hardware.
- Despliegue en 4xH20 con margen de KV: `k64_v3` usa 32,6 GiB/GPU (-57%) y deja 253,7 GiB de KV libre (3,0x), lo que permite servir sesiones concurrentes con contexto de 16K tokens sin cuellos de botella de memoria.
- Generacion de codigo en produccion: con 488,8 tok/s en coding (4xH20, `DSpark k=5`) y `alpha=4,92`, es adecuado para asistentes de codigo interactivos o pipelines de generacion masiva donde la latencia importa.
- Razonamiento en chino: los benchmarks de ZH Reasoning (324,5 tok/s en 4xH20 con `k64_v3`) lo hacen util para aplicaciones de analisis y QA en chino que requieran cadenas de razonamiento.
- Investigacion sobre compresion de MoE: el pack incluye codebook, `hot_order.bin`, `gate_bias_delta.bin` y `override.safetensors` documentados, lo que permite reproducir y extender la tecnica TierVQ en otros MoE.
- Evaluacion comparativa de cuantizacion: las dos variantes (`k64_v3` y `k48_v3`) permiten medir el trade-off entre memoria (111 vs 102 GiB), calidad (MMLU 76,80% vs 76,20%, Wiki PPL 3,286 vs 3,464) y throughput (488,8 vs 442,2 tok/s en 4xH20 coding).
- Fine-tuning o destilacion sobre el modelo base: al estar el pack separado del checkpoint base, se puede mantener el checkpoint nativo para entrenamiento y usar el pack solo para inferencia.

## Benchmarks y rendimiento

Datos de la model card (evaluacion con `umm-dsv41-bench`, 16K KV, CUDA Graph y `DSpark k=5`):

| Variante | VRAM total | VRAM/GPU (2xH20) | VRAM/GPU (4xH20) | 4-Dom Val KL ↓ | Wiki PPL ↓ | MMLU-500 ↑ | Coding 4xH20 | Coding 2xH20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `k64_v3` (recomendada) | 111,0 GiB | 61,7 GiB | 32,6 GiB | 0,2705 | 3,286 | 76,80% | 488,8 tok/s | 351,6 tok/s |
| `k48_v3` | 102,0 GiB | 57,5 GiB | 30,6 GiB | 0,2903 | 3,464 | 76,20% | 442,2 tok/s | 354,0 tok/s |

Comparativa con el checkpoint nativo MXFP4 (mismo benchmark):

| Configuracion | VRAM/GPU | KV libre | Load time | M=1 decode | Coding | ZH Reasoning | Prose |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4xH20 nativo MXFP4 (278,5 GiB) | 74,5 / 73,5 GiB | 85,9 GiB | 45,8 s | 169,3 tok/s | 532,0 tok/s | 314,3 tok/s | 294,2 tok/s |
| 2xH20 nativo MXFP4 | OOM (>96 GiB) | — | — | — | — | — | — |
| 2xH20 `k48_v3` | 57,5 / 56,6 GiB | 76,4 GiB | 18,5 s | 123,5 tok/s | 354,0 tok/s | 291,9 tok/s | 169,6 tok/s |
| 4xH20 `k48_v3` | 30,6 / 29,6 GiB | 261,5 GiB | 18,2 s | 144,0 tok/s | 442,2 tok/s | 365,5 tok/s | 216,9 tok/s |
| 2xH20 `k64_v3` | 61,7 / 60,7 GiB | 68,1 GiB | 33,0 s | 122,5 tok/s | 351,6 tok/s | 265,7 tok/s | 172,4 tok/s |
| 4xH20 `k64_v3` | 32,6 / 31,6 GiB | 253,7 GiB | 20,9 s | 142,8 tok/s | 488,8 tok/s | 324,5 tok/s | 206,1 tok/s |

Notas: en 4xH20 con `k48_v3`, el razonamiento en chino mejora un 16,3% respecto al nativo (365,5 vs 314,3 tok/s). En coding, el nativo sigue siendo mas rapido (532,0 vs 488,8 tok/s con `k64_v3`), pero el pack permite 3,0x mas KV libre y un 57% menos de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 102 GiB (`k48_v3`) o 111 GiB (`k64_v3`) en total, sumando todas las GPUs.
- GPU recomendadas: 2xH20 (96 GB cada una) o 4xH20; tambien valido para 2x96 GB de cualquier GPU con SM90 (H100/H200).
- Cabe en consumer GPU: no. El modelo base es de 552B parametros y el pack minimo ocupa 102 GiB, muy por encima de cualquier GPU consumer (RTX 4090 = 24 GB).
- Opciones de despliegue: `ummInfer` con la rama `feat/tiervq-moe-backend` y el flag `--tiervq-dir` apuntando a `k64_v3` o `k48_v3`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: ver tabla de benchmarks. M=1 decode entre 122,5 y 144,0 tok/s; coding entre 351,6 y 488,8 tok/s; ZH Reasoning entre 265,7 y 365,5 tok/s; Prose entre 169,6 y 216,9 tok/s.
- Tiempo de carga: 18,2-33,0 s segun configuracion (vs 45,8 s del nativo en 4xH20).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash nativo MXFP4 | 552B | 16K (config. benchmark) | no disponible | no disponible | checkpoint base requerido |
| `k64_v3` (este pack) | 552B (64 hot / 320 cold) | 16K | 76,80% | Apache 2.0 | Hugging Face (cklxx) |
| `k48_v3` (este pack) | 552B (48 hot / 336 cold) | 16K | 76,20% | Apache 2.0 | Hugging Face (cklxx) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparativa mas directa es frente al checkpoint nativo MXFP4 del mismo modelo base, que requiere 278,5 GiB y no cabe en 2xH20.

## Limitaciones y advertencias

- El pack no es un modelo autonomo: requiere el checkpoint base DeepSeek-V4.1-Flash para cargar los expertos calientes y las capas core. Sin el, no funciona.
- La inferencia solo esta soportada por `ummInfer` (rama `feat/tiervq-moe-backend`) con un PR nativo C++/CUDA para SM90. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- La compresion a 1 bit de los expertos frios introduce perdida de calidad medible: Wiki PPL sube de 3,286 (`k64_v3`) a 3,464 (`k48_v3`), y MMLU-500 baja de 76,80% a 76,20%. El KL de validacion en 4 dominios es 0,2705 y 0,2903 respectivamente.
- El rendimiento en coding con el pack es inferior al nativo en 4xH20 (488,8 vs 532,0 tok/s con `k64_v3`), aunque el pack permite configuraciones (2xH20) donde el nativo directamente hace OOM.
- La model card no detalla sesgos conocidos, riesgos de alucinacion, idiomas soportados ni restricciones de uso comercial mas alla de la licencia Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-23: es un artefacto muy reciente y sin validacion comunitaria.
- El tamano del repo es de 12,3 GB, pero el pack completo requiere ademas el checkpoint base (278,5 GiB en MXFP4), por lo que el almacenamiento total necesario es mucho mayor.
- La licencia Apache 2.0 del pack no necesariamente cubre el checkpoint base DeepSeek-V4.1-Flash; hay que verificar la licencia del modelo base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/cklxx/DeepSeek-V4.1-Flash-TierVQ-MoE
- Codigo y paper tecnico: https://github.com/cklxx/tiervq-moe
- PR del motor nativo SM90 C++/CUDA: https://github.com/thinkseek/ummInfer/pull/9
