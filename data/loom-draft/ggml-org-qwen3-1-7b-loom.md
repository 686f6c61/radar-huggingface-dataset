# loom-draft/ggml-org-Qwen3-1.7B-loom

## Resumen

`loom-draft/ggml-org-Qwen3-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen3-1.7B-GGUF`, en su cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y esta pensado para ejecutar Qwen3-1.7B sobre GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070) mediante el runtime Loom de ROCm/hrx-system.

No es un modelo nuevo ni un fine-tuning: es un artefacto de empaquetado y compilacion especifica para hardware AMD, generado con la herramienta `loom-port` (sin LLM en el bucle). Su relevancia radica en que ofrece una alternativa de inferencia al backend llama.cpp ROCm en GPUs AMD de consumo, con mediciones publicadas de throughput en Strix Halo.

El estado del artefacto es de borrador: los programas provienen de una revision concreta de `loom-port` (`85a695125d`) construida contra `hrx-system` `cffb8e5e85`, y ni la version publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde esa misma revision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B del checkpoint base `ggml-org/Qwen3-1.7B-GGUF`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de llama.cpp usada en el benchmark emplea `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-1.7B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Runtime | Loom / `hrx-loom` (ROCm/hrx-system), servido con `loom-serve` |
| API | Endpoint compatible con `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros publicado por el equipo Qwen (Alibaba) y redistribuido en GGUF por `ggml-org`. La informacion proporcionada no incluye detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen3-1.7B, no reproducida aqui.

