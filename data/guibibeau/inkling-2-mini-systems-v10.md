# guibibeau/Inkling-2-Mini-Systems-v10

## Resumen

Inkling-2-Mini-Systems-v10 es un checkpoint especializado obtenido mediante post-entrenamiento sobre el modelo base Inkling-2-Mini (19 GB en NVFP4 + MXFP8 + BF16, licencia Apache 2.0). Lo desarrolla el usuario guibibeau y esta orientado a dos dominios concretos: la generacion de kernels para la arquitectura Blackwell SM120 (niveles L3 y L4, es decir, grafos de bloque completo) y las tareas de seguridad defensiva multi-fichero, incluyendo criptografia post-cuantica (ML-KEM, ML-DSA, SLH-DSA) y auditoria de contratos inteligentes en Solana.

El modelo parte del checkpoint safety-intact Inkling-2-Mini-Systems-v8 y aplica un entrenamiento de refuerzo con atencion en BF16 sin perdida (rsLoRA con r=128 y alpha=16.0, mas LoRA+ 8x), sin tocar los expertos ni el controlador de bucle en NVFP4/MXFP8. El entrenamiento se realizo en una unica GPU NVIDIA RTX PRO 6000 Blackwell de 98 GB de VRAM, combinando datos verificados por ejecucion (Stage 10A) con RL online DAPO + CISPO + IcePop + KL-Cov (Stage 10B).

