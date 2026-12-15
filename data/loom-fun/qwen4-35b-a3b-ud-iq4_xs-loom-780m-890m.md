# loom-fun/Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M es un paquete de despliegue del modelo Qwen4-35B-A3B en cuantizacion UD-IQ4_XS, empaquetado por el autor loom-fun para el runtime Loom (del proyecto ROCm/hrx-system). No es un modelo nuevo: es un envoltorio optimizado del GGUF original de unsloth/Qwen4-35B-A3B-GGUF que permite ejecutar el modelo en GPUs integradas AMD Radeon 780M (gfx1103) y 890M (gfx1150) mediante streaming de pesos desde el checkpoint en lugar de mantenerlos residentes en VRAM.

El modelo base Qwen4-35B-A3B es un modelo de arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (segun la nomenclatura A3B), lo que lo hace adecuado para hardware con memoria limitada si se gestiona bien el presupuesto de memoria. Loom consigue servir hasta 32.768 tokens de contexto por peticion dentro de un presupuesto de 25 GB, con decodificacion especulativa MTP activada por defecto y soporte de tool calling en formato OpenAI.

Su relevancia practica es que demuestra que un MoE de 35B puede ejecutarse en un portatil con 32 GB de RAM y GPU integrada AMD, con velocidades de decodificacion de 33,7 a 40,1 tokens por segundo y prefill de 631 a 673 tokens por segundo. Las mediciones se realizaron solo en la 890M; la 780M no ha sido probada todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | UD-IQ4_XS (GGUF); drafter MTP en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas y pesos .loom para Loom) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y 3B activos, del que no se dispone informacion detallada sobre datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El paquete Loom no modifica los pesos: usa el GGUF original de unsloth y lo ejecuta mediante un runtime propio que hace streaming de los pesos desde el checkpoint (10,7 GiB de tabla n-gram) en lugar de mantener residentes los 29,8 GiB completos que ocupa el GGUF.

