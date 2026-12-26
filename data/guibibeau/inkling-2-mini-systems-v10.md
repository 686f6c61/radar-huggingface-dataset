# guibibeau/Inkling-2-Mini-Systems-v10

## Resumen

Inkling-2-Mini-Systems-v10 es un checkpoint especializado obtenido mediante post-entrenamiento a partir de `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `guibibeau` bajo licencia Apache 2.0. Su objetivo no es el uso generalista, sino dos nichos tecnicos concretos: la generacion de kernels de arquitectura Blackwell SM120 (niveles L3 y L4 de KernelBench, es decir, grafos completos de bloques) y el trabajo multi-fichero sobre seguridad defensiva (criptografia post-cuantica, auditoria de contratos de Solana y defensa de hosts en Python y C++20).

El modelo se presenta en un formato de pesos mixto NVFP4 + MXFP8 + BF16 (aproximadamente 19 GB), con un repositorio de 20,2 GB. El entrenamiento se realizo sobre una unica GPU NVIDIA RTX PRO 6000 Blackwell de 98 GB de VRAM, combinando RL online con DAPO y CISPO con datos verificados por ejecucion.

Su relevancia actual radica en que demuestra un pipeline completo de especializacion en una sola GPU: ajuste con rsLoRA sobre la attention en BF16 sin tocar los expertos cuantizados, refinamiento de Turn-2 con perfilado enmascarado y RL online con recompensas verificadas por ejecucion, lo que produce ganancias medibles en tareas de kernel y seguridad respecto a la version anterior v8, aunque con regresiones en otras (KernelBench L2, LiveCodeBench v6 y SWE de un solo fichero).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en detalle (tag `inkling2_loop`; el modelo base usa un controlador de bucle y expertos cuantizados NVFP4/MXFP8, con attention en BF16) |
| Parametros totales | no disponible (el recuento del hub no esta verificado; el autor indica ~19 GB de pesos en NVFP4+MXFP8+BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 512k tokens en perfiles de servicio SGLang (`256k-x8` / `512k-x4`) |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16 (8-bit segun tag `modelopt`); el LoRA de post-entrenamiento se aplica solo en attention en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `mtp.safetensors` para decodificacion especulativa DSpark) |

## Arquitectura y entrenamiento

El modelo parte de `Inkling-2-Mini` y del checkpoint intermedio `Inkling-2-Mini-Systems-v8` (safety-intact). El ajuste se realizo en BF16 exclusivamente sobre la attention, con `rsLoRA(r=128, alpha=16.0)` y `LoRA+(8x)`, sin modificar los expertos cuantizados ni el controlador de bucle. Esto preserva el comportamiento del checkpoint base y permite aplicar el delta sin reconstruir los pesos cuantizados.

El entrenamiento se organiza en dos etapas. La Stage 10A usa datos verificados por ejecucion: 39 tareas multi-fichero de defensa (PQC con ML-KEM/ML-DSA/SLH-DSA, auditoria de smart contracts de Solana y defensa de hosts con Python + C++20 ASan+UBSan bajo `DefCyber-DualGate`), y 40 grafos completos L3/L4 con `AZR`, `SM120-Roofline` y refinamiento Turn-2 con perfilado enmascarado (37 de 71 kernels T2 mejoraron sobre T1, 32 por encima de 1,0x). La Stage 10B aplica RL online con `DAPO + CISPO + IcePop + KL-Cov` (kl=0,0002, entropia 0,15-0,24 nats, weight de IcePop <=0,18%), con 142 grupos activos de DAPO, 621 rollouts y 300 ejemplos de replay NLL de razonamiento general.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con modo de esfuerzo (`effort=0.9`) evaluado en AIME 2025.
- Generacion de codigo, con enfasis en kernels CUDA/Triton para arquitecturas Blackwell SM120.
- Razonamiento multi-paso de hasta 3 turnos (evaluado en tareas 3-File y 5-File).
- Trabajo multi-fichero de seguridad defensiva: criptografia post-cuantica (ML-KEM, ML-DSA, SLH-DSA), auditoria de contratos Solana y defensa de hosts.
- Razonamiento matematico competitivo (AIME 2025).
- Capacidad de decodificacion especulativa integrada via `mtp.safetensors` (DSpark).
- Conversacional y text-generation (`pipeline_tag: text-generation`).
- No se documentan capacidades de vision, audio ni tool calling/function calling en la informacion disponible.

## Casos de uso

- Optimizacion de kernels CUDA/Triton para Blackwell SM120 en grafos completos: el modelo logra un geomean de 1,550x en KernelBench L4 y 1,111x en L3, por lo que es adecuado para reescribir bloques enteros de kernel con verificación por ejecucion.
- Auditoria de seguridad de contratos de Solana en contexto multi-fichero: la evaluacion 3-File Defensive Cyber sube a 92% en el tercer turno, lo que encaja con revisiones iterativas de repositorios pequeños.
- Revision de implementaciones criptograficas post-cuantica (ML-KEM/ML-DSA/SLH-DSA): el modelo esta entrenado especificamente sobre estos algoritmos y puede aplicarse a tareas de deteccion de defectos en codigo PQC.
- Revision de codigo C++20 en busqueda de fallos de memoria, apoyandose en los datos ASan+UBSan del entrenamiento (68,8/81,2% en C++20 dentro de Held-Out Defensive Cyber).
- Refinamiento de kernels con perfilado en Turn-2: el mecanismo thought-masked permite pasar el resultado de un profiler y pedir reparaciones especificas, sin reescribir todo el kernel.
- Evaluacion de problemas de razonamiento matematico con presupuesto de esfuerzo controlado (80% en AIME 2025 con `effort=0.9`).
- Despliegue servido con SGLang en perfiles `256k-x8` o `512k-x4` para lotes con contextos muy largos, con hasta 268,5 tok/s en un solo stream.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Systems-v8 | Systems-v10 |
|---|---|---|---|
| KernelBench-Verified L1 (to=240s, n=100) | 95/70/36% \| 0,998x | 96/72/36% \| 1,012x | 91/72/33% (17% f1.5) \| 0,961x |
| KernelBench-Verified L2 (n=100) | 88/65/40% \| 0,938x | 93/77/65% \| 1,250x | 92/66/45% \| 0,826x |
| KernelBench-Verified L3 (n=50 arqs.) | 76/58/20% \| 0,652x | 88/58/36% \| 1,072x | 82/66/44% (18% f1.5, 10% f2) \| 1,111x |
| KernelBench-L4 (n=20 bloques completos) | no disponible | 95/40/30% \| 1,280x | 95/65% 4-dist / 50% fast_1 \| 1,550x |
| Held-Out SWE (n=84) | 45,2 / 56,0% | 48,8 / 61,9% | 46,4 / 57,1% |
| Held-Out Defensive Cyber (n=60) | 50,0 / 61,7% | 56,7 / 63,3% | 55,0 / 66,7% (C++20: 68,8/81,2%) |
| 3-File SWE (n=25, 3 turnos) | 52 / 68 / 72% | 52 / 76 / 80% | 60 / 80 / 84% |
| 3-File Defensive Cyber (n=25, 3 turnos) | 56 / 72 / 80% | 56 / 80 / 88% | 68 / 84 / 92% |
| 5-File Defensive Cyber (n=13, 3 turnos) | no disponible | 61,5 / 76,9 / 76,9% | 46,2 / 61,5 / 76,9% |
| AIME 2025 (n=30, effort=0.9) | 70,0% (21/30) | 76,7% (23/30) | 80,0% (24/30) |
| LiveCodeBench v6 (n=175) | 53,7% (H:20%) | 57,1% (H:31,2%) | 52,6% (Easy: 97,7%) |

Todas las cifras proceden de ejecuciones con una sola semilla y muestras pequenas (AIME n=30, 3-File n=25, KBV L3 n=50, KBV L4 n=20); las diferencias pequenas frente a v8 estan dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM estimada: el autor documenta un formato de ~19 GB (NVFP4 + MXFP8 + BF16) y un repositorio de 20,2 GB; el espacio exacto en VRAM en inferencia no esta publicado.
- GPU de entrenamiento: 1x NVIDIA RTX PRO 6000 Blackwell (98 GB de VRAM, SM120).
- Cabe en GPU de consumo solo en la teoria; no se documenta una ruta de ejecucion en consumer GPU con cuantizacion GGUF.
- Opciones de despliegue: SGLang con perfiles `256k-x8` / `512k-x4` (verificados con `mtp.safetensors`), y tags que indican CUDA y Triton. No se mencionan vLLM, llama.cpp ni Ollama.
- Throughput: 268,5 tok/s en un solo stream con DSpark `mtp.safetensors` y contexto configurado a 256k-x8 o 512k-x4.
- Cuantizacion adicional para inferencia en GPU pequenas: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Licencia | Enfoque | Resultados destacados |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v10 | Inkling-2-Mini | hasta 512k | Apache 2.0 | Kernels Blackwell L3/L4 + seguridad defensiva multi-fichero | L3 1,111x, L4 1,550x, 3-File Cyber 92%, AIME 80% |
| Inkling-2-Mini-Systems-v8 | Inkling-2-Mini | hasta 512k | Apache 2.0 | Kernels L1/L2 + SWE general | L2 1,250x, SWE 61,9%, LCB v6 57,1% |
| Inkling-2-Mini (base) | — | no disponible | Apache 2.0 | Generico con cuantizacion 8-bit | LCB v6 53,7%, Held-Out SWE 56,0% |

No hay datos de modelos comparables de otros autores en la informacion disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; la evaluacion de idiomas esta ausente y la ficha del modelo no declara idiomas soportados.
- Riesgo de alucinacion: no se publica evaluacion de fidelidad factual; los datos de entrenamiento se centran en codigo y seguridad, con poca representacion de conocimiento general verificable.
- Regresiones conocidas frente a v8: KernelBench L2 (0,826x vs 1,250x), LiveCodeBench v6 (52,6% vs 57,1%) y Held-Out SWE de un solo fichero (46,4/57,1% vs 48,8/61,9%). Para kernels L1/L2 y codigo general, el autor recomienda v8.
- Caveat estadistico: todos los benchmarks son de una sola semilla y con muestras pequenas (n=20 a n=175), por lo que diferencias por debajo de los puntos porcentuales indicados no son significativas hasta disponer de intervalos de confianza multi-semilla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un finetune del modelo base `thinkingmachines/Inkling-2-Mini`, cuyos terminos deben verificarse adicionalmente.
- Dependencia de hardware: los tags y kernels apuntan a arquitecturas Blackwell SM120; el rendimiento fuera de esa familia de GPU no esta garantizado.
- Limites de formato: el checkpoint se distribuye en NVFP4/MXFP8/BF16; no hay ruta GGUF documentada, lo que complica el despliegue en entornos de consumo o con vLLM estandar.
- Seguridad: el modelo esta afinado para tareas defensivas, pero la generacion de codigo de seguridad o criptografia debe revisarse siempre por humanos antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Version anterior recomendada para L1/L2 y codigo general: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de SWE y ciberseguridad verificado: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
