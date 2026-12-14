# ElXreno/DS-V4.1-Flash-1017-DFly2-B6-GGUF

## Resumen

DS-V4.1-Flash-1017-DFly2-B6-GGUF es un paquete de pesos auxiliares de decodificacion especulativa (draft model) en formato GGUF y EXL3, publicado por el usuario ElXreno. No se trata de un modelo de lenguaje autonomo, sino de un cabezal borrador de tipo bloque DFly2 con block_size = 6, afinado sobre el modelo DeepSeek-V4.1-Flash-1017 y pensado para acelerar la inferencia del modelo objetivo mediante decodificacion especulativa. El repositorio empaqueta tres variantes de pesos: un sidecar denso en GGUF, un pack de expertos en EXL3 y un GGUF completo autonomo con expertos MXFP4.

El modelo base declarado (ElXreno/DS-V4.1-Flash-1017-DFly2-B6) deriva de AngelSlim/DS-V4.1-Flash-DFly2-B6, un drafter DFly2 alineado con el DeepSeek-V4.1-Flash-1017 original. El repositorio incluye 810.948.450 parametros segun los metadatos del Hub y ocupa 12,3 GB en total, repartidos entre los distintos ficheros de pesos y perfiles de activacion.

Su relevancia es practica: permite reducir el coste por token generado en despliegues de DeepSeek-V4.1-Flash-1017 con contexto muy largo (hasta 524.288 tokens con KV en FP4), combinando un drafter de bloque con cuantizacion mixta de expertos. La licencia es Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa DFly2 por bloques (block_size = 6), con mezcla de expertos enrutados y correccion oculta (mHC) |
| Parametros totales | 810.948.450 |
| Parametros activos | no disponible (no se detalla el reparto de expertos activos por token) |
| Longitud de contexto | 524.288 tokens en el ejemplo de despliegue con Xolotl; benchmarks realizados a ~30K y 512K |
| Tipos de cuantizacion | GGUF Q8_0 y F32 (tensores densos), MXFP4 (expertos), EXL3 con K = 1..4 (expertos enrutados), requantizacion densa q6_K en runtime |
| Idiomas soportados | en, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y EXL3 (sidecars); safetensors en el modelo base canonico |

## Arquitectura y entrenamiento

El modelo es un drafter de bloques DFly2 con block_size = 6, lo que significa que propone secuencias de hasta seis tokens por paso de especulacion. Incorpora 3 x 128 = 384 expertos enrutados, tensores densos, un router y mecanismos de correccion oculta (mHC). Los pesos se distribuyen en tres ficheros: un GGUF denso de 831 MiB con tensores Q8_0 y F32 (expertos MXFP4 omitidos), un pack EXL3 de 3,10 GiB con cuantizacion mixta K = 1..4 ponderada por activacion (Viterbi tail-biting de 2048 estados) y un GGUF autonomo de 7,54 GiB con los 384 expertos FP4 reempaquetados de forma bit-exacta a MXFP4.

El entrenamiento se realizo sobre trayectorias de DeepSeek-V4.1-Flash-1017, segun se deduce del perfil de conteos de activacion (dfly2_expert_counts.txt) y del proceso de cuantizacion con quant_dfly2_exl3. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion principal es la asignacion de presupuesto de bits por experto segun su trafico real: 144 expertos a K = 1, 135 a K = 2, 86 a K = 3 y 19 a K = 4, de modo que el 98,4 % del trafico enrutado recae en K >= 2 y el 87,6 % en K >= 3. La verificacion de reconstruccion end-to-end reporta SNR de 4,84 dB (K = 1), 10,74 dB (K = 2), 16,56 dB (K = 3) y 22,71 dB (K = 4).

## Capacidades

