# ahrazzle/Silqing

## Resumen

Silqing V2 (`ahrazzle/Silqing`) es un motor de inferencia bare-metal y una distribución cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, publicado por Moissanite Labs / Foundation-0 bajo el identificador de Hugging Face `ahrazzle`. No se trata de un modelo entrenado desde cero, sino de una reimplementación de inferencia en CUDA `sm_86` e Intel `AVX-512` que ejecuta los pesos originales de Inkling-2-Mini mediante un esquema de cuantización propio denominado SiliQuant, con formato de archivo `.slqi`.

El modelo base es un transformer disperso (MoE) de 26,39 mil millones de parámetros totales, de los cuales 26,07B corresponden a la torre de texto y 5,35B son parámetros activos con `K=3`. La arquitectura consta de 24 capas físicas con un núcleo recurrente de 12 capas (`L6..17`) y 128 expertos enrutados por capa con top-8. Silqing V2 comprime estos pesos a un binario de 12,07 GB (3,125 bits por peso en los expertos `L0..19`, 4,5 bpw en los expertos de salida `L20..23`, atención y `lm_head`, y 168 tensores del núcleo recurrente en BF16 sin cuantizar).

La relevancia del proyecto reside en su enfoque de ingeniería de sistemas: inferencia con paridad FP32 verificada (error máximo de logits de `9,06e-6` en `B=1`), cero spill de registros en los kernels, un sistema de caché de expertos con reducción del 96,22% en swaps y un rendimiento declarado de 46,38 tok/s en una RTX 3080 Laptop con solo 6,179 GiB de VRAM estática. Todo el código y los pesos heredan la licencia Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (12 capas `L6..17`), 24 capas físicas, 128 expertos enrutados por capa, top-8 |
| Parámetros totales | 26,39B (26,07B en la torre de texto) |
| Parámetros activos | 5,35B con `K=3` |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3,125 bpw (SoA `g=128`) en expertos `L0..19`; 4,5 bpw (`g=32`) en expertos de salida `L20..23`, 132 lineales de atención y `lm_head`; 168 tensores del núcleo recurrente en BF16 sin cuantizar |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (binario propietario SiliQuant, 12,07 GB / 11,239 GiB), con motores CUDA `sm_86` y `AVX-512` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 24 capas físicas, de las cuales las capas `L6` a `L17` forman un núcleo recurrente de 12 capas que se ejecuta en bucle. Cada capa dispone de 128 expertos enrutados con activación top-8, y el modelo activa 5,35B parámetros con `K=3`. Silqing V2 no entrena el modelo: redistribuye y cuantiza los pesos originales mediante SiliQuant, un esquema de cuantización de retícula (`lattice-quantization`, `a16-lattice`) con transformadas de Hadamard por bloques (`block-hadamard`) y codificación extendida de Hamming (`extended-hamming`).

La innovación técnica del release es fundamentalmente de sistemas. El motor compila 39 kernels principales, 135 de benchmark y 135 compartidos en `.so` con `nvcc -arch=sm_86 -O3 --Werror all-warnings`, todos con un máximo de 48 registros, cero bytes de pila y cero spill (`0` instrucciones SASS `LDL`/`STL`). Incluye decodificación entera post-MMA con escalado FP32, Split-K dual-split BF16 en `wo_ud` (`mma.sync.aligned.m16n8k16`), protección SECDED con `VPOPCNTDQ`, trampas de runtime fail-closed (`3/3` en DED de GPU, canario IRIS y DED de cold-batch AVX-512) y ejecución escalar `B=1` preservando frecuencia con diferencia cero entre ISA sobre INT8 con signo. El sistema de caché de expertos combina `ClassLRU` con `CRF(half_life=128)`, filtro de host `cpu_share` de 128 bits y bypass por ráfagas `max_batch`, logrando una reducción del 96,22% en swaps frente a LRU filtrado (720 frente a 19.030), una tasa de acierto del 95,07% y un 31,65% de cold stall.

