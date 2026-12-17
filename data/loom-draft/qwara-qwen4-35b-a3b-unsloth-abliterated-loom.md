# loom-draft/Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom

## Resumen

Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado `Qwen4-35B-A3B-UD-Q4_K_M-abliterated` del repositorio `Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF`. Lo publica el usuario `loom-draft` y su proposito no es aportar pesos nuevos, sino ofrecer una via de ejecucion del modelo base sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, orientado especificamente al APU AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151).

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con 3.000 millones activos (arquitectura MoE, segun la nomenclatura A3B), en una variante «abliterated» que elimina los mecanismos de rechazo del modelo original mediante la tecnica de abliteracion, y cuantizado en Q4_K_M (Unsloth Dynamic). El paquete declara contexto de 40.960 tokens por peticion, una concurrencia de 1 peticion y un limite de 4.096 tokens de salida.

Su relevancia es acotada pero concreta: permite ejecutar un MoE de 35B en hardware AMD de consumo profesional (Strix Halo) sin depender de llama.cpp, con una API compatible con OpenAI. No obstante, la propia tarjeta advierte de que se trata de un runtime en borrador (loom-port `c78994a957`), que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas, y que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (Unsloth Dynamic, UD-Q4_K_M) en el checkpoint de origen; el paquete Loom no ofrece otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos por token. El paquete no modifica los pesos: `loom-port` genera programas `.loom` a partir del GGUF `Qwen4-35B-A3B-UD-Q4_K_M-abliterated-00001-of-00002.gguf` sin intervencion de un LLM en el bucle de generacion. El checkpoint de origen es una variante «abliterated» producida por Qwara sobre una cuantizacion Unsloth del modelo Qwen4, lo que implica la supresion de direcciones de rechazo en el espacio de activaciones; no se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `hrx-loom` compila kernels especificos para la GPU AMD gfx1151 y expone una API OpenAI-compatible (`/v1/chat/completions`). La tarjeta menciona opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de rendimiento) y `--pool_backing=fixed` (reserva fija del pool de memoria). La decodificacion especulativa figura como «no aplicable».

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API OpenAI-compatible.
- Razonamiento y modo «thinking»: estado no determinado en la tarjeta del paquete.
- Tool calling / function calling: estado no determinado.
- Soporte de agentes y razonamiento multi-paso: estado no determinado; existe una puerta de correccion `agent` definida pero sin medicion registrada.
- Capacidades multilingues: no disponibles.
- Vision: el modelo de origen soporta entrada de imagen, pero Loom no la soporta en este paquete (marcado como no soportado).
- Audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Concurrencia: 1 peticion simultanea; limite de 4.096 tokens de salida por peticion.
- Contexto efectivo: 40.960 tokens por peticion.

## Casos de uso

- Inferencia local en Strix Halo: ejecutar un MoE de 35B/3B activos en un APU AMD Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, aprovechando que solo se activan 3B parametros por token para reducir el ancho de banda de memoria necesario.
- Servidor compatible con OpenAI en estacion de trabajo: exponer `/v1/chat/completions` en `127.0.0.1:8080` para integrar el modelo en clientes y frameworks que ya hablan el protocolo OpenAI, sin reescribir la capa de integracion.
- Asistencia de codigo y generacion de texto en local: usar la ventana de 40.960 tokens para pegar ficheros completos o varios modulos y pedir refactorizaciones o explicaciones, con la salida limitada a 4.096 tokens.
- Analisis de documentos largos de hasta ~40k tokens: resumen, extraccion de datos o preguntas sobre contratos, informes o documentacion tecnica en una unica peticion, sin troceado.
- Evaluacion de runtimes alternativos a llama.cpp: comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF mediante las puertas `golden`, `compare` y `kl`, una vez que estas se midan en gfx1151.
- Prototipado de modelos sin censura: la variante abliterated permite explorar respuestas sin rechazo en entornos de investigacion controlados, con la advertencia de que el estado de las capacidades de tool calling y razonamiento no esta determinado.
- Pruebas de integracion continua de kernels: usar `kernel_tests` y el resto de puertas de `loom-benchmark` para validar cambios en el generador `loom-port` contra implementaciones de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) «no se han vuelto a medir» y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como «not yet re-measured». Tampoco hay latencia ni throughput publicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros en Q4_K_M (aproximadamente 4,5 bits por peso) el peso del checkpoint ronda los 19-20 GB, mas overhead de contexto y pool de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), con memoria unificada; es el unico dispositivo para el que el paquete esta construido.
- GPU NVIDIA: no soportadas por este paquete (kernels generados para AMD).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `c78994a957` de loom-port), Lemonade (`lemonade pull`), y `loom-fetch` para descargar los programas.
- Advertencia de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom | 35B totales / 3B activos | 40.960 | Loom (hrx-loom, AMD gfx1151) | MIT | Paquete de despliegue, no pesos nuevos; runtime en borrador |
| Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF | 35B / 3B activos | no disponible | llama.cpp y compatibles GGUF | no disponible | Checkpoint de origen; misma cuantizacion UD-Q4_K_M |
| Qwen4-35B-A3B (modelo original) | 35B / 3B activos | no disponible | GGUF, safetensors | no disponible | Version no abliterated; soporta entrada de imagen |

No se dispone de modelos comparables adicionales con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957`, construido contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven todavia.
- Sin mediciones: todas las puertas de correccion y el rendimiento en Strix Halo estan sin medir; no hay evidencia registrada de fidelidad frente a llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo figuran como «not determined».
- Vision no soportada por Loom aunque el modelo de origen si la tenga.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens.
- Modelo abliterated: la supresion de rechazos aumenta el riesgo de respuestas inapropiadas o poco fiables; no se documentan evaluaciones de seguridad.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base y del checkpoint de origen no se detalla; conviene verificarla antes de uso comercial.
- Idiomas soportados no documentados.
- Paquete con 0 descargas y 0 likes, creado y actualizado el 2026-12-17; sin validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwara-Qwen4-35B-A3B-Unsloth-abliterated-loom
- Checkpoint de origen: https://huggingface.co/Qwara/Qwen4-35B-A3B-Unsloth-abliterated-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit c78994a957): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