- Decodificacion especulativa por bloques de hasta 6 tokens por paso, con paridad bit-exacta verificada en 512/512 tokens en el benchmark de 512K.
- Aceleracion de inferencia sobre DeepSeek-V4.1-Flash-1017 en tareas de agente con tool calling (formato DSML), refactorizacion multiarchivo y generacion de codigo.
- Soporte de contexto muy largo: benchmarks a ~30K tokens y despliegue documentado con --ctx 524288 y KV en FP4.
- Capacidades multilingues limitadas a en y ru segun los metadatos; el benchmark incluye una prueba en ruso (pub_ru_sys_30k, Go de sistemas).
- Integracion con el runtime Xolotl (rama feat/dfly2-serve-exl3) y con el ecosistema GGUF.
- Dos modos de despliegue: sidecar denso + pack EXL3 (menor VRAM) o GGUF autonomo sin EXL3.
- No es un modelo generativo autonomo: no produce respuestas por si mismo, solo propone tokens que el modelo objetivo verifica.

## Casos de uso

- Aceleracion de agentes con tool calling: el drafter eleva el rendimiento de 2,419 a 4,656 tok/p (+92,5 %) en el test pub_agent_dsml_30k con llamadas DSML de 28,3K tokens, lo que reduce la latencia en pipelines de agentes que encadenan herramientas.
- Refactorizacion de codigo multiarchivo: en long_refactor (29,9K tokens) mantiene 5,333 tok/p con full5 del 69,8 %, adecuado para tareas de edicion cross-file en produccion.
- Generacion de codigo C++20 greenfield: en pub_en_swe_30k sostiene 3,606 tok/p con full5 del 27,5 %, util para asistentes de codigo en IDE.
- Sistemas en ruso (Go): en pub_ru_sys_30k ofrece 2,510 tok/p, apropiado para equipos que trabajan con documentacion y codigo en ruso.
- Servicio de inferencia de alta concurrencia: con --serve y KV FP4 a 512K de contexto logra 77,33 tok/s en greedy y 71,71 tok/s en muestreo T = 1,0, con paridad bit-exacta.
- Despliegue con VRAM limitada: la combinacion densa + EXL3 ocupa 4,01 GB de VRAM para el drafter, lo que permite reservar mas memoria para el modelo objetivo en GPUs de gama alta.
- Evaluacion de tecnicas de decodificacion especulativa: los ficheros de conteos de activacion y checksums permiten reproducir y auditar la asignacion de bits por experto.

## Benchmarks y rendimiento

Gate de trayectoria forzada a ~30K de contexto (depth = 5, T = 0, modelo objetivo DeepSeek-V4.1-Flash-1017 limpio):

| Brazo del drafter | VRAM | pub_agent_dsml_30k | long_refactor | pub_en_swe_30k | pub_ru_sys_30k |
|---|---|---|---|---|---|
| AngelSlim/DS-V4.1-Flash-DFly2-B6 (MXFP4 GGUF crudo) | 8,09 GB | 2,419 tok/p (full5 11,3 %) | 5,495 tok/p (full5 78,5 %) | 3,606 tok/p (full5 28,9 %) | 2,573 tok/p (full5 7,5 %) |
| DFly2-1017-B6-ds41.gguf (MXFP4 GGUF) | 8,09 GB | 4,515 tok/p (+86,6 %, full5 54,5 %) | 5,495 tok/p (full5 76,3 %) | 3,556 tok/p (full5 27,8 %) | 2,639 tok/p (full5 6,2 %) |
| DFly2-1017-B6-dense.gguf + dfly2-1017.exl3 | 4,01 GB | 4,656 tok/p (+92,5 %, full5 56,2 %) | 5,333 tok/p (full5 69,8 %) | 3,606 tok/p (full5 27,5 %) | 2,510 tok/p (full5 5,9 %) |

ABBA de 4 piernas con --ctx --kv-fp4 --serve a 512K sobre long_refactor (512 tokens):

| Modo | Throughput | Tokens/paso | Comparativa |
|---|---|---|---|
| Greedy T = 0,0 | 77,33 tok/s | 5,450 | +6,8 % throughput y +25,6 % tokens/paso frente a dspark.exl3 (72,42 tok/s, 4,340 tokens/paso) |
| Muestreo T = 1,0 | 71,71 tok/s | 5,220 | +7,5 % throughput y +27,3 % tokens/paso frente a dspark.exl3 (66,70 tok/s, 4,100 tokens/paso) |

