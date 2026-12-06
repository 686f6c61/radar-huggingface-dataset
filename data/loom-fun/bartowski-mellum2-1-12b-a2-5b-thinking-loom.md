# loom-fun/bartowski-Mellum2.1-12B-A2.5B-Thinking-loom

## Resumen

Loom-fun/bartowski-Mellum2.1-12B-A2.5B-Thinking-loom es un paquete de distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Mellum2.1-12B-A2.5B-Thinking-Q4_K_M.gguf` de bartowski. El autor del paquete es loom-fun, y su proposito no es reentrenar ni modificar el modelo, sino empaquetar el GGUF original para su ejecucion en GPUs AMD concretas mediante el runtime `loom-serve` del ecosistema Loom (repositorio ROCm/hrx-system). El modelo subyacente es un Mellum 2.1 de 12B totales con 2,5B parametros activos (arquitectura MoE) y modo de razonamiento explicito ("Thinking"), originalmente publicado por JetBrains segun la referencia del propio ejemplo de peticion de la model card.

La relevancia de este paquete es de infraestructura mas que de modelado: ofrece un artefacto listo para desplegar en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB), con mediciones de rendimiento comparadas frente a llama.cpp ROCm y llama.cpp Vulkan sobre el mismo GGUF. La cuantizacion es Q4_K_M, la licencia declarada es MIT y el paquete se genero con el flujo de trabajo loom-skills.

Conviene subrayar que la model card no documenta la arquitectura interna, los datos de entrenamiento ni los benchmarks academicos del modelo base; toda la informacion tecnica disponible se refiere al empaquetado, al runtime y a las metricas de inferencia medidas en hardware AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo MoE segun el nombre: 12B totales, 2,5B activos) |
| Parametros totales | 12B (segun denominacion del checkpoint) |
| Parametros activos | 2,5B (segun denominacion del checkpoint) |
| Longitud de contexto | no disponible en la model card; las pruebas de rendimiento cubren hasta 32k tokens de contexto |
| Tipos de cuantizacion | Q4_K_M (unico peso incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Mellum2.1-12B-A2.5B-Thinking-Q4_K_M.gguf`) empaquetado como artefacto Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: la model card del paquete Loom no describe el transformer, la composicion del dataset, el numero de tokens de entrenamiento ni si hubo RLHF, DPO u otras fases de alineamiento. La unica informacion estructural deducible es la del nombre del checkpoint: 12B parametros totales con 2,5B activos, lo que corresponde a un diseno de mezcla de expertos (MoE) con activacion dispersa, y un modo de razonamiento ("Thinking") que se puede desactivar mediante `chat_template_kwargs: {"enable_thinking": false}` en la peticion al servidor.

