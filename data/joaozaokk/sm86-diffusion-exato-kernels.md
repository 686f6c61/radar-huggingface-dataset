# JoaoZaokk/sm86-diffusion-exato-kernels

## Resumen

`sm86-diffusion-exato-kernels` es un paquete de kernels CUDA C y Triton de precisión exacta (bit-exact) optimizados para modelos de difusión sobre NVIDIA Ampere con compute capability `sm_86` (RTX 3090). Lo publica el usuario JoaoZaokk en el Hugging Face Kernels Hub con licencia Apache 2.0 y el formato `noarch` de `build/torch-cuda/`, sin dependencia de ABI de `libtorch` (se carga como C ABI puro vía `ctypes` más Python Triton puro).

No es un modelo de lenguaje ni un modelo de difusión: es una librería de kernels fusionados que acelera operaciones concretas de pipelines de difusión (cuantización INT8 ConvRot-256, RMSNorm+adaLN, RoPE, SwiGLU, GEMM INT8, atención BF16/INT8). Su relevancia radica en que ofrece paridad numérica verificada (29 comprobaciones de paridad) frente a referencias en PyTorch puro, con speedups medidos de hasta 59,94x en micro-benchmarks y una reducción del 11,9 % en tiempo por imagen en una ejecución end-to-end de Krea2 INT8 ConvRot a 1024² en ComfyUI.

El paquete compila un fatbin multi-arquitectura (`sm_80, sm_86, sm_89, sm_90, sm_120`) con flags matemáticos preservados por archivo: `--use_fast_math` donde se requiere paridad exacta de ConvRot-256/adaLN, e IEEE sin fast-math con redondeo PTX explícito en los kernels de norm/RoPE/SiLU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (librería de kernels CUDA C y Triton; no es un modelo neuronal) |
| Parámetros totales | No disponible (no es un modelo de parámetros) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | INT8 (rowwise, ConvRot-256), BF16, FP16 |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 (kernel opcional `libampere_int8_attention.so` bajo MIT) |
| Formato de pesos | No aplica; formato de paquete `noarch` de Hugging Face Kernels Hub (`build/torch-cuda/`), fatbin CUDA multi-arquitectura y módulos Python Triton |

## Arquitectura y entrenamiento

No es un modelo entrenado, por lo que no hay datos de entrenamiento, RLHF ni DPO. La "arquitectura" del paquete es un conjunto de kernels especializados:

- **Kernels CUDA C** compilados en fatbin multi-arquitectura (`sm_80, sm_86, sm_89, sm_90, sm_120`) con flags matemáticos por archivo.
- **Kernels Triton** (`triton/auto_kernel.py`, `triton/bias_kernel.py`) afinados para `sm_86`.
- **Kernel opcional INT8 de atención** (`libampere_int8_attention.so`, MIT) compilado solo para `sm_86`, que rechaza en tiempo de ejecución arquitecturas distintas con `AIA_UNSUPPORTED`.

Los kernels incluidos cubren: `quant_convrot256` (FWHT-256 + cuantizador INT8 rowwise, con `act=0` identidad, `act=2` SwiGLU, BF16/FP16 y PCG estocástico opcional), `quant_convrot256_pair` (fusión de dos punteros con `act=3` swiglu2 y `act=4` sigmoid_gate), `quant_convrot256_situ` (fusión `situ(hidden, gate)` + INT8), `rmsnorm_adaln_quant256` (RMSNorm + adaLN + ConvRot-256 + INT8, Krea2/MOSS), `dp_int8_gemm` y `dp_int8_gemm_residual` (CUTLASS Sm80, tile `128x256x64`, 3 etapas, `Identity<8>`/`Identity<16>`), `qk_rmsrope` y `qk_rmsrope_strided` (QK-RMSNorm + RoPE con `head_dim=128`, BF16, para Krea2 y FLUX.2), `silu_cat` (fusión `silu(mlp[:m2]) * mlp[m2:]` escrito directamente en `cat([attn, mlp_out], -1)`, con límite `B*L <= 65535`, para FLUX.2), `pos_gate_res` y `pre_mod_quant` (Z-Image, con redondeo PTX explícito), `prod_adaln_quant` (Qwen-Image 2.1, `layer_norm(x, 4096) * (1 + scale)` + ConvRot-256 + INT8, `stats=0/1`), y los kernels Triton de atención exacta BF16 con acumulación FP16 en `P·V` y guarda de rango de exponente por bloque (`c3e`), más atención con sesgo de región sin máscara densa `L×L`.

Nota del autor: `krea2_gate_sigmoid` quedó excluido porque su directorio de origen solo contenía andamiaje de pruebas sin implementación optimizada.

## Capacidades

