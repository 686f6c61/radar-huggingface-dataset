# Jlfn/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Repositorio GGUF de cuantizacion Q8_0 del modelo Swift-Qwen4-35B-A3B (base `ukisai/Swift-Qwen4-35B-A3B`), publicado por el usuario Jlfn. No aporta pesos propios: reempaqueta los ficheros oficiales split 00001 y 00002 del repositorio `ukisai/Swift-Qwen4-35B-A3B-GGUF` y anade una receta de decodificacion especulativa denominada DFlash2 (un drafter Q8_0 de 431 MB), un script de arranque y los resultados medidos de rendimiento y precision.

El modelo es un transformer de tipo Mixture-of-Experts con 35B de parametros totales y 3B activos (segun la nomenclatura A3B), con soporte de contexto de hasta 1.048.576 tokens en la configuracion medida. Su relevancia practica esta en la combinacion de decodificacion especulativa DFlash2 y un motor llama.cpp parcheado (PR #2 del fork de JLFN), que alcanza 134,67 tok/s en generacion de codigo corto con una tasa de aceptacion del 91,23 % sobre hardware DGX Spark GB10.

La licencia es Apache 2.0. El repositorio ocupa 0,4 GB (solo drafter, scripts y evidencias; los pesos se descargan del repositorio base) y acumula 737 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen4) |
| Parametros totales | 35B (395.158.784 segun metadatos del Hub para el drafter/repo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M, configurado con `-c 1048576` y KV cache q8_0) |
| Tipos de cuantizacion | Q8_0 (pesos principales y drafter), KV cache q8_0; mmproj en BF16 |
| Idiomas soportados | Multilingue (verificado en aleman y japones sin fuga de chino ni ingles); lista oficial no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split 00001-of-00002 y 00002-of-00002), drafter GGUF Q8_0, mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B de parametros totales y 3B activos por token. Incluye un modulo de vision (mmproj-BF16.gguf) y un fichero opcional de "engram" independiente. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos no estan disponibles.