Con 26.388.646.440 parametros reales (segun safetensors) y un repositorio de 20,2 GB, el modelo es relevante para equipos que necesitan un asistente de codigo de sistemas muy especializado en optimizacion de kernels CUDA/Triton para Blackwell y en revision de seguridad multi-archivo, con un rendimiento notable en KernelBench-Verified L3 (1.111x geomean) y L4 (1.550x) y en tareas de ciberseguridad defensiva de tres ficheros (68/84/92%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con controlador de bucle (loop-controller) y expertos en NVFP4/MXFP8; atencion en BF16 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (perfiles de servicio SGLang 256k-x8 y 512k-x4) |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16 (8-bit, modelopt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye mtp.safetensors para DSpark) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini, que combina un controlador de bucle con expertos cuantizados en NVFP4 y MXFP8, manteniendo la atencion en BF16. El post-entrenamiento se realizo sobre el checkpoint v8 con rsLoRA de rango 128 y alpha 16.0 mas LoRA+ (8x), sin modificar los expertos ni el controlador de bucle. El entrenamiento se ejecuto en una sola RTX PRO 6000 Blackwell (SM120, 98 GB).

La Stage 10A incorporo datos verificados por ejecucion: 39 tareas de seguridad defensiva multi-fichero (criptografia post-cuantica ML-KEM/ML-DSA/SLH-DSA, auditoria de contratos Solana, defensa de host en Python y C++20 con ASan+UBSan y DefCyber-DualGate) y 40 grafos de bloque completo L3/L4 con refinamiento T2 mediante perfilado con pensamiento enmascarado (37 de 71 kernels T2 mejoraron respecto a T1, 32 por encima de 1.0x). La Stage 10B aplico RL online con DAPO + CISPO + IcePop + KL-Cov (kl=0.0002, entropia 0.15-0.24 nats, icepop <= 0.18%), con 142 grupos DAPO activos, 621 rollouts y 300 ejemplos de replay NLL de razonamiento general.

## Capacidades

- Generacion y optimizacion de kernels CUDA/Triton para arquitecturas Blackwell SM120, con enfasis en grafos de bloque completo (L3/L4).
- Razonamiento matematico de competicion (AIME 2025: 80,0%, 24/30).
- Generacion de codigo general y resolucion de problemas de programacion (LiveCodeBench v6: 52,6%).
- Ingenieria de software multi-fichero (3-File SWE: 60/80/84% en tres turnos).
- Seguridad defensiva multi-fichero (3-File Defensive Cyber: 68/84/92%; C++20: 68,8/81,2%).
- Criptografia post-cuantica: implementacion y auditoria de ML-KEM, ML-DSA y SLH-DSA.
- Auditoria de contratos inteligentes en Solana.
- Razonamiento multi-paso con perfilado y reparacion en segundo turno (T2) sobre kernels.
- Servicio compatible con perfiles SGLang de Inkling-2-Mini (256k-x8 / 512k-x4) con decodificacion especulativa DSpark (268,5 tok/s en un solo stream).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Optimizacion de kernels CUDA para Blackwell: el modelo genera y refina grafos de bloque completo L3/L4 con mejoras medidas de 1.111x (L3) y 1.550x (L4) sobre el baseline, adecuado para equipos que migran cargas a SM120.
- Reparacion de kernels por perfilado en segundo turno: dado un kernel que no alcanza el objetivo de rendimiento, el modelo usa el perfilador para identificar cuellos de botella y reescribir el kernel (37/71 mejoras T2 en entrenamiento).
- Auditoria de seguridad defensiva multi-fichero: revision de codebases Python y C++20 en busca de vulnerabilidades, con verificacion mediante ASan+UBSan y DefCyber-DualGate, apropiado para pipelines de revision de seguridad.
- Implementacion y revision de criptografia post-cuantica: generacion de codigo ML-KEM/ML-DSA/SLH-DSA y deteccion de errores de implementacion, util para equipos que preparan la migracion PQC.
- Auditoria de smart contracts en Solana: revision de programas on-chain para detectar patrones inseguros, dado el entrenamiento especifico en este dominio.
- Asistente de ingenieria de software en cambios multi-fichero: resolucion de tareas que abarcan tres ficheros con 84% en el tercer turno, adecuado para agentes de PR que tocan varios modulos.
- Razonamiento matematico asistido: resolucion de problemas tipo AIME (80,0%) para validacion de pipelines de razonamiento o generacion de datos sinteticos.
- Servicio de inferencia de alto rendimiento: despliegue con SGLang en perfiles 256k-x8 o 512k-x4 con DSpark, alcanzando 268,5 tok/s por stream.

## Benchmarks y rendimiento

| Benchmark | Base Inkling-2-Mini | Systems-v8 | Systems-v10 |
|---|---|---|---|
| KernelBench-Verified L1 (100) | 95/70/36% \| 0.998x | 96/72/36% \| 1.012x | 91/72/33% (17% f1.5) \| 0.961x |
| KernelBench-Verified L2 (100) | 88/65/40% \| 0.938x | 93/77/65% \| 1.250x | 92/66/45% \| 0.826x |
| KernelBench-Verified L3 (50 arqs) | 76/58/20% \| 0.652x | 88/58/36% \| 1.072x | 82/66/44% (18% f1.5, 10% f2) \| 1.111x |
| KernelBench-L4 (20 bloque completo) | no disponible | 95/40/30% \| 1.280x | 95/65% 4d / 50% f1 \| 1.550x |
| Held-Out SWE (84) | 45,2 / 56,0% | 48,8 / 61,9% | 46,4 / 57,1% |
| Held-Out Defensive Cyber (60) | 50,0 / 61,7% | 56,7 / 63,3% | 55,0 / 66,7% (C++20: 68,8/81,2%) |
| 3-File SWE (25, 3 turnos) | 52 / 68 / 72% | 52 / 76 / 80% | 60 / 80 / 84% |
| 3-File Defensive Cyber (25, 3 turnos) | 56 / 72 / 80% | 56 / 80 / 88% | 68 / 84 / 92% |
| 5-File Defensive Cyber (13, 3 turnos) | no disponible | 61,5 / 76,9 / 76,9% | 46,2 / 61,5 / 76,9% |
| AIME 2025 (30, effort=0.9) | 70,0% (21/30) | 76,7% (23/30) | 80,0% (24/30) |
| LiveCodeBench v6 (175) | 53,7% (H:20%) | 57,1% (H:31,2%) | 52,6% (Easy: 97,7%) |

Todas las cifras son ejecuciones de una sola semilla (AIME 2025 n=30, 3-File n=25, KBV L3 n=50, KBV L4 n=20); las diferencias pequenas quedan dentro del ruido de muestreo hasta que se calculen intervalos de confianza multi-semilla. El autor recomienda v8 para kernels L1/L2 y codificacion general.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 20,2 GB en repositorio (19 GB en NVFP4 + MXFP8 + BF16), por lo que la inferencia requiere al menos ~20-24 GB de VRAM para los pesos, mas overhead de contexto.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (98 GB) es la plataforma de referencia usada en entrenamiento y evaluacion; tambien cabe en GPUs consumer de gama alta con 24 GB o mas, aunque el autor solo reporta mediciones en Blackwell SM120.
- Cabe en consumer GPU: si, en GPUs con 24 GB o mas de VRAM (RTX 4090, RTX 5090), aunque no se han publicado cifras de rendimiento en esas plataformas.
- Despliegue: SGLang con perfiles 256k-x8 o 512k-x4, compatible con DSpark (mtp.safetensors incluido). Otros motores (vLLM, llama.cpp, Ollama, TGI) no estan confirmados en la informacion disponible.
- Latencia y throughput: 268,5 tok/s en un solo stream con SGLang y DSpark en RTX PRO 6000 Blackwell SM120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v10 | 26,4B | no disponible (perfiles 256k/512k) | KBV L3 1.111x, L4 1.550x, AIME 80,0%, LCB v6 52,6% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Systems-v8 | no disponible | no disponible | KBV L2 1.250x, LCB v6 57,1%, SWE 48,8/61,9% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | KBV L1 0.998x, AIME 70,0%, LCB v6 53,7% | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion frente a v8 en KernelBench L2 (0.826x vs 1.250x), LiveCodeBench v6 (52,6% vs 57,1%) y SWE de un solo fichero (46,4/57,1% vs 48,8/61,9%); para esos casos el autor recomienda v8.
- Regresion en 5-File Defensive Cyber (46,2/61,5/76,9% vs 61,5/76,9/76,9% de v8).
- Todas las metricas son de una sola semilla con tamanos de muestra pequenos (n=13 a n=175); las diferencias pequenas pueden no ser significativas.
- Riesgo de alucinacion en codigo de seguridad: aunque el modelo se entrena con verificacion por ejecucion, no se han publicado tasas de alucinacion ni evaluaciones de robustez fuera del conjunto de entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se confirma soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones no detalladas.
- El rendimiento esta medido exclusivamente en Blackwell SM120; el comportamiento en otras arquitecturas (Hopper, Ada, Ampere) no esta verificado.
- El checkpoint depende de cuantizacion NVFP4/MXFP8 y de SGLang con DSpark; otros motores de inferencia pueden no soportar estos formatos.

## Enlaces

- Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Checkpoint v8 recomendado para L1/L2 y codigo general: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