El valor tecnico anadido de este repositorio es el empaquetado para Loom: `loom-port` compila el checkpoint GGUF en programas `.loom` especificos para las arquitecturas AMD gfx1151 y gfx1201, con presets de memoria (pool fijo o elastico, slabs de estado y pesos) y opciones de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`). El benchmark compara Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismas prompts y mismo runner, sin barrido de ajuste en ninguno de los dos motores.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y codigo: heredados de Qwen3-1.7B, aunque la model card de este paquete no detalla capacidades especificas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.
- Decodificacion especulativa: no aplica en este paquete; el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.
- Servicio multi-stream: soportado por el runtime (se midio un escenario de 4 streams, aunque el dato agregado no se registro).

## Casos de uso

- Inferencia local en Strix Halo: ejecutar Qwen3-1.7B cuantizado en Q4_K_M sobre un Ryzen AI Max+ 395 con `loom-serve`, aprovechando el preset de memoria fija (`--pool_backing=fixed`) para evitar crecimiento elastico durante el servicio.
- Sustitucion de llama.cpp en GPUs AMD de consumo: el paquete reporta entre un 3 % y un 16 % mas de rendimiento que el mejor backend llama.cpp medido en Strix Halo, por lo que es candidato para pipelines que ya usan llama.cpp ROCm y quieren probar un runtime alternativo sin cambiar el GGUF.
- Servicio de chat ligero con API OpenAI-compatible: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, lo que permite integrarlo en clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de prompts largos en local: con 5609,4 tok/s de prefill en documentos de 1k y 5976,4 tok/s en 2k, el modelo es adecuado para tareas de resumen o extraccion sobre documentos de varios miles de tokens en una maquina de escritorio.
- Evaluacion de la cadena de herramientas Loom: el repositorio sirve como caso de prueba reproducible para desarrolladores que quieran validar `loom-port`, `loom-fetch` y `loom-serve` sobre gfx1151 o gfx1201 antes de adoptar el runtime.
- Despliegue en Radeon RX 9070 XT / RX 9070 (16 GB): el preset `chat-16gb` con `--memory_bytes=15000000000` esta pensado para GPUs discretas de 16 GB, util para estaciones de trabajo con grafica AMD y sin acelerador dedicado de datacenter.
- Banco de pruebas de rendimiento en AMD DevLab: las mediciones publicadas (mediana de 6 sesiones, runner X2-LA03-S01-D02) permiten reproducir comparativas Loom frente a llama.cpp en condiciones controladas.

## Benchmarks y rendimiento

Mediciones en AMD Strix Halo (gfx1151), runner AMD DevLab Dispatch X2-LA03-S01-D02, limite de potencia de 85 W, Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismas prompts. Valores en tokens por segundo; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 152,7 | +3 % |
| Decode, contexto de 2k | 133,5 | +7 % |
| Decode, contexto de 32k | No medido | No medido |
| Prefill, documento de 1k | 5609,4 | +9 % |
| Prefill, documento de 2k | 5976,4 | +16 % |
| Prefill, documento de 8k | No medido | No medido |
| Prefill, documento de 16k | No medido | No medido |
| Prefill, documento de 32k | No medido | No medido |
| 4 streams, decode agregado | No registrado | No registrado |
| Decodificacion especulativa (tokens aceptados) | No aplica | No aplica |

Notas de metodologia: la mediana de 6 sesiones por fila (4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp ROCm `-ngl 99 -cram 0 -c 65536 -np 1`; medido el 2026-12-20 con `loom-serve` de `loom-port 85a695125d` sobre `hrx-system cffb8e5`; el roofline no se calculo. En Radeon gfx1201 de 16 GB el paquete sirve, pero el rendimiento no se ha medido todavia.

## Requisitos de hardware

- VRAM: el preset `chat-16gb` fija un presupuesto de servicio de 15.000.000.000 bytes (unos 15 GB) con `--memory_bytes`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`; el preset de Strix Halo usa `--pool_backing=fixed` sin presupuesto numerico explicito en la documentacion.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en las dos familias AMD citadas; no hay soporte documentado para NVIDIA ni para otras arquitecturas AMD en esta informacion.
- Opciones de despliegue: `hrx-loom` 0.3.0 con `loom-fetch` y `loom-serve`; Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3-1.7B-loom`) como via de instalacion, aunque la propia model card advierte de que la version publicada no puede servir estos programas todavia.
- Compilacion manual: para usar los programas es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput estimado: 152,7 tok/s de decode en prompt corto y 133,5 tok/s con contexto de 2k en Strix Halo a 85 W; prefill de 5609,4 a 5976,4 tok/s para documentos de 1k y 2k.
- Latencia: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/ggml-org-Qwen3-1.7B-loom (este) | 1,7B | No disponible | 152,7 tok/s decode corto, 133,5 tok/s decode 2k, 5609,4-5976,4 tok/s prefill en Strix Halo | MIT | Hugging Face, 85 descargas, 0 likes |
| ggml-org/Qwen3-1.7B-GGUF | 1,7B | No disponible | Base del empaquetado; mismo GGUF Q4_K_M | MIT (segun el repo de este paquete) | Hugging Face |
| llama.cpp ROCm (`llamacpp-rocm/b1412`) sirviendo el mismo GGUF | 1,7B | Configurado a 65536 en el benchmark | 3-16 % por debajo de Loom en las filas medidas | No aplica (runtime) | Publico |

No se dispone de comparativas frente a otros modelos de 1,7B (por ejemplo, alternativas de la familia Qwen o de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port 85a695125d` y no los sirven `hrx-loom` 0.3.0 ni Lemonade en su version publicada; es necesario compilar `loom-serve` desde ese commit.
- Cobertura de hardware muy limitada: solo Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte documentado para NVIDIA, Intel ni otras GPUs AMD.
- Rendimiento en gfx1201 sin medir: la model card indica explicitamente que el paquete sirve en RX 9070 XT y RX 9070 pero que el rendimiento no se ha medido todavia.
- Filas de benchmark incompletas: no hay datos de decode a 32k, prefill a 8k/16k/32k ni del agregado de 4 streams; el roofline no se calculo.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Idiomas no declarados: el campo de idiomas del repositorio esta vacio, por lo que no se puede confirmar cobertura multilingue desde este paquete.
- Repositorio practicamente vacio en metadatos: 0.0 GB de tamano reportado y 0 likes, con solo 85 descargas; no hay senales de validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los heredados de Qwen3-1.7B, cuya model card no se incluye aqui.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint base `ggml-org/Qwen3-1.7B-GGUF` y de Qwen3-1.7B antes de desplegar en produccion.
- Los resultados de busqueda web recuperados corresponden a productos no relacionados (Loom de grabacion de video y la marca textil Loom), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-1.7B-loom
- Checkpoint GGUF base: https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50558923945
