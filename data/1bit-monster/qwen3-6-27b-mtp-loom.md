# 1bit-MONSTER/qwen3.6-27b-mtp-loom

## Resumen

Qwen3.6-27B-MTP-Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.6-27B-MTP-GGUF`, en su cuantización `Qwen3.6-27B-UD-Q4_K_XL.gguf`. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del modelo base Qwen3.6-27B de Alibaba, empaquetados para el runtime Loom sobre hardware AMD.

El interés del artefacto es de infraestructura, no de modelado. Loom es un stack de inferencia para GPUs AMD (ROCm) que en este paquete se sirve sobre un Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con 128 GB de memoria unificada, e incorpora decodificación especulativa DFlash con profundidad 3 usando el drafter `Anbeeld/Qwen3.6-27B-DFlash-GGUF`. La model card reporta mejoras de entre el 30 % y el 73 % frente a llama.cpp ROCm en el mismo equipo y con el mismo GGUF.

Por tanto, esta ficha describe un artefacto de despliegue: un modelo de 27B en cuantización Q4_K_XL con ventana de 166.912 tokens por petición, tool calling estilo OpenAI y modo de razonamiento activado por defecto, servido mediante una API compatible con `/v1/chat/completions`. Es relevante ahora porque demuestra que un 27B cuantizado puede correr con latencias utilizables en hardware AMD de consumo alto (Strix Halo) sin GPU discreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.6-27B); empaquetado Loom con decodificacion especulativa DFlash |
| Parametros totales | 27B (heredado del modelo base; no verificado en la informacion disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 166.912 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion de Unsloth); otras cuantizaciones del GGUF base no detalladas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto |
| Drafter | Anbeeld/Qwen3.6-27B-DFlash-GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-27B, un transformer denso de 27.000 millones de parámetros de la familia Qwen3.6 de Alibaba. Esta ficha no cubre el entrenamiento del modelo base: el paquete Loom no aporta información sobre el número de tokens de preentrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del checkpoint original. Toda esa información debe consultarse en la model card de `unsloth/Qwen3.6-27B-MTP-GGUF` o en la documentación de Qwen.

La innovación técnica del paquete es el runtime. Loom ejecuta el GGUF sobre IREE con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que consume CPU mientras hay trabajo en vuelo pero reduce la latencia de sincronización. La decodificación especulativa DFlash con profundidad 3 está activada por defecto en el preset; el drafter es un modelo separado del mismo autor que propone tokens que el modelo principal acepta o rechaza. En el benchmark de la model card la fila de "drafted tokens accepted" aparece sin medir.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling y function calling con esquema estilo OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`, lo que permite reutilizar clientes y SDKs existentes.
- Procesamiento de contextos largos de hasta 166.912 tokens por petición.
- Servicio concurrente de hasta 4 peticiones simultáneas.
- Decodificación especulativa integrada (DFlash) para acelerar la generación.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Audio: no aplica.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Estrategia de muestreo: no determinada en la model card.

## Casos de uso

- Asistente de código en local sobre estación de trabajo AMD: el modelo se sirve con `loom-serve` en un Strix Halo y se expone como endpoint compatible con OpenAI para plugins de IDE, con tool calling para leer ficheros y ejecutar comandos.
- Procesamiento de documentos largos: con 166.912 tokens de contexto por petición se pueden analizar contratos, informes o bases de código completas en una sola pasada, sin trocear ni usar RAG obligatorio.
- Atención al cliente multi-turno: la ventana larga permite arrastrar historial extenso y el tool calling habilita consultas a sistemas internos (pedidos, stock, tickets) desde el propio modelo.
- Automatización de agentes con razonamiento multi-paso: el modo thinking activado por defecto y el soporte de `tool_calls` permiten construir bucles de planificación-acción-observación sobre la API estándar.
- Evaluación de modelos en hardware AMD sin GPU discreta: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y la misma máquina.
- Prototipado de pipelines de inferencia con decodificación especulativa: el preset DFlash permite medir el impacto del drafter en latencia y throughput sin modificar el modelo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita la integración en productos comerciales, sujeta a las condiciones del modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card, medidos el 2026-12-03 en un AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF. Los valores son la mediana de una sesión.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 18,1 | 25,7 | +42 % | 13,3 | 193 % |
| Decode tok/s, contexto 2k | 15,4 | 22,4 | +45 % | 13,2 | 170 % |
| Decode tok/s, contexto 32k | 14,4 | 18,7 | +30 % | 11,8 | 158 % |
| Prefill tok/s, documento 1k | 294,1 | 509,0 | +73 % | 880,4 | 58 % |
| Prefill tok/s, documento 2k | 295,0 | 498,8 | +69 % | 876,9 | 57 % |
| Prefill tok/s, documento 8k | 303,9 | 509,7 | +68 % | 856,7 | 59 % |
| Prefill tok/s, documento 16k | 286,6 | 477,3 | +67 % | 831,1 | 57 % |
| Prefill tok/s, documento 32k | 261,3 | 426,0 | +63 % | 784,3 | 54 % |
| 4 streams, decode agregado tok/s | 38,4 | 46,7 | +22 % | 52,9 | 88 % |
| Tokens draftados aceptados | — | — | — | n/a | n/a |

