# loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-VL-32B-Instruct-GGUF` (concretamente el fichero `Qwen3VL-32B-Instruct-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (commit `40c6eb6cf9`), sin bucle de LLM en el proceso de generacion.

El objetivo no es ofrecer un modelo nuevo, sino un runtime alternativo para hardware AMD (en concreto Strix Halo, gfx1151) que expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Es relevante porque permite ejecutar un modelo de vision-lenguaje de 32B en GPUs integradas AMD dentro del ecosistema ROCm/hrx-system, aunque con limitaciones importantes: el paquete es un borrador de runtime, la entrada de imagen no esta soportada por Loom (aunque el modelo base si la tiene) y las mediciones de rendimiento y correctitud aun no se han vuelto a medir en esta configuracion.

La licencia declarada es MIT, heredada del modelo base, y el contexto por peticion es de 40.960 tokens con una sola peticion concurrente y un maximo de 4.096 tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL-32B-Instruct; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 32B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3VL-32B-Instruct-Q4_K_M.gguf` del repositorio `Qwen/Qwen3-VL-32B-Instruct-GGUF` (revision `e3e1fe0`) y genera, mediante `loom-port`, programas Loom (`.loom`) y un fichero `weights.loom` que `loom-serve` ejecuta sobre ROCm/hrx-system. La arquitectura subyacente es la del modelo Qwen3-VL-32B-Instruct, del que este paquete no aporta detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La innovacion tecnica del paquete es el propio runtime Loom: kernels generados para AMD gfx1151 (Strix Halo), API compatible con OpenAI, y una bateria de puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida con llama.cpp sobre el mismo GGUF. En esta revision todas las puertas figuran como "not yet re-measured", por lo que no hay evidencia registrada de correctitud para esta configuracion.

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion.
- Hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo base si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, etc.): estado "not determined".
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat de texto en hardware AMD Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para desplegar un asistente conversacional local en GPUs integradas AMD Ryzen AI Max+ 395 sin depender de CUDA.
- Prototipado de aplicaciones compatibles con OpenAI: al mantener el esquema de API de OpenAI, se puede apuntar un cliente existente a `http://127.0.0.1:8080/v1/chat/completions` y cambiar de backend sin reescribir el codigo cliente.
- Evaluacion de runtimes alternativos frente a llama.cpp: las puertas de correctitud (`golden`, `compare`, `kl`, `sampling`) permiten comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Documentos largos de hasta 32k tokens: el contexto de 40.960 tokens permite tareas de resumen o preguntas y respuestas sobre documentos extensos, aunque con una sola peticion concurrente.
- Integracion en Lemonade: el paquete se puede instalar con `lemonade pull loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom`, lo que facilita su uso dentro del ecosistema Lemonade.
- Investigacion sobre ejecucion de modelos 32B cuantizados en Q4_K_M en GPUs AMD: util para medir latencia y throughput en gfx1151 una vez se publiquen las mediciones pendientes.
- Generacion de texto en pipelines de una sola peticion: con 4.096 tokens de salida y concurrencia 1, encaja en tareas batch secuenciales mas que en servicios de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correctitud figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 32B, lo que en la practica ronda los 18-20 GB de pesos, pero el paquete no publica una cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- GPU recomendadas: no disponible (el paquete esta orientado a AMD ROCm/hrx-system, no a NVIDIA).
- Cabe en consumer GPU: no disponible; el hardware de referencia es una APU AMD con memoria unificada, no una GPU de escritorio.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput estimados: no disponible; las mediciones frente a llama.cpp no se han vuelto a medir.
- Nota de despliegue: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom | 32B | 40.960 tokens | Loom (.loom) + GGUF Q4_K_M | MIT | Paquete de runtime para AMD Strix Halo; sin imagen; mediciones pendientes |
| Qwen/Qwen3-VL-32B-Instruct-GGUF | 32B | no disponible en la informacion | GGUF | MIT | Modelo base sin modificar; soporta entrada de imagen |
| llama.cpp (referencia de comparacion) | 32B (mismo GGUF) | no disponible | GGUF | MIT | Referencia usada por las puertas de correctitud de Loom |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- La entrada de imagen no esta soportada por Loom, aunque el modelo base Qwen3-VL-32B-Instruct si la tiene; el paquete no puede usarse para tareas de vision.
- Tool calling y muestreo figuran como "not determined": no hay garantia de que funcionen correctamente.
- Todas las puertas de correctitud estan sin volver a medir en Strix Halo; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con carga concurrente.
- Maximo de 4.096 tokens de salida por peticion.
- No se especifican los idiomas soportados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los del modelo base Qwen3-VL-32B-Instruct.
- Licencia MIT, por lo que el uso comercial esta permitido segun los terminos de dicha licencia, pero conviene verificar las condiciones del modelo base y del runtime.
- El paquete tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-15), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-VL-32B-Instruct-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
