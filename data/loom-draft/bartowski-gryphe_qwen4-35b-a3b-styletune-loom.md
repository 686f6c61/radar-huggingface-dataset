# loom-draft/bartowski-Gryphe_Qwen4-35B-A3B-StyleTune-loom

## Resumen

Este repositorio no contiene un modelo nuevo entrenado, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir de un checkpoint GGUF ya existente: `Gryphe_Qwen4-35B-A3B-StyleTune-Q4_K_M.gguf`, publicado por bartowski y basado a su vez en un fine-tune de estilo de Gryphe sobre un Qwen4 de 35B con arquitectura MoE (35B totales, 3B activos). El paquete lo publica el usuario `loom-draft` y esta generado con la herramienta `loom-port`, sin intervencion de un LLM en el proceso.

Su relevancia es de infraestructura mas que de modelado: permite ejecutar ese GGUF sin modificar sobre GPUs AMD mediante `loom-serve` (proyecto ROCm/hrx-system) y Lemonade, con una API compatible con `/v1/chat/completions` de OpenAI. Segun la model card, el runtime esta en estado borrador: los programas se generaron contra un commit concreto de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

Las mediciones de rendimiento y las puertas de correccion (comparacion frente a llama.cpp) no estan re-medidas en Strix Halo, por lo que no hay evidencia publicada de calidad numerica en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (según nombre del checkpoint base); detalles no disponibles |
| Parametros totales | 35B (según nombre del checkpoint) |
| Parametros activos | 3B (según nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como `.loom` / `weights.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es `Gryphe_Qwen4-35B-A3B-StyleTune`, un fine-tune de estilo de Gryphe sobre la familia Qwen4 con mezcla de expertos: 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia por token frente a un modelo denso de tamano equivalente. El checkpoint distribuido por bartowski esta cuantizado a Q4_K_M en GGUF.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del fine-tune. El paquete Loom no modifica los pesos: solo aporta programas generados por `loom-port` (commit `c78994a957`, construidos contra `hrx-system` `4804a0259e`) y un `model.json` con los ficheros fijados por sha256. El runtime soporta espera activa de completions en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: estado "no determinado".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en GPUs AMD: desplegar el GGUF Q4_K_M sin recompilar ni convertir pesos, exponiendo `/v1/chat/completions` con `loom-serve` y consumiendolo desde clientes compatibles con OpenAI.
- Integracion con Lemonade: una vez que la version publicada de Lemonade incorpore la revision de `hrx-system` necesaria, `lemonade pull` permite instalar y servir el paquete como cualquier otro modelo del catalogo.
- Asistentes de escritura y estilo: el checkpoint es un StyleTune de Gryphe, por lo que encaja en tareas de generacion creativa y reescritura con tono controlado, siempre que se valide la calidad con prompts propios (no hay gates re-medidos).
- Procesado de documentos largos: la ventana de 40.960 tokens permite resumir, extraer datos o responder preguntas sobre documentos de decenas de miles de tokens en una sola peticion, con la limitacion de una unica peticion concurrente.
- Prototipado de pipelines de agentes: la API es compatible con OpenAI y admite historial de conversacion; el bucle multi-turno con tool calling esta contemplado en las puertas `agent` y `agent_think_off`, aunque sin resultados registrados.
- Evaluacion de la pila Loom frente a llama.cpp: el paquete incluye `REPORT.md` e `info.json` con el esquema de medicion (gates `golden`, `compare`, `kl`, `sampling`, `logits`, `consistency`), util para equipos que quieran reproducir la comparativa en su propio hardware.
- Inferencia en equipos con Ryzen AI Max+ 395 (Strix Halo, gfx1151): es el objetivo declarado del paquete, con la salvedad de que las cifras de rendimiento aun no se han vuelto a medir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como no re-medidas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un GGUF Q4_K_M de 35B totales suele requerir del orden de 20 GB de pesos, mas KV cache para 40.960 tokens; el dato exacto no esta publicado en esta ficha.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Otras GPU AMD con ROCm: no confirmadas en la informacion disponible.
- GPU NVIDIA: no soportadas por esta pila (basada en ROCm/hrx-system).
- Cabe en GPU de consumo: no disponible; Strix Halo es un APU con memoria unificada, no una GPU discreta.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade cuando incluya la revision necesaria. `loom-fetch` descarga el paquete desde Hugging Face.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Q4_K_M) | 35B totales / 3B activos | 40.960 tokens | `.loom` + `model.json` | MIT | Runtime AMD en borrador, gates sin re-medir |
| `bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF` | 35B totales / 3B activos | no disponible | GGUF | MIT (segun este repo) | Checkpoint origen; ejecutable con llama.cpp |
| Modelo base Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors/GGUF | no disponible | Sin el fine-tune de estilo de Gryphe |

No se dispone de datos de rendimiento comparado para establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas se generaron contra un commit concreto de `hrx-system`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` manualmente.
- Sin evidencia de correccion: ninguna puerta de calidad (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene resultados registrados en Strix Halo.
- Tool calling, razonamiento y muestreo aparecen como "no determinado"; no asumir su funcionamiento en produccion sin validacion previa.
- La entrada de imagen del modelo original no esta soportada por Loom.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas con varios usuarios concurrentes.
- Salida maxima de 4.096 tokens por peticion (valor del preset).
- Solo plataforma AMD/ROCm; no hay soporte para CUDA en esta pila.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; son los heredados del checkpoint base y del fine-tune de estilo, no evaluados aqui.
- Idiomas soportados: no disponibles; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Licencia MIT declarada en este repositorio, pero la licencia del checkpoint base y del modelo Qwen4 subyacente no se detalla en la informacion proporcionada; revisar antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Gryphe_Qwen4-35B-A3B-StyleTune-loom
- Checkpoint GGUF de origen: https://huggingface.co/bartowski/Gryphe_Qwen4-35B-A3B-StyleTune-GGUF
- Proyecto Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
