# Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2.1-PTQ1_0-MoTE es un checkpoint de investigacion de 35B parametros totales con arquitectura Mixture-of-Ternary-Experts (MoTE) desarrollado por Aitherium sobre el modelo base Qwen/Qwen4-35B-A3B (Apache-2.0). Se distribuye en formato GGUF cuantizado a 1.75 bits por peso (PTQ1_0, tipo 143) mediante tecnicas de cuantizacion-aware training con Hadamard-512 a seq_len=2048, seguido de 11 pasos de destilacion on-policy reverse-KL (GKD) con rollouts del estudiante (max_new_tokens=768, presupuesto de 65 minutos en 4x H100).

La propuesta diferencial es ofrecer un modelo de 35B con huella de GPU de 8.81 GiB (21.93 GiB incluyendo PLE) que mantiene un rendimiento alto en razonamiento y conocimiento en 1-bit, pensado para ejecucion local en GPUs de consumo. Se caracteriza por construirse sin el Stage 1B SFT LoRA de la version v2, lo que permite apilar LoRAs modulares de forma limpia para investigacion. La licencia Apache-2.0 y el soporte de decodificacion especulativa lo hacen relevante para despliegues locales con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos Hub); 35B-A3B segun nomenclatura del base |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la version v2 del flagship declara 1M; esta v2.1 no lo especifica) |
| Tipos de cuantizacion | PTQ1_0 (tipo 143), 1.75 bpw, ternario con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y aplica cuantizacion ternaria PTQ1_0 (tipo 143) con transformacion Hadamard-512 a seq_len=2048 en un esquema de KL-QAT, reduciendo la KL forward de validacion de 1.4627 a 0.5816 (reduccion de 2.51x). Posteriormente se ejecutan 11 pasos de destilacion on-policy reverse-KL GKD con rollouts del estudiante (max_new_tokens=768) en un presupuesto de 65 minutos sobre 4x H100. No se aplica el Stage 1B SFT LoRA presente en la version v2, lo que convierte a v2.1 en un checkpoint "clean-base" para investigacion y apilado de LoRAs.

La inferencia se apoya en el runtime awzeal-core v1.5.0, que implementa un reescalado de router por peticion segun EMNLP 2026 Eq. 4 con k=16, y soporte de decodificacion especulativa. El runtime incluye un mecanismo de loop_steer (AWZEAL_LOOP_STEER=1) que aplica pivotes de reflexion controlados sincronizados con la KV cache dentro de las etiquetas think, sesgos de escape decrecientes en modo contenido y proteccion de arrays JSON (DetectMode::Structured).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento agentico y conocimiento: 0.8894 en AitherBench de 65 items con k=16 Eq. 4, con 9 de 15 dimensiones en 1.0000 (knowledge, logic_traps, repl).
- Busqueda y recuperacion: dimension search con 0.8333 (mejora desde 0.50 en la version anterior).
- Razonamiento multi-paso con modo thinking (etiquetas think) y mitigacion de bucles mediante loop_steer.
- Soporte de decodificacion especulativa (tag speculative-decoding).
- Capacidades de investigacion con LoRAs modulares apilables al no incluir SFT LoRA.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se declara soporte de vision, tool calling ni audio en esta variante v2.1 (la version v2 flagship si declara vision, MTP y 5/5 tool_calls).

## Casos de uso

- Investigacion de cuantizacion ternaria: el checkpoint sirve como base limpia para estudiar el efecto de PTQ1_0 y GKD sin la interferencia del SFT LoRA, permitiendo comparar configuraciones de cuantizacion y destilacion de forma controlada.
- Apilado de LoRAs modulares: al no incluir Stage 1B SFT LoRA, se pueden entrenar y combinar adaptadores especificos (dominio, estilo, tarea) sobre la base ternaria sin conflictos de pesos.
- Evaluacion de razonamiento agentico en local: con 8.81 GiB de huella GPU, se puede ejecutar en una RTX 5090 para reproducir el score de 0.8894 en AitherBench y validar pipelines de evaluacion propios.
- Generacion de texto en ingles de bajo consumo: para entornos con VRAM limitada donde se necesita un modelo de 35B con calidad de razonamiento alta a 1.75 bpw, con throughput de 128.53 tok/s batch=1 en RTX 5090.
- Desarrollo de runtimes de inferencia: el modelo se usa junto a awzeal-core para probar loop_steer, reescalado de router Eq. 4 y decodificacion especulativa en escenarios controlados.
- Benchmarking comparativo de modelos ternarios: util como referencia para comparar tecnicas de cuantizacion sub-2-bit frente a alternativas como AitherZeal-35B-v2-128E (1.75 bpw cosine-folded) o AitherZeal-35B-v2-LB2-v2 (0.787 bpp).

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| AitherBench (65 items) | 0.8894 | k=16 Eq. 4, comparable: True, 9/15 dimensiones a 1.0000 |
| AitherBench - knowledge | 1.0000 | k=16 Eq. 4 |
| AitherBench - logic_traps | 1.0000 | k=16 Eq. 4 |
| AitherBench - repl | 1.0000 | k=16 Eq. 4 |
| AitherBench - search | 0.8333 | k=16 Eq. 4 (mejora desde 0.50) |
| KL forward de validacion | 1.4627 -> 0.5816 | Reduccion de 2.51x tras KL-QAT |
| Throughput | 128.53 tok/s (batch=1); 142.71 tok/s (k=8) | RTX 5090 |
| Throughput con loop_steer | 138.7-145.4 tok/s (batch=1) | AWZEAL_LOOP_STEER=1, 10/10 clean |
| Bucles en gate de 5 canarios | 0/5 con loop_steer; 4/5 sin loop_steer | max_tokens=8192 greedy |

