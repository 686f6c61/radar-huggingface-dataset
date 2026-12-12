# cambash23/Inkling-2-Mini-FITQ-4.70bpw-v103-selfcalib

## Resumen

Inkling-2-Mini FITQ 4.70 bpw v1.0.3-selfcalib es una cuantizacion de 4,70 bits por peso (bpw) del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario cambash23. El artefacto se ha generado con el cuantizador Morrowmake/fitq v1.0.3 (commit e9345aa) mediante un proceso de calibracion on-policy de dos turnos (600 secuencias on-policy mas 150 secuencias ancla) y el modo de empaquetado single-doc, sin filas cosidas. El resultado es un unico fichero model.fitq de 15.902.526.656 bytes (15,907 GB en disco, 14,512 GiB de pesos de texto en GPU).

El modelo base es un transformer de tipo mezcla de expertos (MoE) de Thinking Machines Lab, distribuido bajo licencia Apache-2.0. La cuantizacion reduce el peso original de 20,19 GB a unos 15,9 GB, lo que permite servir el modelo en GPUs con 64 GiB de VRAM como la NVIDIA CMP 170HX, manteniendo una calidad muy cercana al original: la divergencia KL agrupada es de 0,007099 frente a 0,008075 de la version v1.0.0, con un 85,7% de victorias por documento en comparacion pareada y un delta de perplejidad de solo +0,04%.

La relevancia de esta ficha radica en que demuestra un flujo completo de cuantizacion y servicio de un MoE con decodificacion especulativa (drafter DFlash2 de 5 capas y bloque 16), cache KV en int8 y soporte de contexto de hasta 1M tokens, todo ello sobre hardware de mineria reconvertido (CMP 170HX) y con recetas de servicio publicadas como parches en repositorios de GitHub. Es un ejemplo practico de optimizacion de inferencia para entornos con VRAM limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Inkling-2-Mini |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en la receta de servicio; soporta hasta 1M tokens con prompt-cache |
| Tipos de cuantizacion | FITQ a 4,70 bpw (formato propietario model.fitq); cache KV int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato FITQ de Morrowmake), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de parametros totales, parametros activos por token, numero de tokens de entrenamiento ni composicion del dataset en la informacion proporcionada. Tampoco se documenta si hubo fases de RLHF o DPO.

La innovacion principal de esta publicacion es el proceso de cuantizacion FITQ v1.0.3 con calibracion self-calib de dos turnos: se usan 600 secuencias on-policy generadas por el propio modelo mas 150 secuencias ancla, y se empaqueta en modo single-doc sin filas cosidas (0 stitched rows). El artefacto resultante se sirve con el motor TensorFold y un drafter de decodificacion especulativa DFlash2 (5 capas, block_size=16, BF16, 945 MiB, descrito como lossless por el autor). La receta de servicio incluye parches especificos (patches/0014 a 0019, MODEL_PRESET=v103) y flags como TF_INKLING2_DFLASH2_SHARED_MAX_K=7 y --kv-cache int8.

## Capacidades

- Generacion de texto en dominios de prosa, codigo y salida estructurada, con rendimiento medido en tok/s para cada carga.
- Razonamiento multi-turno con modo thinking activable mediante el flag --thinking en el servidor.
- Soporte de contextos largos: la receta usa 262.144 tokens y se han validado pruebas needle a 1M tokens con prompt-cache de 32 GiB.
- Servicio concurrente con --parallel 8 y hasta 32.768 tokens de salida por peticion.
- Decodificacion especulativa con drafter DFlash2 para acelerar la generacion.
- Capacidades agenticas y de chat mencionadas en las metricas de high-confidence flips (dominios agentic/chat/struct/multi).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat y asistente conversacional: el modelo puede gestionar conversaciones multi-turno con contexto de 262.144 tokens, adecuado para sesiones largas o documentos extensos adjuntos, con cache KV int8 para reducir VRAM.
- Generacion de codigo en produccion: los benchmarks Easy-54 (54/54) y CORE6 (5/6, 37/38 tests ocultos) muestran un rendimiento solido en tareas de programacion; puede integrarse en pipelines de CI/CD como generador de parches o tests.
- Procesamiento de documentos largos y recuperacion needle: con soporte de hasta 1M tokens y pruebas needle al 100% a 1M, es apto para analisis de contratos, informes o bases de conocimiento extensas.
- Salida estructurada y extraccion de datos: el modo Struct alcanza 421,7 tok/s en c=1 y 1.785,1 tok/s en c=16, lo que lo hace util para generar JSON, formularios o registros normalizados a alta velocidad.
- Despliegue en hardware de bajo coste: al ocupar 15,9 GB en disco y caber en una CMP 170HX de 64 GiB, permite montar un servidor de inferencia economico para prototipos y entornos de investigacion.
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye metricas detalladas de KL, perplejidad y acuerdos top-1/top-5, util para investigadores que comparan tecnicas de cuantizacion.
- Agentes multi-paso: el modelo soporta modo thinking y tool calling segun la receta de servicio (--thinking), adecuado para flujos agenticos con varias llamadas encadenadas.

## Benchmarks y rendimiento

Calidad frente al modelo original y a la version v1.0.0 (medido en CMP 170HX a 180 W, mismo tamano en disco):

