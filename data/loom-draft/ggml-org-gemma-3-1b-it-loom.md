# loom-draft/ggml-org-gemma-3-1b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-1b-it-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `gemma-3-1b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-1b-it-GGUF`, es decir, el modelo Gemma 3 de 1.000 millones de parametros en su variante instruct y cuantizado en Q4_K_M. El autor, `loom-draft`, no entrena ni modifica los pesos: genera programas `.loom` y una tarjeta `model.json` con la herramienta `loom-port` a partir del GGUF original.

El objetivo del paquete es ofrecer una ruta de ejecucion optimizada para GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la clase Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). El modelo base es un transformer decoder-only de 1B parametros con una ventana de contexto nativa de 32.768 tokens, pensado para tareas de generacion de texto e instrucciones en un perfil de recursos muy reducido.

Su relevancia radica en que demuestra la portabilidad de un GGUF estandar a un runtime alternativo a llama.cpp con rendimiento comparable (hasta 167,1 tok/s de decodificacion en Strix Halo), pero con la advertencia importante de que se trata de un runtime en borrador que aun no puede servirse con las versiones publicadas de `hrx-loom` ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 1.000 millones (1B), segun el nombre del modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (segun la metodologia del benchmark) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (etiqueta del repo y de la model card) |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B instruct, un transformer decoder-only de la familia Gemma 3 de Google. La informacion proporcionada no incluye detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, volumen de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base en esta ficha.

Lo que si documenta el paquete es la capa de despliegue: los programas `.loom` se generan con `loom-port` (commit `bbb57cca9b`) contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime, y se sirven mediante `loom-serve` exponiendo una API compatible con `/v1/chat/completions`. El paquete incluye dos presets, `chat` para Strix Halo y `chat-16gb` para gfx1201 16 GB, con parametros de slab de memoria (`state_slab_bytes`, `weight_slab_bytes`) y presupuesto de memoria (`memory_bytes=15000000000` en el preset de 16 GB). La espera activa de completados GPU se controla con `completion_spin_ns=4294967295`.

## Capacidades

