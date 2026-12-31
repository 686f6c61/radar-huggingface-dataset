# Navaneeth123456789/NavCoder-4B-Think

## Resumen

NavCoder-4B-Think es un ajuste fino del modelo Qwen3-4B-Thinking-2507, desarrollado por el usuario Navaneeth123456789, orientado a razonamiento y generacion de codigo en Python, C++20 y CUDA C++. El modelo parte de una base densa de 4.022 millones de parametros y aplica un pipeline de refinamiento RLVR (DAPO) en tres fases secuenciales entrenadas en dos GPU NVIDIA Tesla T4, con el objetivo de comprimir las trazas de razonamiento y reducir el consumo de tokens en modo thinking. Segun la model card, las trazas se reducen aproximadamente un 45% y HumanEval+ con presupuesto de 2.560 tokens sube de 0,378 en la base a 0,829 en la version final (+45,1 puntos). Entre las innovaciones destacadas figuran el entrenamiento con verificacion de ejecucion en C++20 bajo ASan/UBSan, un warm-start SFT con kernels CUDA sin fuga de datos y una fase RLVR de compilacion con nvcc para sm_75. El modelo es relevante para desarrolladores con recursos modestos de GPU que necesitan razonamiento de codigo verificable en un envoltorio de 4B denso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16/bf16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Thinking-2507 con 4.022 millones de parametros y se entrena en FP16 sobre dos Tesla T4. El pipeline consta de tres etapas secuenciales de RLVR con DAPO: (1) compresion de razonamiento en Python con pruebas unitarias verificadas por ejecucion y penalizacion suave de longitud, usando rsLoRA con r=32 fusionado en FP16; (2) C++20 de sistemas con compilacion y ejecucion verificadas bajo `g++ -std=c++20 -O2 -fsanitize=address,undefined`, mezclado con repeticion de Python duro sobre KodCode-Light-RL-10K; (3A) SFT de calentamiento en CUDA con kernels `ModelNew` + `load_inline` extraidos de SakanaAI/AI-CUDA-Engineer-Archive, excluyendo por ID y hash normalizado las 20 tareas de evaluacion de KernelBench Level-1; y (3B) RLVR de compilacion y speedup con nvcc para `sm_75`, evaluacion en subproceso aislado, paridad `torch.allclose` con 3 ensayos aleatorizados y recompensas de speedup acotadas sobre tareas KernelBench L1+L2 seguras para T4.

La innovacion principal es el uso de verificacion por ejecucion real como senal de recompensa en tres lenguajes (Python, C++20 con sanitizers y CUDA con nvcc). Esto permite que un modelo de 4B denso obtenga mejoras sustanciales en tareas de codigo con presupuestos de tokens ajustados, algo especialmente relevante en entornos de inferencia con VRAM limitada. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las referencias citadas.

## Capacidades

- Generacion de codigo en Python, C++20 y CUDA C++ (kernels con `load_inline`).
- Razonamiento en modo thinking con trazas comprimidas (~45% mas cortas que la base).
- Verificacion implicita de correccion: el entrenamiento penaliza errores de compilacion y fallos de ASan/UBSan.
- Generacion de codigo C++20 compilable con `g++ -std=c++20`, con tasa de compilacion del 100% en tareas competitivas disjuntas (n=54).
- Generacion de kernels CUDA compilables con `nvcc` para `sm_75` (9/20 en KernelBench L1, 11/20 con reparacion en 3 turnos).
- Soporte conversacional (tag `conversational`) y compatibilidad con text-generation-inference y endpoints.
- Capacidad de reparacion iterativa de codigo cuando se encadena con un bucle de compilacion/ejecucion externo.
- Capacidades multilingues: no disponibles segun los metadatos.

## Casos de uso

