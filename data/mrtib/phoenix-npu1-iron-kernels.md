# mrtib/phoenix-npu1-iron-kernels

## Resumen

`mrtib/phoenix-npu1-iron-kernels` no es un modelo de lenguaje, sino un repositorio de kernels compilados (xclbins) y diseños IRON para la NPU integrada de los procesadores AMD Ryzen 7 7840HS (familia Phoenix, arquitectura XDNA 1 / AIE-ML / AIE2). El autor, `mrtib`, los ha compilado íntegramente en Linux con el toolchain open source `mlir-aie` v1.3.2 y `llvm-aie`/Peano, sin licencias propietarias, sin Windows y sin cuenta de AMD. El repositorio incluye primitivas de GEMM/GEMV en int16, experimentos de fusión de operadores en bf16 y GEMMs de transformers (MiniLM-L6 y Qwen3-Embedding-0.6B) en bf16.

Su relevancia radica en que demuestra que es posible compilar y ejecutar kernels de IA en la NPU de AMD con herramientas abiertas, algo históricamente restringido al stack propietario de AMD (Ryzen AI) y a Windows. El repositorio documenta verificaciones bit-exactas contra numpy y mediciones reales de rendimiento en hardware (por ejemplo, 264,7 GOPS en un GEMM int16 de 512³ con 16 núcleos), lo que lo convierte en una referencia útil para quien quiera explorar la programación de NPUs XDNA desde Linux.

El tamaño del repositorio es de 0,0 GB según Hugging Face, la licencia es Apache-2.0 y el idioma declarado es inglés. No contiene pesos de modelo ni una pipeline de inferencia de extremo a extremo: es un conjunto de bloques de construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; kernels AIE2 (AIE-ML) compilados con mlir-aie/Peano para NPU AMD XDNA 1 (Phoenix) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | int16 (GEMM/GEMV i16→i32) y bf16 (GEMMs de transformer y fusión add-add) |
| Idiomas soportados | en (etiqueta declarada; no aplica a kernels) |
| Licencia | Apache-2.0 |
| Formato de pesos | xclbin + ficheros `.insts.txt` (instrucciones) y código fuente Python/IRON |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino artefactos de compilación para la matriz de unidades AIE2 de la NPU XDNA 1. Los kernels se generan con `mlir-aie` y el compilador Peano de `llvm-aie`, y se empaquetan como xclbins acompañados de ficheros de instrucciones. El diseño `NpuKernel` (en `designs/npu_kernel.py`) abstrae XRT y `pyxrt` para cargar y ejecutar los kernels sobre arrays de numpy, con buffers de objetos (BO) agrupados y ejecución en pipeline mediante `run_many()`.

Los kernels incluidos cubren: GEMM int16 de 256³ en 1 núcleo (30,5 GOPS), GEMM int16 de 512³ en 16 núcleos con topología 4×4 (264,7 GOPS), GEMV int16 de 288² en 1 núcleo (0,4 GOPS, penalizado por el round-trip host↔NPU), y experimentos de fusión de dos sumas bf16 frente a una suma simple. Además, se incluyen GEMMs de transformers en bf16 para MiniLM-L6 (shapes qkv 384→1152, o 384→384, ffn1 384→1536, ffn2 1536→384, con M de 512 a 8192) y para Qwen3-Embedding-0.6B (qkv 1024→4096, o 2048→1024, gate_up 1024→6144, down 3072→1024, con M=4096). Los tiles de Qwen3 usan m=128 para qkv/o y m=64 para gate_up/down.

## Capacidades