## Requisitos de hardware

- VRAM estimada: 8.81 GiB de GPU para el cuerpo del modelo; 21.93 GiB incluyendo PLE (8.82 GiB body split). Tamano del repo en disco: 23.6 GB.
- GPU recomendadas: RTX 5090 (referencia de rendimiento declarada, 128-145 tok/s batch=1); DGX Spark (aarch64) soportado por awzeal-d segun la model card.
- Cabe en GPU de consumo: si, en RTX 5090 con 8.81 GiB de cuerpo o 21.93 GiB con PLE. No se especifican requisitos para GPUs de gama inferior en esta variante.
- Opciones de despliegue: awzeal-core v1.5.0 (awzeal-d), formato GGUF compatible con llama.cpp; tag endpoints_compatible indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: 128.53 tok/s batch=1 y 142.71 tok/s a k=8 en RTX 5090; 138.7-145.4 tok/s con loop_steer activado.
- Nota de runtime: con loop_steer desactivado (loop_steer: false) se preserva la paridad exacta con los benchmarks de pesos crudos; AWZEAL_LOOP_STEER_LOG permite capturar trayectorias para GKD a nivel de pesos en v2.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Huella GPU |
|---|---|---|---|---|---|
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B-A3B (55.5B en metadatos) | No disponible | 0.8894 AitherBench 65 items (k=16) | Apache-2.0 | 8.81 GiB (21.93 GiB w/ PLE) |
| AitherZeal-35B-v2-PTQ1_0-MoTE | 35B-A3B | 1M | 0.8735 AitherBench (k=16); 73.8% en 345 tareas | Apache-2.0 | 8.81 GiB (21.93 GiB w/ PLE) |
| AitherZeal-35B-v2-128E | 35B-A3B | No disponible | 66.7% (228/345) | Apache-2.0 | 5.49 GiB (18.61 GiB w/ PLE) |
| AitherZeal-35B-v2-LB2-v2 | 35B-A3B | No disponible | 53.1% (0.787 bpp) | Apache-2.0 | 5.21 GiB WebGPU |

La variante v2.1 obtiene el mayor score de razonamiento en AitherBench (0.8894 frente a 0.8735 de v2) pero carece de las capacidades de produccion de v2 (vision, MTP, tool calling 5/5 y contexto de 1M). Frente a 128E y LB2-v2, v2.1 prioriza calidad de razonamiento sobre reduccion de huella.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara multilingue.
- No incluye vision, tool calling ni MTP en esta variante (a diferencia de v2 flagship).
- Sin loop_steer activado, el gate greedy de max_tokens=8192 presenta bucles en 4 de 5 canarios mas alla del token 1536; en produccion es necesario AWZEAL_LOOP_STEER=1 o limitar la generacion.
- La longitud de contexto no se especifica en la informacion disponible; no asumir 1M como en v2.
- Al ser un checkpoint de investigacion clean-base, no se recomienda como daily-driver de produccion sin validacion propia.
- La cuantizacion ternaria a 1.75 bpw puede degradar tareas fuera de las dimensiones evaluadas en AitherBench; los benchmarks publicados son de 65 items, muestra pequena.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Flagship v2: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE
- Variante 128E: https://huggingface.co/Aitherium/AitherZeal-35B-v2-PTQ1_0-MoTE/blob/main/AitherZeal-35B-v2-128E-PTQ1_0-MoTE.gguf
- Variante LB2-v2: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Variante Engineer: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- AitherBits-4B: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Runtime awzeal-core v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- Commit loop_steer: https://github.com/Aitherium/awzeal-core/commit/cba53c30a7882b94773730af4c63f62d8da46e5a
- Issue aitherkvcache#2: https://github.com/Aitherium/aitherkvcache/issues/2
- Release aitherkvcache 128E: https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