## Capacidades

- Generación de texto en inglés mediante decodificación autoregresiva sobre los pesos de Inkling-2-Mini.
- Razonamiento y matemáticas heredados del modelo base (el release reporta evaluación NLL sobre GSM8K con `K=4`).
- Ejecución MoE con enrutamiento top-8 y activación selectiva de 5,35B parámetros por token.
- Inferencia por lotes: `B=1`, `B=2` (con Split-KV hasta `seq_pos=0..259`) y `B=16` (hasta `seq_pos=0..7`).
- Modo adaptativo con `K` variable (`mean_k = 2,011` en la evaluación held-out reportada).
- Paridad numérica FP32 verificada frente a la referencia, con top-1 del 16/16 en `B=16 seq_pos=0..7`.
- Ejecución híbrida GPU + CPU con reparto de expertos (`cpu_share`) y ejecución escalar en `AVX-512`.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Despliegue de un MoE de 26B en hardware de consumo: el motor cabe en 6,179 GiB de VRAM estática, lo que permite ejecutar el modelo en una RTX 3080 Laptop o GPUs con 8 GB o más, algo inviable con los pesos BF16 originales.
- Servicio de generación de texto en inglés con latencia interactiva: los 46,38 tok/s en `B=1 K=3` y los 85,60 tok/s en `B=1 K=1` permiten respuestas en tiempo real para asistentes y chatbots de un solo usuario.
- Procesamiento por lotes de alto rendimiento: los 144,13 tok/s en `B=16 K=3` con 0,514 J/tok lo hacen adecuado para tareas de generación masiva donde prima el throughput y la eficiencia energética.
- Investigación en cuantización extrema: el esquema de 3,125 bpw con paridad FP32 verificada sirve como banco de pruebas para estudiar el impacto de la cuantización de retícula en modelos MoE.
- Inferencia en entornos con restricciones de memoria estricta: la asignación estática de 6,179 GiB sin asignación dinámica evita fragmentación y permite planificar el uso de memoria en servidores compartidos.
- Validación de motores de inferencia alternativos: los harnesses de paridad (`collapse_kv_1pass`, Split-KV, SECDED) permiten comparar implementaciones propias contra una referencia con métricas de divergencia publicadas.
- Experimentación con decodificación adaptativa: el modo Adaptive con `K` variable permite explorar el compromiso entre calidad y coste computacional en cargas de trabajo variables.

## Benchmarks y rendimiento

| Métrica | Resultado | Condiciones |
|---|---|---|
| Throughput | 46,38 tok/s | `B=1 K=3`, 1,653 J/tok |
| Throughput | 60,93 tok/s | `B=1` Adaptive (2,02x sobre V1) |
| Throughput | 85,60 tok/s | `B=1 K=1` |
| Throughput | 144,13 tok/s | `B=16 K=3`, 0,514 J/tok |
| Aceleración vs Form A | 12,85x | `B=1 K=3` frente a 3,608 tok/s |
| Aceleración vs V1 | 2,17x (`B=1 K=3`), 2,02x (Adaptive), 3,33x (`B=16`) | — |
| Paridad FP32 (error máx. logits) | 9,06e-6 | `B=1` |
| Paridad FP32 (error máx. logits) | 2,35e-4 | `B=16 seq_pos=0` (59,1% mejor que V1) |
| Paridad FP32 (error máx. logits) | 3,81e-5 | `B=16 seq_pos=0..7`, top-1 16/16 |
| Split-KV `B=2` | 1,06e-3, `cos_min = 0,99999994` | `seq_pos=0..259` |
| Reducción de swaps | 96,22% | 720 frente a 19.030 LRU filtrado |
| Tasa de acierto de caché | 95,07% | — |
| Recall de prefetch | 89,67% | — |
| Cold stall | 31,65% | Umbral `<= 35%` |
| GSM8K NLL (`K=4`) | 1,3874 | Frente a 1,2832 de la línea base Form A |
| Deriva adaptativa held-out WT2 | +0,7237 | `mean_k = 2,011` |