- Cuantización INT8 rowwise con transformada FWHT-256 (ConvRot-256) exacta en BF16/FP16, con variantes fusionadas para SwiGLU, sigmoid gate y situ.
- Fusión de RMSNorm + adaLN + cuantización en un solo kernel (Krea2/MOSS).
- GEMM INT8 data-parallel CUTLASS Sm80 con epílogo de residual fusionado.
- QK-RMSNorm + RoPE fusionado para `head_dim=128` en BF16, en variantes contigua y strided (FLUX.2).
- Fusión de SiLU y concatenación de salidas MLP/atención (`silu_cat`).
- Fusión de operaciones específicas de Z-Image (`pos_gate_res`, `pre_mod_quant`) y Qwen-Image 2.1 (`prod_adaln_quant`).
- Atención exacta BF16 en Triton con acumulación FP16 en `P·V` y guarda de rango de exponente por bloque.
- Atención con sesgo de región (filas objetivo × columnas de referencia) sin materializar máscara densa `L×L`.
- Atención INT8 QK / FP16 PV opcional para `sm_86` (licencia MIT).
- No incluye tool calling, agentes, capacidades multilingües ni modos de razonamiento: no es un modelo generativo.

## Casos de uso

- **Aceleración de pipelines de difusión en RTX 3090**: sustituir las operaciones de cuantización, normalización y atención por los kernels fusionados del paquete para reducir el tiempo por imagen; en Krea2 INT8 ConvRot a 1024² se midió una reducción del 11,9 % (de 7,41 a 6,53 s/imagen) en ComfyUI con PyTorch 2.13.0+cu130.
- **Cuantización INT8 de activaciones en modelos de difusión**: usar `quant_convrot256` y sus variantes fusionadas para convertir activaciones BF16/FP16 a INT8 rowwise con transformada FWHT-256 manteniendo paridad exacta (`q`: 0) frente a la referencia PyTorch.
- **Fusión de bloques transformer de difusión**: emplear `rmsnorm_adaln_quant256`, `qk_rmsrope` y `silu_cat` para colapsar varias operaciones por capa en un solo lanzamiento de kernel, reduciendo overhead de lanzamiento y tráfico de memoria.
- **Inferencia de FLUX.2 y Krea2**: los kernels `qk_rmsrope_strided` y `silu_cat` están específicamente adaptados a las formas y disposiciones de memoria de FLUX.2, y `qk_rmsrope`/`rmsnorm_adaln_quant256` a Krea2.
- **Atención con máscaras de región en difusión**: usar `bias_attn_pv16` para atención con sesgo de región (filas objetivo × columnas de referencia) sin construir una máscara densa `L×L`, con speedup medido de 2,69x frente a SDPA con máscara en `L=2048`.
- **Integración en el Hugging Face Kernels Hub**: el paquete se distribuye en formato `noarch` (`build/torch-cuda/`) sin dependencia de ABI de `libtorch`, lo que facilita su carga vía `ctypes` y Python Triton puro en entornos con distintas versiones de PyTorch.
- **Validación de paridad numérica en CI**: el repositorio incluye `tests/test_parity_all.py` y `benchmarks/bench_sm86.py`, utilizables como suite de regresión para verificar que los kernels mantienen paridad exacta o dentro de 1 ULP de BF16 frente a referencias PyTorch.

## Benchmarks y rendimiento

Micro-benchmarks medidos en RTX 3090 (`sm_86`), PyTorch `2.15.0+cu132`, Triton `3.9.0`, con VRAM pico de 466,3 MiB en paridad y 288,06 MiB en benchmark. Las 29 comprobaciones de paridad pasan frente a referencias PyTorch puras.

| Kernel | Forma | Fusionado (us) | Referencia PyTorch (us) | Speedup | Paridad |
|---|---|---:|---:|---:|---|
| `quant_convrot256_act0` | `4096x3072 bf16` | 69,60 | 4171,84 | 59,94x | `q`: exacta (0), `s`: 1,86e-9 |
| `quant_convrot256_swiglu2` | `4096x3072 bf16` | 107,08 | 3269,67 | 30,54x | `q`: exacta (0), `s`: 1,86e-9 |
| `quant_convrot256_siggate` | `4096x3072 bf16` | 107,32 | 3245,19 | 30,24x | `q`: exacta (0), `s`: 1,86e-9 |
| `rmsnorm_adaln_quant256` | `4096x3072 bf16` | 91,65 | 3776,07 | 41,20x | `q`: `max_abs=1`, `cos=0,99999994` |
| `dp_int8_gemm` | `2048x6144x2048 int8` | 260,85 | 612,97 | 2,35x | exacta (0) |
| `dp_int8_gemm_residual` | `2048x6144x2048 int8` | 302,73 | 956,52 | 3,16x | exacta (0) |
| `qk_rmsrope` | `1x2048x24x128 bf16` | 37,89 | 700,33 | 18,48x | `max_abs=0,00391` (1 ULP BF16), `cos=1,0` |
| `silu_cat` | `1x1024 (3072+12288)` | 110,59 | 252,25 | 2,28x | exacta (0) |
| `pos_gate_res` | `1x1024x3840 bf16` | 32,22 | 85,32 | 2,65x | exacta (0) |
| `pre_mod_quant` | `1x1024x3840 bf16` | 37,99 | 1039,36 | 27,36x | `q`: exacta (0), `s`: 3,73e-9 |
| `prod_adaln_quant_stats0` | `1x1024x4096 bf16` | 32,70 | 1220,74 | 37,33x | `q`: `max_abs=2`, `cos=1,0` |
| `triton_auto_attn_pv16` | `1x24/6x2048x128 bf16` | 573,75 | 472,78 (SDPA) | 0,82x | `max_abs=0,00195`, `cos=0,99999928` |
| `triton_bias_attn_pv16` | `1x24/6x2048x128 bias` | 516,85 | 1391,38 (SDPA con máscara) | 2,69x | `max_abs=0,00195`, `cos=0,99999940` |
| `ampere_int8_attention` | `1x2048x24/6x128 bf16` | 589,41 | 575,28 (SDPA) | 0,98x | `max_abs=0,00781`, `cos=0,99995440` |

