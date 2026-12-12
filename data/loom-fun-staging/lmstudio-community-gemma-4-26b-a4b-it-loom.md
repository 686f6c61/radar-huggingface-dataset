# loom-fun-staging/lmstudio-community-gemma-4-26B-A4B-it-loom

## Resumen

`lmstudio-community-gemma-4-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` mas una tarjeta `model.json`) para el checkpoint GGUF `gemma-4-26B-A4B-it-Q4_K_M.gguf` publicado por `lmstudio-community`. Lo mantiene el usuario `loom-fun-staging` dentro del ecosistema Loom, una pila de inferencia orientada a GPUs AMD que emplea el runtime `loom-serve` sobre ROCm. El modelo subyacente es Gemma 4 26B A4B en version instruct, una arquitectura Mixture-of-Experts con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token.

El interes de este repositorio no esta en el modelo en si (que es un derivado sin modificar del GGUF de `lmstudio-community`), sino en el empaquetado especifico para hardware AMD: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). Incluye presets de memoria, comandos de arranque y decodificacion especulativa mediante DFlash con un modelo borrador separado.

La model card reporta mejoras de rendimiento frente a llama.cpp ROCm y Vulkan en el mismo hardware: hasta +100 % en decodificacion de contexto corto y +80 % en prefill de 1k tokens en Strix Halo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB (los pesos se obtienen via `loom-fetch` desde el checkpoint base). Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4), segun el modelo base |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | ~4B (sufijo A4B) |
| Longitud de contexto | 65 536 tokens en la configuracion de llama.cpp reportada; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa Loom |
| Modelo base | lmstudio-community/gemma-4-26B-A4B-it-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | loom-serve (hrx-loom 0.3.0) sobre ROCm |
| Decodificacion especulativa | DFlash (gemma4-26b-a4b-it-dflash-Q4_K_M.gguf), profundidad 1 en Loom |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B A4B en variante instruct, una arquitectura Mixture-of-Experts con 26B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base; esos datos corresponden a la model card original de Gemma 4 y no se reproducen aqui.

La innovacion tecnica de este repositorio es el empaquetado Loom: presets de memoria (`--pool_backing=fixed` reserva el pool por adelantado), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa con DFlash usando un modelo borrador Q4_K_M separado. La model card reporta una tasa de aceptacion del 77 % de tokens redactados por el borrador en Strix Halo. El paquete incluye dos presets distintos (`chat` para Strix Halo y `chat-r9700` para R9700) que ajustan el reparto de memoria a cada GPU.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruct.
- Modo de razonamiento opcional, desactivable con `chat_template_kwargs.enable_thinking: false` (etiquetas think en la plantilla).
- Razonamiento y matematicas: capacidades heredadas del modelo base Gemma 4; no se detallan en la informacion disponible.
- Generacion de codigo: no confirmado en la informacion proporcionada.
- Tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.
- Servidor compatible con la API OpenAI (`/v1/chat/completions`) a traves de `loom-serve` en `127.0.0.1:8080`.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: el preset `chat` permite servir Gemma 4 26B A4B en un Ryzen AI Max+ 395 con decodificacion de 68,3 tok/s en contexto corto, adecuado para asistentes interactivos en escritorio sin GPU dedicada.
- Inferencia en Radeon AI PRO R9700: el preset `chat-r9700` esta ajustado a los 32 GB de la tarjeta, lo que permite servir el modelo cuantizado en un unico acelerador para tareas de generacion en servidor de un solo nodo.
- Procesamiento de documentos largos: con 65 536 tokens de contexto configurados y un prefill de 2211,9 tok/s en documentos de 1k tokens (1663,5 tok/s en 32k), es viable resumir o extraer informacion de contratos, informes o transcripciones extensas.
- Chat multi-turno con API compatible OpenAI: al exponer `/v1/chat/completions`, se puede integrar en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de cliente.
- Razonamiento con thinking mode controlable: util para tareas que requieren cadena de razonamiento (analisis, planificacion) y para desactivarlo cuando prima la latencia en respuestas simples.
- Evaluacion comparativa de motores de inferencia en AMD: el paquete incluye metodologia y cifras frente a llama.cpp ROCm y Vulkan, lo que lo hace util como referencia reproducible en pruebas de rendimiento sobre gfx1151 y gfx1201.
- Servicio con multiples peticiones concurrentes: con 4 streams el agregado alcanza 161,5 tok/s en Strix Halo, adecuado para pequenos equipos o demos con carga moderada.

