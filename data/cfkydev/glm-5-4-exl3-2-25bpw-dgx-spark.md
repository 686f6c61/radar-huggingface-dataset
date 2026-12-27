# cfkydev/GLM-5.4-EXL3-2.25bpw-DGX-Spark

## Resumen

GLM-5.4-EXL3-2.25bpw-DGX-Spark es un checkpoint cuantizado en EXL3 a precision mixta (2,25 bits por peso de media) del modelo zai-org/GLM-5.4, un transformer MoE con arquitectura de bucle (loop transformer) de 754.000 millones de parametros y 106 capas virtuales distribuidas en tres regiones: prelude (L0..25), region de bucle ejecutada dos veces por token (L26..53 x 2) y coda (L54..77). Lo publica el usuario cfkydev el 24 de diciembre de 2026 con el objetivo de hacer correr el modelo completo en un par de estaciones NVIDIA DGX Spark (GB10, sm_121a, 128 GB de memoria unificada por nodo).

El paquete no es solo un fichero de pesos: incluye un parche en Zig y CUDA para el motor ExpertAtlas que implementa la ejecucion nativa de doble bucle, decodificacion especulativa batcheada con el drafter DFlash2 de Inferact y especulacion de contexto completo (SAM), con un lanzador listo para dos Sparks conectados por RoCE. Segun el autor, la pila es estrictamente sin perdida (4 de 4 coincidencias SHA-256 bit a bit frente al modelo objetivo en decodificacion determinista) y alcanza entre 27 y 45 tokens por segundo en cargas de trabajo reales tipo SWE-bench.

