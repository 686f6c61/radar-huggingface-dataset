# jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF es una coleccion de builds GGUF cuantizados de forma agresiva del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario jdziat. El modelo base es un transformer MoE de 40 capas con dimension oculta H=5120, dimension intermedia I=2304 y 384 expertos sin podar con enrutamiento top-6, ademas de componentes propietarios como Engram (memoria de 196.6B parametros en las capas L1 y L14), CSA2, single-pass mHC y DSpark MTP. Los pesos completos declarados en los metadatos del Hub suman 762.720.031.570 parametros.

El interes de esta publicacion no esta en el modelo base sino en el pipeline de cuantizacion y post-entrenamiento aplicado: SFT con EP=8, DQ-OPD/EOPD, RLVR con DAPO online, WiSE-FT y cuantizacion de muy bajo bit (QTIP 2-bit, FLUTE 4-bit, MXFP4, AllPQ4_1, SpQR, KBVQ y Super-Expert). El autor reporta que el build MXFP4 alcanza 89.71% en LiveCodeBench v6 y que el build QTIP2 comprimido a 282.91 GiB retiene el 91.7% de esa cifra, lo que permite desplegar un modelo de este tamano en tres nodos de 128 GB de memoria unificada.

La relevancia practica es que estos formatos requieren el runtime Newt (no son compatibles con llama.cpp upstream), lo que condiciona por completo el despliegue. La licencia declarada es MIT, aunque la model card del autor no detalla las condiciones de los datos de entrenamiento subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, H=5120, I=2304, 384 expertos, top-6) con Engram, CSA2, single-pass mHC y DSpark MTP |
| Parametros totales | 762.720.031.570 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible (top-6 sobre 384 expertos; no se publica el conteo activo) |
| Longitud de contexto | 65536 tokens en los ejemplos de despliegue; los benchmarks se reportan a 32K |
| Tipos de cuantizacion | QTIP 2-bit, FLUTE 4-bit, MXFP4, AllPQ4_1 (PolarQuant 4-bit, 4.125 bpw, QK=128), Q8_0 denso, Q4_K/Q2_K/Q4_0 en Engram y embebidos, SpQR 0.2%, KBVQ, SE4 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF dividido en shards (7 a 10 shards por variante, <= 45 GB por shard salvo dos tensores Engram Q4_K de 55.30 GB) |

Variantes publicadas:

| Subdirectorio | Formato | Shards | Tamano total | Hardware objetivo |
|---|---|---:|---:|---|
| QTIP2-Engram-Q4_K | 4L MXFP4 + 36L QTIP-2b + SE4 + KBVQ + SpQR 0.2%, Q8_0 denso, Q4_K Engram | 7 | 282.91 GiB | 3x 128 GB Strix Halo o 4x 96 GB GPU |
| QTIP2-Engram-Q2_K | Igual que la anterior con Engram Q2_K | 7 | 240.00 GiB | 3x 128 GB Strix Halo |
| FLUTE4-Engram-Q2_K | 40L FLUTE 4-bit (21.0-21.3 dB SNR), Q8_0 denso, Q2_K Engram | 9 | 345.05 GiB | 4x 128 GB unificada o 4x 96 GB GPU |
| MXFP4-Engram-Q4_K | MXFP4 nativo, Q8_0 denso, Q4_K Engram | 10 | 387.97 GiB | 4x 96 GB+ o servidores de 512 GB+ |
| AllPQ4_1-Engram-Q4_K | PolarQuant 4-bit en los 384 expertos y matmuls densos, Q4_0 token_embd, Q4_K Engram | 9 | 375.44 GiB | 4x 128 GB unificada o 4x 96 GB GPU |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos sin podar y enrutamiento top-6, dimension oculta de 5120 y dimension intermedia de 2304. Sobre esa columna vertebral el autor anade tres componentes propietarios: Engram, una memoria de 196.6B parametros situada en las capas L1 y L14; CSA2, un mecanismo de atencion propio; y single-pass mHC, junto con cabezas DSpark MTP alineadas de tres capas. El autor indica que un intento de poda de 384 a 256 expertos supero el umbral de KL de 0.08 (obtuvo 0.1483), por lo que se conservaron los 384 expertos.

