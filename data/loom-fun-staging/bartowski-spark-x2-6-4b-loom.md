# loom-fun-staging/bartowski-Spark-X2.6-4B-loom

## Resumen

El repositorio `loom-fun-staging/bartowski-Spark-X2.6-4B-loom` no es un modelo de lenguaje nuevo, sino un paquete de distribucion en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `bartowski/Spark-X2.6-4B-GGUF`, en su variante `Spark-X2.6-4B-Q4_K_M.gguf`. Lo publica la organizacion `loom-fun-staging` dentro del ecosistema Loom, una pila de inferencia basada en ROCm (repositorio `ROCm/hrx-system`) orientada a GPUs AMD, y se genera con el flujo de trabajo `loom-skills`.

El objetivo del paquete es ofrecer un artefacto listo para servir en hardware AMD concreto: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (arquitectura gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM). El modelo subyacente Spark-X2.6-4B tiene 4 mil millones de parametros segun su nombre, y el paquete se distribuye bajo licencia MIT.

La relevancia de este artefacto no esta en el modelo en si, sino en la comparativa de rendimiento que acompania: el autor publica mediciones de decodificacion y prefill de Loom frente a llama.cpp (backend ROCm y Vulkan) sobre el mismo GGUF y el mismo tipo de runner, con incrementos de entre el 15 % y el 60 % en distintos escenarios. Es, por tanto, un paquete de optimizacion de inferencia para AMD mas que una ficha de modelo con benchmarks de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; se sirve como GGUF) |
| Parametros totales | 4B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65.536 tokens en la configuracion de llama.cpp ROCm (`-c 65536`); el preset Loom no detalla el valor exacto |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Spark-X2.6-4B-Q4_K_M.gguf`), empaquetado como programa `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Spark-X2.6-4B en la documentacion proporcionada: ni tipo de transformer, ni composicion del dataset, ni si hubo RLHF o DPO. El paquete Loom no modifica los pesos; se limita a envolver el GGUF original de bartowski junto con presets de ejecucion para dos dispositivos AMD.

