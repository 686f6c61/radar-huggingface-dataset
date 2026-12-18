# loom-draft/lmstudio-community-gemma-4-E4B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-E4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `lmstudio-community/gemma-4-E4B-it-GGUF`, en concreto la cuantizacion `Q4_K_M`. El autor del paquete es `loom-draft`, que lo produce con la herramienta `loom-port` (sin intervencion de ningun LLM en el proceso). El modelo subyacente es Gemma 4 E4B instruct, aunque esta ficha se centra en el artefacto Loom publicado, no en la model card original de Gemma.

El paquete esta orientado a la ejecucion del modelo en GPUs AMD Strix Halo mediante el runtime `hrx-loom` (repositorio `ROCm/hrx-system`), y expone una API compatible con OpenAI en `/v1/chat/completions`. Es relevante porque demuestra una via alternativa de inferencia en hardware AMD con rendimiento comparable o ligeramente superior a llama.cpp ROCm en decodificacion, aunque con carencias en prefill a contextos largos.

Se trata de una publicacion experimental ("draft runtime"): los programas generados no son servibles por la version publicada de `hrx-loom` 0.3.0 ni por Lemonade sin compilar `loom-serve` desde el commit concreto de `loom-port`. El repositorio ocupa 0.0 GB y no incluye los pesos del modelo, solo los programas Loom y la tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `gemma-4-E4B-it`; no se detalla en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-E4B-it-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura del modelo subyacente (tipo de transformer, atencion, capas, dimensiones) ni sobre el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. El paquete Loom se genera con `loom-port` commit `c78994a957`, compilado contra `ROCm/hrx-system` commit `4804a0259e`, y contiene kernels generados para ejecutar el GGUF sin modificar en GPUs AMD.

La innovacion tecnica destacable del artefacto es el propio runtime Loom: ejecucion de un GGUF Q4_K_M en Strix Halo con backend `amdgpu://`, opcion de espera activa en completions de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No se documenta decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto) ni atencion lineal.

## Capacidades

- Generacion de texto en chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado en la model card del paquete.
- Modo razonamiento / thinking: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la soporta).
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Inferencia local en AMD Strix Halo: el paquete esta disenado para ejecutarse en GPUs AMD Strix Halo mediante `loom-serve`, con backend `amdgpu://` y pool de memoria fijo, lo que permite desplegar un modelo Q4_K_M en hardware AMD sin depender de CUDA.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede integrarse como backend en aplicaciones existentes que ya consumen la API de OpenAI, cambiando solo la URL base.
- Procesamiento de documentos de hasta 40k tokens: el contexto de 40.960 tokens permite tareas de resumen, extraccion o QA sobre documentos largos, aunque el prefill a 32k cae un 30 % respecto a llama.cpp.
- Evaluacion de rendimiento en hardware AMD: el paquete incluye mediciones frente a llama.cpp ROCm b1411 en el mismo runner, util para comparar motores de inferencia en Strix Halo.
- Prototipado de pipelines de agentes: con 4.096 tokens de salida y contexto largo, es adecuado para prototipos de agentes de un solo paso, siempre que no se requiera concurrencia (1 peticion simultanea).
- Experimentacion con el runtime Loom: sirve como caso de prueba para desarrolladores que quieran evaluar `hrx-loom` y `loom-port` en un modelo GGUF real antes de adoptar la herramienta.

## Benchmarks y rendimiento

Mediciones del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` en AMD DevLab Dispatch Strix Halo (limite de 85 W), mismo GGUF y mismos prompts. Margen = (Loom / max(ROCm, Vulkan) - 1) x 100; un margen dentro de +-3 % se considera empate.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 60,7 | +5 % |
| Decode, contexto 2k | 58,5 | +7 % |
| Decode, contexto 32k | 46,3 | +9 % |
| Prefill, documento 1k | 2512,1 | -3 % |
| Prefill, documento 2k | 2600,8 | -3 % |
| Prefill, documento 8k | 2536,2 | -9 % |
| Prefill, documento 16k | 1976,7 | -19 % |
| Prefill, documento 32k | 1421,0 | -30 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: valores medianos de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k, 1 para el resto). Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-17 en runner X2-LA03-S03-D02. Roofline no calculado.

Correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card del paquete.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (probado en AMD DevLab Dispatch Strix Halo, limite de 85 W).
- VRAM estimada: no disponible en la informacion (el paquete no incluye pesos; depende del GGUF Q4_K_M base).
- GPU recomendadas: Strix Halo; no se documentan otras.
- Compatibilidad con GPU consumer: no disponible.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la version publicada 0.3.0 no sirve estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-4-E4B-it-loom`).
- Latencia y throughput: ver tabla de benchmarks (decode 60,7 tok/s en prompt corto; prefill 2512,1 tok/s en documento 1k).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-E4B-it-loom` | no disponible | 40.960 tokens | decode 60,7 tok/s; prefill 2512,1 tok/s (Strix Halo) | MIT | Hugging Face (paquete Loom) |
| `lmstudio-community/gemma-4-E4B-it-GGUF` | no disponible | no disponible | referencia GGUF Q4_K_M | MIT (heredada) | Hugging Face |
| llama.cpp ROCm b1411 con el mismo GGUF | no disponible | 65.536 tokens (segun `-c 65536`) | decode ~57,8 tok/s (inferido del margen +5 %); prefill ~2590 tok/s a 1k | MIT | llama.cpp |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas generados no son servibles por `hrx-loom` 0.3.0 ni por Lemonade; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificacion publicada frente a la referencia de llama.cpp.
- Prefill degradado a contextos largos: -19 % a 16k y -30 % a 32k frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream si los soporta.
- Tool calling, razonamiento, muestreo y multilingue: no determinados.
- Repositorio de 0.0 GB: no incluye los pesos del modelo, solo los programas Loom y la tarjeta; hay que descargar el GGUF base por separado.
- Licencia MIT del paquete; verificar la licencia del modelo base Gemma 4 antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Mediciones realizadas en un unico tipo de hardware (Strix Halo, 85 W); no extrapolables a otras GPUs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-E4B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-E4B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50158252914
