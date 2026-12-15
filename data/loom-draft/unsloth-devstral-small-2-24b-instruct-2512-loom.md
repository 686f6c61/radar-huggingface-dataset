# loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue en formato Loom (`.loom` programs y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `Devstral-Small-2-24B-Instruct-2512-UD-Q4_K_XL.gguf` publicado por Unsloth. El modelo subyacente es Devstral-Small-2-24B-Instruct-2512, un modelo de 24 mil millones de parametros orientado a tareas de agente y programacion, derivado de la familia Devstral de Mistral AI. El paquete lo publica el usuario `loom-draft` bajo licencia MIT y esta pensado para ejecutarse en GPUs AMD mediante el runtime `hrx-loom` (parte del ecosistema ROCm/hrx-system) y el servidor `loom-serve` o Lemonade.

La relevancia de este artefacto es de infraestructura: permite servir un GGUF cuantizado en Q4_K_XL sobre hardware AMD (concretamente apuntando a Ryzen AI Max+ 395 "Strix Halo", gfx1151) con una API compatible con OpenAI (`/v1/chat/completions`). Se trata de un "draft runtime": los programas se generaron contra una revision concreta de `hrx-system` y no son servibles por la version publicada `hrx-loom 0.3.0` ni por Lemonade sin recompilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene 0.0 GB de tamano declarado, 8 descargas y 0 likes, y la model card no incluye mediciones de rendimiento re-medidas para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo subyacente de la familia Devstral de Mistral AI; el paquete es un runtime Loom, no una arquitectura nueva) |
| Parametros totales | 24B (segun el nombre del checkpoint base `Devstral-Small-2-24B-Instruct-2512`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de caracteristicas del paquete) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL) en el checkpoint GGUF de origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB (declarado) |
| Modelo base | unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no describe ni modifica la arquitectura del modelo subyacente: la model card indica explicitamente que se trata de un GGUF "unmodified" (`Devstral-Small-2-24B-Instruct-2512-UD-Q4_K_XL.gguf`) empaquetado para Loom. La generacion se realizo con `loom-port` (commit `40c6eb6cf9`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime, sin intervencion de un LLM en el bucle ("the generator alone, no LLM in the loop"). Los artefactos generados son `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md` y `model.json` con su fichero de bloqueo `model.json.lock` (verificacion sha256 mediante `loom-fetch`).

No se proporcionan datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas del propio modelo en la informacion disponible. Lo que si documenta el paquete es la capa de ejecucion: kernels generados para AMD gfx1151, con gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida frente a llama.cpp sobre el mismo GGUF. Todos los gates aparecen como "not yet re-measured" para Strix Halo, por lo que no hay evidencia registrada de correccion en ese hardware.

## Capacidades

- Generacion de texto y conversacion via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente.
- Maximo de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Tool calling: estado "not determined" en la tabla de caracteristicas del paquete (no verificado).
- Razonamiento / modo thinking: marcado como "not applicable".
- Esfuerzo de razonamiento (reasoning effort): "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: "not applicable".
- Muestreo (sampling): estado "not determined".
- Capacidades multilingues: no disponible.

## Casos de uso

- Servir Devstral-Small-2-24B-Instruct-2512 en hardware AMD Strix Halo (Ryzen AI Max+ 395, gfx1151): el paquete esta disenado para ejecutarse con `loom-serve` y `--device=amdgpu://`, lo que permite desplegar el modelo en equipos con GPU integrada AMD sin depender de CUDA.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom` permite obtener el paquete desde el gestor de Lemonade, aunque la propia model card advierte que la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo sin recompilar `loom-serve`.
- Experimentacion con runtimes alternativos a llama.cpp sobre GGUF: los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) permiten comparar token a token y en probabilidades la salida de Loom frente a llama.cpp sobre el mismo checkpoint, util para validar kernels generados en ROCm.
- Asistente de programacion local en estaciones de trabajo con GPU AMD: el modelo base Devstral esta orientado a tareas de agente y codigo, y el paquete expone un endpoint de chat compatible con OpenAI que se puede consumir desde clientes existentes con `curl` o SDKs.
- Procesamiento de documentos largos de hasta ~40k tokens: la ventana de contexto de 40.960 tokens permite pasar ficheros de codigo o documentacion extensos en una sola peticion, con un limite de 4.096 tokens de respuesta.
- Evaluacion comparativa de cuantizaciones Q4_K_XL: al estar empaquetado el GGUF UD-Q4_K_XL sin modificar, el paquete sirve como banco de pruebas para medir calidad y velocidad de esa cuantizacion concreta en GPU AMD.
- Base para pipelines de agentes multi-turno (con reservas): la tabla de caracteristicas marca tool calling como "not determined" y existe un gate `agent` especifico para bucles de tool calling, pero no hay resultados registrados; solo es recomendable tras re-medir esos gates.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que "the results for this package are not yet re-measured" para Strix Halo (gfx1151), y todos los gates de correccion aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint es un GGUF de 24B cuantizado en Q4_K_XL; el paquete apunta a Strix Halo (Ryzen AI Max+ 395), que comparte memoria unificada entre CPU y GPU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU consumer: el paquete esta orientado a una APU AMD con memoria unificada; no se indica soporte para GPUs NVIDIA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull ...`). Para usar este paquete hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque la version publicada 0.3.0 no lo sirve.
- Opciones de runtime recomendadas en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en GPU; es el ajuste usado en las mediciones de la card) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles (no re-medidos para Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom | 24B | 40.960 tokens | Paquete Loom (GGUF Q4_K_XL empaquetado) | MIT | Runtime Loom para AMD gfx1151; gates sin re-medir |
| unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF | 24B | no disponible | GGUF | no disponible | Checkpoint de origen sin modificar; ejecutable con llama.cpp |
| Devstral-Small-2-24B-Instruct-2512 (Mistral AI) | 24B | no disponible | safetensors (upstream) | no disponible | Modelo original; soporta entrada de imagen, que Loom no soporta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un "draft runtime": los programas se generaron contra una revision concreta de `hrx-system` y no funcionan con `hrx-loom 0.3.0` publicado ni con Lemonade sin recompilar `loom-serve` desde el commit indicado.
- Todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo: no hay evidencia registrada de que la salida coincida con llama.cpp en ese hardware.
- Tool calling y sampling figuran como "not determined": no se ha verificado su comportamiento.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion concurrente.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens por defecto.
- El repositorio declara 0.0 GB de tamano y solo 8 descargas; es un artefacto experimental con poca validacion externa.
- No se proporcionan datos sobre sesgos, riesgo de alucinacion ni idiomas soportados del modelo base en la informacion disponible.
- La licencia del paquete es MIT, pero la licencia del modelo base Devstral no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El rendimiento en Strix Halo no esta medido, por lo que no hay garantias de latencia ni throughput en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Devstral-Small-2-24B-Instruct-2512-loom
- Checkpoint base (Unsloth): https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
