# loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF` en su variante `Q4_K_M`. Lo publica el autor `loom-draft` y se ha generado con la herramienta `loom-port`, sin ningun LLM en el bucle de generacion, a partir del repositorio `ROCm/hrx-system`.

El paquete no es un modelo nuevo: es una reempaquetado de un destilado de DeepSeek-R1 sobre la base Qwen-7B, orientado a ejecutarse en GPUs AMD mediante el runtime Loom (hrx-loom) sobre hardware Strix Halo (gfx1151). Su relevancia es de nicho: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en el ecosistema Loom/ROCm sin pasar por llama.cpp.

Es un draft runtime: los programas se generaron contra una revision concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, por lo que hay que compilar `loom-serve` desde el mismo commit de `loom-port`. El paquete tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilado de DeepSeek-R1 sobre base Qwen-7B); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 7B (indicado en el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

Otros parametros operativos declarados en la model card: maximo de tokens de salida 4.096 (preset `max_tokens`), concurrencia de 1 peticion simultanea, API estilo OpenAI en `/v1/chat/completions`.

## Arquitectura y entrenamiento

El paquete envuelve el checkpoint `DeepSeek-R1-Distill-Qwen-7B-Q4_K_M.gguf` de `unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF` (revision `097680e`), que a su vez es un destilado de DeepSeek-R1 sobre Qwen-7B. La model card no aporta detalles del entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles en la informacion proporcionada.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y un `weights.loom` a partir del GGUF, junto con `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El runtime `loom-serve` expone una API compatible con OpenAI. La model card indica que las funciones de tool calling, reasoning/thinking, reasoning effort, speculative decoding, imagen y audio no aplican a este paquete.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion.
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable segun la model card.
- Reasoning / thinking: no aplicable segun la model card.
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado indeterminado ("not determined").
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete esta pensado para servir el destilado Q4_K_M con `loom-serve` sobre `amdgpu://` (gfx1151), exponiendo `/v1/chat/completions` para integrarse con clientes compatibles con OpenAI.
- Prototipado de la pila Loom: util para desarrolladores que quieran probar el runtime Loom y sus programas `.loom` generados por `loom-port` con un modelo de 7B cuantizado en Q4_K_M.
- Evaluacion de correctitud frente a llama.cpp: la model card define gates (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Integracion con Lemonade: el flujo documentado (`lemonade pull loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom`) permite desplegar el paquete desde Lemonade una vez que la version de `hrx-loom` incluya la revision necesaria.
- Analisis de documentos largos de hasta ~40k tokens: el limite de contexto por peticion permite tareas de resumen o extraccion sobre documentos extensos, siempre con una sola peticion concurrente.
- Entorno de investigacion sobre cuantizacion Q4_K_M en ROCm: el paquete incluye `REPORT.md` con el setup, comandos y valores medidos, lo que facilita reproducir experimentos de rendimiento y correctitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Un gate sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint es Q4_K_M de un modelo de 7B, pero la model card no publica cifras de memoria.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a traves del backend `amdgpu://` de `loom-serve`.
- GPU recomendadas: no disponibles; el paquete esta orientado a AMD Strix Halo y no se documentan otras.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada.
- Opciones de despliegue: `loom-serve` (con `hrx-loom` 0.3.0 o compilado desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; la model card no incluye mediciones para este paquete.
- Nota de ejecucion: la model card indica que `completion_spin_ns=4294967295` activa espera activa de completions en GPU (consume CPU mientras hay trabajo en vuelo) y que `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos; la unica referencia es el propio checkpoint base `unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF` y la comparacion cualitativa con llama.cpp que la model card deja pendiente de medir.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y `loom-port` (`c78994a957`); las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit de `loom-port`.
- Correctitud sin evidencia: todos los gates de correctitud aparecen como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento sin medir: no hay mediciones de rendimiento para Strix Halo en este paquete.
- Concurrencia limitada a 1 peticion simultanea.
- Sin tool calling, sin reasoning/thinking, sin reasoning effort, sin decodificacion especulativa, sin imagen y sin audio segun la model card.
- Muestreo no determinado ("not determined").
- Idiomas soportados no disponibles.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del checkpoint base y de las dependencias del runtime.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un destilado de DeepSeek-R1 sobre Qwen-7B, hereda las caracteristicas del modelo base, que no se detallan aqui.
- Paquete con 0 descargas y 0 likes: no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-Distill-Qwen-7B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-7B-GGUF
- Repositorio Loom (hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
