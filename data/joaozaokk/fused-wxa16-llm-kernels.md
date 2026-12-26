# JoaoZaokk/fused-wxa16-llm-kernels

## Resumen

`fused-wxa16-llm-kernels` es un paquete de kernels CUDA fusionados para operaciones WxA16 (GEMV con pesos cuantizados y activaciones en BF16) y operaciones elementales típicas de transformers (RMSNorm, SwiGLU, GeGLU, RoPE, Hadamard). Lo publica el usuario JoaoZaokk en Hugging Face bajo el identificador `JoaoZaokk/fused-wxa16-llm-kernels` y licencia Apache 2.0. No es un modelo de lenguaje, sino una librería de kernels de inferencia.

El paquete se distribuye como un fatbin multiarquitectura (`sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_120` más PTX `compute_120`) compilado con `nvcc 13.5 -O3 --shared -Xcompiler -fPIC`, con ABI `extern "C"` y carga mediante `ctypes`, lo que evita el bloqueo de ABI de `libtorch` y permite usarlo desde cualquier versión de PyTorch/CUDA en Linux x86_64. Según el autor, no hay derrame de registros (0 bytes register spill) en ningún kernel ni arquitectura, y la `cudart` se enlaza de forma estática.

Es relevante para desarrolladores que despliegan LLMs en GPUs con memoria limitada: los GEMV cuantizados en INT4/INT8/FP8/NVFP4 con `M=1..8` cubren el caso de decodificación autoregresiva (batch pequeño), donde la carga de pesos domina el coste. El repositorio incluye además utilidades de empaquetado, repaquetado de capas GPTQ/AutoRound, parcheo automático de modelos de Hugging Face y helpers de KV cache estática compatibles con CUDA Graphs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: librería de kernels CUDA fusilados (GEMV WxA16, RMSNorm, SwiGLU/GeGLU, RoPE NeoX, Walsh-Hadamard) con ABI `extern "C"` cargada por `ctypes` |
| Parametros totales | No aplica (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo generativo) |
| Tipos de cuantizacion | INT8 per-channel, FP8 `e4m3fn` per-channel, INT4 simétrico g=32 y g=128, INT4 asimétrico g=128, GPTQ/AutoRound INT4 g=128 nativo, NVFP4 (E2M1 + FP8 e4m3fn, g=16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; distribución como librería compartida `libfused_wxa16_llm.so` (fatbin CUDA) y fuente `csrc/fused_wxa16.cu` |

## Arquitectura y entrenamiento

No hay entrenamiento ni arquitectura de red neuronal. El repositorio contiene kernels CUDA escritos específicamente para operaciones de inferencia de LLMs. Los GEMV fusionados cubren `M` entre 1 y 8 (decodificación y batch pequeño) con distintos formatos de cuantización de pesos: INT8 por canal, FP8 e4m3fn por canal (decodificación exacta IEEE mediante LUT en memoria compartida, compatible de Ampere a Blackwell), INT4 simétrico con `group_size` 32 y 128, INT4 asimétrico con `group_size` 128 y `(q - zp) * s`, INT4 nativo GPTQ/AutoRound en layout `[K/8, N] int32` sin repaquetado, y NVFP4 (`E2M1` + `FP8 e4m3fn`, `g=16`) mediante LUT BF16x2.

Las operaciones elementales fusionadas incluyen RMSNorm (variantes estándar, `w + 1.0` para Gemma/Qwen3.5, sin escala, pesos BF16 o FP32), SwiGLU y GeGLU con E/S BF16 y matemáticas en FP32, RoPE NeoX in-place (`rotate_half`) sobre Q y K con dimensión rotatoria parcial y cos/sin en BF16 o FP32, y una Walsh-Hadamard por bloques mediante registros y `warp shuffle` (0 memoria compartida, 0 barreras para `B <= 256`). El paquete incluye también `pack_int4_g128_sym`, `pack_int4_g128_asym`, `repack_gptq_to_rowmajor`, la función `patch_llm_fused(model)` que autodetecta Gemma2/3/4, Qwen2/3/3.5, Llama, Mistral, Nemotron, MiniCPM, Dory y MiMo para parchear RMSNorm y SwiGLU/GeGLU con verificación de paridad de un solo paso, y los helpers `SimpleStaticKVCache` y `CUDAGraphDecoder`.

## Capacidades

- GEMV cuantizado INT8 por canal con E/S BF16 para `M=1..8`.
- GEMV FP8 `e4m3fn` por canal con decodificación IEEE exacta vía LUT en memoria compartida.
- GEMV INT4 simétrico con `group_size` 32 y 128, y asimétrico con `group_size` 128.
- GEMV INT4 nativo GPTQ/AutoRound sin repaquetado y ruta de repaquetado a layout row-major.
- GEMV NVFP4 (`E2M1` + `FP8 e4m3fn`, `group_size` 16).
- RMSNorm fusionado en BF16 con soporte de variantes Gemma/Qwen (desplazamiento `w + 1.0`) y sin escala.
- SwiGLU y GeGLU fusionados con E/S BF16 y acumulación en FP32.
- RoPE NeoX in-place sobre Q y K con dimensión rotatoria parcial.
- Transformada de Walsh-Hadamard normalizada por bloques de potencias de 2 entre 2 y 256.
- Parcheo automático de modelos de Hugging Face (RMSNorm + SwiGLU/GeGLU) con verificación de paridad.
- KV cache estática sin ramas compatible con CUDA Graphs y decodificador con CUDA Graphs.
- Portabilidad por ABI `extern "C"`: uso desde `ctypes` sin dependencia de ABI de `libtorch`, en Linux x86_64.

## Casos de uso

- Decodificación autoregresiva en GPUs de consumo: los GEMV INT4 g=128 e INT8 sustituyen la capa `Linear` cuantizada en pasos `M=1..8`, donde el cuello de botella es la lectura de pesos. En RTX 3090 el kernel INT4 g=128 simétrico sobre `15360x3840` pasa de 3,35 ms en eager a 0,039 ms.
- Cuantización GPTQ/AutoRound sin repaquetado: `fused_gemv_int4_g128_gptq` consume directamente `qweight` en layout `[K/8, N] int32` y `scales` en `[K/128, N] fp16`, lo que permite ejecutar checkpoints GPTQ ya publicados sin conversión previa.
- Inferencia FP8 en Ampere: `fused_gemv_fp8_e4m3_per_ch` decodifica `e4m3fn` de forma exacta en sm_80/sm_86, donde no hay FP8 nativo; en `15360x3840` reporta 809 GB/s efectivos y 22,67x frente a eager.
- Aceleración de checkpoints Gemma y Qwen: `patch_llm_fused` detecta el modelo y sustituye RMSNorm y SwiGLU/GeGLU por las versiones fusionadas, con verificación de paridad de un solo paso para confirmar que la salida coincide.
- Despliegue con CUDA Graphs: `SimpleStaticKVCache` y `CUDAGraphDecoder` permiten capturar el bucle de decodificación sin ramas dependientes de datos, reduciendo el overhead de lanzamiento en servidores de baja latencia.
- Investigación en cuantización y rotaciones: `fused_hadamard_bf16` (sin memoria compartida ni barreras para bloques hasta 256) sirve para probar rotaciones Hadamard en pipelines de cuantización y para experimentos de transformadas rápidas sobre activaciones.
- Inferencia NVFP4 en sm_120 (Blackwell): `fused_gemv_nvfp4_g16` cubre pesos NVFP4 con `group_size` 16 mediante LUT BF16x2, con 561 GB/s efectivos sobre `15360x3840`.

## Benchmarks y rendimiento

Según el autor, en RTX 3090 (`sm_86`, `torch 2.15.0+cu132`) pasan 188/188 comprobaciones de paridad con `cos_sim >= 0.9999` (mínimo 0.9999900) para `M in {1, 2, 4, 8}` y formas `3840x4096`, `14336x3840`, `15360x3840`, `4096x12288` y `2560x6912`. `rmsnorm_unscaled`, `swiglu_bf16`, `geglu_bf16`, `rope_neox_bf16` y `hadamard_b2/4/8/16/64/256` son bit-exactas en BF16 (`max_abs_diff = 0.0`).

Micro-benchmarks de kernels (CUDA Events, mediana de 5 x 80 iteraciones):

| Kernel | Forma | Fusionado (ms) | Eager (ms) | GB/s efectivos | Speedup vs eager |
|---|---:|---:|---:|---:|---:|
| `fused_gemv_int8_per_ch` | `15360x3840` | 0.1645 | 1.5635 | 359.1 | 9.50x |
| `fused_gemv_fp8_e4m3_per_ch` | `15360x3840` | 0.0730 | 1.6551 | 809.2 | 22.67x |
| `fused_gemv_int4_g32_sym` | `15360x3840` | 0.0418 | 4.0846 | 795.5 | 97.83x |
| `fused_gemv_int4_g128_sym` | `15360x3840` | 0.0387 | 3.3499 | 787.5 | 86.63x |
| `fused_gemv_int4_g128_asym` | `15360x3840` | 0.0401 | 3.3485 | 770.8 | 83.50x |
| `fused_gemv_int4_g128_gptq` | `12288x4096` | 0.0793 | 2.8728 | 327.7 | 36.23x |
| `fused_gemv_nvfp4_g16` | `15360x3840` | 0.0592 | 4.6849 | 561.4 | 79.19x |
| `fused_rmsnorm_bf16` | `512x4096` | 0.0127 | 0.1429 | 660.6 | 11.24x |
| `fused_swiglu_bf16` | `512x12288` | 0.0480 | 0.0816 | 786.0 | 1.70x |
| `fused_geglu_bf16` | `512x15360` | 0.0600 | 0.1022 | 786.5 | 1.70x |

La tabla de micro-benchmarks de la model card está truncada en el último kernel (`fused_r...`); el resto de resultados está en `benchmarks/bench_sm86.json`, no incluido en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con capacidad de cómputo 8.0, 8.6, 8.9, 9.0 o 12.0 (Ampere, Ada, Hopper, Blackwell). PTX `compute_120` incluido para recompilación adelantada.
- Precisión de operaciones: pesos cuantizados en memoria (INT4 a 4 bits por peso, INT8 a 8 bits, FP8/NVFP4 a 8 y 4 bits respectivamente); activaciones y salidas en BF16.
- Sistema operativo: Linux x86_64.
- Kit CUDA: precompilado con nvcc 13.5; recompilable desde `csrc/fused_wxa16.cu` para otras versiones con el comando `nvcc -O3 --shared -Xcompiler -fPIC` y los `-gencode` correspondientes.
- Dependencias en tiempo de ejecución: `libstdc++`, `libm`, `libgcc_s` y `libc` (cudart enlazada estáticamente).
- Uso con PyTorch: requiere `torch` con soporte CUDA (probado con `torch 2.15.0+cu132` en RTX 3090); no hay acoplamiento al ABI de `libtorch`.
- Carga: `torch.utils.cpp_extension` / `kernels.get_kernel("JoaoZaokk/fused-wxa16-llm-kernels", version=1, trust_remote_code=True)`.
- VRAM estimada: no disponible como dato del repositorio; depende del modelo LLM sobre el que se apliquen los kernels.
- Latencia y throughput: los valores de la sección de benchmarks corresponden a micro-benchmarks de kernel en RTX 3090, no a extremo a extremo de un modelo.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el paquete se integra vía PyTorch y CUDA.

## Comparativa con modelos similares

| Proyecto | Categoría | Formatos soportados | Licencia | ABI / integración |
|---|---|---|---|---|
| `JoaoZaokk/fused-wxa16-llm-kernels` | Kernels CUDA GEMV WxA16 + elementales | INT8, FP8 e4m3fn, INT4 g32/g128 sim/asim, GPTQ nativo, NVFP4 g16 | Apache 2.0 | `extern "C"` + `ctypes`, sin ABI de `libtorch` |
| PyTorch nativo (`torch.nn.functional`) | Operaciones de referencia en eager | BF16/FP16/FP32, cuantización vía `bitsandbytes` o `torchao` | BSD-3 | Dependencia de ABI de `libtorch` |
| `bitsandbytes` | Kernels de cuantización y optimizadores | INT8, NF4, FP4 | MIT | Extensión PyTorch con ABI de `libtorch` |
| `flash-attn` / FlashInfer | Kernels de atención | FP16/BF16/FP8 | BSD-3 / Apache 2.0 | Extensión PyTorch/CUDA |
| `llama.cpp` (GGUF) | Motor de inferencia cuantizada | Q4_0 a Q8_0, K-quants, IQ | MIT | C/C++, no requieren PyTorch |

No se han publicado comparativas directas con estos proyectos en la información disponible. La ventaja declarada frente a `bitsandbytes` y `torchao` es la ausencia de dependencia del ABI de `libtorch`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, visión o multilingües. Cualquier uso requiere un checkpoint LLM externo (Llama, Qwen, Gemma, Mistral, Nemotron, MiniCPM, Dory, MiMo, según los detectores del parcheo).
- Los kernels GEMV están limitados a `M=1..8`; para prefill o batch grande (M mayor) no hay kernel incluido en la información disponible.
- El fatbin precompilado requiere CUDA 13.5 y una GPU con capacidad de cómputo 8.0 o superior; en GPUs más antiguas (Volta, Turing) o con toolkits anteriores hay que recompilar.
- Solo Linux x86_64; no se menciona soporte para Windows, macOS ni ARM.
- La comprobación de paridad reportada se limita a cinco formas de matriz y a `cos_sim >= 0.9999` para los GEMV; las operaciones elementales reportan igualdad bit a bit en BF16. No hay validación publicada en otras arquitecturas de GPU distintas de `sm_86`.
- Las cifras de speedup proceden de micro-benchmarks de kernel en RTX 3090 y no implican la misma mejora en extremo a extremo, donde dominan atención y otros cuellos de botella.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no incluye patentes explícitas (cláusula de patentes estándar de Apache 2.0).
- Uso de `trust_remote_code=True` en `get_kernel`: implica ejecutar código del repositorio; revisar la fuente antes de usarlo en producción.
- El repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB y fue creado y actualizado el mismo día; no hay historial de mantenimiento ni validación comunitaria disponible.
- La model card está truncada en la sección de benchmarks; faltan resultados de los últimos kernels.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/fused-wxa16-llm-kernels
- Resultados de benchmarks referenciados en la model card: `benchmarks/bench_sm86.json` (dentro del repositorio)
- Fuente CUDA referenciada: `csrc/fused_wxa16.cu` (dentro del repositorio)
- Paper, blog, repositorio GitHub o demo: no disponibles en la información proporcionada.