- Generacion de texto e instrucciones en el formato chat de Gemma 3 1B instruct.
- Razonamiento basico y respuesta a prompts conversacionales multi-turno dentro de la ventana de 32.768 tokens.
- Generacion de codigo y tareas de matematicas sencillas, limitadas por el tamano de 1B parametros.
- Servicio mediante API HTTP compatible con el endpoint `/v1/chat/completions` de estilo OpenAI.
- Ejecucion en GPU AMD mediante el runtime Loom, con presets especificos para Strix Halo y gfx1201 16 GB.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede atender un endpoint `/v1/chat/completions` en una GPU integrada Strix Halo o en una RX 9070, con 167,1 tok/s de decodificacion en prompt corto, suficiente para un chatbot de un solo usuario.
- Procesamiento de documentos de hasta 32.000 tokens: la ventana nativa de 32.768 tokens permite resumir o extraer informacion de documentos largos, con un prefill medido de 8.310 tok/s para 16k tokens en Strix Halo.
- Clasificacion y etiquetado por lotes: al ser un modelo de 1B en Q4_K_M, cabe holgadamente en 16 GB y permite procesar lotes de prompts cortos con alto rendimiento de prefill (hasta 9.080 tok/s en documentos de 8k).
- Prototipado de pipelines de inferencia en AMD: el paquete sirve para validar el runtime Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas condiciones, util para equipos que evaluan alternativas de serving en hardware AMD.
- Generacion de codigo asistida en entornos con recursos limitados: adecuado para autocompletado y sugerencias cortas en editores o scripts, aunque no para tareas complejas de ingenieria de software.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/ggml-org-gemma-3-1b-it-loom` permite incorporar el modelo a un entorno Lemonade, siempre que se resuelva la dependencia del runtime en borrador.
- Evaluacion comparativa de runtimes: los datos de benchmark publicados (decode, prefill, 4 streams) permiten reproducir la comparativa Loom frente a llama.cpp ROCm en runners DevLab.

## Benchmarks y rendimiento

Rendimiento en AMD Strix Halo (gfx1151), limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1409`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 167,1 | +0 % |
| Decode tok/s, contexto de 2k | 163,0 | -5 % |
| Decode tok/s, contexto de 32k | n/a | n/a |
| Prefill tok/s, documento de 1k | 8.289,7 | +1 % |
| Prefill tok/s, documento de 2k | 9.015,1 | +2 % |
| Prefill tok/s, documento de 8k | 9.080,8 | -4 % |
| Prefill tok/s, documento de 16k | 8.310,3 | -6 % |
| Prefill tok/s, documento de 32k | n/a | n/a |
| 4 streams, decode agregado tok/s | no registrado | no registrado |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Las filas de 32k son n/a porque el documento supera el contexto nativo de 32.768 tokens. La decodificacion especulativa es n/a porque el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo. Los valores son medianas de 6 sesiones medidas el 2026-12-15 en runners AMD DevLab Dispatch (X2-LA03-S04-D03), con `llama.cpp` ejecutado con `-ngl 99 -cram 0 -c 65536 -np 1`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el preset de gfx1201 fija un presupuesto de 15.000.000.000 bytes (unos 14 GB) con slabs de 4 MiB para estado y 64 MiB para pesos; un GGUF Q4_K_M de 1B ocupa del orden de 0,7-0,8 GB de pesos, por lo que el margen es amplio.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, el modelo cabe en cualquier GPU con 1-2 GB de VRAM libre, aunque el paquete Loom solo documenta los dos perfiles AMD citados.
- Opciones de despliegue: `loom-serve` (runtime Loom, compilado desde el commit `bbb57cca9b` de `loom-port`), `hrx-loom[hf]==0.3.0` para `loom-fetch`, y Lemonade mediante `lemonade pull`. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 167,1 tok/s de decode en prompt corto y 163,0 tok/s con 2k de contexto en Strix Halo; prefill entre 8.289,7 y 9.080,8 tok/s para documentos de 1k a 8k. No hay mediciones publicadas para gfx1201 en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-gemma-3-1b-it-loom` | 1B | 32.768 | 167,1 tok/s decode en Strix Halo (Q4_K_M) | MIT | Paquete Loom para AMD, runtime en borrador |
| `ggml-org/gemma-3-1b-it-GGUF` | 1B | 32.768 | No disponible en esta ficha | MIT | GGUF estandar, sirve en llama.cpp |
| llama.cpp ROCm `b1409` con el mismo GGUF | 1B | 32.768 | Referencia del benchmark: Loom queda entre -6 % y +2 % | MIT | Runtime generico para AMD ROCm |

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo con alternativas de la misma categoria mas alla del propio GGUF base y del runtime de referencia.

## Limitaciones y advertencias

- El runtime es un borrador: los programas provienen de `loom-port` `bbb57cca9b` y no pueden servirse con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- La cuantizacion Q4_K_M introduce perdida de calidad frente al modelo en precision completa, especialmente en tareas de razonamiento y codigo.
- Un modelo de 1B parametros tiene capacidad limitada para razonamiento multi-paso, matematicas complejas y generacion de codigo extenso; el riesgo de alucinacion es mayor que en modelos de mayor tamano.
- El contexto nativo de 32.768 tokens impide procesar documentos de 32k completos en las filas de benchmark de 32k, que aparecen como n/a.
- No se documentan sesgos conocidos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia MIT declarada en el repo.
- No hay datos de rendimiento publicados para el perfil gfx1201 16 GB en la informacion proporcionada.
- El repo tiene 0,0 GB de tamano declarado y 1 descarga, lo que sugiere un paquete en fase muy temprana de publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-1b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49626146078
