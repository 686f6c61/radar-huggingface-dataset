# JoaoZaokk/sm86-imma-audio-sparse-kernels

## Resumen

`sm86-imma-audio-sparse-kernels` no es un modelo de lenguaje, sino un paquete de kernels CUDA precompilados publicado por el usuario JoaoZaokk bajo el identificador `JoaoZaokk/sm86-imma-audio-sparse-kernels`. Su proposito es acelerar operaciones concretas de inferencia de modelos de audio (ASR, TTS, atencion con ventana deslizante, cabezas de clasificacion) sobre GPUs NVIDIA Ampere de gama consumer, en particular la RTX 3090 (`sm_86`, 82 SM). Se distribuye como librerias nativas (`libsm86_imma_audio_sparse.so` de 12 MB y `libsp24_sm86.so` de 3,8 MB) que no dependen de `libtorch` ni de `libcudart.so`, y se consumen en Python mediante el mecanismo `kernels.get_kernel` de Hugging Face.

El paquete agrupa cinco familias de kernels: GEMM con instrucciones IMMA INT4/INT8, atencion FlashAttention con soporte varlen y epilogos fusionados, kernels de vocoder DAC para TTS, operadores de ASR tipo Conformer/Whisper/FastConformer y GEMM con dispersion estructurada 2:4 usando CUTLASS. La relevancia practica esta en que cubre huecos que las librerias generalistas no optimizan para `sm_86` (por ejemplo, rutas INT4 con `mma.sync.aligned.m16n8k64.s4.s4`, o atencion con `D=256` y `D=512` en BF16 con GQA y ventana deslizante), y lo hace con un backend `ctypes` de ABI estable frente a PyTorch.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-12-26, y un tamano de repositorio de 0,0 GB, lo que sugiere que los binarios se distribuyen fuera del arbol Git o mediante releases. No incluye pesos de ningun modelo: es infraestructura de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (suite de kernels CUDA, no un modelo neuronal) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (los kernels soportan secuencias varlen arbitrarias via `cu_seqlens`) |
| Tipos de cuantizacion | INT4, INT8, FP16, BF16, FP32, Q8_0 (SoA), W4A16 group-128, dispersion 2:4 (2,5 bits/peso en INT4 por pares) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica; se distribuyen librerias compartidas `.so` y codigo fuente en `csrc/` |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: el artefacto es codigo CUDA compilado con `nvcc 13.5` (V13.5.79) a partir del directorio `csrc/`. Las cinco familias implementadas son:

1. **IMMA INT4/INT8 con epilogo fusionado.** GEMM basados en `mma.sync.aligned.m16n8k64.s4.s4` y `mma.sync.aligned.m16n8k32.s8.s8`, con tiles `64x64` que llenan la onda de ejecucion y Split-K configurable (1, 2 o 4). Incluye una cabeza LM fusionada con argmax que evita escribir logits a memoria global, con recorte de vocabulario activo y LUT `inv_perm` opcional; packers FWHT-256/2048 con matriz de Rademacher ortogonal; y ShortConv-7 en version prefill por tiles y decode con buffer circular.
2. **Cortex: FlashAttention varlen y GEMM HMMA con epilogos FP32.** Atencion con `cu_seqlens` para `D=32` en FP32 con ALiBi exacto, `D=64` en FP16, `D=256` con ventana deslizante y GQA en BF16, y `D=512` con GQA global en BF16. Ademas, GEMM FP16 HMMA con epilogos fusionados (`bias_f16`, `bias_gelu_f16`, `bias_f32`), GEMM BF16 y Q8_0 en layout SoA para M pequeno con Split-K, y operadores fusionados de RMSNorm, GeGLU, PostNorm+Res+PreNorm y Res+LayerNorm.
3. **Kernels de audio para TTS (Fish).** Vocoder DAC `Snake1d` vectorizado en `bf16x2`, con variantes escalares `bf16`, `fp16` y `fp32`; packer W4A16 group-128 y GEMV sin split-K para `M=1,2,4` con suma residual fusionada opcional.
4. **Kernels de ASR y habla.** `fa_d64_sm86_launch` para FlashAttention BLHD causal y no causal, `relpos_fa_d128_sm86_launch` con posiciones relativas, y operadores fusionados de LayerNorm, GELU, SiLU, DWConv, desempaquetado QKV, cuantizacion, GEMV, argmax TDT-RNNT y argmax de Whisper.
5. **GEMM con dispersion estructurada 2:4.** `SparseGemm` de CUTLASS con ABI C pura en `libsp24_sm86.so`: BF16 `m16n8k32`, INT8 `m16n8k64` e INT4 por pares `m16n8k128` a 2,5 bits por peso. La model card documenta que el tile `256x128x64 s4` excede el limite de memoria compartida dinamica de `sm_86` (101.376 B), detectable mediante una consulta de `sizeof(SharedStorage)` calculada por el compilador.