## Benchmarks y rendimiento

Rendimiento reportado en la model card para Strix Halo (gfx1151), mediana de 3 sesiones, mismo GGUF y mismos prompts:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 34,2 | 68,3 | +100 % | 101,1 | 68 % | 21,7 |
| Decode tok/s, contexto 2k | 32,7 | 56,0 | +71 % | 90,2 | 62 % | 20,4 |
| Decode tok/s, contexto 32k | 25,8 | 50,5 | +96 % | 65,9 | 77 % | 19,5 |
| Prefill tok/s, documento 1k | 1231,8 | 2211,9 | +80 % | 6786,5 | 33 % | 971,0 |
| Prefill tok/s, documento 2k | 1305,0 | 2278,8 | +75 % | 6497,8 | 35 % | 1071,3 |
| Prefill tok/s, documento 8k | 1278,4 | 2196,2 | +72 % | 6048,0 | 36 % | 1075,5 |
| Prefill tok/s, documento 16k | 1143,5 | 1989,3 | +74 % | 5546,1 | 36 % | 978,7 |
| Prefill tok/s, documento 32k | 917,0 | 1663,5 | +81 % | 4756,7 | 35 % | 810,1 |
| 4 streams, decode agregado tok/s | 133,5 | 161,5 | +21 % | 325,4 | 50 % | 126,9 |
| Decodificacion especulativa, tokens aceptados | — | 77 % | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 26B, lo que tipicamente requiere del orden de 15-17 GB solo para pesos, mas overhead de contexto KV y pool de memoria. El preset R9700 asume 32 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPUs NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete Loom, que esta construido sobre ROCm; para esas GPUs habria que usar el GGUF base con otro runtime.
- Cabe en GPU de consumo: si, en el caso de Strix Halo como APU; en GPU dedicada de consumo AMD no se confirma soporte.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (via `pipx install`); alternativas para el mismo GGUF son llama.cpp ROCm y llama.cpp Vulkan, ambas medidas en la model card.
- Latencia y throughput: 68,3 tok/s de decode en contexto corto y 2211,9 tok/s de prefill en Strix Halo con Loom; 161,5 tok/s agregados con 4 streams. En R9700 no se publican cifras de rendimiento en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it (este paquete Loom) | 26B | ~4B | 65 536 (config. reportada) | MIT | GGUF via Loom, AMD ROCm |
| lmstudio-community/gemma-4-26B-A4B-it-GGUF (base) | 26B | ~4B | no disponible | MIT | GGUF generico |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables (por ejemplo, otros MoE de ~25B o modelos densos de ~7-8B) con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Repositorio de staging con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por terceros.
- El paquete depende de `hrx-loom==0.3.0` y de hardware AMD especifico (gfx1151, gfx1201); no es portable a NVIDIA ni a otras GPUs AMD sin adaptacion.
- Las cifras de rendimiento comparan sesiones distintas (llama.cpp medido el 2026-11-13, Loom el 2026-12-01) y runners que difieren entre sesiones; el propio autor indica que la variabilidad del mismo runner es de +-3 %.
- La decodificacion especulativa requiere cargar un segundo modelo (DFlash Q4_K_M), lo que incrementa el consumo de memoria.
- No se detallan sesgos conocidos, tasas de alucinacion ni comportamiento multilingue del modelo base en la informacion disponible; conviene consultar la model card original de Gemma 4.
- Licencia MIT declarada en este repositorio; deben verificarse los terminos del modelo base Gemma 4 para uso comercial, ya que el empaquetado no sustituye la licencia del checkpoint original.
- El contexto de 65 536 tokens aparece como configuracion de llama.cpp en la metodologia, no necesariamente como limite nativo del modelo.
- La fecha de creacion (2026-12-01) y el tamano de repo de 0,0 GB indican que los pesos no estan alojados en este repositorio y se obtienen via `loom-fetch`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/lmstudio-community-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-26B-A4B-it-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/gemma-4-26B-A4B-it-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Run de referencia llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300361
- Run de referencia Loom: https://github.com/loom-fun/loom-skills/actions/runs/46562189409
