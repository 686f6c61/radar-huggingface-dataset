# gzmo/Nemotron-3.5-Bolt-E4B-Edge-GGUF

## Resumen

Nemotron-3.5-Bolt-E4B-Edge-GGUF es una distribucion cuantizada en formato GGUF del modelo NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 de NVIDIA, publicada por el usuario gzmo. El modelo base ha sido sometido a un post-entrenamiento con GRPO (Group Relative Policy Optimization) en dos oleadas desacopladas y posteriormente cuantizado con recetas de precision mixta guiadas por matriz de importancia (imatrix), con el objetivo de servir en entornos de baja VRAM (4-8 GiB) y alto rendimiento energetico en llama.cpp.

La ficha tecnica destaca por incluir un drafter especulativo DFlash en Q8_0 (381 MB) que, segun las mediciones del autor, acelera la decodificacion 3,157 veces en una RTX 5070 Ti (de 147,66 a 466,12 tok/s) y reduce el consumo energetico de GPU un 71,8%. En una GPU de borde de 8 GB (RTX A2000 Laptop) el drafter mejora el rendimiento verificado por kilojulio en 1,98 veces y el tiempo de pared en 2,14 veces sin perdida estadisticamente significativa de precision.

El repositorio ofrece tres ficheros: una variante principal de borde (4,8 GB, con 3,72 GiB de VRAM usando PLE en CPU), un hermano de fidelidad completa (6,5 GB) y el drafter especulativo. La licencia es OpenMDW 1.1 y el modelo esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings por capa (PLE, heredados de Gemma 4); detalles completos no disponibles |
| Parametros totales | 7.518.069.290 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | 8.192 tokens (medido en la configuracion de borde); 16.384 tokens probados con 3.915 MiB de VRAM |
| Tipos de cuantizacion | GGUF: Q8_0 (atencion, proyeccion PLE, token_embd), Q5_K / Q6_K (ffn_down), Q4_K / Q5_K (ffn_gate/up, PLE), con imatrix; tambien IQ3_S en la variante negativa de control |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, una arquitectura transformer que incorpora embeddings por capa (per_layer_token_embd, PLE) heredados de Gemma 4. La variante publicada aqui es un post-entrenamiento con GRPO en dos oleadas desacopladas: LoRA BF16 en 2 GPU con r=16 y alpha=32, regularizacion KL Schulman k3 no negativa (kl_beta=0,04, 103 pasos de optimizador, mean_kl entre 0,022 y 0,032) sobre tareas publicas de programacion, seguimiento de instrucciones verificable y uso de herramientas multiturno, estrictamente descontaminadas. No se incluyen datos de entrenamiento en el repositorio.

La cuantizacion emplea recetas de precision mixta guiadas por matriz de importancia: atencion, proyeccion PLE y token_embd en Q8_0, ffn_down en Q5_K o Q6_K y ffn_gate/up en Q4_K o Q5_K. Una innovacion destacable es el uso de decodificacion especulativa mediante un drafter DFlash en Q8_0 (381 MB) invocado con --spec-type draft-dflash --spec-draft-n-max 7, que acelera la decodificacion y reduce el consumo energetico. Ademas, el autor propone descargar la tabla PLE (per_layer_token_embd, busqueda pura por ID de token) a RAM de host con -ot "per_layer_token_embd=CPU" para reducir la VRAM de GPU.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento configurable (--reasoning off --reasoning-budget 0 en las evaluaciones).
- Seguimiento de instrucciones estricto y laxo (IFEval estricto 88,17% y laxo 89,09% en la variante de borde).
- Generacion de codigo (HumanEval 81,71%, MBPP 73,54%).
- Uso de herramientas y function calling (BFCL v3 Simple: 90,25%).
- Razonamiento agentico multiturno en entornos Docker (0,6625 en 20x4 tareas; 0,5000 en conjunto sellado de 4x4).
- Decodificacion especulativa integrada mediante drafter DFlash Q8_0.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistente de codigo en portatil o estacion de trabajo con GPU de 8 GB: la variante de borde cabe en 3,72 GiB de VRAM con contexto de 8k y PLE en CPU, permitiendo autocompletado y generacion de funciones en HumanEval al 81,71% sin necesidad de GPU de datacenter.
- Agente de automatizacion de tareas con herramientas: con BFCL v3 Simple al 90,25% y soporte multiturno, puede orquestar llamadas a funciones en pipelines internos o scripts de operaciones.
- Servicio de borde con restricciones energeticas: el drafter DFlash reduce el consumo de GPU un 71,8% y mejora passes/kJ 1,98 veces en RTX A2000, adecuado para despliegues en vehiculos, kioscos o dispositivos con alimentacion limitada.
- Atencion al cliente automatizada en ingles: el modo de razonamiento desactivable y el seguimiento de instrucciones del 88,17% permiten respuestas controladas y conformes a politicas en conversaciones multiturno.
- Generacion de codigo en CI/CD: integrado via llama.cpp o servidor compatible con endpoints, puede generar parches y tests en pipelines con GPU compartida, aprovechando la cuantizacion Q4_K/Q5_K para minimizar huella.
- Evaluacion de agentes en entornos aislados: las pruebas multiturno en Docker muestran 0,6625 de exito, util para prototipar agentes que ejecutan comandos en contenedores antes de escalar a modelos mayores.
- Inferencia en CPU o GPU integrada: la variante de 4,8 GB y la posibilidad de descargar PLE a RAM permiten ejecutar en equipos sin GPU dedicada, aunque con latencias mayores no medidas en la informacion disponible.