El pipeline de post-entrenamiento descrito en la model card incluye SFT con EP=8, DQ-OPD/EOPD, RLVR con DAPO online, WiSE-FT y la alineacion de las cabezas MTP. La parte de cuantizacion combina calibracion EBSS con 128 secuencias multidominio y seleccion Top-4 Super-Expert, y despues aplica QTIP 2-bit, FLUTE 4-bit, MXFP4, PolarQuant (AllPQ4_1), SpQR al 0.2% y KBVQ. El autor describe un proceso de "healing" aplicado tras el RLVR para recuperar calidad en los builds de 2 bits. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de DPO o RLHF adicionales mas alla del RLVR citado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y resolucion de problemas de codigo, con resultados publicados en LiveCodeBench v6, HumanEval, HumanEval+ y MBPP/MBPP+.
- Modo de razonamiento con ramificacion controlada: los ejemplos de despliegue usan el parametro `--think-branch-penalty 0.35`, lo que indica soporte de etiquetas think y control del presupuesto de razonamiento.
- Decodificacion especulativa mediante las cabezas DSpark MTP alineadas.
- Memoria de largo alcance mediante Engram, con 196.6B parametros dedicados en L1 y L14.
- Soporte de contexto largo: los ejemplos de servidor arrancan con `-c 65536`.
- Capacidades de agente y multi-paso: no se detalla explicitamente en la model card si hay soporte de tool calling o function calling; no disponible.
- Capacidades de vision o audio: no disponibles; el pipeline declarado es text-generation.
- Despliegue distribuido con tensor parallelism en 3 nodos (`--tp 3`, `--tp-rank`, `--tp-hub`).

## Casos de uso

- Generacion de codigo en produccion: el modelo reporta 89.71% en LiveCodeBench v6 y 95.10% en HumanEval en el build MXFP4, por lo que es adecuado para asistentes de autocompletado y generacion de funciones en pipelines de CI/CD, siempre que el entorno ejecute el runtime Newt.
- Revision y reparacion de codigo en repositorios grandes: con 65536 tokens de contexto y el modulo Engram de memoria, puede cargar varios ficheros y mantener coherencia entre ellos en tareas de refactorizacion o deteccion de bugs.
- Razonamiento matematico y algorithmic de varios pasos: el modo think con penalizacion de ramas permite ajustar el coste de razonamiento por consulta, util en entornos donde la latencia importa.
- Despliegue on-premise en hardware de memoria unificada: el build QTIP2 de 240-282 GiB cabe en tres nodos de 128 GB Strix Halo con tensor parallelism, lo que permite servir el modelo sin GPUs de datacenter.
- Servicio de chat multilingue ingles-chino: el modelo declara soporte de en y zh, adecuado para atencion al cliente o soporte tecnico bilingue en esos dos idiomas.
- Evaluacion comparativa de tecnicas de cuantizacion: las cinco variantes publicadas (QTIP2, FLUTE4, MXFP4, AllPQ4_1) permiten medir el impacto de cada esquema de cuantizacion sobre las mismas tareas de codigo, con cifras publicadas por el autor.
- Investigacion en RLVR y post-entrenamiento: el pipeline SFT + DAPO RLVR + WiSE-FT documentado sirve como referencia reproducible para estudiar la interaccion entre RL y cuantizacion de bajo bit.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a benchmarks oficiales de codigo a 32K con pass@1 y decodificacion greedy:

| Benchmark | MXFP4 (387.97 GiB) | QTIP2-SE4-Engram-Q4_K (282.91 GiB) |
|---|---:|---:|
| LiveCodeBench v6 | 89.71% (157/175) | 82.29% |
| LiveCodeBench v6 Easy | 100.0% | 100.0% |
| LiveCodeBench v6 Medium | 92.31% | 88.46% |
| LiveCodeBench v6 Hard | 82.50% | 68.75% |
| HumanEval | 95.10% | 93.90% |
| HumanEval+ | 90.90% | 88.41% |
| MBPP | 92.10% | 89.95% |
| MBPP+ | 78.60% | 76.98% |

