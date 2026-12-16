# 1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom

## Resumen

`1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom` es un paquete de despliegue en formato Loom (ficheros `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF no modificado `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`, en su variante `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`. No es un modelo nuevo ni un fine-tuning: es un empaquetado optimizado para ejecutar Qwen3.5-35B-A3B-MTP sobre hardware AMD, concretamente en un Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S, mediante el runtime `hrx-loom`.

El interés del paquete es de infraestructura más que de modelado. El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con decodificación especulativa MTP (multi-token prediction) activada por defecto a profundidad 3 y una ventana de contexto de 262.144 tokens por petición. El paquete aporta un preset de memoria, un servidor compatible con la API de OpenAI y mediciones comparativas frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina.

Su relevancia práctica es acotada pero concreta: permite servir un MoE de 35B en cuantización Q4_K_XL sobre una APU AMD de memoria unificada, con un rendimiento de prefill entre un 85 % y un 127 % superior al de llama.cpp ROCm en las mediciones publicadas, a cambio de un decode entre un 16 % y un 25 % inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con predicción multi-token (MTP); detalles internos del backbone no disponibles en la información proporcionada |
| Parametros totales | 35B (según nomenclatura del checkpoint base `Qwen3.5-35B-A3B-MTP`) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | No disponible (la model card del paquete no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |
| Modelo base | `unsloth/Qwen3.5-35B-A3B-MTP-GGUF` |
| Runtime | `hrx-loom` 0.3.0, servidor `loom-serve` |
| Concurrencia | 4 peticiones simultáneas |
| Decodificación especulativa | MTP, profundidad 3, activada por defecto |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo subyacente: no se indica número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí se describe es la arquitectura de ejecución. El checkpoint es un MoE de 35B totales con 3B activos por token, lo que explica que el techo de roofline en decode sea bajo en términos absolutos pero que el modelo quepa en la memoria unificada de una APU con 228 GB/s de ancho de banda.

La innovación técnica destacable es la decodificación especulativa mediante MTP a profundidad 3, activada por defecto en `loom-serve`. Las mediciones de decode se tomaron con MTP activo en Loom y sin drafting en llama.cpp ROCm, una asimetría que el propio autor reconoce explícitamente en la metodología. El paquete también configura `completion_spin_ns=4294967295`, que habilita espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elástica. En hosts con el límite por defecto de 8 MiB de memlock hay que lanzar `loom-serve` bajo `systemd-run` con `SystemCallFilter=~io_uring_setup`, o bien elevar `ulimit -l`.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling con esquema estilo OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa MTP integrada en el servidor, con profundidad configurable (3 por defecto).
- Ventana de contexto de 262.144 tokens por petición, con rendimiento de prefill medido hasta 32k tokens de documento.
- Servidor HTTP compatible con `/v1/chat/completions` de OpenAI, con 4 peticiones concurrentes.
- Capacidades multilingües: no disponibles en la documentación del paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada o salida de audio: no aplicable.
- Nivel de esfuerzo de razonamiento (reasoning effort): no aplicable.
- Muestreo (sampling): no determinado en la documentación.

## Casos de uso

- Servicio local de chat sobre APU AMD: el paquete está pensado para ejecutarse en un Ryzen AI Max+ 395 con GPU Radeon 8060S y memoria unificada, sirviendo un endpoint compatible con OpenAI en `127.0.0.1:8080`. Es adecuado cuando se quiere un MoE de 35B en Q4_K_XL sin GPU discreta.
- Procesamiento de documentos largos: el prefill escala hasta 2.715,9 tok/s con documentos de 8k tokens y 2.135,3 tok/s con 32k, entre un 85 % y un 127 % por encima de llama.cpp ROCm en las mediciones publicadas. Encaja en tareas de resumen, extracción o preguntas sobre documentos extensos donde el coste dominante es el prefill.
- Agentes con tool calling: el soporte de `tools` y `tool_calls` estilo OpenAI permite integrar el modelo en bucles de agente que invocan funciones externas, con el modo thinking activado para planificación multi-paso.
- Asistentes de código en local: el modelo puede atender peticiones de generación y revisión de código a través de la API, con contexto largo para incluir varios ficheros en la ventana.
- Atención al cliente con contexto largo: los 262.144 tokens por petición permiten mantener historiales extensos o adjuntar documentación de producto sin truncar, con hasta 4 conversaciones concurrentes.
- Evaluación y benchmarking de runtimes: el paquete incluye mediciones de decode, prefill y concurrencia frente a llama.cpp ROCm, lo que lo convierte en un banco de pruebas reproducible para comparar motores de inferencia sobre Strix Halo.
- Despliegue en entornos sin root: el arranque mediante `systemd-run --user` con `SystemCallFilter=~io_uring_setup` permite levantar el servidor en hosts con memlock restringido sin privilegios de administrador.

## Benchmarks y rendimiento

Mediciones publicadas por el autor el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts. Loom sirvió con el preset del paquete y espera activa; llama.cpp con sus valores por defecto más los argumentos de servidor (no registrados). Carga de la máquina: load average de 3,52 al inicio y 7,85 al final sobre 32 núcleos, por lo que los valores son un suelo y no una medición en máquina silenciosa.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 70,3 | 54,0 | -23 % | 81,2 | 67 % |
| Decode tok/s, contexto 2k | 63,3 | 53,1 | -16 % | 80,0 | 66 % |
| Decode tok/s, contexto 32k | 50,8 | 38,2 | -25 % | 65,8 | 58 % |
| Prefill tok/s, documento 1k | 1256,9 | 2319,6 | +85 % | 8611,7 | 27 % |
| Prefill tok/s, documento 2k | 1270,6 | 2550,9 | +101 % | 8475,2 | 30 % |
| Prefill tok/s, documento 8k | 1267,1 | 2715,9 | +114 % | 7739,1 | 35 % |
| Prefill tok/s, documento 16k | 1104,1 | 2494,5 | +126 % | 6936,0 | 36 % |
| Prefill tok/s, documento 32k | 940,9 | 2135,3 | +127 % | 5743,8 | 37 % |
| 4 streams, decode agregado tok/s | 137,4 | 157,3 | +14 % | 322,5 | 49 % |
| Tokens draft aceptados | — | — | — | n/a | n/a |

Notas metodológicas relevantes: en las filas de un solo stream Loom usó MTP a profundidad 3 y llama.cpp ROCm no usó drafting, por lo que la comparación de decode no es simétrica. En la fila de 4 streams ambos motores corrieron sin drafting. Los valores son medianas de una única sesión. El roofline se calcula para 228 GB/s y 44 TFLOP/s sostenidos a 85 W (spec 59) mediante `loom-roofline`; para 4 streams asume que los cuatro flujos enrutan a los mismos expertos. No se midió la tasa de aceptación de tokens draft. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: no se publica una cifra explícita. El modelo es un GGUF Q4_K_XL de 35B, ejecutado en una APU con memoria unificada; el preset del paquete usa `pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W según el cálculo de roofline del autor.
- GPU consumer: el paquete está construido y medido específicamente para Strix Halo; no se documenta compatibilidad con GPUs NVIDIA ni con otras AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom:chat --materialize=copy --output=Qwen3.5-35B-A3B` y `loom-serve --model=Qwen3.5-35B-A3B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- En hosts con memlock de 8 MiB: lanzar bajo `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS`, con lo que IREE recurre a su proactor POSIX, o elevar `ulimit -l`.
- Throughput medido: decode de 54,0 tok/s con prompt corto y 38,2 tok/s a 32k de contexto; prefill de 2.319,6 a 2.715,9 tok/s entre 1k y 8k; 157,3 tok/s agregados con 4 streams.
- Latencia: no publicada de forma explícita; puede inferirse de las tasas de prefill y decode anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-MTP (paquete Loom) | 35B totales / 3B activos | 262.144 tokens | Decode 54,0 tok/s y prefill 2.319,6 tok/s en Strix Halo | Apache 2.0 | Paquete Loom en HF; 110 descargas |
| Qwen3.5-35B-A3B-MTP-GGUF (unsloth) | 35B totales / 3B activos | No disponible en la información | Mismo GGUF; ejecutable con llama.cpp ROCm a 70,3 tok/s decode y 1.256,9 tok/s prefill | Apache 2.0 | GGUF en HF |
| llama.cpp ROCm como motor de referencia | No aplica (runtime) | Configurable | Decode 70,3 tok/s, prefill 1.256,9 tok/s, 4 streams 137,4 tok/s | No aplica | Build no registrada |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~35B con 3B activos) en la información proporcionada, por lo que la comparativa se limita al checkpoint base y al motor de referencia empleado en las mediciones.