- Ejecución de GEMM int16 (i16→i32) y GEMV int16 sobre la NPU de Ryzen 7 7840HS, verificados bit-exactos frente a numpy.
- GEMMs en bf16 para capas de transformers (MiniLM-L6 y Qwen3-Embedding-0.6B), con verificación frente a referencia fp32 (coseno 0,999 en MiniLM y 0,80 en Qwen3 tras 28 capas).
- Experimentos de fusión de operadores (dos sumas bf16 fusionadas frente a una suma simple) para demostrar reducción de lanzamientos.
- Runner `NpuKernel` que abstrae XRT y permite ejecutar kernels desde Python con arrays de numpy.
- Ejecución agrupada (pooled BOs, 2,1× de mejora en dispatch) y en pipeline (`run_many()`, 4× de mejora).
- Scripts de reproducción del toolchain (`bootstrap.sh`, `setup-env.sh`) para compilar con `mlir-aie` y Peano en Linux.
- No incluye generación de texto, razonamiento, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Prototipado de kernels de IA en NPU desde Linux: usar los xclbins y el runner `NpuKernel` para ejecutar GEMMs int16 o bf16 en la NPU de un Ryzen 7 7840HS sin depender del stack propietario de AMD, útil para validar ideas de aceleración antes de portarlas a producción.
- Aceleración de capas de embedding en pipelines de búsqueda semántica: los GEMMs bf16 de Qwen3-Embedding-0.6B permiten ejecutar las proyecciones qkv, o, gate_up y down en la NPU, con M=4096 (batch 64 × secuencia 64), reduciendo la carga de la CPU en servidores con APU AMD.
- Evaluación de precisión numérica de kernels: las verificaciones incluidas (coseno, error relativo normalizado por K, barrido de profundidad) sirven como plantilla para medir cómo degrada la acumulación bf16 a lo largo de capas de un transformer.
- Investigación sobre fusión de operadores en aceleradores: los experimentos `fused-add-add` y `single-add` permiten estudiar el impacto de fusionar operaciones en el número de lanzamientos y en la latencia, con un caso reproducible de dos sumas bf16 sobre 4096 elementos.
- Benchmarking de NPUs XDNA: los datos de throughput (30,5 GOPS en 1 núcleo, 264,7 GOPS en 16) y las latencias medidas (51,8 ms para qkv 4096×1024×4096, 168,8 ms para gate_up 4096×1024×6144) sirven para comparar el rendimiento de la NPU con CPU y GPU en cargas de GEMM.
- Docencia y formación en programación de aceleradores: el repositorio incluye el código fuente IRON, los scripts de compilación y la documentación de verificación, lo que lo convierte en material práctico para aprender a compilar kernels con `mlir-aie` y Peano.
- Base para servir modelos completos en NPU: aunque el autor indica que el serving de modelos completos está en curso (issue #12 del repositorio), los GEMMs de MiniLM y Qwen3 son los bloques necesarios para ensamblar una pipeline de inferencia de extremo a extremo en la NPU.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son mediciones reales en hardware (Ryzen 7 7840HS), no benchmarks estandarizados de modelos de lenguaje.

| Kernel | Operación | Forma | Núcleos | Throughput |
|---|---|---|---|---|
| `gemm-256-1col` | GEMM int16 (i16→i32) | 256³ | 1 | 30,5 GOPS |
| `gemm-512-4col` | GEMM int16 | 512³ | 16 (4×4) | 264,7 GOPS |
| `gemv-288` | GEMV int16 (batch=1) | 288² | 1 | 0,4 GOPS (1,4 en pipeline) |
| `fusion/fused-add-add` | suma bf16 fusionada en 2 etapas | 4096 | 2 | prueba de fusión |
| `fusion/single-add` | suma bf16 simple | 4096 | 1 | línea base |

Verificación de los GEMMs de Qwen3 en hardware (M=4096, entradas normales aleatorias, referencia fp32 en CPU):

| Kernel | M | K | N | Coseno | Error relativo | Tiempo (ms) |
|---|---|---|---|---|---|---|
| qkv | 4096 | 1024 | 4096 | 0,999572 | 0,0365 | 51,8 |
| o | 4096 | 2048 | 1024 | 0,998382 | 0,0611 | 15,4 |
| gate_up | 4096 | 1024 | 6144 | 0,999572 | 0,0374 | 168,8 |
| down | 4096 | 3072 | 1024 | 0,996448 | 0,0825 | 22,9 |

Barrido de profundidad (mismos 8 textos, kernels NPU frente a referencia fp32, batch ajustado a M=4096):

| Profundidad | Capas conservadas | Coseno medio |
|---|---|---|
| 1 | 1 | 0,99378 |
| 2 | 2 | 0,98944 |
| 4 | 4 | 0,97844 |
| 8 | 8 | 0,96035 |
| 14 | 14 | 0,92430 |
| 28 | 28 | 0,79616 (mínimo 0,73164) |

El error relativo por elemento normalizado por K se mantiene en la misma banda (aproximadamente 1,1×10⁻⁴) en todos los kernels de Qwen3 y MiniLM, lo que indica que el coseno de 0,80 a 28 capas se debe a la acumulación bf16, no a un GEMM defectuoso. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) porque no aplica a un repositorio de kernels.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen 7 7840HS con NPU Phoenix (XDNA 1 / AIE-ML / AIE2). Los artefactos no cargan en NPU2/NPU4 (Strix, Strix Halo, Krackan), que usan AIE2P y overlays distintos.
- Sistema operativo: Linux, con el toolchain `mlir-aie` v1.3.2 y `llvm-aie`/Peano para compilar; XRT para ejecutar.
- VRAM: no aplica (se ejecuta en la NPU integrada, no en GPU); no se especifican requisitos de memoria del host más allá de los buffers de los tensores.
- GPU recomendadas: no aplica; el repositorio no usa GPU.
- Cabe en hardware consumer: sí, en portátiles y mini-PC con Ryzen 7 7840HS u otros Phoenix/Hawk Point.
- Opciones de despliegue: ejecución directa con el runner `NpuKernel` sobre `pyxrt`/XRT; scripts `bootstrap.sh` y `setup-env.sh` para reproducir el entorno. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: GEMM int16 de 512³ a 264,7 GOPS en 16 núcleos; GEMMs bf16 de Qwen3 con latencias de 15,4 ms (o), 22,9 ms (down), 51,8 ms (qkv) y 168,8 ms (gate_up) para M=4096. El GEMV de batch=1 es 8× más lento que la CPU por el round-trip host↔NPU.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la información proporcionada, ya que se trata de un repositorio de kernels para una NPU concreta y no de un modelo de lenguaje. Como referencias del mismo ámbito (aceleración en NPU XDNA) se puede mencionar el stack propietario de AMD (Ryzen AI, con licencia y soporte en Windows), pero no se han proporcionado datos de rendimiento de ese stack en la información disponible para una comparación cuantitativa. Tampoco hay datos de otros repositorios de kernels open source para NPU XDNA en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo de embeddings completo: son bloques de construcción (GEMM, GEMV, fusión) y el serving de modelos completos en NPU está en curso (issue #12 del repositorio).
- Específico de hardware: solo funciona en NPU1 (Phoenix / Hawk Point, AIE2); no carga en NPU2/NPU4 (Strix / Strix Halo / Krackan), que usan AIE2P y overlays diferentes.
- El GEMV de batch=1 (`gemv-288`) es 8× más lento que la CPU debido al coste del round-trip host↔NPU; el camino viable es el GEMM por lotes.
- El compilador Peano es de un solo núcleo; el diseño de 4 columnas logra el rendimiento multicolumna mediante la topología del array, no mediante un compilador multinúcleo.
- Precisión: la acumulación bf16 a lo largo de 28 capas reduce el coseno a 0,80 (mínimo 0,73) frente a la referencia fp32; para tareas sensibles a la precisión conviene evaluar el impacto.
- Requiere Linux y el toolchain `mlir-aie`/Peano; no hay soporte documentado para Windows ni para el stack propietario de AMD.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías de idoneidad para producción.
- El repositorio tiene 0 descargas y 1 like en Hugging Face, por lo que el soporte de la comunidad es mínimo.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/mrtib/phoenix-npu1-iron-kernels
- Repositorio de código: https://github.com/tibrezus/xdna-npu-toolkit
- Issue de serving de modelos completos: https://github.com/tibrezus/xdna-npu-toolkit/issues/12
- Experimento de fusión: https://github.com/tibrezus/xdna-npu-toolkit/blob/main/iron/results/fusion-experiment.md
- Registro de investigación: https://github.com/tibrezus/xdna-npu-toolkit/issues/8
- Toolchain mlir-aie: https://github.com/Xilinx/mlir-aie
- Toolchain llvm-aie: https://github.com/Xilinx/llvm-aie