En muestreo T = 1,0 se reporta per-slot 1 - TV de 0,985 / 0,956 / 0,921 / 0,913 / 0,927. No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del drafter: 4,01 GB con la combinacion densa + EXL3 (recomendada) y 8,09 GB con el GGUF autonomo MXFP4.
- VRAM adicional necesaria para el modelo objetivo DeepSeek-V4.1-Flash-1017, no cuantificada en la informacion disponible.
- GPU recomendadas: no especificadas; el despliegue documentado usa backend CUDA y KV en FP4, lo que sugiere GPUs con soporte de FP4 (serie H100 o superior) para el modo de 512K de contexto.
- Cabe en GPU de consumo: el drafter si (4,01 GB), pero el modelo objetivo completo requiere evaluacion aparte; no hay datos para confirmarlo.
- Opciones de despliegue: runtime Xolotl (rama feat/dfly2-serve-exl3) con el binario ds41_generate; el modelo base canonico soporta AngelSpec, vLLM y SGLang con safetensors.
- Throughput estimado: 77,33 tok/s en greedy y 71,71 tok/s en muestreo T = 1,0 a 512K de contexto; latencia por token no reportada de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DS-V4.1-Flash-1017-DFly2-B6-GGUF (este) | 810.948.450 | 524.288 (despliegue) | 4,656 tok/p en agente 30K; 77,33 tok/s a 512K | Apache-2.0 | Hugging Face, runtime Xolotl |
| AngelSlim/DS-V4.1-Flash-DFly2-B6 | no disponible | no disponible | 2,419 tok/p en agente 30K | Apache-2.0 | Hugging Face, GGUF MXFP4 |
| dspark.exl3 (ventana local de 128 tokens) | no disponible | 128 (ventana local) | 72,42 tok/s greedy a 512K | no disponible | referencia en benchmarks del autor |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: requiere siempre un modelo objetivo DeepSeek-V4.1-Flash-1017 para verificar las propuestas; no genera respuestas por si mismo.
- Idiomas limitados a en y ru segun los metadatos; el rendimiento en otros idiomas no esta evaluado.
- El benchmark en ruso muestra el peor resultado (2,510 tok/p, full5 5,9 %), lo que indica menor eficacia del drafter en ese dominio.
- La cuantizacion EXL3 introduce perdida de fidelidad: SNR de solo 4,84 dB en expertos K = 1 y 10,74 dB en K = 2, aunque el 87,6 % del trafico recae en K >= 3.
- Dependencia de un runtime especifico (rama feat/dfly2-serve-exl3 de Xolotl) y de variables de entorno concretas (STRATA_SERVE_DFLY2, STRATA_DSPARK_DENSE_TYPE, STRATA_DSPARK_SAMPLE); no es plug-and-play con llama.cpp u Ollama estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un drafter, los sesgos del modelo objetivo dominan la salida final.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017 y de AngelSlim/DS-V4.1-Flash-DFly2-B6.
- El contexto de 524.288 tokens depende de KV en FP4 y del backend CUDA; no se documenta el comportamiento en otros backends.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ElXreno/DS-V4.1-Flash-1017-DFly2-B6-GGUF
- Modelo base (safetensors y receta de entrenamiento): https://huggingface.co/ElXreno/DS-V4.1-Flash-1017-DFly2-B6
- Modelo objetivo: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Drafter de referencia: https://huggingface.co/AngelSlim/DS-V4.1-Flash-DFly2-B6
- Runtime Xolotl (rama feat/dfly2-serve-exl3): https://github.com/ElXreno/Xolotl/tree/feat/dfly2-serve-exl3
- Paper AngelSpec (Tencent): arXiv:2611.34776
- Paper adicional citado: arXiv:2607.25852