Hardware de referencia: RTX 3080 Laptop GPU + Intel Core i9-11900H. El autor declara explícitamente que algunas métricas no alcanzan los objetivos fijados (collapse_kv_1pass, Split-KV `B=2`, GSM8K NLL, deriva adaptativa y techos de ancho de banda/TDP del portátil).

## Requisitos de hardware

- VRAM estática: 6,179 GiB, sin asignación dinámica.
- GPU validadas: RTX 3080 Laptop (sm_86). El motor compila para `sm_86`, por lo que requiere GPUs Ampere o superiores compatibles con ese target.
- Cabe en GPUs de consumo con 8 GB o más de VRAM; no se documenta funcionamiento en GPUs de 4 o 6 GB.
- CPU: se valida con Intel Core i9-11900H con soporte `AVX-512`; la ruta híbrida depende de instrucciones `AVX-512` y `VPOPCNTDQ`.
- Despliegue: motor propio `custom-cuda` con kernels `.so`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado: 46,38 tok/s (`B=1 K=3`), 85,60 tok/s (`B=1 K=1`), 144,13 tok/s (`B=16 K=3`).
- Eficiencia energética: 1,653 J/tok en `B=1 K=3` y 0,514 J/tok en `B=16 K=3`.
- El autor reporta techos físicos del portátil de 220 tok/s (`B=16 K=3`), 100 tok/s (`B=1 K=1`) y 65 tok/s (Adaptive), no alcanzados en las mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Silqing V2 (este) | 26,39B | 5,35B (`K=3`) | no disponible | Apache 2.0 | `.slqi` + motor CUDA/AVX-512 | 6,179 GiB VRAM, 46,38 tok/s en RTX 3080 Laptop |
| Inkling-2-Mini (base) | 26,39B | 5,35B (`K=3`) | no disponible | Apache 2.0 | safetensors (BF16) | Pesos originales sin cuantizar; referencia de paridad |
| Silqing V1 | 26,39B | 5,35B (`K=3`) | no disponible | Apache 2.0 | `.slqi` | 30,11 tok/s en Adaptive; V2 lo supera 2,02x |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparativa se limita a las variantes del propio proyecto y su modelo base.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- La longitud de contexto no se especifica en la información disponible.
- El autor reconoce desviaciones en varias métricas: `collapse_kv_1pass` (1,61e-4 frente al umbral 1e-5), Split-KV `B=2` (1,06e-3 frente a 1e-3), GSM8K NLL `K=4` (1,3874 frente a 1,2832 de la línea base) y deriva adaptativa WT2 (+0,7237).
- La paridad FP32 es aproximada, no exacta: el error máximo de logits llega a 2,35e-4 en `B=16 seq_pos=0`, lo que puede acumular divergencia en secuencias largas.
- El motor está acoplado a hardware específico: requiere GPU `sm_86` y CPU con `AVX-512` y `VPOPCNTDQ`; no es portable a otras arquitecturas sin recompilación.
- El formato `.slqi` es propietario y solo se consume con el motor `custom-cuda` del autor; no hay integración con ecosistemas estándar de inferencia.
- El binario de pesos (12,07 GB) está verificado como inmutable, pero el proyecto tiene un solo like y 203 descargas, lo que indica validación comunitaria muy limitada.
- Riesgo de alucinación y sesgos heredado del modelo base; no se documentan evaluaciones de seguridad ni de sesgo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del repositorio original de Thinking Machines.
- El rendimiento medido corresponde a una GPU de portátil; los techos de ancho de banda y TDP no se alcanzan, por lo que las cifras en hardware de escritorio pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Silqing
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Moissanite-Labs/silqing
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