La innovacion tecnica destacable es la receta DFlash2 de decodificacion especulativa: un drafter Q8_0 de 431 MB que propone hasta 7 tokens por paso (`--spec-draft-n-max 7`), con umbral de probabilidad minima 0,5 y corte acumulado 0,30 (`Q4_DFLASH_P_CUM_MIN=0.30`). Requiere un motor llama.cpp especifico (PR #2 del fork JLFN, rama `qwen4-dflash2-upstream`, commit `f3174e6b55d80c25d9b57c43ee4d082d56ad3b60`) compilado para `sm_121`. Un detalle relevante: la variable `LLAMA_KV_ROWS_DISABLE=1` desactiva la ruta fusionada de row-list y mantiene la mascara QSA densa; con la ruta fusionada activada la aceptacion baja de 91,23 % a 80,31 % en la sonda de codigo corto y la continuacion greedy cambia. La ruta densa es ademas mas rapida en este modelo.

## Capacidades

- Generacion de texto conversacional en modo chat (pipeline `text-generation`, tag `conversational`).
- Generacion de codigo: HumanEval 87,80 % (144/164) y HumanEval+ 84,15 % (138/164) con evalplus oficial.
- Razonamiento con modo thinking desactivable (`--no-reasoning-preserve` en el servidor de referencia; los benchmarks se midieron con thinking off).
- Capacidades multimodales a traves de `mmproj-BF16.gguf` (proyeccion de vision; el detalle de tareas soportadas no esta documentado).
- Multilingue: probado con exito en aleman y japones sin contaminacion de chino ni ingles.
- Compatible con endpoints (`endpoints_compatible` en tags del Hub).
- Soporte de contexto largo real: prefill medido con exito en un prompt de 991.329 tokens.
- Decodificacion especulativa integrada mediante DFlash2 (hasta 7 tokens draft por paso).
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de codigo en produccion con baja latencia: con 134,67 tok/s en codigo corto y 125,57 tok/s en referencias de 400 tokens, el modelo es adecuado para autocompletado y generacion de funciones en IDE o pipelines de CI/CD, siempre que se despliegue el motor llama.cpp parcheado con DFlash2.
- Procesamiento de repositorios completos: el contexto de 1M tokens permite pasar ficheros fuente enteros (el benchmark usa un fichero real de llama.cpp repetido hasta 112K tokens) para tareas de analisis, refactorizacion o resumen sin trocear.
- Continuacion y analisis de documentos largos: el barrido con "Promessi Sposi" demuestra continuacion coherente de prosa en prefijos de hasta 34,8K tokens con 56,65 tok/s y 69,62 % de aceptacion; util para resumen o Q&A sobre libros y contratos extensos.
- Atencion al cliente multilingue: el modelo responde en aleman y japones sin fuga de idioma, lo que lo hace apto para conversaciones multi-turno en entornos europeos y asiaticos con contexto largo.
- Servidor de inferencia compartido: la configuracion medida usa `--parallel 3 --kv-unified` con KV cache q8_0, pensada para servir tres slots concurrentes en un unico nodo (DGX Spark GB10) con 8 GB de cache RAM.
- Evaluacion comparativa de motores de inferencia: el repositorio incluye los 164 samples de HumanEval, respuestas crudas y JSON de evalplus, utiles como banco de pruebas reproducible para validar cambios en llama.cpp o en la receta especulativa.
- Asistente de analisis multimodal: con `mmproj-BF16.gguf` y `--no-mmproj-offload`, puede procesar imagenes junto a texto en el mismo servidor, aunque el alcance concreto de vision no esta detallado.

## Benchmarks y rendimiento

Medidos en DGX Spark GB10, Q8_0, KV q8_0, 1M de contexto, tres slots unificados, drafter DFlash2 Q8 con n_max 7, p_min 0,5 y corte acumulado 0,30, commit `f3174e6b5`, 128 tokens greedy, temperatura 0, thinking off.

| Carga de trabajo | Decode (tok/s) | Aceptacion | Aceptados por paso |
|---|---:|---:|---:|
| Codigo corto (merge_intervals) | 134,67 | 91,23 % | 5,33 |
| Prosa corta | 60,86 | 56,12 % | 1,75 |
| Promessi 34,8K | 56,65 | 69,62 % | 1,70 |
| Referencia de codigo 400 tokens | 125,57 | 80,60 % | 5,56 |
| Referencia de prosa 400 tokens | 57,72 | 61,70 % | 1,77 |

Prefill: 2060 tok/s en 34,8K; 290-300 tok/s en prompts cortos.

Barrido de contexto en codigo (fichero de llama.cpp repetido, tarea merge_intervals, 128 tokens greedy):

| Contexto (tokens) | Prefill (tok/s) | Generacion (tok/s) | Aceptacion |
|---:|---:|---:|---:|
| 1.875 | 1961,47 | 136,27 | 94,55 % |
| 7.067 | 2065,23 | 107,17 | 79,69 % |
| 27.781 | 1988,61 | 99,72 | 84,87 % |
| 112.096 | 1794,15 | 118,69 | 89,83 % |

Barrido de contexto en prosa (Promessi Sposi):

| Contexto (tokens) | Prefill (tok/s) | Generacion (tok/s) | Aceptacion |
|---:|---:|---:|---:|
| 2.073 | 2114,60 | 49,28 | 66,07 % |
| 8.449 | 2233,64 | 44,30 | 47,22 % |
| 34.831 | 2060,56 | 56,65 | 69,62 % |

Un millon de tokens: prompt de 991.329 tokens (libro repetido cuatro veces), primer token tras 1.119 s a 886,1 tok/s de prefill; 16 tokens generados a 19,5 tok/s con 25,0 % de aceptacion. La generacion no es monotona con la longitud porque la velocidad de DFlash depende de la aceptacion del draft, que varia segun el texto de cada prefijo.

Precision: HumanEval 87,80 % (144/164) y HumanEval+ 84,15 % (138/164) con evalplus oficial, backend chat de OpenAI, temperatura 0,7, top_p 0,8, top_k 20, presence penalty 1,5, 512 tokens, una muestra por problema, thinking off, sobre el mismo build `f3174e6b5`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos son Q8_0 de 35B (aproximadamente 35 GB solo en pesos) mas el drafter de 431 MB, la proyeccion mmproj en BF16 y la KV cache q8_0 para el contexto configurado. Con 1M de tokens la KV cache domina el consumo.
- GPU de referencia: DGX Spark GB10 (arquitectura `sm_121`), donde se midieron todos los numeros.
- No cabe en GPU de consumo: 35B en Q8_0 supera los 24 GB de una RTX 4090. No se han publicado mediciones en consumer GPU.
- Opciones de despliegue: llama.cpp (obligatorio para DFlash2; build del PR #2 de JLFN, rama `qwen4-dflash2-upstream`, commit `f3174e6b5`). No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Parametros del servidor medido: `-ngl 99 -t 20 --flash-attn on --lazy-mode on --batch-size 4096 --ubatch-size 2048 --cache-ram 8192 --parallel 3 --kv-unified -c 1048576 -ctk q8_0 -ctv q8_0 -ot per_layer_token_embd=CPU`.
- Latencia y throughput: ver tabla de benchmarks; en 991K tokens el prefill tarda 1.119 s en producir el primer token.
- Requiere `LLAMA_KV_ROWS_DISABLE=1` para la ruta densa QSA, que es la mas rapida y precisa en este modelo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia interno es el propio modelo base `ukisai/Swift-Qwen4-35B-A3B` y su variante FP8, que segun la model card incorpora el arreglo de cabeza multilingue LPFchan (no aplicado aqui porque la cabeza oficial ya pasa la prueba). No se han publicado numeros comparativos con otros MoE de tamano similar.

## Limitaciones y advertencias

- El repositorio no contiene los pesos completos: hay que descargar el split Q8_0 oficial de `ukisai/Swift-Qwen4-35B-A3B-GGUF` (ficheros 00001 y 00002) y el `mmproj-BF16.gguf` por separado.
- La decodificacion DFlash2 solo funciona con el motor llama.cpp del PR #2 de JLFN en el commit exacto `f3174e6b5`; no es compatible con llama.cpp upstream ni con otros runtimes.
- Activar la ruta fusionada de KV row-list degrada la aceptacion del drafter (de 91,23 % a 80,31 % en la sonda de codigo) y altera la continuacion greedy; es imprescindible `LLAMA_KV_ROWS_DISABLE=1`.
- A 991K tokens el motor esta limitado por el prefill (886 tok/s frente a 2.115 tok/s a 2K) y la aceptacion del draft cae al 25 %; el rendimiento a contexto extremo es muy inferior al de contextos cortos.
- La aceptacion del draft depende del contenido: en prosa baja hasta el 47,22 % (prefijo de 8,4K), con generacion de 44,30 tok/s.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks se midieron con thinking off y temperatura 0 en rendimiento, pero HumanEval uso temperatura 0,7.
- La lista oficial de idiomas soportados no esta publicada; solo hay verificacion cualitativa en aleman y japones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el motor parcheado deben verificarse por separado antes de produccion.
- El fichero de engram independiente es opcional; la model card no detalla su funcion ni su impacto medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pesos GGUF oficiales: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Motor llama.cpp parcheado (PR #2): https://github.com/JLFN/llama.cpp/pull/2
- Grafica de barrido de contexto: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-GGUF/resolve/main/speed-bench/swift_ctx.png
- Grafica de prosa Promessi: https://huggingface.co/Jlfn/Swift-Qwen4-35B-A3B-GGUF/resolve/main/speed-bench/swift_promessi.png
