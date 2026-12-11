# loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision con arquitectura MoE (mixture of experts) de 35 000 millones de parametros totales y 3000 millones activos por token. Lo desarrolla el equipo Qwen (Alibaba), y esta ficha describe el paquete `loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom`, una distribucion en formato Loom generada por el usuario loom-fun a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su cuantizacion `UD-Q4_K_XL`.

El paquete no contiene pesos nuevos: empaqueta el GGUF original como programas `.loom` mas una tarjeta `model.json`, optimizados para el motor `loom-serve` sobre GPUs integradas AMD Strix Halo (Ryzen AI Max+ 395, gfx1151). Su interes es el rendimiento medido: frente a llama.cpp, declara incrementos del 30-67 % en decodificacion y del 212-332 % en prefill, ademas de decodificacion especulativa con un 70 % de tokens aceptados.

La relevancia practica esta en que permite ejecutar un modelo multimodal de 35 000 millones de parametros en cuantizacion Q4 en hardware de consumo AMD (memoria unificada, no VRAM dedicada), con soporte de tool calling, vision y modo thinking opcional, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal imagen-texto |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 32768 tokens en los presets del paquete (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | UD-Q4_K_XL (unsloth dynamic 4-bit, formato GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (los pesos se descargan aparte via `loom-fetch`) |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Hardware objetivo | AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) |
| Motor de inferencia | loom-serve (hrx-loom 0.3.0) |
| Decodificacion especulativa | Si (MTP), 70 % de tokens aceptados |
| Vision | Si (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE: de los 35 000 millones de parametros totales solo se activan 3000 millones por token, lo que reduce el coste computacional de decodificacion manteniendo la capacidad de un modelo grande. Es multimodal (procesa imagen y texto) y soporta modo thinking opcional, desactivable mediante `chat_template_kwargs.enable_thinking`. Los detalles de composicion del dataset, numero de tokens de entrenamiento y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

El paquete Loom anade sobre el checkpoint original tres elementos tecnicos: decodificacion especulativa basada en MTP (multi-token prediction) con un 70 % de tokens borrador aceptados; un preset `vision-mtp` que activa vision y decodificacion especulativa conjuntamente; y una gestion de memoria con `prefill_capacity = 16384` y pool de memoria fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado. La opcion `completion_spin_ns=4294967295` activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y es la configuracion usada en todas las mediciones de rendimiento.

## Capacidades

- Generacion de texto y razonamiento con modo thinking opcional (activado o desactivado por peticion).
- Comprension de imagenes (image-text-to-text): descripcion, respuesta a preguntas sobre imagenes y contexto visual.
- Tool calling / function calling: validado con cuatro esquemas OpenAI en los benchmarks del autor.
- Razonamiento multi-paso y flujos de agente, con contexto de hasta 32768 tokens.
- Generacion de codigo y resolucion de problemas matematicos (incluidos en los benchmarks de prompts estructurados).
- Servicio concurrente: hasta 64 peticiones en cola simultaneas sin errores HTTP 503 (configuracion `pending_requests: 64` en los presets).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Asistente de codigo en local: el modelo mantiene 135,5 tok/s en generacion de codigo con prompts estructurados sobre Strix Halo, suficiente para autocompletado y generacion de funciones en un IDE sin depender de la nube.
- Automatizacion de tool calling: con 116,3 tok/s en prompts de tool calling y soporte de esquemas OpenAI, se puede integrar en pipelines que consulten APIs, bases de datos o sistemas internos mediante function calling.
- Analisis de documentos e imagenes: la variante `vision-mtp` permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto, con prefill de 4005 tok/s a 32k de contexto.
- Servicio de atencion al cliente autoalojado: con 64 peticiones concurrentes admitidas y 504,2 tok/s agregados, puede atender un pico de usuarios en una sola maquina Strix Halo sin infraestructura de GPU dedicada.
- Razonamiento matematico asistido: 172,7 tok/s en soluciones matematicas paso a paso lo hacen viable para tutoria o verificacion de calculos en entornos educativos.
- Procesamiento por lotes de resumenes y clasificacion: el prefill de 3164-4052 tok/s permite ingerir documentos largos rapidamente en trabajos batch nocturnos.
- Prototipado de agentes multi-paso: el contexto de 32k y el modo thinking permiten cadenas de razonamiento largas en estaciones de trabajo con GPU AMD integrada.

## Benchmarks y rendimiento

Rendimiento medido en un EVO-X2 con Strix Halo a 123 W de limite de potencia, frente a la mejor configuracion de llama.cpp:

| Metrica | Loom | Margen vs llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto, muestreo recomendado | 89,0 | +67 % | 69 % |
| Decode tok/s, prompt corto, greedy | 91,6 | +60 % | 66 % |
| Decode tok/s, contexto 2k, muestreo recomendado | 93,9 | +49 % | 63 % |
| Decode tok/s, contexto 32k, muestreo recomendado | 79,3 | +52 % | 58 % |
| Prefill tok/s, documento 1k | 3164,1 | +212 % | 38 % |
| Prefill tok/s, documento 8k | 3626,7 | +225 % | 48 % |
| Prefill tok/s, documento 32k | 4005,4 | +332 % | 70 % |
| 4 streams, decode agregado, muestreo recomendado | 195,4 | +66 % | 16 % |
| Tokens borrador aceptados (especulativa) | 70 % | n/a | n/a |

Decodificacion en prompts estructurados (tok/s):

| Carga | Loom greedy | Loom muestreo | llama.cpp ROCm | llama.cpp Vulkan |
|---|---:|---:|---:|---:|
| Generacion de codigo (4 prompts) | 135,5 | 132,4 | 71,2 / 69,3 | 76,6 / 76,3 |
| Soluciones matematicas (4 prompts) | 172,7 | 169,2 | 82,0 / 79,3 | 88,4 / 83,8 |
| Tool calling (4 esquemas OpenAI) | 116,3 | 102,8 | 86,3 / 83,6 | 91,6 / 84,2 |

Concurrencia (400 tokens de salida, greedy, mediana de 3 ejecuciones):

| Peticiones concurrentes | Motor | Completadas | tok/s agregados | Latencia mediana (s) |
|---|---|---|---|---|
| 32 | Loom (esta tarjeta) | 32 de 32 | 396,1 | 31,1 |
| 32 | llama.cpp ROCm b1397 | 32 de 32 | 244,6 | 52,3 |
| 64 | Loom (esta tarjeta) | 64 de 64 | 504,2 | 48,6 |
| 64 | llama.cpp ROCm b1397 | 64 de 64 | 363,4 | 70,4 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete esta ajustado a `prefill_capacity = 16384` y pool de memoria fijo.
- VRAM estimada: no disponible de forma explicita; un GGUF de 35B en Q4 ronda los 20-22 GB, lo que encaja en la memoria unificada de Strix Halo.
- GPU recomendadas: Strix Halo (unico hardware validado). AMD Radeon AI PRO R9700 (gfx1201, 32 GB) no esta soportada en esta version (variantes de kernel RDNA4 en progreso, sin validar).
- GPU de consumo: si, en APUs Strix Halo; no hay datos para GPUs discretas NVIDIA o AMD en esta ficha.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con pipx) o Lemonade (`lemonade pull loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este paquete.
- Rendimiento: 89-94 tok/s en decodificacion de un stream, 195-207 tok/s con 4 streams, 3164-4052 tok/s de prefill segun longitud de documento, hasta 504,2 tok/s agregados con 64 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 35B | 3B | 32k en presets | MIT | GGUF/Loom, loom-serve |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B | 3B | no disponible | MIT (heredada) | GGUF, llama.cpp y otros |
| llama.cpp ROCm b1397 (mismo modelo) | 35B | 3B | 32k-64k segun flags | MIT | GGUF, llama.cpp |

La comparativa real es de motor, no de modelo: sobre el mismo checkpoint, Loom supera a llama.cpp ROCm entre un 30 y un 67 % en decodificacion y hasta un 332 % en prefill, y completa 64 de 64 peticiones concurrentes frente a las 37-43 (con HTTP 503) de la version anterior de Loom. No se dispone de datos de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD Strix Halo (gfx1151); no funciona en R9700 ni, presumiblemente, en GPUs NVIDIA sin trabajo de portabilidad no documentado.
- La cuantizacion Q4_K_XL introduce perdida de precision frente al modelo en BF16; no hay evaluacion publicada del impacto en calidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking puede mitigarlo parcialmente a costa de latencia y tokens.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano sin evaluacion propia.
- El repo tiene 0,0 GB: los pesos se descargan aparte con `loom-fetch`, lo que exige conexion y espacio en disco adicional.
- Las mediciones de rendimiento provienen del autor del paquete en una unica maquina (EVO-X2 a 123 W); los runners DevLab usan 85 W y los resultados pueden diferir.
- El uso de `completion_spin_ns=4294967295` consume CPU de forma activa durante la inferencia, lo que puede degradar otras cargas en el mismo equipo.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del checkpoint base de Qwen por si impone condiciones adicionales.
- La fecha de creacion del repo (diciembre de 2026) y la referencia a "Qwen4" no se pueden contrastar con fuentes independientes en la informacion disponible; validar la procedencia antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
