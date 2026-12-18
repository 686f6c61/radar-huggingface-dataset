# loom-draft/unsloth-Qwen3-4B-loom

## Resumen

`loom-draft/unsloth-Qwen3-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3-4B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3-4B-GGUF`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), orientada al runtime `hrx-loom` de ROCm sobre GPUs AMD.

El modelo subyacente es Qwen3-4B en cuantizacion dinámica UD-Q4_K_XL, con una ventana declarada de 40.960 tokens por peticion, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida segun el preset. Su interes ahora es que permite ejecutar un modelo de 4B en GPUs AMD integradas tipo Strix Halo (gfx1151) mediante un runtime alternativo a llama.cpp, aunque el propio autor advierte de que es un runtime en estado de borrador.

Se trata de un artefacto experimental: el repo pesa 0.0 GB, no tiene descargas relevantes ni likes, y la model card indica explicitamente que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir. No es un finetune nuevo, sino un reempaquetado del GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), segun el checkpoint base Qwen3-4B |
| Parametros totales | 4B (segun nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la card) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-4B-UD-Q4_K_XL.gguf`) empaquetado como programas Loom (`program/*.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parametros de la familia Qwen3. Este repositorio no aporta entrenamiento propio: es un paquete generado por `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (revision `4804a0259e`) que compila los programas `.loom` a partir del GGUF cuantizado `Qwen3-4B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-4B-GGUF` (revision `22c9fc8`).

La innovacion tecnica no esta en el modelo sino en el runtime: Loom genera kernels especificos para la GPU destino y expone un servidor compatible con la API OpenAI (`/v1/chat/completions`). El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, `info.json` con mediciones y evidencias de gates, y `REPORT.md` con la metodologia. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) existen pero aparecen como "not yet re-measured".

## Capacidades

- Generacion de texto en chat multi-turno mediante API estilo OpenAI.
- Contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la card.
- Razonamiento / thinking: estado "not determined" en la card.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente de chat local en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que un cliente compatible con OpenAI puede conectarse sin cambios de codigo.
- Prototipado de aplicaciones sobre ROCm: util para desarrolladores que quieren validar el runtime `hrx-loom` frente a llama.cpp con un modelo de 4B y cuantizacion Q4_K_XL como referencia.
- Procesamiento de documentos largos de hasta ~40k tokens: la ventana declarada permite resumir o extraer informacion de contratos, informes o transcripciones en una sola peticion.
- Evaluacion comparativa de runtimes: el repo incluye `REPORT.md` y gates de correccion pensados para contrastar tokens y log-probs frente a llama.cpp.
- Generacion de codigo asistida en local: un modelo Qwen3-4B es adecuado para autocompletado y explicacion de fragmentos en entornos sin acceso a la nube, siempre que se asuma el estado experimental del runtime.
- Integracion en pipelines de CI para pruebas de inferencia: el servidor local con concurrencia 1 y salida limitada a 4.096 tokens encaja en tareas de validacion deterministas con `temperature=0`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento en Strix Halo (gfx1151) "aun no se han vuelto a medir" y que ninguna puerta de correccion tiene evidencia registrada.

## Requisitos de hardware

- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend ROCm via `hrx-loom`.
- VRAM estimada: no disponible en la informacion (un GGUF Q4_K_XL de 4B suele situarse en torno a 2,5-3 GB de pesos, pero la card no lo indica).
- GPU recomendadas: no disponible; el paquete esta orientado a GPUs AMD con ROCm y no menciona NVIDIA.
- GPU consumer: no confirmado; el runtime depende de `hrx-loom` y de la generacion de kernels para el dispositivo destino.
- Despliegue: `lemonade pull loom-draft/unsloth-Qwen3-4B-loom`, o `loom-fetch` + `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`. Requiere build de `loom-serve` desde el commit `c78994a957` de `loom-port` porque `hrx-loom 0.3.0` publicado y Lemonade aun no sirven estos programas.
- Latencia y throughput: no disponibles; la card indica que no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-4B-loom | 4B | 40.960 | Loom (GGUF Q4_K_XL) | MIT | Borrador, sin mediciones |
| unsloth/Qwen3-4B-GGUF | 4B | no disponible en la info | GGUF | MIT (heredada) | Checkpoint fuente, ampliamente usado |
| Qwen3-4B original | 4B | no disponible en la info | safetensors | MIT (heredada) | Modelo base oficial |

La comparativa se limita al mismo checkpoint en distintos empaquetados; no hay datos de rendimiento del paquete Loom frente al GGUF original ni frente a llama.cpp.

## Limitaciones y advertencias

- Runtime en estado de borrador: la propia card advierte de que `hrx-loom 0.3.0` publicado y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde un commit concreto.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) figuran como "not yet re-measured".
- Sin mediciones de rendimiento en Strix Halo.
- Tool calling, thinking y muestreo sin determinar.
- Concurrencia limitada a 1 peticion simultanea.
- Salida limitada a 4.096 tokens por defecto.
- Riesgo de alucinacion: no evaluado en este paquete; depende del modelo Qwen3-4B subyacente.
- Sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en la card; el uso comercial esta permitido por la licencia, pero el estado experimental del runtime desaconseja produccion.
- El repositorio tiene tamano 0.0 GB y no incluye mediciones propias; la informacion de rendimiento debe obtenerse ejecutando los gates.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-4B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