Las librerias enlazan unicamente contra `libstdc++`, `libm`, `libgcc_s` y `libc`. La compilacion se verifico para `sm_80`, `sm_86`, `sm_89`, `sm_90` y `sm_120` (con PTX `compute_120`), pero solo `sm_86` cuenta con verificacion en hardware real (RTX 3090, 51 de 51 comprobaciones ejecutables en PASS).

## Capacidades

- GEMM cuantizado INT4 e INT8 con instrucciones tensor core IMMA y Split-K configurable.
- Cabeza LM fusionada con argmax sin trafico de logits a memoria global, con recorte de vocabulario activo.
- Transformada rapida de Walsh-Hadamard (FWHT-256 y FWHT-2048) con matriz ortogonal de Rademacher, util para rotaciones que reducen el error de cuantizacion.
- Convolucion ShortConv-7 en prefill por tiles y decode con buffer circular.
- FlashAttention varlen con `cu_seqlens` para `D=32` (FP32 + ALiBi), `D=64` (FP16), `D=256` (BF16, SWA + GQA) y `D=512` (BF16, GQA global).
- GEMM FP16 HMMA con epilogos fusionados de bias y GELU en FP16 y FP32.
- GEMM BF16 y Q8_0 SoA para M pequeno con Split-K.
- Operadores fusionados de normalizacion y activacion: RMSNorm, GeGLU, PostNorm+Res+PreNorm, Res+LayerNorm, LayerNorm, GELU y SiLU.
- Vocoder DAC `Snake1d` en `bf16x2` vectorizado y escalar en `bf16`, `fp16`, `fp32`.
- Packer W4A16 group-128 y GEMV para `M=1,2,4` con suma residual fusionada.
- Operadores de ASR: DWConv, desempaquetado QKV, cuantizacion, GEMV, argmax TDT-RNNT y argmax de Whisper.
- Atencion con posiciones relativas (`relpos_fa_d128`) y atencion causal/no causal para `D=64`.
- GEMM con dispersion estructurada 2:4 en BF16, INT8 e INT4 por pares.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision: es una biblioteca de operadores.

## Casos de uso

- **Aceleracion de decodificacion de modelos de audio en RTX 3090.** Los kernels `imma_lmhead_argmax_s4` y `s8` ejecutan la proyeccion final y el argmax en un solo paso sin escribir logits, lo que reduce el ancho de banda de memoria en la fase de decode, tipicamente limitada por memoria en GPUs consumer.
- **Inferencia de ASR tipo Whisper o FastConformer con atencion varlen.** `fa_d64_sm86_launch` y `relpos_fa_d128_sm86_launch` permiten procesar lotes de audio de duracion variable empaquetados con `cu_seqlens` sin relleno, lo que evita computo desperdiciado en tokens de padding.
- **Sintesis de voz con vocoder DAC.** `fish_dac_snake1d_bf16x2` acelera la activacion `Snake1d` del vocoder en BF16 vectorizado; en la medicion publicada alcanza 387,1 GB/s con `B=2, C=256, T=4096` en 0,02167 ms, adecuado para sintesis en tiempo real por chunks.
- **Cuantizacion y despliegue de modelos de audio en INT4/INT8.** Los packers FWHT y las rutas IMMA permiten servir pesos de 4 y 8 bits con rotacion ortogonal previa, reduciendo el error de cuantizacion sin cambiar la arquitectura del modelo.
- **Atencion con ventana deslizante y GQA para modelos de contexto largo en audio.** `cortex_flash_attn_varlen_d256_swa_bf16` soporta `swa=64` con `Hq=4, Hkv=2`, util en codificadores de audio que combinan atencion local y global.
- **Integracion en pipelines de PyTorch sin recompilar extensiones C++.** Al usar un backend `ctypes` sin dependencia de `libtorch`, el paquete se puede cargar con `kernels.get_kernel` en entornos donde la ABI de PyTorch cambia entre versiones, evitando reconstruir extensiones en cada actualizacion.
- **Prototipado de capas dispersas 2:4.** `libsp24_sm86.so` expone GEMM 2:4 en BF16, INT8 e INT4 por pares con ABI C, lo que facilita experimentar con poda estructurada en modelos de habla antes de adoptarla en produccion.
- **Benchmarking de kernels alternativos.** El repositorio incluye `benchmarks/bench_sm86.json` con latencias y errores de paridad, util como referencia para comparar implementaciones propias en `sm_86`.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre NVIDIA GeForce RTX 3090 (`sm_86`, 82 SM, `shared_memory_per_block_optin = 101.376 B`), PyTorch `2.15.0+cu132`, CUDA runtime `13.2`, pico de VRAM asignada 215,36 MiB.