| Metrica | Stock Inkling-2-Mini (20,19 GB) | FITQ v1.0.0 (15,903 GB) | v1.0.3-selfcalib (15,907 GB) |
|---|---:|---:|---:|
| Forward KL agrupada | 0,000000 | 0,008075 | 0,007099 (-12,1%, p = 6,39e-8) |
| Victorias pareadas vs v1.0.0 (84 docs) | — | baseline | 72/84 (85,7%) |
| Acuerdo top-1 / top-5 | 100% | 97,98% / 99,97% | 98,15% / 99,98% |
| High-confidence flips (p >= 0,90) | 0 | 40 (0,0338%) | 36 (0,0304%) |
| Delta de perplejidad | +0,00% (2,794) | +0,11% (2,797) | +0,04% (2,795) |
| Easy-54 (c=8, low) | 53,7/54 | 54/54 | 54/54 |
| CORE6 (medium, 38 tests) | 4/6 (31/38) | 3/6 (30/38) | 5/6 (37/38, 97,4%) |

Rendimiento de servicio (1x CMP 170HX, v103-df16-kopt + WiSE70-BF16, KV int8, T=0):

| Carga | 180 W (64 GiB) | 250 W Ref (80 GiB) |
|---|---:|---:|
| c=1 Struct / Code / Prose (tok/s) | 398,4 / 280,7 / 237,0 | 445,3 / 320,7 / 292,4 |
| c=8 Struct / Code / Prose (tok/s) | 1.363,4 / 709,5 / 755,8 | 1.505,6 / 806,9 / 790,6 |
| 16x128K c=16 S / C / P (tok/s) | no disponible (fits 59,9 GiB) | 1.830,2 / 1.090,1 / 1.140,3 |
| Prefill 4K / 32K (tok/s) | 9.471 / 9.157 | 10.984 / 10.501 |

## Requisitos de hardware

- VRAM estimada: 14,512 GiB de pesos de texto en GPU; con cache KV int8 y contexto de 262.144 tokens, la receta usa --parallel 8 y reserva de memoria de 1 GiB. Para 16x128K c=16 se ajusta en 59,9 GiB.
- GPU recomendadas: NVIDIA CMP 170HX (64 GiB u 80 GiB), que es el hardware de referencia de las mediciones; tambien cabria en A100 80 GB o H100 80 GB, aunque no se han publicado mediciones en esas GPUs.
- GPU de consumo: no se ha validado en RTX 4090 (24 GB) ni en GPUs de 24 GB o menos; el peso de 14,5 GiB mas cache KV y drafter de 945 MiB probablemente no quepa con contexto largo en 24 GB.
- Opciones de despliegue: motor TensorFold con la imagen tensorfold-fitq-hc:v103-df16-kopt y el drafter DFlash2; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato model.fitq no es compatible con ellos.
- Latencia y throughput: prefill de 9.471 tok/s a 4K y 9.157 tok/s a 32K; decodificacion de 398,4 tok/s (Struct c=1) hasta 1.363,4 tok/s (Struct c=8); 1M de contexto validado con needle PASS al 100% y 91-104 tok/s de decodificacion a 1M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini (stock) | no disponible | no disponible | Apache-2.0 | original (20,19 GB) | Referencia de calidad, KL 0,000000 |
| Inkling-2-Mini FITQ v1.0.0 | no disponible | no disponible | Apache-2.0 | model.fitq (15,903 GB) | KL 0,008075, 54/54 Easy-54 |
| Inkling-2-Mini FITQ v1.0.3-selfcalib | no disponible | 262.144 (hasta 1M) | Apache-2.0 | model.fitq (15,907 GB) | KL 0,007099, 54/54 Easy-54, 5/6 CORE6 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El formato model.fitq es propietario y solo se sirve con el motor TensorFold; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- La receta de servicio depende de parches especificos (patches/0014 a 0019, MODEL_PRESET=v103) y de la imagen Docker tensorfold-fitq-hc:v103-df16-kopt, lo que anade complejidad operativa.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente de la comunidad.
- La cuantizacion a 4,70 bpw introduce una perdida de calidad medible: 36 high-confidence flips (0,0304%) y un delta de perplejidad de +0,04%, aceptable pero no nulo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion proporcionada.
- El rendimiento medido se ha obtenido exclusivamente en NVIDIA CMP 170HX; no hay datos en A100, H100 ni GPUs de consumo.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y del cuantizador FITQ antes de un uso comercial.
- El contexto de 1M requiere prompt-cache de 32 GiB y puede no ser viable en configuraciones de VRAM reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cambash23/Inkling-2-Mini-FITQ-4.70bpw-v103-selfcalib
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
- Receta de servicio y parches: https://github.com/Morrowmake/Inkling-2-Mini-CMP-170HX-TensorFold/pull/4
- Parche upstream TensorFold #7633: https://github.com/ashhart/TensorFold/pull/7633
- Parche upstream TensorFold #7634: https://github.com/ashhart/TensorFold/pull/7634
- Drafter DFlash2: https://huggingface.co/cambash23/Inkling-2-Mini-DFlash2-v103-5L-B16-WiSE70-BF16
- Drafter original Inco AI: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Paper WiSE-FT: https://arxiv.org/abs/2109.01903
- Repositorio photon-forge: https://github.com/shanedertrain/photon-forge
- Repositorio inkling-cmp-engine: https://github.com/shanedertrain/inkling-cmp-engine
- Evaluacion Easy-54 / CORE6: https://github.com/lotar/inkling-2-mini-rtx
- Mia's AI Lab: https://github.com/MiaAI-Lab
- Sybil Solutions: https://github.com/sybil-solutions/inference-optimisation-skill