- Autocompletado y generacion de funciones Python en IDE o pipelines de CI: el modelo produce codigo con trazas de razonamiento cortas, lo que reduce el consumo de tokens y la latencia en entornos con presupuesto ajustado (2.560 tokens), manteniendo HumanEval+ en 0,829.
- Generacion de soluciones C++20 para problemas de programacion competitiva: con verificacion ASan/UBSan integrada en el entrenamiento, el modelo genera codigo compilable con `g++ -std=c++20 -O2` y sin violaciones de memoria en el 83,3% de las soluciones compiladas en Codeforces no vistas.
- Escritura de kernels CUDA basicos para GPU consumer (sm_75, T4): util para prototipar operaciones elementales (activaciones, normalizaciones) con `load_inline` y verificar compilacion con nvcc antes de integrar en un proyecto.
- Agente de reparacion de codigo en bucle: combinado con un harness que compile y ejecute, el modelo puede corregir errores en hasta 3 turnos, elevando la tasa de compilacion CUDA de 9/20 a 11/20 en KernelBench L1.
- Asistente de refactorizacion con verificacion: al estar entrenado con senales de ejecucion, es adecuado para tareas donde el codigo generado se valida automaticamente (tests unitarios, sanitizers), reduciendo el coste de revision manual.
- Evaluacion comparativa de modelos de codigo en entornos academicos: su tamano de 4B permite ejecutarlo en GPUs de 16 GB, facilitando experimentos reproducibles de RLVR y evaluacion de reasoning budgets en laboratorios con recursos limitados.
- Generacion de codigo en produccion con cuantizacion: al ser un modelo denso de 4B con licencia Apache 2.0, puede desplegarse en servidores modestos con vLLM o TGI para tareas de generacion de codigo acotadas.

## Benchmarks y rendimiento

| Stage | HumanEval pass@1 | HumanEval+ pass@1 | Codeforces C++20 pass@1 (n=50) | C++20 Compile / ASan | KernelBench L1 Closed (n=20) | KernelBench L1 nvcc Compile | KernelBench L1 Correct |
|---|---|---|---|---|---|---|---|
| Base Qwen3-4B-Thinking-2507 | 0,390 | 0,378 | — | — | — | — | — |
| Stage 1 (Python DAPO) | 0,854 | 0,823 | 0,080 | 0,100 / 0 | — | — | — |
| Stage 2 (C++20 + Py DAPO) | 0,854 | 0,817 | 0,100 | 0,120 / 0 | 4/20 | 2/20 | 0/20 |
| Stage 3A (CUDA SFT) | 0,890 | 0,817 | — | — | 20/20 | — | — |
| Stage 3B (NavCoder-4B-Think, pass@1) | 0,878 | 0,829 | — | — | 20/20 | 9/20 (45%) | 1/20 |
| Stage 3B (NavCoder-4B-Think, repair@3) | 0,878 | 0,829 | — | — | 20/20 | 11/20 (55%) | 1/20 |

Evaluacion en LiveCodeBench v6 (slice estratificado sin fuga, n=60):

| Modelo y modo | Tamano | Paradigma | LiveCodeBench v6 |
|---|---|---|---|
| NavCoder-4B-Think (pass@1, @4096) | 4B Dense | Single-Shot (Budget-Capped) | 43,3% (95% E / 30% M / 5% H) |
| NavCoder-4B-Think + ExecSearch@4 + Repair | 4B Dense | Test-Time Search (@4096) | 56,7% (95% E / 60% M / 15% H) |
| NavCoder-4B-Think + ExecSearch@8 + Repair | 4B Dense | Test-Time Search (@3584) | 60,0% (100% E / 70% M / 10% H) |
| Qwen3-4B-Thinking-2507 (base, referencia) | 4B Dense | Single-Shot (Thinking, 32K cap) | 55,2% |

C++20 ASan/UBSan (g++ -std=c++20 -O1 -fsanitize=address,undefined): 40,0% single-shot pass@1 y 43,3% ExecSearch@4 + Repair en test6.jsonl (n=30, @4096); 100,0% de compilacion y 61,1% de aprobados en tareas competitivas disjuntas (n=54).