| Familia | Kernel | Forma | Estado | Error / paridad | Latencia (ms) | Rendimiento |
|---|---|---|---|---|---|---|
| IMMA | `imma_s8_gemm_64x64_sk1_rfwht2048` | `M=128,N=2048,K=2048` | PASS | `exact_max=0.0`, `cos=0.99993` | 0,02501 | 42,94 TOPS |
| IMMA | `imma_s4_gemm_64x64_sk1_rfwht2048` | `M=128,N=2048,K=2048` | PASS | `exact_max=0.0`, `cos=0.977811` | 0,01573 | 68,27 TOPS |
| IMMA | `imma_s8_gemm_64x64_tail_sk2` | `M=73,N=1024,K=512` | PASS | `exact_max=0.0` | no disponible | no disponible |
| IMMA | `imma_s4_gemm_64x64_tail_sk2` | `M=73,N=1024,K=512` | PASS | `exact_max=0.0` | no disponible | no disponible |
| IMMA | `imma_lmhead_argmax_s8` | `M=135,N_act=16111/16384,K=2048` | PASS | 0 discrepancias | 0,68561 | 13,21 TOPS |
| IMMA | `imma_lmhead_argmax_s4` | `M=135,N_act=16111/16384,K=2048` | PASS | 0 discrepancias | 0,43186 | 20,98 TOPS |
| IMMA | `imma_shortconv7_prefill_2048` | `L=128,D=2048,K=7` | PASS | `max_abs=0.00195` | 0,01763 | no disponible |
| IMMA | `imma_shortconv7_decode_ring_2048_bf16` | `B=8,D=2048,K=7` | PASS | `max_abs=0.00391` | no disponible | no disponible |
| Cortex | `cortex_flash_attn_varlen_d32_alibi_f32` | `cu=[0,37,110,174],H=12,D=32` | PASS | `max_abs=0.00024` | 0,06408 | no disponible |
| Cortex | `cortex_flash_attn_varlen_d64_f16` | `cu=[0,37,110,174],H=16,D=64` | PASS | `max_abs=0.00014` | 0,02202 | no disponible |
| Cortex | `cortex_flash_attn_varlen_d256_swa_bf16` | `cu=[0,37,110,174],Hq=4,Hkv=2,D=256,swa=64` | PASS | `max_abs=0.00055` | 0,02527 | no disponible |
| Cortex | `cortex_flash_attn_varlen_d512_global_bf16` | `cu=[0,37,110,174],Hq=4,Hkv=1,D=512` | PASS | `max_abs=0.00060` | 0,03316 | no disponible |
| Cortex | `cortex_gemm_f16_epi_bias_f16` | `M=256,N=1024,K=1024` | PASS | `max_abs=0.003801` | 0,05241 | 10,24 TFLOPS |
| Cortex | `cortex_gemm_f16_epi_bias_gelu_f16` | `M=256,N=1024,K=1024` | PASS | `max_abs=0.002534` | 0,05593 | 9,60 TFLOPS |
| Cortex | `cortex_gemm_f16_epi_bias_f32` | `M=256,N=1024,K=1024` | PASS | `max_abs=0.000027` | 0,04819 | 11,14 TFLOPS |
| Cortex | `cortex_gemm_bf16_smallm_splitk_sm86` | `M=32,N=512,K=1024` | PASS | `max_abs=0.01562` | 0,14475 | no disponible |
| Cortex | `cortex_gemm_q8_0_soa_smallm_splitk_sm86` | `M=32,N=512,K=1024` | PASS | `max_abs=0.02532` | 0,01018 | no disponible |
| Fish TTS | `fish_dac_snake1d_bf16x2` | `B=2,C=256,T=4096` | PASS | `max_abs=0.015619` | 0,02167 | 387,1 GB/s |

La tabla de la model card queda truncada en la ultima fila (`fish_dac_sna...`), por lo que las mediciones restantes de la familia Fish TTS y de las familias ASR y 2:4 no estan disponibles en la informacion proporcionada. El JSON completo se referencia en `benchmarks/bench_sm86.json`.

## Requisitos de hardware

