# ahrazzle/SilInkling-1.0

## Resumen

SilInkling 1.0 es un motor de inferencia bare-metal y una distribución cuantizada (formato propietario `.slqi`) del modelo `thinkingmachines/Inkling-2-Mini`, publicado por ahrazzle (Moissanite Labs / Foundation-0). No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue que empaqueta los pesos del modelo base en un binario de 11,239 GiB (12,07 GB) y los ejecuta mediante kernels CUDA `sm_86` combinados con rutas Intel AVX-512, sin dependencia de frameworks habituales como PyTorch o vLLM.

El modelo base es un transformer MoE con 26,39B parámetros totales (26,07B de texto), 5,35B activos con K=3, 24 capas físicas —de las cuales las capas L6 a L17 forman un núcleo recurrente de 12 capas— y 128 expertos enrutados por capa con top-8. La propuesta de SilInkling 1.0 es ejecutar ese modelo en un portátil con RTX 3080 Laptop (8 GB) e Intel Core i9-11900H dentro de 6,179 GiB de VRAM estática, con paridad FP32 verificada frente al modelo original y velocidades de 46,38 tok/s (B=1, K=3) hasta 144,13 tok/s (B=16, K=3).

Es relevante porque demuestra una vía de despliegue de MoEs de ~26B en hardware de consumo mediante cuantización de retícula (3,125 bpw y 4,5 bpw), decodificación con caché KV, planificación de swaps por clase LRU y verificación formal de seguridad de memoria (SECDED). La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente (24 capas físicas, bucle de 12 capas L6..L17, 128 expertos enrutados por capa, top-8) |
| Parametros totales | 26,39B (26,07B de texto) |
| Parametros activos | 5,35B con K=3 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,125 bpw SoA g=128 (expertos L0..L19); 4,5 bpw g=32 (expertos de salida L20..L23, 132 lineales de atención, lm_head); 168 tensores del núcleo recurrente en BF16 sin cuantizar |
| Idiomas soportados | en |
| Licencia | Apache 2.0 (heredada de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | `.slqi` (binario propietario, 11,239 GiB / 12,07 GB), con kernels CUDA `sm_86` y AVX-512 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos: 24 capas físicas, 128 expertos enrutados por capa con activación top-8 y un núcleo recurrente de 12 capas (L6..L17) que se reutiliza en bucle. SilInkling 1.0 no entrena: cuantiza y compila ese modelo base. La cuantización usa una retícula A16 con transformada de Hadamard por bloques (`block-hadamard`), codificación Hamming extendida y decodificación entera exacta post-MMA con escalado FP32, lo que permite GEMMs cuantizados de 3,125 bpw y 4,5 bpw sin desviación apreciable respecto al original.

El motor combina kernels CUDA compilados con `nvcc -arch=sm_86 -O3 --Werror all-warnings` (39 kernels principales, 135 de benchmark y 135 compartidos en `.so`), todos con ≤48 registros, 0 B de pila, 0 B de spill y 0 instrucciones SASS `LDL`/`STL`. La ruta de CPU usa AVX-512 con `VPOPCNTDQ` para SECDED y ejecución escalar fría para B=1. La paridad FP32 reportada es 9,06e-6 (B=1), 2,35e-4 (B=16, seq_pos=0) y 3,81e-5 (B=16, seq_pos=0..7, 16/16 top-1), con una mejora del 59,1% en el error máximo de logits para B=16 frente a la versión V1. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque el autor no los publica en esta ficha: corresponden al modelo base.

## Capacidades

- Generación de texto en inglés, con soporte de decodificación autoregresiva por tokens y bucle recurrente sobre el núcleo L6..L17.
- Razonamiento multi-paso mediante el bucle recurrente y la mezcla de expertos con top-8 (K configurable: K=1, K=3, modo Adaptive).
- Ejecución en lote (B=1, B=2, B=16) con verificación de paridad FP32 frente al modelo original.
- Gestión de caché KV con `collapse_kv_1pass`, split-KV para secuencias de hasta 259 posiciones y planificación de swaps por clase LRU (CRF(128), `HYST_2`).
- Prefetch de expertos con recall del 89,67% y hit rate del 95,07%.
- Seguridad de memoria: SECDED sobre GPU (VPOPCNTDQ), canario IRIS y trampas de runtime fail-closed (3/3 SEC, 3/3 DED, 1/1 IRIS, 3/3 trampas).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Despliegue de un MoE de ~26B en portátiles con GPU de consumo: el binario de 12,07 GB se ejecuta en 6,179 GiB de VRAM estática en una RTX 3080 Laptop, lo que permite probar y servir el modelo sin clúster ni GPUs de datacenter.
- Inferencia de bajo consumo energético: 1,653 J/token en B=1 K=3 y 0,514 J/token en B=16 K=3 (1,947 tok/J), adecuado para entornos con presupuesto energético ajustado o alimentación por batería.
- Servicio por lotes en una sola máquina: 144,13 tok/s con B=16 K=3 permite atender cargas de generación de texto en batch (resúmenes, clasificación, extracción) con un único equipo.
- Evaluación de cuantización extrema: sirve como banco de pruebas reproducible para comparar 3,125 bpw y 4,5 bpw frente al modelo BF16, con métricas de paridad FP32 y divergencia de logits ya instrumentadas.
- Investigación en sistemas de memoria y caché: la planificación ClassLRU, el prefetch de expertos y las métricas de cold stall (31,65%) y swaps (720 frente a 19.030) son un caso de estudio para optimización de MoEs con expertos fuera de VRAM.
- Verificación de seguridad en hardware: los mecanismos SECDED, IRIS y las trampas de runtime permiten auditar la robustez de un motor de inferencia ante errores de memoria en GPU y CPU, útil en entornos con requisitos de fiabilidad.
- Prototipado de asistentes conversacionales en inglés sobre hardware local: la ventana de contexto no está documentada, pero el split-KV verificado hasta 259 posiciones y el modo Adaptive (60,93 tok/s) permiten conversaciones multi-turno de longitud moderada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Throughput B=1 K=3 | 46,38 tok/s (1,653 J/tok; 12,85x sobre Form A 3,608 tok/s) |
| Throughput B=1 Adaptive | 60,93 tok/s (2,024x sobre V1 30,11 tok/s) |
| Throughput B=1 K=1 | 85,60 tok/s |
| Throughput B=16 K=3 | 144,13 tok/s (0,514 J/tok; 3,331x sobre Bring-Up) |
| Paridad FP32 B=1 | 9,06e-6 |
| Paridad FP32 B=16 seq_pos=0 | 2,35e-4 (mejora del 59,1% vs V1: 5,74e-4) |
| Paridad FP32 B=16 seq_pos=0..7 | 3,81e-5 (16/16 top-1) |
| Split-KV B=2 seq_pos=0..259 | 1,06e-3 (cos_min 0,99999994) |
| Divergencia `collapse_kv_1pass` | 1,61e-4 por paso / 4,44 en secuencia de 4 tokens |
| Swaps frente a LRU filtrada | 720 vs 19.030 (96,22% de reducción) |
| Hit rate de caché | 95,07% |
| Recall de prefetch | 89,67% |
| Cold stall | 31,65% |
| NLL GSM8K K=4 | 1,3874 frente a 1,2832 de la línea base Form A |
| Drift adaptativo WT2 | +0,7237 con mean_k=2,011 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K en exactitud) en la información disponible; los datos anteriores son métricas de sistema y de paridad numérica, no de calidad de tarea.

