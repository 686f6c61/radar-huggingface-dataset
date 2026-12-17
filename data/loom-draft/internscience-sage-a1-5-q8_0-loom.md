# loom-draft/InternScience-Sage-A1.5-Q8_0-loom

## Resumen

InternScience-Sage-A1.5-Q8_0-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `InternScience/Sage-A1.5-Q8_0-GGUF` (fichero `Sage-A1.5-Q8_0.gguf`, revision `1cbe292`). Lo publica el usuario `loom-draft` y su proposito no es definir un modelo nuevo, sino empaquetar el checkpoint original para ejecutarlo en GPUs AMD mediante el runtime Loom (`hrx-loom` / `hrx-system`), orientado especificamente a APUs Strix Halo (gfx1151).

El paquete se genero con `loom-port` (commit `c78994a957`), una herramienta que traduce el GGUF a programas Loom sin intervencion de un LLM en el bucle. El modelo subyacente, Sage-A1.5, es un modelo multimodal (la model card indica que el modelo original admite entrada de imagen) cuantizado en Q8_0; sin embargo, el runtime Loom todavia no soporta entrada de imagen, por lo que en este paquete la capacidad de vision queda deshabilitada.

Su relevancia es acotada y experimental: se trata de un "draft runtime" cuyos programas no pueden servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el commit indicado, y cuyas medidas de rendimiento y gates de correccion aun no se han vuelto a medir en Strix Halo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`, `weights.loom`) |

Otros datos del paquete: `max_tokens` del preset 4.096; concurrencia de 1 peticion simultanea; API compatible con OpenAI (`/v1/chat/completions`); esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`; `loom-skills` y `hrx-loom` desconocidos.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Sage-A1.5 (tipo de transformer, numero de capas, dimensiones, mecanismo de atencion) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card del paquete Loom solo describe el proceso de empaquetado: `loom-port` genera programas `.loom` y `weights.loom` a partir del GGUF sin modificar, junto con `tokenizer.json` y `llm_config.json` extraidos de la configuracion del checkpoint.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom compila el grafo de inferencia a kernels especificos para el dispositivo (en este caso gfx1151, Strix Halo) y expone un servidor HTTP con API estilo OpenAI. El paquete incluye un conjunto de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF, pero en la informacion disponible todos figuran como "not yet re-measured" para Strix Halo, es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de la pila Loom en hardware AMD: el paquete sirve para probar el flujo completo `loom-fetch` + `loom-serve` sobre una APU Strix Halo (gfx1151) con un modelo Q8_0 real, validando que los kernels generados compilan y producen texto coherente antes de adoptar Loom en produccion.
- Servidor local de chat con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede conectarse a clientes compatibles con OpenAI (por ejemplo, interfaces de chat o scripts propios) para prototipos de asistente en una maquina con Ryzen AI Max+ 395.
- Integracion con Lemonade: el flujo documentado (`lemonade pull loom-draft/InternScience-Sage-A1.5-Q8_0-loom`) permite gestionar el paquete desde el gestor de modelos de Lemonade, util para equipos que ya usan ese servidor en estaciones AMD.
- Procesamiento de documentos largos de hasta 40k tokens: con 40.960 tokens de contexto por peticion, el modelo puede recibir documentos extensos (por ejemplo, informes o bases de codigo de tamano medio) en una sola llamada, siempre que se acepte la concurrencia de 1 peticion.
- Banco de pruebas de cuantizacion Q8_0: al derivar de un GGUF Q8_0 sin modificar, el paquete permite comparar la fidelidad numerica de Loom frente a llama.cpp mediante los gates `golden`, `compare` y `kl` una vez que se recompilen y ejecuten las mediciones.
- Desarrollo de kernels y backends ROCm: los ficheros `program/*.loom` y `weights.loom` sirven como material de referencia para desarrolladores que trabajen en `hrx-system` o en el generador `loom-port`, ya que documentan como se traduce un GGUF concreto a programas Loom.
- Reproduccion de entornos de investigacion: con licencia MIT y pesos Q8_0, puede usarse en experimentos academicos de inferencia local en GPU AMD, siempre que se documente que el runtime es un borrador no validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q8_0, pero no se indica el numero de parametros, por lo que no puede calcularse el tamano en memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card. No se mencionan otras GPU compatibles.
- GPU consumer: no hay datos que confirmen compatibilidad con GPUs NVIDIA o AMD de escritorio; el paquete esta orientado a `amdgpu://` en Strix Halo.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como gestor. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete Loom; el GGUF base podria usarse con llama.cpp, pero no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles. La model card menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`, pero no publica cifras.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (mismo tamano o misma tarea), ni parametros del modelo base Sage-A1.5 que permitan establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo; no hay prueba registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no se han vuelto a medir latencia ni throughput frente a llama.cpp en gfx1151.
- Vision deshabilitada: aunque el modelo original admite entrada de imagen, Loom no la soporta en este paquete.
- Tool calling, razonamiento y muestreo sin determinar: el estado de estas funciones es "not determined", por lo que no deben asumirse en produccion.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Salida maxima de 4.096 tokens por peticion, lo que limita respuestas largas aunque el contexto de entrada sea de 40.960 tokens.
- Idiomas no documentados: no puede garantizarse un buen rendimiento en castellano ni en otros idiomas.
- Sesgos y alucinaciones: no hay informacion sobre sesgos conocidos ni sobre tasas de alucinacion del modelo base.
- Licencia MIT: permite uso comercial, pero al derivar de un GGUF de terceros conviene verificar las condiciones del checkpoint `InternScience/Sage-A1.5-Q8_0-GGUF` y de sus dependencias.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/InternScience-Sage-A1.5-Q8_0-loom
- Checkpoint base: https://huggingface.co/InternScience/Sage-A1.5-Q8_0-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port citado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a Loom (marca de ropa), no al runtime Loom para AMD; no se han utilizado como fuente.