## Limitaciones y advertencias

- El paquete no es un modelo entrenado ni ajustado: reproduce el checkpoint de `unsloth/Qwen3.5-35B-A3B-MTP-GGUF` sin modificaciones. Cualquier limitación del modelo base se hereda íntegramente.
- La comparación de decode frente a llama.cpp no es simétrica: Loom usa MTP a profundidad 3 y llama.cpp ROCm no usa drafting. Los márgenes de -16 % a -25 % en decode no aíslan el efecto del motor.
- Las mediciones son medianas de una sola sesión, en una máquina con carga de fondo (load average de 3,52 a 7,85 sobre 32 núcleos), por lo que son un suelo y no un rendimiento en máquina dedicada.
- La build de llama.cpp ROCm no está registrada y sus argumentos de servidor tampoco, lo que impide reproducir exactamente la línea base.
- El roofline de 4 streams asume que los cuatro flujos enrutan a los mismos expertos; es una cota superior, no una medición.
- No se midió la tasa de aceptación de tokens draft, por lo que no se conoce la ganancia real de MTP.
- El paquete está atado a hardware AMD Strix Halo y al runtime `hrx-loom`; no se documenta funcionamiento en NVIDIA ni en otras GPUs AMD.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tiene.
- El muestreo no está determinado en la documentación; no hay valores recomendados de temperatura, top-p o top-k.
- No se declaran idiomas soportados en la model card del paquete.
- El límite de memlock por defecto de 8 MiB obliga a usar `systemd-run` o a elevar `ulimit -l`; sin ello el servidor no arranca en un host estándar.
- La espera activa (`completion_spin_ns`) consume CPU mientras hay trabajo en vuelo en la GPU; en máquinas compartidas puede degradar otras cargas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base Qwen subyacente por si añaden restricciones.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de calidad, sesgo o seguridad en la información proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-35b-a3b-mtp-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