La innovacion tecnica destacable esta en la capa de inferencia, no en el modelo. Loom sirve el GGUF con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y con un pool de memoria de asignacion fija (`--pool_backing=fixed`), lo que evita el crecimiento elastico del backing y reduce la sobrecarga en el arranque. La model card menciona explicitamente que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs.enable_thinking` (desactivado por defecto en el ejemplo de la model card).
- Servicio multi-stream: la comparativa mide 4 peticiones paralelas con decodificacion agregada.
- Soporte de contextos largos: se miden escenarios de prefill de hasta 32k tokens y decodificacion tras 32k tokens de contexto.
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y vision: no disponible en la documentacion.

## Casos de uso

- Servicio de chat en local sobre APU Strix Halo: el paquete incluye el preset `chat` y el comando `loom-serve` listo para arrancar, de modo que un equipo con Ryzen AI Max+ 395 puede exponer un endpoint compatible con OpenAI sin configuracion adicional.
- Despliegue en GPU de estacion de trabajo R9700: el preset `chat-r9700` esta calibrado para los 32 GB de la Radeon AI PRO R9700, lo que permite servir el modelo en una sola GPU profesional AMD.
- Procesamiento de documentos largos: con prefill medido de 2.517 tok/s a 16k tokens y 2.149 tok/s a 32k, resulta adecuado para resumir o extraer informacion de documentos extensos en una sola pasada.
- Atencion al cliente automatizada en local: la ventana de contexto de hasta 65.536 tokens permite mantener conversaciones multi-turno largas con historial completo, sin depender de APIs externas.
- Evaluacion comparativa de motores de inferencia AMD: el paquete sirve como banco de pruebas reproducible (mismo GGUF, mismos prompts) para medir Loom frente a llama.cpp ROCm y Vulkan.
- Prototipado de asistentes con razonamiento opcional: el conmutador `enable_thinking` permite activar o desactivar el modo de razonamiento por peticion, util para alternar entre respuestas rapidas y respuestas mas elaboradas.
- Inferencia por lotes en entornos con multiples usuarios: los 4 streams agregados a 244,9 tok/s permiten atender varias conversaciones concurrentes en un solo dispositivo.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K). Si incluye una comparativa de rendimiento de inferencia frente a llama.cpp sobre Strix Halo (gfx1151), con el mismo GGUF y los mismos prompts:

| Metrica | llama.cpp (mejor backend) | Loom | Margen |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 61,9 (Vulkan) | 71,3 | +15 % |
| Decodificacion tok/s, contexto 2k | 57,9 (Vulkan) | 67,2 | +16 % |
| Decodificacion tok/s, contexto 32k | 42,6 (Vulkan) | 50,0 | +17 % |
| Prefill tok/s, documento 1k | 1.750,6 (ROCm) | 2.782,2 | +59 % |
| Prefill tok/s, documento 2k | 1.851,2 (ROCm) | 2.799,7 | +51 % |
| Prefill tok/s, documento 8k | 1.804,3 (ROCm) | 2.744,1 | +52 % |
| Prefill tok/s, documento 16k | 1.632,4 (ROCm) | 2.517,9 | +54 % |
| Prefill tok/s, documento 32k | 1.339,9 (ROCm) | 2.149,5 | +60 % |
| 4 streams, decodificacion agregada tok/s | 164,9 (Vulkan) | 244,9 | +49 % |
| Decodificacion especulativa | n/a | n/a | n/a |

Metodologia declarada: llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, medidos el 2026-11-13; Loom medido el 2026-12-01 con `hrx-loom 0.3.0`. Valores medianos de 3 sesiones (2 en el caso de 4 streams). Loom se cronometra desde el cliente y llama.cpp desde su servidor. El techo roofline para este GGUF en Strix Halo se fija en 216 GB/s y 59 TFLOP/s; Loom alcanza el 83-89 % del roofline en decodificacion y solo el 37-39 % en prefill. No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 4B ocupa tipicamente entre 2,5 y 3 GB, pero el paquete no publica la cifra.
- Hardware objetivo declarado: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no disponible; el paquete solo documenta los dos dispositivos AMD anteriores. No se mencionan GPUs NVIDIA ni Radeon de consumo.
- Despliegue: `hrx-loom[hf]==0.3.0` via pipx, con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Rendimiento medido en Strix Halo: 71,3 tok/s de decodificacion en prompt corto, 50,0 tok/s con 32k de contexto, 2.782 tok/s de prefill a 1k y 244,9 tok/s agregados con 4 streams.
- Nota sobre medicion: la model card indica que el dispositivo no quedo registrado en la medicion de Loom y que los runners difieren entre sesiones, lo que limita la reproducibilidad exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Spark-X2.6-4B (este paquete Loom) | 4B | hasta 65.536 (config llama.cpp) | GGUF Q4_K_M + `.loom` | MIT | Inferencia optimizada para AMD |
| bartowski/Spark-X2.6-4B-GGUF | 4B | no disponible | GGUF | MIT (heredada) | Checkpoint base sin empaquetar |
| llama.cpp (ROCm / Vulkan) sobre el mismo GGUF | 4B | 65.536 (ROCm) / 36.864-147.456 (Vulkan) | GGUF | MIT | Motor de inferencia generico |

No se dispone de datos para comparar con otros modelos de 4B de la misma categoria (por ejemplo, variantes tipo Qwen o Llama) porque la model card no aporta benchmarks de calidad ni especifica la familia del modelo base.

## Limitaciones y advertencias

- El repositorio no describe el modelo base: se desconoce la arquitectura, los datos de entrenamiento, los idiomas y las capacidades reales de Spark-X2.6-4B.
- La comparativa de rendimiento mide exclusivamente velocidad de inferencia, no calidad de las respuestas; no hay benchmarks de MMLU, HumanEval, GSM8K ni similares.
- Las mediciones de Loom y de llama.cpp se tomaron en fechas distintas (2026-12-01 y 2026-11-13) y en jobs distintos, y la model card reconoce que el dispositivo no quedo registrado en la medicion de Loom.
- El margen frente a llama.cpp se calcula contra el mejor backend disponible por fila, no contra una unica configuracion; con un solo backend valido se usa ese, y sin ninguno no se mide.
- La decodificacion especulativa no esta disponible: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- El paquete solo esta probado en dos dispositivos AMD concretos; no hay garantia de funcionamiento en otras GPUs ni en CPU.
- El repositorio tiene 0 descargas y 0 likes y esta en una organizacion de staging (`loom-fun-staging`), lo que sugiere un artefacto de pruebas mas que una release estable.
- La licencia MIT del paquete no aclara si cubre los pesos del modelo base; conviene verificar la licencia original de Spark-X2.6-4B antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible, al no haber documentacion sobre el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/bartowski-Spark-X2.6-4B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Spark-X2.6-4B-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975630
- Ejecucion de referencia Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46561557215
