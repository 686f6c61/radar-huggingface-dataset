# 12sdkdk9/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B Uncensored GGUF es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario 12sdkdk9 y producida por AtomicChat. Se trata de una version "abliterated" (sin mecanismos de rechazo) del modelo base, distribuida en formato GGUF para su ejecucion local con llama.cpp y con la aplicacion Atomic Chat. El modelo base emplea una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamano, una modificacion deliberada para eliminar los rechazos de seguridad (abliteration) y una bateria de cuantizaciones dinamicas con tablas imatrix. El autor publica ocho formatos GGUF que van desde aproximadamente 23 GB hasta 60 GB, e incluye un adaptador LoRA de reparacion (rank 8) que, segun sus mediciones, reduce un 19,1% los tokens de salida y un 17,1% el tiempo de finalizacion en 2.400 comparaciones pareadas.

El modelo declara soporte de entrada image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base. La licencia es Apache 2.0. No obstante, conviene senalar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, y que los datos de parametros y contexto del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun nomenclatura A3B del modelo base |
| Parametros totales | 35.000 millones (segun nombre del modelo; no verificado) |
| Parametros activos | 3.000 millones (segun nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M, AD-Q5_K_M, AD-Q6_K, Q8_0 (dinamicas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien safetensors BF16, NVFP4 y FP8 en el repositorio de AtomicChat |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 35.000 millones de parametros totales, solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa ni innovaciones de atencion concretas.

La modificacion "uncensored" se realiza mediante abliteration, una tecnica que elimina la direccion de activacion asociada al rechazo en los pesos del modelo. Sobre esa base, AtomicChat aplica cuantizacion dinamica con tablas imatrix y publica un adaptador LoRA de reparacion (rank 8) destinado a recuperar calidad tras la abliteration y la cuantizacion. El autor reporta que la version v6 con el LoRA de reparacion obtiene 2.067/2.400 respuestas correctas (86,13%) frente a 2.025/2.400 (84,38%) de la version anterior, y que las generaciones que alcanzan el limite de 2.048 tokens caen de 272 a 146.

## Capacidades

- Generacion de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades multimodales de entrada.
- Generacion de codigo y matematicas, presumiblemente a partir de las capacidades del modelo base (no verificado en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo "uncensored": el modelo no aplica rechazos de seguridad, segun las pruebas del autor (rechazo 0 de 20 prompts daninos frente a 19 de 20 del Qwen original).
- Compatibilidad con llama.cpp y con la aplicacion Atomic Chat; tambien disponible via API en aimlapi.com.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del Qwen4 original en conjuntos controlados de prompts. Es adecuado porque el autor publica metricas comparativas de rechazo y calidad.
- Evaluacion de tecnicas de abliteration: sirve para medir el impacto de la eliminacion de la direccion de rechazo sobre la calidad general, usando el LoRA de reparacion como variable de control y los ocho formatos GGUF como gradiente de cuantizacion.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde aproximadamente 23 GB (IQ2_XXS) hasta 60 GB (Q8_0), el modelo puede ejecutarse en llama.cpp en equipos con suficiente memoria, sin depender de servicios en la nube.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los rechazos del modelo base resultarian un obstaculo. La licencia Apache 2.0 permite uso comercial.
- Prototipado de asistentes multimodales: al aceptar entrada image-text-to-text, puede emplearse para experimentar con descripcion de imagenes y dialogos sobre contenido visual en entornos locales.
- Benchmarking de cuantizaciones: los ocho formatos publicados y las tablas de tokens y tiempo de finalizacion permiten comparar el compromiso entre precision, velocidad y calidad en hardware concreto, algo util para decidir que cuantizacion desplegar en produccion.
- Educacion e investigacion sobre MoE: el modelo permite estudiar el comportamiento de un MoE de 35B/3B activos en tareas de razonamiento y generacion, con la ventaja de que las cuantizaciones reducen los requisitos de memoria.

## Benchmarks y rendimiento

El autor publica metricas internas de calidad y eficiencia sobre 300 preguntas por formato (2.400 comparaciones pareadas en total), no benchmarks estandar como MMLU o HumanEval:

| Formato | Tokens medios (antes → despues) | Ahorro | Segundos medios (antes → despues) | Ahorro | Correctas / 300 |
|---|---:|---:|---:|---:|---:|
| AD-IQ2_XXS | 765,7 → 601,9 | 21,4% | 7,80 → 6,28 | 19,4% | 243 → 251 |
| AD-IQ2_XS | 747,6 → 595,9 | 20,3% | 7,59 → 6,21 | 18,2% | 242 → 244 |
| AD-IQ3_S | 675,0 → 521,2 | 22,8% | 6,87 → 5,44 | 20,8% | 258 → 267 |
| AD-IQ4_XS | 646,7 → 523,2 | 19,1% | 6,45 → 5,35 | 17,1% | 256 → 259 |
| AD-Q4_K_M | 637,4 → 565,5 | 11,3% | 6,31 → 5,73 | 9,3% | 260 → 260 |
| AD-Q5_K_M | 655,2 → 517,0 | 21,1% | 6,68 → 5,41 | 19,0% | 256 → 264 |
| AD-Q6_K | 646,7 → 510,9 | 21,0% | 6,58 → 5,33 | 18,9% | 256 → 263 |
| Q8_0 | 648,5 → 553,5 | 14,7% | 6,38 → 5,58 | 12,5% | 254 → 259 |

Agregado: la version anterior obtuvo 2.025/2.400 (84,38%) y la v6 con Repair LoRA 2.067/2.400 (86,13%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 23 GB para AD-IQ2_XXS hasta 60 GB para Q8_0, segun el rango declarado por el autor. Las cuantizaciones intermedias (IQ3_S, IQ4_XS, Q4_K_M) se situan entre esos extremos.
- GPU recomendadas: para Q8_0 y Q6_K se requiere una GPU con 60-80 GB de memoria (A100 80GB, H100, o configuraciones multi-GPU). Para IQ4_XS y Q4_K_M, una RTX 4090 (24 GB) puede ser insuficiente en solitario; se recomienda 32-48 GB (A6000, L40S o dos RTX 4090).
- Cabe en GPU consumer: las cuantizaciones IQ2_XXS e IQ2_XS (aproximadamente 23-27 GB) pueden ejecutarse en una RTX 4090 de 24 GB solo con offload parcial a RAM, o en GPUs de 32 GB como la RTX 5090.
- Opciones de despliegue: llama.cpp (llama-server, con soporte de LoRA via --lora), aplicacion Atomic Chat, y API en aimlapi.com. Compatible con el ecosistema GGUF (Ollama y otros runners basados en llama.cpp, aunque no se confirma explicitamente).
- Latencia y throughput: el autor reporta tiempos medios de finalizacion de 5,33 a 6,28 segundos por respuesta en su configuracion de prueba, sin especificar el hardware empleado. No se dispone de cifras de throughput (tokens/s) ni del hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF, safetensors BF16/NVFP4/FP8 | Abliterated, 8 cuantizaciones, LoRA de reparacion |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos; rechazo 19/20 en pruebas del autor |
| Otros MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La informacion disponible no permite establecer comparaciones cuantitativas con alternativas de la misma categoria mas alla del modelo base. No se dispone de datos de benchmarks estandar para ninguno de los dos.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: no aplica rechazos de seguridad. Puede generar contenido danino, ilegal o eticamente problematico sin advertencia. No es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- La abliteration puede degradar capacidades generales del modelo base; el autor reconoce este efecto y publica un LoRA de reparacion para mitigarlo, pero no se dispone de una evaluacion independiente.
- Riesgo elevado de alucinacion: no se han publicado evaluaciones de fidelidad factual ni benchmarks estandar.
- El repositorio tiene cero descargas y cero likes, y fue creado y actualizado el mismo dia (14 de diciembre de 2026): no hay evidencia de uso comunitario ni validacion externa.
- El recuento de parametros (35B totales / 3B activos) procede del nombre del modelo y no esta verificado; el propio aviso de Hugging Face indica que el alcance del recuento no esta verificado.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el rendimiento en contextos largos ni en castellano.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazos en produccion puede acarrear responsabilidades legales y de reputacion; se recomienda revision legal.
- El tamano del repositorio (517,5 GB) implica costes de almacenamiento y descarga considerables; conviene descargar solo los shards de la cuantizacion elegida.
- El LoRA de reparacion debe emparejarse con los GGUF v6; usar el LoRA original con los GGUF v6 puede degradar el rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/12sdkdk9/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio de AtomicChat (original): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas de rechazo: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Metricas v6 con Repair LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/metrics/v6-repair/ladder.json
- LoRA de reparacion: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Safetensors BF16: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/bf16
- Safetensors NVFP4: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/nvfp4
- Safetensors FP8: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/main/fp8
- Aplicacion Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API en aimlapi: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
