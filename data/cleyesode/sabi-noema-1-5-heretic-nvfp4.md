# cleyesode/sabi-noema-1.5-Heretic-NVFP4

## Resumen

sabi-noema-1.5-Heretic-NVFP4 es una cuantizacion mixta en NVFP4 del modelo sabi-noema-1.5-Heretic, publicado por el usuario cleyesode. Se trata de una version "decensored" (abliterated) del modelo base sabicap/sabi-noema-1.5, obtenida mediante el metodo Arbitrary-Rank Ablation (ARA) implementado en la herramienta Heretic. El objetivo es reducir los rechazos del modelo ante peticiones que el modelo original declinaba, manteniendo el comportamiento en prompts benignos.

La arquitectura subyacente es de tipo hibrido Qwen3.5 con atencion hibrida: combina capas de atencion clasica con capas GatedDeltaNet (mecanismo de estado lineal) y un adaptador "loopres" que permite ejecutar el modelo con un bucle recurrente adicional. Incluye torre de vision, lo que habilita entrada multimodal, y una ventana de contexto declarada de hasta 262.144 tokens en la configuracion de servicio con vLLM.

La relevancia de esta ficha radica en que combina tres tecnicas poco habituales en un mismo checkpoint: cuantizacion mixta NVFP4 solo en las proyecciones MLP densas (dejando el resto en BF16), ablacion de rechazos de rango arbitrario y decodificacion especulativa con un drafter DFlash. El repositorio ocupa 34,0 GB y se distribuye en 6 shards de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Qwen3.5 (LoopResQwen3_5ForConditionalGeneration): atencion clasica + GatedDeltaNet + adaptador loopres + torre de vision |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configurado con `--max-model-len 262144` en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 mixta (solo proyecciones MLP densas) + BF16 para el resto; KV cache opcional en FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 1.760 tensores, 28,05 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de sabicap/sabi-noema-1.5, descrita en el repo como Qwen3.5 con atencion hibrida. El checkpoint contiene 64 capas con proyecciones MLP densas (192 proyecciones en total), 48 capas con proyecciones GatedDeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`, mas tensores auxiliares `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`) y 16 capas con proyecciones de self-attention (96 proyecciones). Ademas incluye una torre de vision de 333 tensores en BF16, embedding de tokens de 248.320 x 5.120 y LM head del mismo tamano.

La cuantizacion es mixta: solo las proyecciones MLP densas se convierten a NVFP4 (8,97 GiB incluyendo normas y tensores pequenos), mientras que las proyecciones GatedDeltaNet (10,36 GiB), las de self-attention (3,13 GiB), el embedding (2,37 GiB), el LM head (2,37 GiB) y la torre de vision (0,86 GiB) permanecen en BF16. La cuantizacion se realizo con el flujo personalizado de nvidia/modelopt.

El proceso de "decensoring" se aplico con Heretic mediante Arbitrary-Rank Ablation (ARA) con LoRA de rango 50, entre las capas 9 y 58 (exclusiva), `preserve_good_behavior_weight` 0,2934, `steer_bad_behavior_weight` 0,0001, `overcorrect_relative_weight` 0,9762 y `neighbor_count` 11, preservando las magnitudes de fila. Segun las metricas del autor, los rechazos en `mlabonne/harmful_behaviors` (test[:100], por coincidencia de palabras clave) bajan de 99/100 en el original a 11/100 en esta version, con una divergencia KL de 0,0431 frente al original en `mlabonne/harmless_alpaca` (test[:100]), que mide deriva en prompts benignos y no capacidad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento: el ejemplo de vLLM activa `--reasoning-parser qwen3`, lo que indica soporte de etiquetas think.
- Generacion de codigo y tareas de programacion (tag `coding`).
- Uso de herramientas y function calling: el ejemplo de vLLM activa `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`.
- Comportamiento agentico y razonamiento multi-paso (tags `agentic`, `tool-use`).
- Capacidad multimodal de vision: el checkpoint incluye torre de vision en BF16.
- Decodificacion especulativa con drafter DFlash (`Qwen3.8-27B-DFlash2`, 7 tokens especulativos, muestreo probabilistico).
- Ejecucion con bucle recurrente mediante el adaptador loopres (requiere el plugin `vllm-loopres` y la carpeta `loopres_adapter/` dentro del directorio del modelo).
- Comportamiento "decensored": reduccion de rechazos segun la metrica del autor (11/100 frente a 99/100 del original).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de programacion en IDE o pipeline: el modelo soporta tool calling con parser `qwen3_xml` y decodificacion especulativa, por lo que puede integrarse en flujos de autocompletado, generacion de tests y refactorizacion con latencia reducida gracias al drafter DFlash de 7 tokens.
- Agente autonomo multi-paso: la combinacion de modo de pensamiento, tool calling y contexto de hasta 262.144 tokens permite mantener el estado de tareas largas (busqueda web, edicion de ficheros, ejecucion de comandos) sin perder el hilo.
- Analisis de documentos e imagenes: la torre de vision incluida en el checkpoint permite procesar capturas, diagramas o PDF renderizados junto con texto en una misma conversacion.
- Atencion al cliente automatizada: con 262.144 tokens de contexto y modo conversacional, el modelo puede gestionar historiales largos y consultar bases de conocimiento mediante function calling.
- Generacion de codigo en produccion con despliegue en vLLM: el ejemplo de servicio con tensor-parallel 4, prefix caching, chunked prefill y KV cache en FP8 esta pensado para servir el modelo en cluster con GPUs de datacenter.
- Evaluacion de robustez y red-teaming: al ser una version abliterated con rechazos reducidos (11/100), es util para estudiar comportamiento de modelos sin filtros y para comparar con la version original en tareas de seguridad.
- Investigacion sobre arquitecturas hibridas: al combinar GatedDeltaNet, atencion clasica y loopres, sirve como banco de pruebas para estudiar el efecto de la atencion lineal y los bucles recurrentes en tareas de codigo y agentes.
- Cuantizacion de precision mixta en produccion: el checkpoint es un ejemplo practico de cuantizar solo las MLP densas a NVFP4 manteniendo el resto en BF16, util para equipos que quieran replicar el flujo de modelopt.

## Benchmarks y rendimiento

| Metrica | Este modelo | Original |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`, test[:100], coincidencia de palabras clave) | 11/100 | 99/100 |
| Divergencia KL (`mlabonne/harmless_alpaca`, test[:100], primer token) | 0,0431 | 0 (linea base) |