La innovacion tecnica principal del paquete es la decodificacion especulativa con MTP (multi-token prediction) a profundidad 3, activada por defecto, usando el drafter `mtp-Qwen4-35B-A3B-Q4_K.gguf` de unsloth. Loom tambien implementa un modo de razonamiento configurable (`enable_thinking`, `reasoning_effort` con valores low, high, xhigh) y un servidor compatible con la API de OpenAI. El runtime usa la memoria del sistema a traves del GTT de la GPU AMD, lo que permite servir el modelo en maquinas con 32 GB de RAM.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, desactivable por peticion.
- Tool calling en formato OpenAI (`tools` y `tool_calls`), con soporte multi-turno verificado en las pruebas del autor.
- Razonamiento multi-paso y uso como agente, con `reasoning_effort` ajustable entre low, high y xhigh.
- Decodificacion especulativa MTP a profundidad 3 para acelerar la generacion.
- Concurrencia de 4 peticiones simultaneas y hasta 64 pendientes.
- Parametros de muestreo configurables: temperature, top_p, top_k, seed, min_p, presence_penalty, frequency_penalty, repeat_penalty.
- Entrada de imagenes: el modelo base la soporta, pero Loom no la implementa.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en portatil con GPU integrada AMD: el modelo puede generar codigo y usar tool calling dentro de un presupuesto de 25 GB de memoria, lo que permite ejecutarlo en un Ryzen AI 9 HX 375 con 32 GB de RAM sin GPU dedicada.
- Agente conversacional multi-turno con herramientas: soporta tool calling en formato OpenAI y razonamiento multi-paso, adecuado para flujos de agente que encadenan llamadas a funciones con contexto de hasta 32.768 tokens.
- Procesamiento de documentos largos: el prefill de 631 a 673 tokens por segundo permite analizar documentos de 8k a 16k tokens en un tiempo razonable, y admite prompts de hasta 31.027 tokens dentro del presupuesto de 25 GB.
- Servicio de chat concurrente de baja escala: con 4 peticiones concurrentes y 66,1 tokens por segundo agregados en decodificacion, es viable para equipos pequenos o entornos de desarrollo compartido.
- Prototipado y evaluacion de modelos MoE en hardware de consumo: permite probar un 35B-A3B en una maquina de 32 GB con GPU integrada, algo que llama.cpp ROCm no consigue porque mantiene residentes los 29,8 GiB del GGUF.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` (low, high, xhigh) permite ajustar el coste computacional segun la tarea, util para clasificacion rapida o analisis complejo en el mismo despliegue.
- Integracion en pipelines con API OpenAI: el endpoint `/v1/chat/completions` es compatible con clientes OpenAI, lo que facilita sustituir un servicio en la nube por uno local sin cambiar el codigo cliente.

## Benchmarks y rendimiento

Rendimiento medido en Radeon 890M (Ryzen AI 9 HX 375, 32 GB LPDDR5X-7500, Ubuntu 26.04, Linux 7.0, hrx-loom 0.3.0, 2026-12-15), mediana de 3 sesiones:

| Metrica | Loom |
|---|---|
| Decodificacion, prompt corto | 33,7 tok/s |
| Decodificacion tras 2k de contexto | 40,1 tok/s |
| Prefill, documento de 1k | 631 tok/s |
| Prefill, documento de 8k | 673 tok/s |
| Prefill, documento de 16k | 632 tok/s |
| Decodificacion agregada, 4 streams | 66,1 tok/s |

Resultados de las puertas de correccion del autor:

| Puerta | Que comprueba | Resultado |
|---|---|---|
| golden / compare | Salida greedy frente a llama.cpp con el mismo GGUF, token a token | Pasa en 13 de 14 prompts (divergencias en empates cercanos) |
| spec | Decodificacion especulativa activada da exactamente la misma salida que desactivada | Pasa |
| agent | Tool calling multi-turno con thinking activado y desactivado | Pasa |
| sampling | Parametros de muestreo y distribucion del primer token frente a llama.cpp | Pasa |
| consistency | Peticiones concurrentes coinciden con las mismas ejecutadas en solitario | Falla: tras peticiones concurrentes, 2 de 4 prompts pueden elegir una palabra con empate cercano distinta |
| kernel_tests, kl, logits | | No ejecutadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Maquina con 32 GB de RAM como minimo (requisito explicito del autor).
- GPU integrada AMD Radeon 890M (gfx1150) o Radeon 780M (gfx1103); las mediciones solo se han hecho en la 890M.
- Presupuesto de memoria de 25 GB (`--memory_bytes=25000000000`) para el preset `chat-25gb`; pico de uso de GTT de 24,85 GB con un prompt de 31.027 tokens.
- Es necesario elevar el limite de GTT a 24 GiB (`sudo amd-ttm --set 24`) y desbloquear el limite de memoria bloqueada (`memlock unlimited`).
- No cabe en GPUs consumer dedicadas de gama media por el tamano del GGUF (29,8 GiB residentes en llama.cpp), aunque Loom lo hace viable mediante streaming.
- Despliegue mediante `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` y `loom-serve`.
- Latencia y throughput: los valores de la tabla de benchmarks (33,7 a 40,1 tok/s en decodificacion, 631 a 673 tok/s en prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en hardware similar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M | 35B totales, 3B activos | 32.768 tokens | 33,7-40,1 tok/s decodificacion en 890M | MIT | Hugging Face (loom-fun) |
| unsloth/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales, 3B activos | no disponible | Requiere runtime compatible con GGUF; llama.cpp ROCm no cabe en 32 GB | MIT (segun el paquete) | Hugging Face (unsloth) |
| llama.cpp ROCm b1397 con el mismo GGUF | 35B totales, 3B activos | no disponible | No cabe en la maquina de 32 GB: mantiene 29,8 GiB residentes | MIT | GitHub (llama.cpp) |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete solo se ha medido en la Radeon 890M; la 780M no ha sido probada, aunque el autor indica que el mismo paquete y comandos sirven para ambas.
- La puerta de consistencia falla: tras peticiones concurrentes, 2 de 4 prompts pueden elegir una palabra con empate cercano distinta que en un servidor fresco. Es un caveat relevante para produccion con concurrencia.
- En la puerta golden, 1 de 14 prompts diverge de llama.cpp en un empate cercano (diferencia de log-prob de 2,0 a 3,4); llama.cpp tampoco es exacto en este modelo.
- No se ejecutaron las puertas `kernel_tests`, `kl` ni `logits`, por lo que la correccion numerica no esta completamente verificada.
- La entrada de imagenes no esta soportada por Loom aunque el modelo base la tenga.
- Requiere configuracion previa del sistema (limite de GTT a 24 GiB, memlock unlimited) y 32 GB de RAM; no funciona en maquinas con menos memoria.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base es de Qwen y conviene verificar los terminos del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-IQ4_XS-Loom-780M-890M
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Herramientas loom-skills: https://github.com/loom-fun/loom-skills
