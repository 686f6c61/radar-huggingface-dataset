# loom-draft/ggml-org-gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/ggml-org-gemma-4-26B-A4B-it-loom` es un paquete de despliegue para la plataforma Loom (runtime de AMD sobre ROCm) generado a partir del checkpoint GGUF cuantizado en Q8_0 de `ggml-org/gemma-4-26B-A4B-it-GGUF`, una variante instruction-tuned de Gemma 4 con arquitectura MoE de 26.000 millones de parametros totales y 4.000 millones activos (de ahi el sufijo A4B). El paquete incluye programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervencion de un LLM en el bucle.

El interes del artefacto no es el modelo en si, sino el runtime: permite servir Gemma 4 26B-A4B en GPU AMD Strix Halo (APU con memoria unificada) mediante una API compatible con OpenAI (`/v1/chat/completions`), con un rendimiento de decodificacion comparable a llama.cpp ROCm y una penalizacion muy fuerte en prefill (entre un 71 % y un 77 % por debajo del mejor backend de llama.cpp). Es un draft runtime: requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo.

El repo tiene un tamano de 0,0 GB, 44 descargas y 0 likes, con licencia MIT declarada en la tarjeta (heredada del empaquetado, no necesariamente del modelo base). No hay informacion sobre idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun el sufijo A4B del checkpoint base; detalles de capas no disponibles |
| Parametros totales | 26.000 millones (26B) |
| Parametros activos | 4.000 millones (4B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el checkpoint base podria soportar mas, no disponible |
| Tipos de cuantizacion | Q8_0 (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el repo del paquete; la licencia del modelo base no se detalla) |
| Formato de pesos | GGUF (Q8_0) empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Dispositivo objetivo | AMD Strix Halo (amdgpu via ROCm) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B-A4B-it, un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 4.000 millones de parametros por token, lo que reduce el coste de inferencia frente a un denso de 26B manteniendo la capacidad del modelo completo. El checkpoint esta en formato GGUF cuantizado a Q8_0, lo que implica pesos de 8 bits con escalas por bloque; no se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineacion.

La innovacion relevante de este artefacto es el propio runtime Loom: `loom-port` genera kernels y programas `.loom` especificos para el GGUF sin modificar el checkpoint, y `loom-serve` los ejecuta sobre ROCm con opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones publicadas.

## Capacidades

- Generacion de texto conversacional en formato chat (instruction-tuned, sufijo `-it`).
- Razonamiento y matematicas: capacidades esperables del modelo base, pero no verificadas en este paquete (la tarjeta marca reasoning/thinking como "not determined").
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Agentes y razonamiento multi-paso: no determinado; el limite de 1 peticion concurrente y 4.096 tokens de salida restringe flujos agenticos largos.
- Multilingue: no disponible (idiomas no declarados).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream si la tiene.
- Contexto largo: hasta 40.960 tokens por peticion, con decodificacion medida hasta 32k.
- API compatible con OpenAI para integracion directa con clientes existentes.

## Casos de uso

- Servicio local de chat en estacion de trabajo con GPU AMD Strix Halo: el paquete expone `/v1/chat/completions` en `127.0.0.1:8080`, de modo que cualquier cliente compatible con OpenAI puede consumirlo sin adaptadores, con 40.960 tokens de contexto por peticion.
- Procesamiento de documentos de hasta 32k tokens en local: el modelo mantiene 33,9 tok/s de decodificacion tras un contexto de 32k, suficiente para resumen y extraccion sobre documentos largos en una APU sin GPU dedicada.
- Asistente de codigo en IDE para un unico usuario: con 4.096 tokens de salida y tool calling no verificado, es adecuado para autocompletado y explicacion de fragmentos, no para pipelines agenticos complejos.
- Prototipado de aplicaciones sobre ROCm: util para equipos que quieran evaluar el stack Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, ya que la tarjeta publica metodologia y numeros comparativos.
- Evaluacion de cuantizacion Q8_0 en MoE: permite medir la perdida de calidad frente a pesos de mayor precision en un modelo de 26B con solo 4B activos, donde Q8_0 ocupa un espacio manejable en memoria unificada.
- Despliegue en entornos con requisitos de licencia permisiva: el paquete declara MIT, lo que simplifica la redistribucion del artefacto de runtime (conviene verificar la licencia del modelo base antes de uso comercial).
- Banco de pruebas de rendimiento en hardware AMD: las metricas de decode y prefill a 85 W permiten comparar configuraciones de memoria y opciones de espera activa en runners Strix Halo.

## Benchmarks y rendimiento

Mediciones publicadas en la tarjeta, sobre AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 44,8 | +1 % |
| Decode tok/s, contexto 2k | 42,5 | +8 % |
| Decode tok/s, contexto 32k | 33,9 | -2 % |
| Prefill tok/s, documento 1k | 327,8 | -75 % |
| Prefill tok/s, documento 2k | 332,8 | -75 % |
| Prefill tok/s, documento 8k | 314,5 | -77 % |
| Prefill tok/s, documento 16k | 299,6 | -75 % |
| Prefill tok/s, documento 32k | 276,3 | -71 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la tarjeta.

## Requisitos de hardware

- VRAM/memoria estimada: un checkpoint Q8_0 de 26B ocupa aproximadamente 26-28 GB en pesos; en Strix Halo se usa memoria unificada, no VRAM dedicada. No se publica el pico de memoria del preset.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada) mediante ROCm. No hay datos de soporte en NVIDIA ni en GPU AMD discretas.
- GPU consumer: no aplica en el sentido habitual; el modelo no cabe en una RTX 4090 de 24 GB en Q8_0, y Loom solo sirve sobre `amdgpu://`.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade via `lemonade pull loom-draft/ggml-org-gemma-4-26B-A4B-it-loom` (aunque la tarjeta advierte de que las versiones publicadas aun no pueden servirlo).
- Opciones de despliegue alternativas: llama.cpp ROCm con el GGUF original de `ggml-org/gemma-4-26B-A4B-it-GGUF`; vLLM, Ollama y TGI no estan documentados para este paquete.
- Latencia y throughput: 44,8 tok/s de decode en prompt corto y 276-332 tok/s de prefill segun longitud, medidos a 85 W en Strix Halo con espera activa (`completion_spin_ns=4294967295`) y pool fijo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it via Loom (este paquete) | 26B totales / 4B activos | 40.960 tokens (preset) | 44,8 tok/s decode; prefill 276-332 tok/s en Strix Halo | MIT (paquete) | GGUF empaquetado `.loom`; runtime draft |
| gemma-4-26B-A4B-it via llama.cpp ROCm | 26B totales / 4B activos | 65.536 tokens (`-c 65536` en el benchmark) | Decode similar (+-3 %); prefill hasta 77 % superior | no disponible | GGUF estandar, ampliamente soportado |
| gemma-4-26B-A4B-it via llama.cpp Vulkan | 26B totales / 4B activos | no disponible | Usado como referencia en el margen vs mejor backend | no disponible | GGUF estandar |
| Otros MoE de ~25-30B con ~3-4B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa significativa es entre motores de inferencia sobre el mismo checkpoint, no entre modelos: Loom iguala o supera ligeramente a llama.cpp ROCm en decodificacion (+1 % a +8 %) pero queda muy por detras en prefill (-71 % a -77 %), lo que lo hace menos adecuado para cargas con prompts largos.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Prefill muy lento frente a llama.cpp (hasta un 77 % inferior), lo que penaliza cargas con documentos largos o RAG.
- Concurrencia limitada a 1 peticion simultanea y 4.096 tokens maximos de salida.
- Sin soporte de imagen ni audio en Loom, pese a que el modelo upstream si los tiene.
- Tool calling y modo de razonamiento sin determinar; no asumir su funcionamiento en produccion.
- Decodificacion especulativa no aplicable: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto.
- Licencia: el paquete declara MIT, pero la licencia del modelo base Gemma 4 no se detalla en la informacion disponible; verificar antes de uso comercial.
- Solo soporta GPU AMD via `amdgpu://`; no hay soporte documentado en NVIDIA ni en CPU.
- El repo tiene 0,0 GB y 44 descargas: los pesos se obtienen mediante `loom-fetch` desde el checkpoint base, no estan incluidos en el repositorio.
- Sesgos y riesgo de alucinacion: no hay informacion especifica del modelo base en la documentacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-4-26B-A4B-it-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run 50554633303): https://github.com/loom-fun/loom-port/actions/runs/50554633303
