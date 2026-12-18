# loom-draft/unsloth-Qwen3.5-4B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-4B-MTP-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-4B-UD-Q4_K_XL.gguf` publicado por unsloth, que a su vez deriva del modelo Qwen3.5-4B-MTP. No es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce los pesos GGUF a programas Loom ejecutables sobre ROCm/hrx-system, orientados a GPUs AMD (en concreto Strix Halo, gfx1151).

El objetivo es servir el modelo con `loom-serve` o Lemonade mediante una API compatible con OpenAI (`/v1/chat/completions`), con un preset de 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. La generacion se hizo con `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle, a partir del checkpoint fijado en `86835bf`.

Es relevante ahora porque demuestra un flujo de portabilidad de GGUF a un runtime alternativo para hardware AMD, aunque el propio autor lo marca como *draft runtime*: las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo y las mediciones de rendimiento y correctitud estan pendientes de re-medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3.5-4B-MTP; el paquete Loom no la detalla) |
| Parametros totales | 4B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no incluye informacion sobre la arquitectura interna del modelo base ni sobre su entrenamiento: no se documentan numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. El checkpoint de origen es `Qwen3.5-4B-UD-Q4_K_XL.gguf` de unsloth, cuantizado en Q4_K_XL, y el sufijo MTP del nombre sugiere soporte de multi-token prediction, aunque la model card no lo confirma ni lo describe.

La innovacion tecnica del artefacto es el propio flujo de portabilidad: `loom-port` genera programas `.loom` y un `model.json` a partir del GGUF sin modificar el checkpoint, con verificacion de sha256 mediante `loom-fetch`. El runtime se construye contra ROCm/hrx-system (`4804a0259e`) con backports propios, y el despliegue admite dos ajustes relevantes: `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo de *reasoning effort* figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado.
- Capacidades multilingues: no disponible.
- Concurrencia limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone una API compatible con OpenAI, por lo que cualquier cliente que hable ese protocolo puede conectarse sin adaptadores.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion se pueden resumir o analizar contratos, informes o transcripciones completas en una sola llamada, siempre que la salida no supere los 4.096 tokens.
- Prototipado de aplicaciones de IA en hardware AMD: util para desarrolladores que quieran validar un modelo de 4B en cuantizacion Q4_K_XL sobre ROCm sin depender de CUDA.
- Evaluacion de la cadena de portabilidad Loom: el paquete incluye `REPORT.md`, `info.json` y un conjunto de gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que permiten reproducir y auditar el comportamiento frente a llama.cpp.
- Generacion de codigo y tareas de razonamiento en local: al ser un modelo de 4B cuantizado en Q4, el consumo de memoria es bajo y cabe en equipos de escritorio, aunque el soporte de tool calling y thinking esta sin determinar en este paquete.
- Servicio de inferencia de un solo usuario: con concurrencia de 1 peticion, encaja en escenarios de uso personal o de estacion de trabajo, no en servidores multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todos los gates de correctitud figuran como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de fidelidad numerica frente a llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 4B en Q4_K_XL ocupa del orden de 2-3 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD distintas de gfx1151.
- Opciones de despliegue: `loom-serve` (hrx-loom), Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-4B-MTP-loom`) y `loom-fetch` para descargar el paquete.
- Aviso de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de re-medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-4B-MTP-loom` | 4B | 40.960 tokens | Loom (`.loom`) desde GGUF Q4_K_XL | MIT | Runtime draft para AMD Strix Halo; gates sin re-medir |
| `unsloth/Qwen3.5-4B-MTP-GGUF` | 4B | no disponible en la informacion | GGUF | MIT (heredada) | Checkpoint de origen, sin empaquetado Loom |
| Qwen3.5-4B (modelo upstream) | 4B | no disponible en la informacion | safetensors / GGUF | no disponible en la informacion | Modelo original; el paquete Loom no soporta su entrada de imagen |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven el paquete; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Correctitud sin verificar: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con llama.cpp.
- Rendimiento sin medir en Strix Halo (gfx1151).
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el estado draft del runtime y la ausencia de verificacion de correctitud desaconsejan su uso en produccion sin validacion previa.
- El tamano del repo figura como 0.0 GB en los metadatos de Hugging Face, lo que puede indicar que los pesos se descargan por otra via o que los metadatos no reflejan el contenido real.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-4B-MTP-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-4B-MTP-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
