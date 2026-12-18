# loom-draft/MaziyarPanahi-Qwen3-32B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-32B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-32B-GGUF`, en concreto la cuantizacion `Qwen3-32B.Q4_K_M.gguf`. No es un modelo entrenado por `loom-draft`, sino una adaptacion de runtime: los pesos son los de Qwen3-32B (32.000 millones de parametros, familia Qwen3 de Alibaba) y lo que anade el repositorio es la compilacion de kernels y el preset de ejecucion para GPU AMD via ROCm/HRX (`strix-halo`).

El objetivo del paquete es servir Qwen3-32B en hardware AMD Strix Halo (APU con memoria unificada) mediante el stack Loom, una alternativa a llama.cpp ROCm. La model card reporta mejoras de prefill de entre +8 % y +41 % frente a llama.cpp ROCm en documentos de 1k a 32k tokens, con un decode practicamente empatado en contexto corto (11,2 tok/s) y una penalizacion del -19 % a 32k de contexto.

Es relevante ahora porque demuestra la viabilidad de servir modelos de 32B en cuantizacion Q4_K_M sobre APUs AMD con memoria unificada, un nicho donde las opciones de inferencia local son escasas. El repositorio esta marcado explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-32B, modelo base); empaquetado como programas Loom |
| Parametros totales | 32.000 millones (heredados del modelo base Qwen3-32B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-32B.Q4_K_M.gguf`) empaquetado como `.loom` + `model.json` |
| Tamano del repo | 0,0 GB reportado en Hugging Face (los pesos se referencian desde el repo base) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-compatible `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer decoder-only denso de 32.000 millones de parametros desarrollado por Alibaba. El paquete Loom no modifica los pesos: toma el GGUF `Qwen3-32B.Q4_K_M.gguf` de `MaziyarPanahi/Qwen3-32B-GGUF` y genera, mediante la herramienta `loom-port` (commit `c78994a957`), un conjunto de programas `.loom` y una tarjeta `model.json` que describen el grafo de ejecucion y el preset de memoria.

La generacion se hizo "the generator alone, no LLM in the loop", es decir, sin asistencia de un modelo generativo en el proceso de portado. El runtime objetivo es `hrx-system` (repositorio `ROCm/hrx-system`, revision `4804a0259e`) con backports propios de `loom-port`. El paquete esta ajustado a `strix-halo`, la APU de AMD con memoria unificada, y usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO). Tampoco se documenta decodificacion especulativa: la model card indica explicitamente que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo, y que las mediciones se hicieron sin drafting.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API OpenAI-compatible (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, util para documentos largos y conversaciones extensas.
- Capacidad de razonamiento y modo thinking: la model card marca "not determined" para reasoning/thinking, por lo que no hay confirmacion de que las etiquetas think funcionen en este runtime.
- Tool calling / function calling: marcado como "not determined" en la model card; no hay evidencia de que este soportado en este paquete.
- Capacidades de agente y razonamiento multi-paso: no verificadas en este runtime.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base Qwen3-32B, pero sin confirmacion en el paquete).
- Vision y audio: no aplicables segun la model card (`—`).
- Muestreo (sampling): marcado como "not determined".
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el caso principal del paquete. Permite ejecutar un modelo de 32B en cuantizacion Q4_K_M sobre memoria unificada sin GPU dedicada, usando `loom-fetch` y `loom-serve` con `--device=amdgpu://`.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 212,5 tok/s a 32k (un +8 % frente a llama.cpp), es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Evaluacion comparativa de runtimes de inferencia: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, tal como documenta la model card.
- Desarrollo de kernels y portado de modelos: el repositorio incluye programas `.loom` generados por `loom-port`, utiles para validar la cadena de herramientas de Loom sobre un modelo denso de 32B.
- Asistente conversacional de un solo usuario: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en escenarios de escritorio o estacion de trabajo individual, no en servicios multiusuario.
- Chat de codigo y matematicas en local: Qwen3-32B es un modelo generalista fuerte en codigo y matematicas; en este paquete se puede usar para asistencia de programacion en local, siempre que se acepte la latencia de decode de ~11 tok/s en contexto corto.
- Integracion via API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes y frameworks que esperan la API de OpenAI, sin adaptadores adicionales.

