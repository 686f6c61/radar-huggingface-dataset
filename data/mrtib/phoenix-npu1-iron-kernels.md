# mrtib/phoenix-npu1-iron-kernels

## Resumen

`mrtib/phoenix-npu1-iron-kernels` no es un modelo de lenguaje, sino una colección de artefactos compilados (xclbins e instrucciones) y diseños IRON para la NPU integrada del AMD Ryzen 7 7840HS (arquitectura Phoenix / XDNA 1 / AIE-ML / AIE2). El autor, mrtib, publica kernels de GEMM, GEMV y fusión de operaciones compilados íntegramente en Linux con el toolchain open source `mlir-aie` v1.3.2 y `llvm-aie`/Peano, sin necesidad de licencia propietaria, Windows ni cuenta de AMD.

El repositorio resuelve un problema práctico: hasta ahora compilar para la NPU XDNA requería el stack propietario de AMD, y este proyecto demuestra que es viable hacerlo con herramientas abiertas, verificando cada kernel bit a bit contra numpy sobre hardware real. Incluye además kernels GEMM bf16 para dos transformers concretos (MiniLM-L6 y Qwen3-Embedding-0.6B), lo que lo convierte en material de referencia para quien quiera acelerar cargas de trabajo de inferencia en la NPU de estos APUs.