Advertencias metodológicas: Loom usa DFlash profundidad 3 en las filas de un solo stream mientras llama.cpp ROCm no usa drafting, por lo que la comparación no es simétrica en ese aspecto. Los valores de decode superan el roofline modelado (228 GB/s, 44 TFLOP/s sostenidos a 85 W), lo que el autor atribuye a que el roofline es una estimación. La carga del equipo era baja (load average 2,36 en 32 núcleos al inicio y al final). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S y memoria unificada; el GGUF Q4_K_XL de un 27B ocupa aproximadamente 16-17 GB, que caben en los 128 GB de memoria unificada del sistema.
- GPU recomendadas: la única plataforma validada en la model card es gfx1151 (Strix Halo). No hay datos de rendimiento para A100, H100 ni RTX 4090 con este paquete Loom.
- GPU de consumo: sí cabe en un Strix Halo; no se confirma compatibilidad con GPUs de consumo NVIDIA a través de Loom.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalación vía `pipx`), usando `loom-fetch` para descargar el paquete. En hosts con memlock de 8 MiB hay que lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Latencia y throughput: 25,7 tok/s de decode en prompt corto, 18,7 tok/s a 32k de contexto, 509 tok/s de prefill en documentos de 1k y 46,7 tok/s agregados con 4 streams.
- Memoria: el preset usa pool de respaldo fijo, que reserva la memoria por adelantado en lugar de crecer de forma elástica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-MTP-Loom (este) | 27B | 166.912 | MIT | GGUF empaquetado Loom | Optimizado para AMD Strix Halo con DFlash |
| unsloth/Qwen3.6-27B-MTP-GGUF | 27B | No disponible | No disponible en esta ficha | GGUF | Checkpoint base sin empaquetar; sirve en llama.cpp, Ollama, etc. |
| Anbeeld/Qwen3.6-27B-DFlash-GGUF | No disponible | No disponible | No disponible en esta ficha | GGUF | Drafter de decodificación especulativa para el modelo base |
| llama.cpp ROCm (runtime) | No aplica | No aplica | MIT | GGUF | Motor de referencia en la comparativa; sin drafting en las mediciones |

La comparación relevante es de runtime, no de modelo: Loom frente a llama.cpp ROCm con el mismo GGUF ofrece entre un 30 % y un 73 % más de throughput según la métrica, a costa de usar drafting en Loom y no en llama.cpp. No se dispone de comparativas con otros modelos de 27B en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: la calidad de generación es la del Qwen3.6-27B base, sin mejoras atribuibles al paquete.
- La comparativa de rendimiento no es simétrica: Loom usa decodificación especulativa DFlash y llama.cpp ROCm no, lo que infla el margen reportado en las filas de un solo stream.
- Los valores de decode superan el roofline modelado; el propio autor lo señala como consecuencia de una estimación de roofline, no de una medición independiente.
- Los resultados proceden de una sola sesión (mediana de 1), en una única máquina y con una versión de `hrx-loom` no registrada. La reproducibilidad no está garantizada.
- La entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tenga.
- El límite de 4.096 tokens de salida por petición puede ser insuficiente para generación de código o documentos largos.
- La concurrencia está limitada a 4 peticiones simultáneas en el preset.
- Solo se valida hardware AMD gfx1151; no hay datos para GPUs NVIDIA ni para otras arquitecturas AMD.
- La licencia MIT del paquete no sustituye a la licencia del modelo base Qwen3.6-27B, que debe verificarse por separado antes de uso comercial.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en esta ficha.
- El paquete tiene 27 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.6-27b-mtp-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.6-27B-MTP-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