## Benchmarks y rendimiento

| Benchmark | AttnPLEQ8-FFNQ5K (6,5 GB) | Edge grpo-wave-v4 CPU-PLE (4,8 GB, 3,72 GiB VRAM) | Delta |
|---|---:|---:|---:|
| IFEval Strict (n=541) | 471/541 (87,06%) | 477/541 (88,17%) | +1,11 pp (p=0,263) |
| IFEval Loose (n=541) | 477/541 (88,17%) | 482/541 (89,09%) | +0,92 pp (p=0,359) |
| BFCL v3 Simple (n=400) | 359/400 (89,75%) | 361/400 (90,25%) | +0,50 pp (p=0,754) |
| HumanEval (n=164) | 134/164 (81,71%) | 134/164 (81,71%) | 0,00 pp (p=1,000) |
| MBPP (n=257) | 191/257 (74,32%) | 189/257 (73,54%) | -0,78 pp (p=0,824) |
| Combinado 3 ejes (n=821) | 684/821 (83,31%) | 684/821 (83,31%) | 0,00 pp (p=1,000) |
| Agente Docker multiturno (20x4) | 0,6500 (52/80) | 0,6625 (53/80) | +0,0125 |
| Agente multiturno sellado (4x4) | 0,4375 (7/16) | 0,5000 (8/16) | +0,0625 |

Rendimiento del drafter DFlash Q8_0 en RTX 5070 Ti (decodificacion de un solo flujo, 5.120 tokens): de 147,66 a 466,12 tok/s (3,157x), con energia de GPU de 6.388,4 J a 1.800,8 J (-71,8%, 3,549x tokens/J).

Cruce ABBA en RTX A2000 8 GB (80 completions puntuadas, tope de 256 tokens): con DFlash activado, 5,78 passes/kJ frente a 2,92 (1,98x); tiempo de pared 24,96 s frente a 53,55 s (2,14x); latencia p95 3,20 s frente a 6,59 s (2,06x); VRAM maxima 5.679 MiB frente a 4.215 MiB.

## Requisitos de hardware

- VRAM estimada: 3.807 MiB (3,72 GiB) con contexto de 8.192 y PLE en CPU; 3.915 MiB con contexto de 16.384; 5.679 MiB con el drafter DFlash co-residente en RTX A2000 8 GB; el hermano de fidelidad completa requiere 6,55 GiB en VRAM.
- GPU recomendadas: RTX A2000 Laptop 8 GB (medida), RTX 5070 Ti (medida), GPUs de 4-8 GiB para la variante de borde y de 8-16 GiB para el hermano de fidelidad completa.
- Cabe en GPU de consumo: si, en tarjetas de 4 GiB o mas con la configuracion de borde y descarga de PLE a CPU.
- Opciones de despliegue: llama.cpp (libreria principal); endpoints compatibles; otras herramientas no mencionadas en la informacion disponible.
- Latencia y throughput: 466,12 tok/s en RTX 5070 Ti con DFlash; p95 de 3,20 s en RTX A2000 8 GB con DFlash y tope de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en la misma evaluacion |
|---|---:|---|---|---|
| Nemotron-3.5-Bolt-E4B Edge (este) | 7,52 B | 8k-16k | OpenMDW 1.1 | 13/20 tareas dev, 3.807 MiB, 3.298 J |
| Bolt FFN IQ3_S | no disponible | no disponible | no disponible | 11/20, 3.397 MiB, 3.041 J (-7,8% energia) |
| Gemma 4 E2B-it Q4_K_M | no disponible | no disponible | no disponible | 7/20 (9/20 con receta equivalente), 1.833 MiB, 1.603 J |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modo de razonamiento debe desactivarse explicitamente en algunas evaluaciones; el comportamiento con razonamiento activo no esta documentado en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de 7,5 B parametros; no hay datos de calibracion ni de tasas de alucinacion.
- La licencia OpenMDW 1.1 tiene condiciones especificas; debe revisarse antes de uso comercial.
- Los resultados de DFlash y PLE en CPU provienen de mediciones del autor en hardware concreto (RTX A2000, RTX 5070 Ti); el rendimiento puede variar en otras configuraciones.
- El modelo esta orientado a borde y baja VRAM, por lo que su precision en tareas complejas (agente multiturno sellado: 0,5000) es inferior a la de modelos mayores.
- La cuantizacion Q4_K en ffn_gate/up introduce perdida de precision frente al BF16 original, aunque las diferencias medidas no son estadisticamente significativas en los ejes evaluados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gzmo/Nemotron-3.5-Bolt-E4B-Edge-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- llama.cpp: no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