Es relevante ahora porque la NPU de los APUs Phoenix está presente en millones de portátiles pero apenas tiene soporte de software abierto, y este trabajo documenta tanto los artefactos como la receta de compilación (parámetros `n_aie_cols`, tiles `m/k/n`) para reproducirlos. El tamaño del repo es de 0,0 GB y las descargas registradas son 0, lo que indica que es un recurso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels compilados para AMD XDNA 1 / AIE-ML / AIE2 (NPU1, Phoenix/Hawk Point); no es un modelo transformer |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible; los kernels operan en int16 (GEMM/GEMV), bf16 (adds y GEMMs de transformers) e int32 como salida de acumulacion |
| Idiomas soportados | en (segun metadatos; el contenido tecnico esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | xclbin + ficheros `.insts.txt` (instrucciones del array), diseños fuente en Python (IRON) |

## Arquitectura y entrenamiento

No hay entrenamiento: son artefactos de compilación estática para un acelerador espacial. Cada xclbin contiene un diseño mapeado sobre la topología de columnas del array AIE2 de la NPU Phoenix; los kernels publicados incluyen un GEMM int16 256³ en una columna (30,5 GOPS), un GEMM int16 512³ en 16 núcleos (4×4, 264,7 GOPS), un GEMV int16 288² (0,4 GOPS, 1,4 GOPS con ejecución pooled/pipelined), y dos variantes de suma bf16 (fusión de dos etapas frente a suma simple) para demostrar op-fusion.

La parte más interesante son los GEMM bf16 para transformers: para MiniLM-L6 se cubren las formas qkv 384→1152, o 384→384, ffn1 384→1536 y ffn2 1536→384 con M entre 512 y 8192; para Qwen3-Embedding-0.6B se cubren qkv 1024→4096, o 2048→1024, gate_up 1024→6144 y down 3072→1024 con M=4096 (batch 64 × seq 64). Los tiles usan m=128 para qkv/o y m=64 para gate_up/down. La receta de compilación recuperada de los artefactos es el diseño `whole_array`, `use_iron=1`, `n_aie_cols=4` y m/k/n de 128x64x32 (qkv/o) o 64x64x32 (gate_up/down); el binario `final_4096x3072x1024_64x64x32_4c` es byte-idéntico (sha256) al `down` publicado.

## Capacidades

- Ejecución de GEMM int16 con acumulación int32 sobre la NPU, verificada bit-exacta contra numpy.
- Ejecución de GEMV int16 con batch=1 (aunque limitada por el round-trip host↔NPU).
- Fusión de operaciones bf16 (add + add) en dos etapas sobre el array.
- GEMM bf16 para capas de transformers (qkv, proyección de salida, FFN) con M variable.
- Runner `NpuKernel` que abstrae XRT/pyxrt: carga xclbin + insts y opera sobre arrays de numpy.
- Buffer objects pooled (2,1× de mejora en dispatch) y `run_many()` pipelined (4× de mejora).
- No soporta tool calling, agentes, visión ni generación de texto: es infraestructura de cómputo, no un modelo generativo.

## Casos de uso

- Aceleración de capas lineales en inferencia de embeddings: usar los kernels qkv/o/ffn de MiniLM-L6 para descargar trabajo de la CPU en tareas de retrieval y búsqueda semántica sobre el APU.
- Serving de Qwen3-Embedding-0.6B: los kernels gate_up/down y qkv/o permiten explorar la ejecución de las capas densas del modelo en la NPU con bf16, midiendo el coste de acumulación en 28 capas.
- Investigación de toolchains abiertos para XDNA: punto de partida reproducible (`bootstrap.sh`, `setup-env.sh`) para validar `mlir-aie` y Peano sin el stack propietario de AMD.
- Benchmarking de NPU frente a CPU/iGPU: los kernels publicados permiten medir GOPS reales en un 7840HS y comparar con alternativas de cómputo.
- Prototipado de op-fusion: el experimento `fused-add-add` sirve como plantilla para diseñar cadenas de operadores fusionados en el array.
- Docencia y experimentación con aceleradores espaciales: los diseños IRON y el runner en Python facilitan entender el mapeo de GEMMs sobre una topología de columnas AIE2.
- Validación de portabilidad: comprobar que los xclbins cargan y producen resultados correctos en un 7840HS antes de integrarlos en un pipeline mayor.

## Benchmarks y rendimiento

Datos medidos por el autor sobre un 7840HS real:

| Kernel | Op | Forma | Núcleos | Throughput |
|---|---|---|---|---|
| gemm-256-1col | int16 GEMM | 256³ | 1 | 30,5 GOPS |
| gemm-512-4col | int16 GEMM | 512³ | 16 (4×4) | 264,7 GOPS |
| gemv-288 | int16 GEMV | 288² | 1 | 0,4 GOPS (1,4 pooled) |
| fused-add-add | bf16 add fusion | 4096 | 2 | prueba de fusión |
| single-add | bf16 add | 4096 | 1 | baseline |

Verificación de los GEMM bf16 de Qwen3 (M=4096, referencia fp32):

| Kernel | M | K | N | cos | rel | ms |
|---|---|---|---|---|---|---|
| qkv | 4096 | 1024 | 4096 | 0,999572 | 0,0365 | 51,8 |
| o | 4096 | 2048 | 1024 | 0,998382 | 0,0611 | 15,4 |
| gate_up | 4096 | 1024 | 6144 | 0,999572 | 0,0374 | 168,8 |
| down | 4096 | 3072 | 1024 | 0,996448 | 0,0825 | 22,9 |

La sonda de layout (B = identidad) da error máximo 0,0000 en las cuatro formas. El cos 0,80 de Qwen3 corresponde a la acumulación extremo a extremo en 28 capas, no a un GEMM defectuoso: el error relativo normalizado por K queda en la misma banda (~1,1e-4) que los kernels sanos de MiniLM. MiniLM verifica cos 0,999 frente a fp32.

## Requisitos de hardware

- NPU AMD Ryzen 7 7840HS (Phoenix / XDNA 1 / AIE2). No carga en NPU2/NPU4 (Strix, Strix Halo, Krackan, AIE2P).
- Sistema operativo Linux con el toolchain `mlir-aie` v1.3.2 + `llvm-aie`/Peano para recompilar; para ejecutar basta XRT/pyxrt.
- No requiere GPU dedicada; el cómputo ocurre en la NPU integrada del APU.
- Despliegue mediante el runner `NpuKernel` (Python + numpy) del repo `xdna-npu-toolkit`; no hay integración con vLLM, llama.cpp, Ollama ni TGI.
- Throughput de referencia: hasta 264,7 GOPS en GEMM int16 512³ con 16 núcleos; el GEMV batch=1 es 8× más lento que la CPU por el coste de round-trip.
- Latencia de los GEMM bf16 de Qwen3 entre 15,4 ms (o) y 168,8 ms (gate_up) para M=4096.

## Comparativa con modelos similares

| Alternativa | Tipo | Ventaja | Limitación |
|---|---|---|---|
| Stack propietario AMD (Vitis AI / Ryzen AI) | Toolchain oficial | Soporte amplio, más capas y modelos | Requiere licencia, Windows y cuenta AMD |
| `Xilinx/mlir-aie` (upstream) | Toolchain open source | Base sobre la que se construye este repo | No incluye kernels precompilados para Phoenix |
| `tibrezus/xdna-npu-toolkit` | Repo del mismo autor | Incluye los diseños y scripts de compilación | Trabajo en curso para serving de modelo completo |

## Limitaciones y advertencias

- No es un modelo de embeddings ni de lenguaje: son primitivas (GEMM/GEMV/fusión). El serving de modelo completo en NPU está en curso (issue #12 del repo).
- Los artefactos están atados a NPU1 (Phoenix/Hawk Point, AIE2); no funcionan en NPU2/NPU4.
- El GEMV batch=1 es 8× más lento que la CPU por el coste de ida y vuelta host↔NPU; la vía viable es el GEMM batcheado.
- El compilador Peano es de un solo núcleo; el rendimiento multicolumna del diseño 4-col se logra por la topología del array, no por compilación multicore.
- La acumulación bf16 en 28 capas degrada la similitud coseno a 0,80 en Qwen3; hay que valorar si es aceptable para la aplicación.
- Licencia Apache-2.0, compatible con uso comercial, pero sin garantías de corrección más allá de las verificaciones publicadas.
- Sin datos de sesgo, alucinación ni comportamiento lingüístico: no aplica al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/mrtib/phoenix-npu1-iron-kernels
- Repo del toolkit: https://github.com/tibrezus/xdna-npu-toolkit
- Issue de serving de modelo completo: https://github.com/tibrezus/xdna-npu-toolkit/issues/12
- Experimento de fusión: https://github.com/tibrezus/xdna-npu-toolkit/blob/main/iron/results/fusion-experiment.md
- Log de investigación: https://github.com/tibrezus/xdna-npu-toolkit/issues/8
- Toolchain mlir-aie: https://github.com/Xilinx/mlir-aie
- Toolchain llvm-aie/Peano: https://github.com/Xilinx/llvm-aie
