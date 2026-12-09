# loom-fun-staging/bartowski-Ornith-1.5-35B-A3B-loom

## Resumen

Ornith-1.5-35B-A3B es un modelo de lenguaje multimodal (image-text-to-text) de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun se deduce de la nomenclatura A3B. El checkpoint original procede de ornith-ai y ha sido cuantizado a GGUF por bartowski; el repositorio que nos ocupa es un empaquetado de terceros (loom-fun-staging) que distribuye el mismo GGUF Q4_K_M en formato de programa Loom para GPUs AMD.

El problema que resuelve este paquete concreto no es el modelo en si, sino el despliegue eficiente sobre hardware AMD consumer y profesional: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). Incluye decodificacion especulativa con un modelo borrador DFlash y un preset de memoria fijo, y publica mediciones comparativas frente a llama.cpp ROCm y Vulkan.

Es relevante ahora porque demuestra que un MoE multimodal de 35B puede servirse en una APU con memoria unificada con velocidades de decodificacion de 72,7 tok/s en contexto corto y 50,5 tok/s a 32k, superando a llama.cpp entre un 59 % y un 116 % segun la metrica. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | ~3B (segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens nativos; el preset para R9700 sirve hasta 55.296 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); otras cuantizaciones del GGUF base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: solo se confirma que es un transformer MoE multimodal con entrada de imagen y texto, y que el checkpoint original es un GGUF cuantizado a Q4_K_M por bartowski. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El paquete Loom anade infraestructura de inferencia: decodificacion especulativa con un modelo borrador DFlash (Ornith-1.5-35B-A3B-DFlash-Q8_0.gguf) con profundidad de borrador 1 en Loom y 8 en llama.cpp, aceptacion del 85 % de tokens borrador en Loom. El preset reserva el pool de memoria por adelantado (`--pool_backing=fixed`) y usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). Se menciona una cabeza MTP (multi-token prediction) presente pero aun no soportada por Loom (expertos NextN en q4_0).

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional controlable mediante `enable_thinking` en `chat_template_kwargs`.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que habilita tareas de VQA y descripcion de documentos.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modo thinking sugiere razonamiento extendido.
- Capacidades multilingues: no disponible.
- Servicio compatible con la API OpenAI `/v1/chat/completions`.

## Casos de uso

- Asistente local sobre APU Strix Halo: desplegar el modelo con `loom-serve` en un equipo de sobremesa con memoria unificada y atender conversaciones multi-turno con contexto de hasta 262k tokens nativos, sin GPU dedicada.
- Analisis de documentos largos en R9700: con 55.296 tokens por peticion en el preset de 32 GB, procesar informes o contratos extensos y responder preguntas sobre ellos; el prefill de 32k a 2.084 tok/s permite ingestas rapidas.
- Procesamiento de imagenes y texto: al ser image-text-to-text, sirve para describir capturas, extraer datos de formularios escaneados o responder preguntas sobre diagramas.
- Servicio multi-usuario ligero: con 4 streams agregados a 164,4 tok/s en Strix Halo, atender a un pequeno equipo de desarrollo con un unico nodo AMD.
- Razonamiento con modo thinking: activar `enable_thinking` para tareas que requieren cadenas de razonamiento largas y desactivarlo para respuestas de baja latencia en produccion.
- Prototipado e investigacion en hardware AMD: banco de pruebas para comparar estrategias de decodificacion especulativa (DFlash) y presets de memoria en ROCm sin recompilar el modelo.
- Evaluacion de modelos MoE multimodales: usar el checkpoint Q4_K_M como referencia para medir calidad frente a alternativas densas en tareas de vision-lenguaje.

## Benchmarks y rendimiento