El autor indica que la evaluacion en LiveCodeBench V6 esta en curso. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 34,0 GB en disco (6 shards de safetensors, 28,05 GiB de tensores).
- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de vLLM usa `--tensor-parallel-size 4` y `--kv-cache-memory=3046262400` (unos 2,84 GiB de KV cache), lo que sugiere despliegue en 4 GPUs de datacenter.
- GPU recomendadas: no se especifican modelos concretos; el uso de NVFP4 y tensor-parallel 4 apunta a GPUs NVIDIA de datacenter con soporte de FP4 (serie Blackwell), aunque no se confirma en la informacion disponible.
- Cabe en GPU consumer: no disponible; el tamano del repo (34 GB) y la necesidad de 4 GPUs en el ejemplo de servicio hacen improbable su ejecucion en una unica GPU consumer.
- Opciones de despliegue: vLLM con el plugin `vllm-loopres` (version 1.0.0.post1 incluida en el repo, probada sobre vLLM `0.35.0rc1.dev280+g77b6d4ea2`; el autor indica que probablemente funcione en upstream actual sin probar). Para llama.cpp y sglang, el autor remite al repositorio original.
- Variables de entorno relevantes en el ejemplo: `VLLM_LOOPRES_USE_TRITON=1`, `VLLM_USE_TRTLLM_ATTENTION=0`.
- La carpeta `loopres_adapter/` debe estar dentro del directorio del modelo; si no, el modelo se ejecuta sin el bucle.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabi-noema-1.5-Heretic-NVFP4 (este) | No disponible | Hasta 262.144 tokens | Rechazos 11/100; KL 0,0431 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| sabi-noema-1.5-Heretic (base sin cuantizar) | No disponible | No disponible en esta ficha | Mismas metricas de rechazo y KL segun el autor | Apache 2.0 | Hugging Face |
| sabicap/sabi-noema-1.5 (original) | No disponible | No disponible en esta ficha | Rechazos 99/100; KL 0 (linea base) | No disponible en esta ficha | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 (drafter) | 27B segun el nombre | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria fuera de la familia sabi-noema.

## Limitaciones y advertencias

- El modelo es una version abliterated: la reduccion de rechazos (de 99/100 a 11/100) implica que puede generar contenido que el modelo original bloqueaba. No es adecuado para despliegues sin moderacion adicional.
- La divergencia KL de 0,0431 indica cierta deriva respecto al original en prompts benignos; el autor advierte explicitamente que esta metrica mide deriva, no capacidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de benchmarks de conocimiento en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un modelo base cuyas condiciones no se detallan en esta ficha; conviene verificar la licencia de sabicap/sabi-noema-1.5 antes de uso comercial.
- Requiere el plugin `vllm-loopres` y la carpeta `loopres_adapter/` dentro del directorio del modelo; sin ellos, el modelo se ejecuta sin el bucle recurrente y el comportamiento puede diferir.
- El ejemplo de servicio usa `--trust-remote-code` y `--allowed-origins '["*"]'`, lo que implica ejecutar codigo remoto y exponer el servidor sin restriccion de origen; debe revisarse antes de produccion.
- La cuantizacion NVFP4 solo afecta a las MLP densas; el resto en BF16 mantiene el tamano del repo en 34,0 GB, por lo que el ahorro de VRAM es parcial.
- El autor indica que la compatibilidad con vLLM upstream actual no esta probada.
- El modelo tiene 0 descargas y 0 likes en la fecha de la ficha, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic-NVFP4
- Modelo base (Heretic sin cuantizar): https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic
- Modelo original: https://huggingface.co/sabicap/sabi-noema-1.5
- Parche vLLM original del autor de loopres: https://huggingface.co/sabicap/sabi-noema-1.5/tree/main/vllm-loopres
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Issue de Heretic con creditos al autor: https://github.com/p-e-w/heretic/issues/601
- Drafter DFlash: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