Las cifras de referencia de LiveCodeBench v6 de los modelos comparados (Qwen2.5-Coder-14B/32B, DeepSeek-V3, GPT-4o, Qwen3-Coder-30B-A3B, Qwen3-235B-A22B, etc.) provienen de sus model cards y del leaderboard, y no son directamente comparables con las ejecuciones del autor en un slice estratificado con topes de 3,5K-4K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB de pesos (8,1 GB de repo) mas activaciones y KV cache; en la practica, el desarrollo se ejecuto en dos Tesla T4 de 14,56 GB con el modelo en una sola GPU.
- GPU recomendadas: NVIDIA Tesla T4 (entorno de desarrollo del autor), A100 o H100 para mayor throughput; en consumer, RTX 4090 o RTX 3090 son adecuadas para FP16 y cuantizaciones de 8 o 4 bits (siendo necesario verificar la cuantizacion, no documentada por el autor).
- Cabe en GPU consumer: si, en GPUs con 16 GB o mas en FP16; con cuantizacion de 4 o 8 bits cabria en GPUs de 8-12 GB, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (library_name: transformers), text-generation-inference (tag), endpoints compatibles, y previsiblemente vLLM o llama.cpp si se generan conversiones, aunque el autor no las documenta.
- Latencia y throughput estimados: no disponibles. El modelo esta disenado para presupuestos de 2.560 tokens en modo thinking, con trazas comprimidas ~45% para reducir el coste computacional frente a la base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-4B-Think | 4B Dense | No disponible | HumanEval+ 0,829 @2560; LCB v6 43,3% (60,0% con ExecSearch@8) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 (base) | 4B Dense | 32K cap en evaluaciones | HumanEval+ 0,378 @2560; LCB v6 55,2% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-14B-Instruct | 14B Dense | No disponible | LCB v6 24,6% (single-shot) | Apache 2.0 | Hugging Face |
| Qwen3-Coder-30B-A3B-Instruct | 30,5B / 3,3B MoE | No disponible | LCB v6 36,0% (single-shot) | Apache 2.0 | Hugging Face |

La comparacion directa con el resto de modelos del leaderboard esta condicionada por el(a) distintas configuraciones de evaluacion: NavCoder usa slices estratificados y topes de tokens mas bajos que las cifras publicadas de los modelos de referencia.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de modelos de 4B en modo reasoning; el autor reporta truncamientos de presupuesto (43/50 problemas C++20 sin cierre a 2.560 tokens), lo que puede provocar soluciones incompletas o erróneas.
- En KernelBench Level-1, la correccion funcional single-shot es solo 1/20; la compilacion mejora con reparacion iterativa (11/20), pero la correccion efectiva sigue siendo baja en convoluciones 2D/3D complejas.
- Cuatro tareas de KernelBench L1 (#21 Sigmoid, #26 GELU, #36 RMSNorm, #91 Cumsum) compilan pero producen OOM por asignacion de tensores en la T4 de 14,56 GB, lo que limita su uso en hardware con menos memoria.
- Las capacidades multilingues no estan documentadas; el modelo se evalua en Python, C++20 y CUDA, y su comportamiento en otros idiomas o dominios no esta verificado.
- Los datos sobre sesgos y alineacion no estan publicados; el entrenamiento esta centrado en codigo y verificacion de ejecucion, con un enfasis limitado en generacion de texto general.
- La longitud de contexto no se especifica en la model card; la evaluacion del autor usa presupuestos de 2.560 a 4.096 tokens, por lo que el comportamiento en ventanas largas no esta caracterizado.
- Licencia Apache 2.0: permite uso comercial con atribucion; no obstante, quien la use en produccion debe revisar los sesgos y errores propios de un ajuste fino comunitario con 232 descargas y 2 likes, sin validacion independiente.
- El uso de reparacion iterativa (hasta 3 turnos) es necesario para las tasas de compilacion publicadas; las cifras single-shot son notablemente inferiores.

## Enlaces

- Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-4B-Think
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset citado en el entrenamiento: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K
- Dataset citado en el entrenamiento: https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive
- LiveCodeBench (referencia de evaluacion): https://github.com/LiveCodeBench/LiveCodeBench
- KernelBench (referencia de evaluacion): https://github.com/ScalingIntelligence/KernelBench