- **GPU objetivo principal:** NVIDIA GeForce RTX 3090 (`sm_86`, 82 SM). Es la unica arquitectura verificada en hardware (51/51 comprobaciones en PASS).
- **Otras arquitecturas:** `sm_80`, `sm_89`, `sm_90` y `sm_120` (con PTX `compute_120`) compilan sin error, pero solo cuentan con verificacion de compilacion, no de ejecucion.
- **Memoria compartida:** los kernels asumen el limite de `sm_86` de 101.376 B por bloque con opt-in; el tile `256x128x64 s4` de la ruta 2:4 lo excede y no es ejecutable en esta arquitectura.
- **VRAM:** el pico asignado durante la bateria de benchmarks fue de 215,36 MiB, muy por debajo de los 24 GB de la RTX 3090. La VRAM real dependera del modelo de audio que consuma los kernels, no del paquete en si.
- **Dependencias en tiempo de ejecucion:** `libstdc++`, `libm`, `libgcc_s` y `libc`. No requiere `libtorch` ni `libcudart.so`.
- **Toolchain de compilacion:** `nvcc 13.5` (V13.5.79) para reconstruir desde `csrc/`.
- **Despliegue:** carga mediante `kernels.get_kernel("JoaoZaokk/sm86-imma-audio-sparse-kernels", revision="v1", trust_remote_code=True)` desde Python con PyTorch. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput:** ver la tabla de benchmarks; los valores mas altos publicados son 68,27 TOPS en INT4 IMMA y 387,1 GB/s en el vocoder DAC.

## Comparativa con modelos similares

| Alternativa | Tipo | Cobertura de `sm_86` | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sm86-imma-audio-sparse-kernels` | Suite de kernels CUDA para audio e IMMA | Verificada en hardware (RTX 3090) | Apache-2.0 | Hugging Face, 0 descargas |
| FlashAttention oficial | Kernel de atencion | Soporte general, sin rutas especificas de audio ni INT4 IMMA | BSD-3-Clause | Ampliamente adoptado |
| CUTLASS | Biblioteca de plantillas GEMM y dispersion 2:4 | Generica; este paquete la envuelve con ABI C para `sm_86` | BSD-3-Clause | NVIDIA, muy extendida |
| PyTorch `torch.compile` / Triton | Generacion de kernels | Depende del backend y de la version de PyTorch | BSD-3-Clause | Integrado en PyTorch |

No se dispone de comparativas publicadas de rendimiento frente a estas alternativas en la informacion proporcionada; los unicos datos numericos son los micro-benchmarks internos del propio repositorio.

## Limitaciones y advertencias

- **No es un modelo:** no contiene pesos ni puede generar texto, audio ni codigo por si mismo; solo acelera operadores de otros modelos.
- **Verificacion limitada a `sm_86`:** `sm_80`, `sm_89`, `sm_90` y `sm_120` solo estan verificadas a nivel de compilacion. Su correccion en ejecucion no esta demostrada.
- **Restriccion de memoria compartida:** el tile `256x128x64 s4` de la ruta 2:4 no cabe en los 101.376 B de `sm_86`; en arquitecturas con menos memoria compartida opt-in habra que revisar los tiles.
- **Precision de las rutas INT4:** el coseno de similitud publicado para `imma_s4_gemm_64x64_sk1_rfwht2048` es 0,977811 frente a 0,99993 en INT8, lo que indica una perdida de fidelidad numerica apreciable en 4 bits pese al `exact_max=0.0`.
- **Tabla de benchmarks truncada:** la model card corta la ultima fila de Fish TTS y no incluye resultados de las familias ASR ni 2:4, por lo que no se puede evaluar su rendimiento con los datos disponibles.
- **Madurez del proyecto:** 0 descargas, 0 likes, creado y actualizado el mismo dia (2026-12-26), sin historial de versiones documentado salvo la referencia `revision="v1"`.
- **Riesgo de seguridad:** la carga requiere `trust_remote_code=True` y ejecuta codigo nativo precompilado; conviene auditar los binarios antes de usarlos en produccion.
- **Licencia Apache-2.0:** permite uso comercial con atribucion, pero no se documentan avisos de patentes ni de terceros asociados a CUTLASS o a las tecnicas implementadas.
- **Sin soporte de idiomas ni de contexto:** los campos de idiomas y contexto no aplican, pero la ausencia de documentacion al respecto impide inferir comportamiento en otros dominios.
- **Sesgos y alucinacion:** no aplican al paquete en si; dependeran del modelo de audio que lo consuma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoaoZaokk/sm86-imma-audio-sparse-kernels
- Benchmarks referenciados en la model card: `benchmarks/bench_sm86.json` (ruta relativa dentro del repositorio)
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