La innovacion tecnica documentada pertenece al empaquetado y al runtime, no al modelo. El paquete incluye presets de memoria por GPU, usa `--pool_backing=fixed` para reservar el pool de memoria por adelantado en lugar de crecimiento elastico, y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. El servidor expone una API compatible con `/v1/chat/completions`. Las mediciones indican que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible en ninguna de las dos engines comparadas.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`), con identificador de modelo `JetBrains/Mellum2.1-12B-A2.5B-Thinking`.
- Modo de razonamiento explicito ("Thinking") activable o desactivable por peticion mediante `enable_thinking`.
- Procesamiento de contextos largos: las pruebas de rendimiento cubren prompts de hasta 32k tokens, con decodificacion medida tras contexto de ~2k y ~32k tokens.
- Servicio concurrente: el paquete se ha medido con 4 peticiones en paralelo (agregado de 228 tok/s en Strix Halo).
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete se instala con `lemonade pull` o `loom-fetch` y sirve una API compatible con OpenAI en `127.0.0.1:8080`, lo que permite conectar clientes existentes sin adaptadores adicionales.
- Razonamiento con contexto largo en local: con decodificacion de 77,1 tok/s a 32k de contexto en Strix Halo, es viable procesar documentos extensos y mantener conversaciones largas sin salir del equipo.
- Procesamiento por lotes de documentos: el prefill medido (2.868,6 tok/s a 32k en Strix Halo) permite ingerir documentos grandes en segundos antes de generar la respuesta.
- Despliegue en GPU de 32 GB: en la Radeon AI PRO R9700 (gfx1201) el paquete ofrece un preset especifico, adecuado para servir el modelo en un nodo unico con memoria dedicada.
- Servicio multiusuario ligero: con 4 streams agregando 228 tok/s en Strix Halo, el paquete puede atender varias sesiones concurrentes de un equipo pequeno.
- Evaluacion de motores de inferencia AMD: al incluir comparativas reproducibles frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF, sirve como banco de pruebas para decidir el runtime de produccion en hardware AMD.
- Modo sin razonamiento para tareas de baja latencia: desactivando `enable_thinking` se evita el coste de generacion de tokens de razonamiento en tareas simples.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm o Vulkan), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 100,9 | +29 % | 86 % |
| Decode tok/s, contexto 2k | 92,6 | +26 % | 82 % |
| Decode tok/s, contexto 32k | 77,1 | +22 % | 84 % |
| Prefill tok/s, documento 1k | 3.723,7 | +68 % | 27 % |
| Prefill tok/s, documento 2k | 3.858,9 | +76 % | 29 % |
| Prefill tok/s, documento 8k | 3.756,7 | +67 % | 30 % |
| Prefill tok/s, documento 16k | 3.454,5 | +69 % | 31 % |
| Prefill tok/s, documento 32k | 2.868,6 | +64 % | 30 % |
| 4 streams, decode agregado tok/s | 228,0 | +29 % | 52 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

Metodologia: comparacion frente a llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`; mediana de 6 sesiones (4 para los 4 streams); Loom medido el 2026-12-01 (run 46554677003) y llama.cpp el 2026-11-13 (run 43376548212), en runners DevLab de tipo identico pero jobs distintos; sin barrido de tuning en ninguna de las dos engines; el roofline de Strix Halo se calcula a 216 GB/s y 59 TFLOP/s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPUs soportadas por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM estimada para inferencia: no disponible de forma explicita; el peso es Q4_K_M de un modelo de 12B (~7 GB de pesos mas overhead de contexto y pool de memoria reservado por adelantado).
- Cabe en GPU de consumo: si, en las GPUs AMD objetivo del paquete; no se documenta soporte para GPUs NVIDIA ni para otras Radeon.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-fun/bartowski-Mellum2.1-12B-A2.5B-Thinking-loom`). No se documenta soporte para vLLM, TGI, Ollama o llama.cpp dentro de este paquete, aunque el GGUF subyacente existe de forma independiente.
- Throughput medido en Strix Halo: 100,9 tok/s de decode en prompt corto, 77,1 tok/s a 32k de contexto, 228 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia por peticion (time to first token) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking (este paquete, Loom) | 12B totales / 2,5B activos | no disponible (probado a 32k) | MIT | Paquete Loom para AMD Strix Halo y R9700 | Runtime optimizado para AMD, sin decodificacion especulativa |
| Mellum2.1-12B-A2.5B-Thinking-GGUF (bartowski) | 12B totales / 2,5B activos | no disponible | MIT (heredada) | GGUF generico | Mismo peso sin empaquetado Loom; ejecutable en llama.cpp y otras engines |
| llama.cpp ROCm / Vulkan sobre el mismo GGUF | 12B totales / 2,5B activos | no disponible | MIT | Multiples plataformas | Referencia de rendimiento: Loom supera entre un 22 % y un 76 % segun metrica en Strix Halo |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base; no hay base para afirmar nada sobre alucinacion o sesgo mas alla de lo generico de los modelos de lenguaje.
- El paquete solo incluye la cuantizacion Q4_K_M; no se ofrecen otras cuantizaciones ni pesos en precision completa dentro de este artefacto.
- Soporte de hardware restringido a AMD Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no se documenta funcionamiento en NVIDIA, otras Radeon o CPU.
- Las mediciones comparativas no se hicieron en la misma sesion ni con el mismo job para Loom y llama.cpp, y los runners DevLab difieren entre sesiones; los margenes deben interpretarse con esa cautela.
- No hay cabeza MTP en el GGUF ni drafter publicado, por lo que no hay decodificacion especulativa disponible.
- El identificador de modelo en las peticiones es `JetBrains/Mellum2.1-12B-A2.5B-Thinking`, distinto del ID del repositorio; hay que usarlo tal cual en el campo `model`.
- La licencia MIT se declara en el paquete; conviene verificar la licencia del checkpoint original de JetBrains antes de uso comercial en produccion.
- El paquete tiene un volumen de descargas bajo (102) y ningun like, lo que sugiere poca validacion comunitaria hasta la fecha.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-fun/bartowski-Mellum2.1-12B-A2.5B-Thinking-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Mellum2.1-12B-A2.5B-Thinking-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom (DevLab Dispatch 46554677003): https://github.com/loom-fun/loom-skills/actions/runs/46554677003
- Run de medicion de llama.cpp (DevLab Dispatch 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300502
