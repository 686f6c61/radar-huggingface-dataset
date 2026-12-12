# loom-fun-staging/ggml-org-Qwen3-4B-loom

## Resumen

El repositorio `loom-fun-staging/ggml-org-Qwen3-4B-loom` no contiene un modelo entrenado por el autor, sino un paquete de despliegue para AMD Loom: un conjunto de programas `.loom` y un fichero `model.json` que permiten servir el checkpoint GGUF sin modificar `ggml-org/Qwen3-4B-GGUF` (concretamente la cuantizacion `Qwen3-4B-Q4_K_M.gguf`) sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete se genera con el flujo `loom-skills` y se distribuye bajo licencia MIT.

El modelo subyacente es Qwen3-4B, un transformer denso de 4 mil millones de parametros desarrollado por el equipo Qwen de Alibaba, con soporte de modo pensamiento opcional (etiquetas think) y una ventana de contexto nativa de 32 768 tokens. Este paquete anade decodificacion especulativa mediante un modelo borrador DFlash (`AtomicChat/Qwen3-4B-DFlash-GGUF`, cuantizado Q8_0) con profundidad 3 en Loom, y ofrece una API compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.

Su relevancia es practica: la model card publica mediciones comparativas frente a llama.cpp ROCm (`llamacpp-rocm/b1374`) y llama.cpp Vulkan (`llamacpp-vulkan/b12211`) sobre el mismo GGUF y el mismo tipo de runner. Loom alcanza 100,9 tok/s de decodificacion en prompt corto (+36 % frente al mejor llama.cpp) y 2924,2 tok/s de prefill con documento de 1k (+35 %), aunque pierde un 19 % en decodificacion con contexto de 32k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); paquete de despliegue para AMD Loom |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens (segun mediciones de la model card: 2k y 32k) |
| Tipos de cuantizacion | Q4_K_M (pesos principales); Q8_0 (modelo borrador DFlash) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-4B-Q4_K_M.gguf) + paquete `.loom` y `model.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de 4 mil millones de parametros con atencion por cabezas agrupadas y soporte de modo pensamiento activable o desactivable por peticion mediante `chat_template_kwargs.enable_thinking`. El paquete de Loom no reentrena ni modifica los pesos: envuelve el GGUF original en un preset de servicio especifico para las GPU AMD objetivo, con opciones de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y asignacion de memoria fija (`--pool_backing=fixed`).

La innovacion tecnica del paquete es la integracion de decodificacion especulativa con el modelo borrador DFlash Q8_0 y profundidad de borrador 3 en Loom, frente a `--spec-draft-n-max 15` en llama.cpp. La model card reporta una tasa de aceptacion del 58 % de los tokens borradorados. Los detalles de composicion del dataset de entrenamiento del modelo base (numero de tokens, mezcla, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat compatible con la API de OpenAI.
- Modo pensamiento opcional (etiquetas think), desactivable por peticion para reducir latencia.
- Procesamiento de contexto largo: la model card mide decodificacion tras 32k tokens y prefill de documentos de hasta 32k.
- Servicio concurrente: soporta multiples streams (la medicion de 4 streams da 264,6 tok/s agregados).
- Decodificacion especulativa con modelo borrador DFlash para acelerar la generacion en un solo stream.
- Compatibilidad con el ecosistema Loom (`loom-fetch`, `loom-serve`) y con el esquema de peticiones `/v1/chat/completions`.
- Capacidades de codigo, matematicas, tool calling o vision: no disponibles en la informacion proporcionada para este paquete.

## Casos de uso

- Servicio local de chat sobre GPU AMD de escritorio o workstation: con `loom-serve` y el preset incluido se levanta un endpoint compatible con OpenAI en el puerto 8080, adecuado para prototipos y asistentes internos en hardware Strix Halo o R9700.
- Procesamiento de documentos largos: el prefill de 1266,8 tok/s con documentos de 32k permite resumir o extraer informacion de contratos, informes o articulos extensos en una sola pasada de contexto.
- Generacion interactiva de baja latencia: los 100,9 tok/s en prompt corto hacen viable la escritura asistida, autocompletado y chat en tiempo real en un solo stream.
- Atencion a clientes automatizada: la ventana de 32k y el modo pensamiento desactivable permiten mantener conversaciones multi-turno con historial largo controlando el coste de generacion.
- Evaluacion comparativa de motores de inferencia: el paquete y sus mediciones sirven como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF.
- Despliegue en entornos con GPU AMD sin CUDA: al estar orientado a gfx1151 y gfx1201, cubre escenarios donde las alternativas basadas en CUDA no son aplicables.
- Servicio multiusuario ligero: con 4 streams y 264,6 tok/s agregados, puede atender varias sesiones concurrentes de un equipo pequeno.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, sobre AMD DevLab Dispatch Strix Halo (gfx1151), mismo GGUF y mismos prompts. Valores en tokens por segundo; margen frente al mejor llama.cpp (ROCm o Vulkan).

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 74,1 | 100,9 | +36 % | 176,6 | 57 % |
| Decode, contexto 2k | 69,2 | 83,1 | +20 % | 169,3 | 49 % |
| Decode, contexto 32k | 35,3 | 28,6 | -19 % | 31,6 | 91 % |
| Prefill, documento 1k | 2160,7 | 2924,2 | +35 % | 5792,5 | 50 % |
| Prefill, documento 2k | 2143,2 | 3006,7 | +40 % | 5575,0 | 54 % |
| Prefill, documento 8k | 1704,9 | 2406,6 | +41 % | 4550,2 | 53 % |
| Prefill, documento 16k | 1296,9 | 1801,3 | +39 % | 3654,5 | 49 % |
| Prefill, documento 32k | 868,0 | 1266,8 | +46 % | 2622,2 | 48 % |
| 4 streams, decode agregado | 211,8 | 264,6 | +21 % | 347,2 | 76 % |
| Decodificacion especulativa, tokens aceptados | — | 58 % | — | n/a | n/a |

Metodologia: mediana de 6 sesiones (4 streams: mediana de 4); llama.cpp medido el 2026-11-13 y Loom el 2026-12-01 en runners del mismo tipo pero jobs distintos; sin barrido de ajuste en ninguno de los dos motores. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5 GB de pesos, a lo que se suma el borrador DFlash Q8_0 y la cache KV para 32k de contexto.
- GPU consumer: el paquete esta pensado para GPUs integradas o de workstation AMD; no se documenta soporte para GPUs consumer NVIDIA ni para ROCm en tarjetas de gama baja.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Throughput: 100,9 tok/s de decodificacion en prompt corto y hasta 3006,7 tok/s de prefill con documento de 2k en Strix Halo; 264,6 tok/s agregados con 4 streams.
- Latencia: no se publican valores de latencia por peticion (time to first token) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B (este paquete, Loom) | 4B denso | 32k | MIT | GGUF + paquete `.loom` para AMD | Decodificacion especulativa DFlash; 100,9 tok/s decode en Strix Halo |
| Qwen3-4B via llama.cpp ROCm | 4B denso | 32k | MIT | GGUF | 74,1 tok/s decode en prompt corto; mismo checkpoint |
| Qwen3-4B via llama.cpp Vulkan | 4B denso | 32k (36 864 configurado) | MIT | GGUF | 42,4 tok/s decode en prompt corto; mismo checkpoint |
| Otros modelos de ~4B comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de comparacion adicionales |

## Limitaciones y advertencias

- El paquete esta ligado a hardware AMD concreto (gfx1151 y gfx1201); no es portable a otras GPU sin adaptacion del preset.
- La decodificacion con contexto de 32k es un 19 % mas lenta que llama.cpp ROCm, por lo que cargas con contextos muy largos pueden no beneficiarse del cambio de motor.
- Las mediciones comparativas se hicieron en jobs distintos y fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01), con runners del mismo tipo pero no identicos; el margen de ruido declarado es de +-3 %.
- La tasa de aceptacion del 58 % en decodificacion especulativa implica que parte del trabajo del borrador se descarta; el beneficio depende del prompt y del dominio.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas especificas en la informacion proporcionada; se heredan los del modelo base Qwen3-4B.
- La licencia MIT del paquete no sustituye a la licencia del checkpoint original; conviene verificar la del modelo base antes de uso comercial.
- Repositorio de staging con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por terceros.
- El paquete requiere la version `hrx-loom==0.3.0`; cambios de version pueden alterar el comportamiento del preset.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/ggml-org-Qwen3-4B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-4B-GGUF
- Modelo borrador DFlash: https://huggingface.co/AtomicChat/Qwen3-4B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Run de medicion de Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46556949098
- Run de medicion de llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300485