Rendimiento de inferencia en Strix Halo (gfx1151), Loom frente a llama.cpp ROCm b1374 y llama.cpp Vulkan b12211, mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 38,8 | 72,7 | +87 % | 134,5 | 54 % | 25,0 |
| Decode tok/s, contexto 2k | 38,5 | 61,1 | +59 % | 128,1 | 48 % | 24,9 |
| Decode tok/s, contexto 32k | 28,7 | 50,5 | +76 % | 78,9 | 64 % | 19,1 |
| Prefill tok/s, documento 1k | 1149,3 | 2149,6 | +87 % | 8611,7 | 25 % | 875,1 |
| Prefill tok/s, documento 2k | 1218,8 | 2413,2 | +98 % | 8475,2 | 28 % | 961,8 |
| Prefill tok/s, documento 8k | 1231,3 | 2660,3 | +116 % | 7739,1 | 34 % | 983,7 |
| Prefill tok/s, documento 16k | 1142,6 | 2396,7 | +110 % | 6936,0 | 35 % | 911,3 |
| Prefill tok/s, documento 32k | 985,5 | 2084,1 | +111 % | 5743,8 | 36 % | 792,9 |
| 4 streams, decode agregado tok/s | 135,0 | 164,4 | +22 % | 404,8 | 41 % | 126,4 |
| Tokens borrador aceptados (especulativa) | — | 85 % | — | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M de un MoE de 35B ocupa aproximadamente 20-22 GB; el preset de R9700 (32 GB) reserva pool fijo y limita a 55.296 tokens por peticion.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se documenta soporte para RTX 4090 ni otras GPUs NVIDIA en este paquete; el modelo GGUF base podria ejecutarse en llama.cpp con 24 GB de VRAM a Q4_K_M, pero no esta validado aqui.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el GGUF base es compatible con llama.cpp (ROCm y Vulkan) y presumiblemente con otros runners GGUF, aunque no se detalla.
- Throughput: 72,7 tok/s decode en contexto corto y 2.660 tok/s de prefill a 8k en Strix Halo; 164,4 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia extremo a extremo; la espera activa de GPU (`completion_spin_ns`) consume CPU durante la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (este) | 35B | ~3B | 262.144 | MIT | MoE multimodal, empaquetado Loom para AMD |
| llama.cpp (motor, no modelo) | n/a | n/a | configurable (65k en las pruebas) | MIT | Referencia de rendimiento: 38,8 tok/s decode en Strix Halo |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La unica comparacion con datos concretos es frente a llama.cpp como motor de inferencia, no frente a otros modelos. No se dispone de comparativas de calidad con modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete es de un repositorio de staging (`loom-fun-staging`) con 30 descargas y 0 likes: no es un artefacto consolidado ni ampliamente validado.
- Solo se ha medido en dos GPUs AMD concretas; el rendimiento en otro hardware es desconocido.
- La cabeza MTP no esta soportada por Loom, por lo que se pierde parte del potencial de decodificacion especulativa.
- Las mediciones de llama.cpp son de una ejecucion distinta (2026-11-13) y no se re-midieron para este paquete; la comparacion es entre jobs distintos del mismo tipo de runner.
- El preset de R9700 limita las peticiones a 55.296 tokens pese a un contexto nativo de 262.144.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse antes de produccion.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano sin evaluacion previa.
- La licencia MIT del paquete no aclara si cubre los pesos del modelo base; conviene verificar la licencia del checkpoint original de ornith-ai antes de uso comercial.
- La espera activa de GPU consume CPU de forma sostenida durante la inferencia, lo que puede afectar a otros procesos del sistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/bartowski-Ornith-1.5-35B-A3B-loom
- GGUF base: https://huggingface.co/bartowski/Ornith-1.5-35B-A3B-GGUF
- Modelo borrador DFlash: https://huggingface.co/na0x2c6/Ornith-1.5-35B-A3B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion DevLab de referencia (llama.cpp): https://github.com/loom-fun/loom-skills/actions/runs/43392400146/job/131775276608
- Ejecucion DevLab de referencia (Loom): https://github.com/loom-fun/loom-skills/actions/runs/46755163893
