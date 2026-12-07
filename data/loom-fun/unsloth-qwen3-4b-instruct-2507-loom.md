# loom-fun/unsloth-Qwen3-4B-Instruct-2507-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de `unsloth/Qwen3-4B-Instruct-2507-GGUF` sin modificaciones. Lo publica la organizacion `loom-fun`, responsable del ecosistema Loom y de la herramienta `loom-serve`, orientada a la ejecucion de modelos en GPUs AMD mediante ROCm. El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parametros de la familia Qwen3, en su variante instruct de julio de 2025.

El valor del paquete no reside en el modelo en si, sino en el preset de inferencia afinado para dos aceleradores AMD concretos: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (arquitectura gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB). Incluye comandos listos para `loom-serve` y mediciones de rendimiento frente a llama.cpp (backend ROCm y backend Vulkan) sobre el mismo GGUF, con cifras de decodificacion y prefill en distintos tamanos de contexto.

Es relevante ahora porque documenta el rendimiento real de un modelo de 4B cuantizado en Q4_K_M sobre hardware AMD de consumo y profesional, un nicho con menos referencias publicas que el ecosistema NVIDIA, y porque integra el flujo de descarga via Lemonade y `loom-fetch`. La licencia del paquete es MIT y hereda las condiciones del checkpoint Qwen3 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3); el paquete es un preset de despliegue Loom sobre GGUF |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 768 tokens medidos en las pruebas de prefill; el preset de llama.cpp usa `-c 65536` en ROCm, contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete); modelo base Qwen3 sujeto a su propia licencia |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta entrenamiento propio: reutiliza el checkpoint `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` de Unsloth, que es una cuantizacion Q4_K_M del modelo Qwen3-4B-Instruct-2507. Se trata de un transformer denso de 4B parametros de la familia Qwen3, en su revision instruct de 2507. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica del repositorio esta en la capa de ejecucion. El paquete incluye presets especificos por GPU (`chat` para Strix Halo gfx1151 y `chat-r9700` para R9700 gfx1201) y recomienda dos parametros de `loom-serve`: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. Las mediciones publicadas usan esa configuracion. El paquete se genero con el flujo `loom-skills`.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas de nivel 4B, sin modo thinking explicito documentado en este paquete (la variante -Instruct-2507 del modelo base elimina el modo de razonamiento extendido de Qwen3).
- Generacion de codigo basica, limitada por el tamano del modelo.
- Servicio compatible con la API OpenAI: el ejemplo de la model card usa `POST /v1/chat/completions` en el puerto 8080.
- Ejecucion multi-stream: el preset soporta 4 peticiones concurrentes con decodificacion agregada.
- Despliegue en GPUs AMD via ROCm: Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201).
- Integracion con Lemonade mediante `lemonade pull loom-fun/unsloth-Qwen3-4B-Instruct-2507-loom`.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con APU Strix Halo: el preset `chat` arranca con `loom-serve` y expone una API compatible con OpenAI; con 77,2 tok/s de decodificacion en prompt corto es viable para chat interactivo sin conexion.
- Procesamiento de documentos largos en local: el prefill de 3013,5 tok/s en documentos de 1k y 1250 tok/s en 32k permite resumir o extraer informacion de contratos y articulos en un solo paso sobre la misma maquina.
- Servicio multiusuario ligero: con 4 streams y 270,4 tok/s agregados en Strix Halo, un equipo pequeno puede compartir una instancia para tareas de redaccion o clasificacion.
- Despliegue en estacion de trabajo con Radeon AI PRO R9700: el preset `chat-r9700` esta pensado para una GPU profesional de 32 GB, adecuada para entornos de desarrollo que ya usan hardware AMD.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp ROCm y Vulkan, util para decidir el stack de serving en hardware AMD.
- Prototipado de aplicaciones con la API OpenAI: al responder en `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local para pruebas de integracion sin coste de API.
- Inferencia en entornos sin GPU NVIDIA: cubre el caso de equipos AMD donde las alternativas CUDA no estan disponibles.

## Benchmarks y rendimiento

Rendimiento de Loom frente a llama.cpp en Strix Halo (gfx1151), mismo GGUF Q4_K_M, mediana de 3 sesiones (4 streams: mediana de 2), medido el 2026-12-01:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 77,2 | +5 % | 89 % |
| Decode, contexto 2k | 66,4 | +2 % | 86 % |
| Decode, contexto 32k | 28,8 | -1 % | 96 % |
| Prefill, documento 1k | 3013,5 | +38 % | 39 % |
| Prefill, documento 2k | 3054,7 | +43 % | 41 % |
| Prefill, documento 8k | 2409,3 | +41 % | 39 % |
| Prefill, documento 16k | 1787,2 | +38 % | 36 % |
| Prefill, documento 32k | 1250,0 | +44 % | 35 % |
| 4 streams, decode agregado | 270,4 | +23 % | 89 % |

El roofline se calcula para este GGUF en Strix Halo a 216 GB/s y 59 TFLOP/s. La comparacion usa llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, con argumentos por defecto mas `-ngl 99 -cram 0` y contexto/slots indicados en la model card. La decodificacion especulativa no se uso en ninguna de las filas de un solo stream. Para la Radeon AI PRO R9700 la model card incluye una tabla adicional, pero el contenido disponible esta truncado y no permite reproducir las cifras.

## Requisitos de hardware

- Strix Halo: APU AMD Ryzen AI Max+ 395 (gfx1151), memoria unificada; el paquete se sirve con `--pool_backing=fixed`, que reserva el pool del preset por adelantado.
- Radeon AI PRO R9700: GPU AMD de 32 GB (gfx1201); preset `chat-r9700`.
- El checkpoint es Q4_K_M de 4B, por lo que el peso de los pesos ronda los 2,5 GB; el consumo total depende del pool y del contexto configurado (hasta 65536 tokens en ROCm segun los argumentos de llama.cpp citados).
- Cabe en GPUs de consumo con suficiente VRAM para Q4_K_M y contexto moderado; la model card solo documenta rendimiento en las dos GPUs AMD citadas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y llama.cpp como referencia comparativa (ROCm y Vulkan).
- Throughput medido en Strix Halo: 77,2 tok/s decode en prompt corto, 28,8 tok/s a 32k de contexto, 3013,5 tok/s de prefill a 1k y 270,4 tok/s agregados con 4 streams.
- Latencia y throughput en otras GPUs: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Este paquete (Qwen3-4B-Instruct-2507 Q4_K_M) | 4B denso | 32k medidos | GGUF en paquete Loom | MIT (paquete) | Serving optimizado en AMD ROCm |
| Qwen3-4B-Instruct-2507 (GGUF de Unsloth) | 4B denso | no disponible | GGUF | licencia Qwen3 | Checkpoint original sin preset de serving |
| llama.cpp ROCm / Vulkan sobre el mismo GGUF | 4B denso | 65536 (ROCm) / 36864 (Vulkan) en las pruebas | GGUF | MIT | Motor generico; referencia de rendimiento en la model card |

No se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no entrena ni modifica el modelo: cualquier limitacion de Qwen3-4B-Instruct-2507 (alucinacion, sesgos del dataset original, capacidad limitada de razonamiento por el tamano de 4B) se hereda integra.
- Solo se empaqueta la cuantizacion Q4_K_M; no hay variantes Q8, Q6 ni FP16 en este paquete.
- El rendimiento documentado corresponde exclusivamente a Strix Halo y R9700; en otras GPUs AMD o NVIDIA no hay cifras publicadas y el preset puede no aplicar.
- El paquete esta atado a `hrx-loom 0.3.0` y a una version concreta de `loom-serve`; cambios de version pueden alterar el comportamiento de `completion_spin_ns` y `pool_backing`.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada puede degradar otras cargas.
- La licencia MIT del paquete no sustituye la licencia del modelo base Qwen3, que debe revisarse para uso comercial.
- No se documentan idiomas soportados ni capacidades de tool calling, agentes o vision en la informacion disponible.
- Las mediciones se hicieron en runners de AMD DevLab con sesiones distintas para Loom y llama.cpp; la propia model card advierte que los runners difieren entre sesiones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3-4B-Instruct-2507-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Repositorio `loom-skills`: https://github.com/loom-fun/loom-skills
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46558600795
- Run de medicion de llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300454