## Requisitos de hardware

- VRAM estática: 6,179 GiB con 0 B de asignación dinámica, sobre un binario de 12,07 GB en disco.
- GPU verificada: RTX 3080 Laptop (sm_86, 8 GB). Los kernels se compilan para `sm_86`, por lo que otras GPUs Ampere (RTX 30xx, A100) son compatibles a nivel de arquitectura, aunque no se han validado en la ficha.
- CPU verificada: Intel Core i9-11900H con AVX-512 y `VPOPCNTDQ`; la ruta escalar B=1 requiere AVX-512 para las rutas frías.
- No cabe en GPUs sin soporte `sm_86` ni en hardware sin AVX-512 para la ruta híbrida CPU.
- Despliegue: motor propio basado en CUDA y AVX-512 (librería `custom-cuda`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.slqi` no es compatible con ellos.
- Latencias y throughput: 46,38 tok/s (B=1 K=3), 60,93 tok/s (B=1 Adaptive), 85,60 tok/s (B=1 K=1), 144,13 tok/s (B=16 K=3) en RTX 3080 Laptop + i9-11900H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y despliegue | Notas |
|---|---|---|---|---|---|
| SilInkling 1.0 | 26,39B totales / 5,35B activos (K=3) | no disponible | Apache 2.0 | `.slqi` + CUDA sm_86 + AVX-512 | Cuantización 3,125/4,5 bpw, paridad FP32 verificada, 6,179 GiB VRAM |
| thinkingmachines/Inkling-2-Mini | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | Pesos originales BF16 | Modelo base; requiere más VRAM y framework estándar |
| MoEs abiertos de ~20-30B (p. ej. familia Mixtral) | ~47B totales / ~13B activos | 32k en Mixtral 8x7B | Apache 2.0 en Mixtral | safetensors, GGUF, vLLM, llama.cpp | No disponible comparación directa de rendimiento con SilInkling en la información proporcionada |

La comparación con alternativas de la misma categoría no está documentada en la ficha del autor; los datos de Mixtral se incluyen solo como referencia de categoría y no como comparación medida.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia de capacidades multilingües.
- No se documenta la longitud de contexto máxima; el split-KV verificado llega a 259 posiciones y el `collapse_kv_1pass` muestra divergencia de 4,44 en secuencias de 4 tokens, lo que puede degradar la coherencia en contextos largos.
- El drift adaptativo WT2 es +0,7237 con mean_k=2,011, señal de que el modo Adaptive introduce desviación respecto a la línea base.
- La NLL de GSM8K con K=4 (1,3874) es peor que la línea base Form A (1,2832), lo que sugiere pérdida de calidad en tareas de razonamiento matemático.
- El formato `.slqi` y la librería `custom-cuda` no son estándar: no hay integración con ecosistemas como transformers, vLLM o llama.cpp, lo que limita la portabilidad.
- Requiere GPU `sm_86` y CPU con AVX-512; no funciona en hardware más antiguo ni en GPUs sin esas capacidades.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad factual; al ser un artefacto de cuantización, hereda los sesgos del modelo base sin mitigación adicional.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar el enlace de licencia original para obligaciones de atribución.
- El proyecto tiene 217 descargas y 1 like en el momento de la ficha; es un artefacto de investigación con validación limitada por terceros.
- Las métricas de rendimiento se han medido en un único equipo (RTX 3080 Laptop + i9-11900H); no hay datos de escalado a otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Colección "Best in Class (Custom Stack)": https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio GitHub (Moissanite Labs / silqing): https://github.com/Moissanite-Labs/silqing