El autor indica que el build QTIP2 retiene el 91.7% del rendimiento de LiveCodeBench v6 del build MXFP4 y entre el 97% y el 99% de EvalPlus. No se publican resultados para las variantes FLUTE4 ni AllPQ4_1, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM/memoria estimada: 240.00 GiB (QTIP2 con Engram Q2_K), 282.91 GiB (QTIP2 con Engram Q4_K), 345.05 GiB (FLUTE4), 375.44 GiB (AllPQ4_1) y 387.97 GiB (MXFP4).
- Strix Halo: el build QTIP2-Engram-Q4_K ocupa 94.3 GiB por nodo en 3x 128 GB, con unos 33.7 GiB libres por nodo; la variante con Engram Q2_K baja a 80.0 GiB por nodo con unos 48.0 GiB libres, lo que deja mas margen para KV cache en contexto largo.
- GPU de datacenter: las variantes de 4 bits (FLUTE4, AllPQ4_1, MXFP4) estan pensadas para 4x 96 GB GPU o 4x 128 GB de memoria unificada; los builds QTIP2 pueden ejecutarse en 4x 96 GB GPU.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; el modelo completo exige al menos 240 GiB agregados.
- Despliegue: requiere el runtime Newt (releases en github.com/jdziat/newt), con binarios para Linux x86_64/aarch64 (CPU, CUDA, ROCm, Vulkan), macOS arm64 (Metal) y Windows x64 (Vulkan). Los ejemplos usan `llama-server`, `llama-cli` y `llama-tp-worker` del proyecto Newt. llama.cpp upstream no soporta estos formatos.
- Tensor parallelism: soportado con `--tp 3`, `--tp-rank`, `--tp-hub`, `--tp-shares 1,1,1`, `--tp-wire f32` y `--tp-timeout-ms 3600000` sobre USB4 o Ethernet.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF (este) | 762.720.031.570 totales, MoE 384E top-6 | 65536 en despliegue, 32K en benchmarks | MIT | GGUF con runtime Newt | Cinco variantes de cuantizacion de 2 a 4 bits |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | Mismo modelo base | No disponible en la informacion | No disponible en la informacion | Pesos originales | Referencia de maxima fidelidad frente a los builds cuantizados |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables |

La unica comparacion documentada es interna: el build MXFP4 frente al QTIP2, con una perdida de 7.42 puntos en LiveCodeBench v6 a cambio de reducir el tamano de 387.97 GiB a 282.91 GiB.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los formatos QTIP 2-bit, FLUTE 4-bit, MXFP4, SpQR, KBVQ y Super-Expert no funcionan en llama.cpp upstream; sin Newt el modelo es inutilizable.
- Perdida de calidad por cuantizacion: el build QTIP2 cae del 89.71% al 82.29% en LiveCodeBench v6, con un descenso especialmente marcado en dificultad Hard (82.50% a 68.75%).
- Idiomas limitados: solo ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad ni de tasas de alucinacion; en tareas de codigo los benchmarks son de ejecucion, pero no cubren generacion libre.
- Sesgos: no se documenta ninguna evaluacion de sesgos ni de seguridad.
- Licencia: se declara MIT, pero no se detallan las condiciones de los datos de entrenamiento del modelo base ni posibles restricciones heredadas.
- Requisitos de memoria extremos: el minimo publicado son 240 GiB agregados, lo que excluye cualquier despliegue en una sola GPU de consumo.
- Documentacion incompleta: no se publican parametros activos, numero de tokens de entrenamiento, composicion del dataset, latencia ni throughput.
- Uso en produccion: el autor recomienda el build QTIP2 como "daily driver" de 2 bits, pero no hay evidencia publicada de estabilidad en cargas de produccion sostenidas ni de soporte a largo plazo del runtime Newt.
- Los benchmarks son autoinformados por el autor y no se ha verificado su reproducibilidad de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/DeepSeek-V4.1-Flash-1214-QTIP-FLUTE-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime Newt (repositorio): https://github.com/jdziat/newt
- Runtime Newt (releases): https://github.com/jdziat/newt/releases