## Benchmarks y rendimiento

La model card incluye una comparativa de rendimiento frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y las mismas prompts. Los valores son medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,2 | +0 % |
| Decode tok/s, contexto de 2k | 10,6 | -3 % |
| Decode tok/s, contexto de 32k | 6,4 | -19 % |
| Prefill tok/s, documento de 1k | 390,4 | +30 % |
| Prefill tok/s, documento de 2k | 421,5 | +41 % |
| Prefill tok/s, documento de 8k | 366,9 | +34 % |
| Prefill tok/s, documento de 16k | 299,4 | +23 % |
| Prefill tok/s, documento de 32k | 212,5 | +8 % |
| 4 streams, decode agregado | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplicable | — |

Notas de metodologia: Loom se sirve con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1`. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. Las mediciones son del 17 de diciembre de 2026 en un runner AMD Strix Halo (X2-LA03-S04-D04). No se calcularon techos de roofline. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: no se indica una cifra explicita en la model card. Con 32.000 millones de parametros en Q4_K_M (aproximadamente 4,5-5 bits por peso), el peso del modelo ronda los 18-20 GB, mas overhead de contexto y pool de memoria; en Strix Halo se usa la memoria unificada de la APU.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), con ROCm/HRX. El paquete esta etiquetado como `strix-halo`.
- GPU consumer: no hay datos para RTX 4090 ni otras GPU NVIDIA; el paquete esta compilado para el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-32B-loom`), aunque la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.
- Latencia y throughput: decode de 11,2 tok/s en contexto corto, 10,6 tok/s a 2k y 6,4 tok/s a 32k; prefill de 390,4 a 421,5 tok/s en documentos de 1k-2k, bajando a 212,5 tok/s a 32k. Medido a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea en el preset publicado; no hay datos de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Qwen3-32B-loom | 32B (Q4_K_M) | 40.960 tokens | Loom (`.loom` + GGUF) | MIT | Hugging Face, 56 descargas, 0 likes |
| MaziyarPanahi/Qwen3-32B-GGUF | 32B (varias cuantizaciones) | no disponible | GGUF (llama.cpp, Ollama, etc.) | MIT (heredada) | Hugging Face, modelo base |
| Qwen/Qwen3-32B (original) | 32B | no disponible en esta busqueda | safetensors / transformers | no disponible en esta busqueda | Hugging Face |

La diferencia clave frente al GGUF base es el runtime: el paquete Loom anade kernels compilados y un preset para Strix Halo, con mejor prefill que llama.cpp ROCm pero peor decode en contexto largo. Frente al modelo original en transformers, el paquete Loom esta orientado a inferencia local en APU AMD, no a servidores con GPU dedicada.

## Limitaciones y advertencias

- Runtime en estado draft: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. No es apto para produccion sin ese paso.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card. No hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Tool calling y reasoning sin determinar: la model card marca ambos como "not determined"; no se debe asumir soporte de function calling ni de modo thinking.
- Concurrencia de 1 peticion: el preset limita a una peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Contexto efectivo: aunque el limite es de 40.960 tokens, el decode cae a 6,4 tok/s a 32k de contexto (-19 % frente a llama.cpp), lo que penaliza el uso interactivo con contextos muy largos.
- Licencia MIT: permisiva para uso comercial, pero el modelo base Qwen3-32B tiene sus propios terminos; conviene revisar la licencia del modelo original antes de uso comercial.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; son los inherentes al modelo base Qwen3-32B.
- Idiomas: no se documentan los idiomas soportados en este paquete.
- Repositorio con 0,0 GB y 0 likes: el paquete no incluye los pesos en el repo (se referencian desde el repo base), lo que anade una dependencia externa en el despliegue.
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al stack de inferencia; no aportan informacion tecnica relevante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-32B-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-32B-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50169548990