Es relevante ahora porque demuestra que un MoE de 754B con regiones recurrentes de atencion y contexto de 98K puede servirse en hardware de escritorio de NVIDIA con 256 GB de memoria unificada, algo imposible con tecnicas de cuantizacion convencionales de 4 bits (que no caben en 128 GB por nodo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE loop (2 pasadas sobre L26..53; 106 capas virtuales) |
| Parametros totales | 106.641.381.378 en los metadatos del Hub; el autor declara 754B para el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | Pool KV de 98K tokens (maximo practico de inferencia en 2x DGX Spark) |
| Tipos de cuantizacion | EXL3 a 2,25 bpw media: 2,5 bpw en capas MoE del bucle, 2,0 bpw en MoE externas, 6 bpw en atencion, densas y lm_head |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | "other" con licencia glm-5.4 (enlace LICENSE en el repo) |
| Formato de pesos | safetensors con EXLlamaV3, 198,78 GiB / ~99,4 GiB por nodo |

## Arquitectura y entrenamiento

El modelo base es un MoE con region recurrente de dos pasadas (loop transformer). En la ejecucion normal, cada token atraviesa las capas L0..25 (prelude), luego las L26..53 dos veces consecutivas (region de bucle), y por ultimo L54..77 (coda), lo que da 106 capas virtuales efectivas a partir de 78 bloques fisicos. El autor anade un patch que maneja de forma nativa el control de los gates de bucle (`loop_region_gate_1_{0,1}`), un doble banco de estado con ventana deslizante de 128 (SWA-128) en la segunda pasada y reutilizacion del indice top-k de la primera pasada, ademas de decodificacion EXL3 del lm_head. No se han publicado detalles sobre los datos de entrenamiento (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

En cuanto a inferencia, el paquete incorpora decodificacion especulativa con DFlash2 (Drafter de Inferact, 5 capas, 2 GB de pesos) y la tecnica SAM de busqueda de coincidencias en el contexto completo. El patch batchea multiples conversaciones (blockPassBatch + addTapsBatch) para leer los pesos del drafter una vez por ronda en lugar de una vez por peticion (de 80 ms a 6,4-9,6 ms), ancla en `mlock` los codebooks bf16 del drafter (reduciendo RAM de 317 a 159 MB y eliminando page faults de 10-12 ms), admite anchos de verificacion adaptativos por concurrencia (8,4,3,3,2,2,2,2), y usa capturas CUDA graph de un solo fork (de 32,9 ms a 0,2-0,5 ms). El profiling del autor indica que el motor opera al 95-98% del techo agregado de DRAM de GB10 (472 GB/s).

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino.
- Modo de razonamiento extendido ("thinking mode") con etiquetas think, activado y verificado en trazas de codigo.
- Generacion de codigo en produccion, incluida la produccion de parches SWE-bench de 6K tokens de contexto.
- Razonamiento multi-paso mediante tool calling y uso de harness de agentes (validado en pi-harness con trazas de 13,6K y 24,4K tokens).
- Soporte de agentes concurrentes con pool de inferencia C=1..8 (hasta 8 agentes simultaneos con contexto agregado de 83,4K tokens).
- Decodificacion especulativa sin perdida con drafter DFlash2 y busqueda de coincidencias de hasta 2K en contexto (SAM).
- Speculative tree de dos pasadas para aprovechar la estructura de bucle del modelo (opcion experimental TF_GLM54_TREE=1).
- Servidor compatible con API OpenAI (`/v1/chat/completions`) en el puerto 8090.

## Casos de uso

- Generacion de parches de codigo de gran contexto (6K-24K tokens): el modelo produce parches SWE-bench completos con trazas reales a 27-32 tok/s en un solo stream, gracias al pool KV de 98K. Apto para bots de reparacion de bugs en repositorios medianos.
- Agente de herramientas (tool calling) en terminal: integrable como backend de un harness tipo pi con 13-24K tokens de contexto y tool calls a 22-26 tok/s en C=1, lo que permite un agente autonomo con historial largo sin degradar latencia.
- Servicio multiagente concurrente: el motor soporta C=8 con 30-45 tok/s agregados (5,6-15,5 tok/s por usuario), suficiente para atender a varios desarrolladores o agentes en paralelo sobre un par de Sparks.
- Asistente de razonamiento en matematicas y problemas complejos: el modo thinking con decodificacion especulativa permite cadenas de razonamiento largas sin coste prohibitivo.
- Servidor conversacional self-hosted en ingles y chino: para empresas con datos sensibles que no pueden salir a la nube y disponen de 2x DGX Spark.
- Reproduccion de benchmarks de investigacion: la determinacion bit-exacta bajo TF_GLM53_DETERMINISTIC=1 (SHA-256 coincidente con el modelo base sin cuantizar) permite ejecuciones reproducibles para evaluar decodificacion especulativa.
- Simulacion experimental del bucle del modelo: el patch permite saltar la segunda pasada (TF_GLM54_SKIP_PASS2=1) o hacer early-exit zero-shot, util para investigar el comportamiento interno del transformer de bucle.

## Benchmarks y rendimiento

El autor publica resultados de inferencia (no de calidad del modelo) en 2x DGX Spark con TP=2 y DRAM de 472 GB/s:

| Carga (2x DGX Spark, TP=2) | Objetivo puro sin draft | Port inicial a 2x Spark | Pila final (este repo) | Mejora |
|---|---|---|---|---|
| C=1 SWE-bench (6K-24K ctx) | 6,8-7,1 tok/s | 23,8-27,6 tok/s | 27,1-31,9 tok/s | +15-38% (4,5x vs objetivo) |
| C=1 pi-harness tool calls (13,6K / 24,4K ctx) | 6,7-7,0 tok/s | 17,5-18,0 tok/s | 21,8-25,5 tok/s | +24-41% |
| C=2 agentes concurrentes (19,0K ctx, 384 tok/req) | 13,0 tok/s | 24,8 tok/s | 31,0 tok/s (15,5 tok/usuario) | +25% |
| C=4 agentes concurrentes (41,6K ctx, 384 tok/req) | 23,5 tok/s | 28,2 tok/s | 37,8 tok/s (9,44 tok/usuario) | +34% |
| C=8 agentes concurrentes (83,4K ctx, 384 tok/req) | 35,9 tok/s | 24,8 tok/s | 44,7 tok/s (5,58 tok/usuario) | +80% |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Requiere 2x NVIDIA DGX Spark (SoC GB10, sm_121a, 128 GB de memoria unificada por nodo, interconexion dual-rail 200GbE/400GbE RoCE v2) para encajar los 198,78 GiB (~99,4 GiB por nodo) junto con el pool KV de 98K y el drafter DFlash2 de 2 GB, con solo ~3 GiB libres por nodo.
- No cabe en GPU consumer (RTX 4090, RTX 5090) ni en un unico Spark de 128 GB: haria falta un nodo de al menos 256 GB incluso a 2,25 bpw.
- Toolchain: CUDA 13.0+ con compilacion para sm_121a, Zig 0.17 para construir el motor ExpertAtlas parcheado, y huggingface_hub CLI para la descarga.
- Despliegue: el repositorio incluye `serve.sh` con modo multiagente adaptativo (C=1..8, anchos 8,4,3,3,2,2,2,2) y modo dedicado de un solo stream con PREWARM=1. El servidor expone un endpoint compatible con OpenAI en el puerto 8090.
- No se ha documentado integracion con vLLM, llama.cpp, Ollama ni TGI; el motor especifico es ExpertAtlas (Zig + CUDA) con EXLlamaV3.
- Latencia y throughput estimados: ver la tabla de la seccion de benchmarks; el autor reporta overhead no objetivo de 11,9 ms por ronda en C=8, con drafts de 11,0 ms, captura de 0,5 ms y aceptacion de 0,4 ms.

## Comparativa con modelos similares

No hay modelos comparables equivalentes publicados en la informacion disponible. A modo de referencia, se puede comparar con:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.4-EXL3-2.25bpw-DGX-Spark (este) | 754B (declarado) / 106,6B en metadatos | 98K (pool KV) | other (glm-5.4) | 187 descargas |
| zai-org/GLM-5.4 (bf16, base) | no disponible | no disponible | glm-5.4 | publico en HF |
| Inferact/GLM-5.4-DFlash2 (drafter) | 2 GB de pesos, 5 capas | no disponible | no disponible | publico en HF |
| ExpertAtlas-GLM5.3 (motor) | no es un modelo | no aplica | no disponible | GitHub Fiore-lab |

Rendimiento, parametros y contexto de los modelos comparables: no disponible.

## Limitaciones y advertencias

- La cuantizacion a 2,25 bpw media y 2,0 bpw en las MoE externas es muy agresiva; aunque el autor demuestra coincidencia bit-exacta frente al modelo objetivo en 4 casos deterministas, no se han publicado mediciones de degradacion de calidad (perplejidad, benchmarks) para esta cuantizacion.
- El modelo solo declara ingles y chino; no hay garantias de rendimiento en castellano u otros idiomas.
- Requiere hardware muy especifico (2x DGX Spark con RoCE v2) y un toolchain no estandar (Zig 0.17 + parche CUDA); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El parche del motor y el script `serve.sh` son codigo de un solo autor, no auditado publicamente; riesgo de seguridad y mantenimiento.
- La licencia "other" con nombre glm-5.4 impone restricciones adicionales al uso comercial que no se detallan en la informacion disponible: hay que consultar el fichero LICENSE del repositorio antes de desplegar.
- Riesgo de alucinacion inherente a los modelos MoE grandes de 754B, sin evaluacion publicada especifica para esta cuantizacion.
- El contexto maximo practico (98K KV pool) esta limitado por la memoria libre en 2x DGX Spark (~3 GiB por nodo); ampliarlo exigiria reducir el pool o anadir hardware.
- Las cifras de throughput provienen solo del autor (no reproducidas por terceros) y dependen de un profiling y un tuning muy acoplados al GB10.

## Enlaces

- Hugging Face: https://huggingface.co/cfkydev/GLM-5.4-EXL3-2.25bpw-DGX-Spark
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16 (referenciado en metadatos)
- Drafter: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Motor ExpertAtlas: https://github.com/Fiore-lab/ExpertAtlas-GLM5.3
- Licencia: LICENSE del repositorio de Hugging Face (no enlazado externamente en la informacion disponible)
