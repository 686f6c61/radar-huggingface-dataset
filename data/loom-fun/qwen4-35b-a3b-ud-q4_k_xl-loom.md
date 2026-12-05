# loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su variante de cuantizacion `UD-Q4_K_XL`. Lo publica el usuario loom-fun dentro del ecosistema Loom, un runtime de inferencia orientado a GPUs AMD (ROCm) que en este caso se ejecuta sobre un AMD Ryzen AI Max+ 395 "Strix Halo" con grafica integrada Radeon 8060S (gfx1151). No se trata de un modelo nuevo ni de un fine-tune: es un empaquetado optimizado para servir el modelo base Qwen4-35B-A3B con decodificacion especulativa basada en MTP (multi-token prediction).

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, con capacidades multimodales (image-text-to-text). El paquete Loom anade un preset `vision-mtp` que combina vision, decodificacion especulativa y un servidor compatible con la API de chat completions de OpenAI en el puerto 8080.

Su relevancia es practica: demuestra que un MoE de 35B en cuantizacion Q4 puede servirse en hardware consumer de gama alta (Strix Halo, 128 GB de memoria unificada) con un rendimiento de decodificacion de 93,1 tok/s en prompt corto y prefill de hasta 3359,9 tok/s en documentos de 2k tokens, superando a llama.cpp ROCm y Vulkan en las mismas condiciones de medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con vision; runtime Loom sobre IREE/ROCm |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 73728 tokens configurados en llama.cpp; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unsloth Dynamic 4-bit); MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (paquete Loom con programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Qwen4-35B-A3B es, por nomenclatura, un transformer de mezcla de expertos con 35B parametros totales y ~3B activos, con torre de vision para entrada image-text-to-text. El checkpoint empaquetado es la cuantizacion dinamica de 4 bits de Unsloth (`UD-Q4_K_XL`), dividida en dos ficheros GGUF (`00001-of-00002` y `00002-of-00002`).

La innovacion tecnica del paquete reside en el runtime: Loom sirve el modelo sobre AMD ROCm mediante IREE, con decodificacion especulativa usando un cabezal MTP separado (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) a profundidad de borrador 3. El preset `vision-mtp` habilita simultaneamente vision y drafting. La tarjeta reporta una tasa de aceptacion de tokens borrador del 69-72 %, lo que explica la ganancia de decodificacion frente a llama.cpp. No se documentan datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Modo thinking opcional, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Vision e image-text-to-text: el preset `vision-mtp` procesa entradas de imagen junto a texto.
- Decodificacion especulativa con MTP integrada en el runtime (profundidad de borrador 3).
- Servicio HTTP local en `127.0.0.1:8080` con esquema de chat completions.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local con vision: desplegar el preset `vision-mtp` en un Strix Halo para un chatbot que recibe capturas de pantalla o fotos y responde en texto, aprovechando la torre de vision y el contexto de 73728 tokens configurado.
- Procesamiento de documentos largos: el prefill de 3276 tok/s en documentos de 32k tokens permite indexar o resumir contratos, informes o transcripciones extensas en una sola pasada sobre memoria unificada.
- Prototipado de agentes con API OpenAI: el servidor expone `/v1/chat/completions`, de modo que frameworks que esperan el esquema OpenAI pueden apuntar a `127.0.0.1:8080` sin adaptadores.
- Inferencia en hardware AMD consumer: equipos con Ryzen AI Max+ 395 pueden servir un MoE de 35B en Q4 sin GPU dedicada, con 93,1 tok/s de decodificacion en prompt corto.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia y cifras frente a llama.cpp ROCm y Vulkan, util para reproducir benchmarks de serving en gfx1151.
- Modo thinking para tareas de razonamiento: activando `enable_thinking` se obtiene cadena de razonamiento antes de la respuesta, adecuado para analisis y resolucion de problemas paso a paso.
- Despliegue multiusuario ligero: con 4 streams el runtime alcanza 101,3 tok/s agregados sin drafting, suficiente para un pequeno equipo interno.

## Benchmarks y rendimiento

Medidos en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Ubuntu 24.04, modo 123 W, mismo GGUF y mismos prompts. Medianas de 1-3 sesiones.

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 51,4 | 93,1 (aceptacion 72 %) | +72 % | 149,8 | 62 % | 54,0 |
| Decode tok/s, contexto 32k | 42,4 | no medido | — | 137,8 | — | 45,5 |
| Prefill tok/s, documento 1k | 1010,4 | no medido | — | 8458,5 | — | 830,2 |
| Prefill tok/s, documento 2k | 1100,8 | 3359,9 | +205 % | 8329,1 | 40 % | 934,8 |
| Prefill tok/s, documento 8k | 1125,8 | 3328,0 | +196 % | 8103,8 | 41 % | 976,5 |
| Prefill tok/s, documento 16k | 1076,1 | no medido | — | 8089,4 | — | 943,0 |
| Prefill tok/s, documento 32k | 960,2 | 3276,1 | +241 % | 8060,5 | 41 % | 866,9 |
| 4 streams, agregado tok/s (sin drafting) | 101,3 | no medido | — | 190,9 | — | 101,0 |
| Tokens borrador aceptados (especulativa) | — | 69 % | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint Q4_K_XL de un MoE de 35B ocupa aproximadamente 20 GB de pesos; el cabezal MTP Q8_0 anade unos pocos GB. En Strix Halo se usa memoria unificada (hasta 128 GB en la plataforma), no VRAM dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151). La Radeon AI PRO R9700 (gfx1201, 32 GB) no esta soportada en este paquete: las variantes de kernel RDNA4 estan en desarrollo y no validadas (a fecha de 3 de diciembre de 2026).
- GPU consumer: cabe en un equipo Strix Halo; no se documenta soporte para GPUs NVIDIA ni para otras AMD en este paquete.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch` y servicio con `loom-serve --preset=vision-mtp`. En hosts con memlock de 8 MiB hay que lanzar via `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: 93,1 tok/s de decode en prompt corto y 3276-3359 tok/s de prefill entre 2k y 32k tokens, con espera activa de completions (`completion_spin_ns=4294967295`).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete, Loom) | 35B | ~3B | 73728 config. | Apache 2.0 | Vision + MTP; 93,1 tok/s decode en Strix Halo |
| Qwen4-35B-A3B via llama.cpp ROCm | 35B | ~3B | 73728 | Apache 2.0 | Mismo GGUF; 51,4 tok/s decode, 1100,8 tok/s prefill 2k |
| Qwen4-35B-A3B via llama.cpp Vulkan | 35B | ~3B | 73728 | Apache 2.0 | Mismo GGUF; 54,0 tok/s decode, 934,8 tok/s prefill 2k |
| Alternativas de otro fabricante | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete solo esta validado en AMD Ryzen AI Max+ 395 (gfx1151); la Radeon AI PRO R9700 (gfx1201) no esta soportada y las variantes RDNA4 siguen en desarrollo.
- Las cifras de rendimiento se midieron en un equipo concreto en modo 123 W; los runners de AMD DevLab usan 85 W, por lo que el rendimiento puede diferir.
- Varias filas de la tabla de benchmarks (decode 2k, decode 32k, prefill 1k, prefill 16k, 4 streams) no tienen medicion en Loom, solo en llama.cpp.
- El repo reporta 0 GB de tamano, lo que sugiere que los pesos no estan subidos o la medicion es incorrecta; hay que descargar el GGUF base por separado.
- El modelo base puede alucinar y presenta sesgos no documentados; no hay informacion sobre evaluaciones de seguridad ni de sesgo.
- Idiomas soportados no documentados: no se puede garantizar calidad fuera de los idiomas del modelo base.
- El modo thinking debe desactivarse explicitamente si no se desea; por defecto puede generar cadenas de razonamiento que consumen tokens.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de `hrx-loom` y del ecosistema Loom, cuya licencia y estabilidad no se detallan.
- Requiere gestion de memlock o `systemd-run` en hosts con limite de 8 MiB; sin ello el arranque puede fallar por io_uring.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