También pasaron en `tests/test_parity_all.py`: `quant_convrot256_act0_fp16` (`q`: exacta 0, `s`: 3,73e-9), `quant_convrot256_situ` (`q`: exacta 0, `s`: 1,86e-9), `qk_rmsrope_strided` (`max_abs=0,00781`, `cos=1,0`) y `prod_adaln_quant_stats1` (`q`: `max_abs=1`, `cos=0,99999994`).

Los micro-benchmarks de `triton_auto_attn_pv16` y `ampere_int8_attention` son sintéticos con `L=2048` frente a SDPA de PyTorch 2.15; están orientados a longitudes de secuencia de difusión mayores (`L=4121..8784`).

Rendimiento end-to-end histórico en RTX 3090 (`sm_86`), ejecuciones en ComfyUI con PyTorch `2.13.0+cu130` y resultado bit-idéntico a la línea base:

| Modelo | Línea base -> Fusionado | Delta |
|---|---:|---:|
| Krea2 INT8 ConvRot (1024²) | 7,41 -> 6,53 s/img | -11,9 % |

## Requisitos de hardware

- **GPU objetivo**: NVIDIA Ampere `sm_86` (RTX 3090) es la arquitectura afinada; el fatbin CUDA cubre `sm_80, sm_86, sm_89, sm_90, sm_120`, por lo que los kernels CUDA C son portables a A100 (`sm_80`), RTX 4090 (`sm_89`), H100 (`sm_90`) y arquitecturas `sm_120`.
- **Kernel INT8 de atención**: `libampere_int8_attention.so` está compilado solo para `sm_86`; en tiempo de ejecución rechaza otras arquitecturas con `AIA_UNSUPPORTED`.
- **Kernels Triton**: afinados para `sm_86`; no se documentan requisitos para otras arquitecturas.
- **VRAM**: los benchmarks reportan 466,3 MiB de VRAM pico en las pruebas de paridad y 288,06 MiB en los benchmarks; el requisito real depende del modelo de difusión que se ejecute.
- **Despliegue**: paquete `noarch` del Hugging Face Kernels Hub (`build/torch-cuda/`), cargado vía `ctypes` y Python Triton puro, sin dependencia de ABI de `libtorch`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una librería de kernels).
- **Entorno de referencia**: PyTorch `2.15.0+cu132` y Triton `3.9.0` para los benchmarks; PyTorch `2.13.0+cu130` para las ejecuciones end-to-end en ComfyUI.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo con parámetros, contexto o benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que no hay modelos comparables en el sentido habitual. Como alternativas funcionales en el mismo nicho (kernels fusionados para difusión en GPU), cabría citar librerías de kernels como FlashAttention o los kernels fusionados de xFormers, pero la información proporcionada no incluye datos de comparación con ellas.

## Limitaciones y advertencias

- **Alcance de arquitectura**: el kernel opcional de atención INT8 solo funciona en `sm_86`; en otras GPUs se rechaza en tiempo de ejecución con `AIA_UNSUPPORTED`.
- **Kernels Triton afinados para `sm_86`**: el rendimiento en `sm_80`, `sm_89`, `sm_90` o `sm_120` no está medido en la información disponible.
- **Atención más lenta que SDPA en `L=2048`**: `triton_auto_attn_pv16` rinde 0,82x y `ampere_int8_attention` 0,98x frente a SDPA de PyTorch 2.15 en el benchmark sintético; el autor indica que están orientados a longitudes mayores (`L=4121..8784`), pero no se aportan medidas para esas longitudes.
- **Límite de forma en `silu_cat`**: requiere `B*L <= 65535`.
- **Kernel ausente**: `krea2_gate_sigmoid` fue excluido por no contener implementación optimizada.
- **Paridad no siempre exacta**: algunos kernels presentan diferencias de 1-2 ULP en BF16 o `max_abs` de 0,00781 en atención; hay que validar tolerancias en producción.
- **Licencias**: el paquete principal es Apache 2.0; el kernel opcional `libampere_int8_attention.so` es MIT, por lo que conviene revisar la atribución si se redistribuye.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes, con tamaño de 0,0 GB y sin pipeline declarado; no hay evidencia de uso en producción ni de soporte de la comunidad.
- **Sin datos de idiomas, sesgos ni alucinación**: no aplica al no ser un modelo generativo, pero tampoco se documenta nada al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/sm86-diffusion-exato-kernels
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
