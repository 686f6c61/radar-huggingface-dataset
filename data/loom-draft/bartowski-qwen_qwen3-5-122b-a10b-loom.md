# loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom` es un paquete de despliegue para el runtime Loom de AMD, generado a partir del checkpoint GGUF `Qwen_Qwen3.5-122B-A10B-IQ2_S.gguf` publicado por bartowski (cuantizacion IQ2_S del modelo Qwen3.5-122B-A10B de Qwen). No es un modelo nuevo: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json` mediante la herramienta `loom-port`, sin intervencion de un LLM en el proceso de generacion.

El paquete esta pensado para ejecutar el modelo en GPUs AMD con arquitectura gfx1151, en concreto el Ryzen AI Max+ 395 "Strix Halo", exponiendo una API compatible con OpenAI (`/v1/chat/completions`). La relevancia actual es acotada: se trata de un runtime en estado draft que no puede servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde un commit concreto de `loom-port`.

El modelo subyacente es un MoE de 122B parametros totales con 10B activos, cuantizado a IQ2_S, lo que permite ajustarlo a memoria unificada de un SoC con GPU integrada. La licencia declarada es MIT y el repositorio ocupa 0.0 GB segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-122B-A10B; MoE segun el nombre del checkpoint) |
| Parametros totales | 122B (segun el identificador del modelo base) |
| Parametros activos | 10B (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom) |
| Tipos de cuantizacion | IQ2_S (GGUF de origen); el paquete Loom usa pesos `weights.loom` generados desde ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `bartowski/Qwen_Qwen3.5-122B-A10B-GGUF` @ `fec8b22` |
| Version de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo Qwen3.5-122B-A10B: la model card solo describe el proceso de conversion. Por el identificador del checkpoint se deduce una arquitectura Mixture-of-Experts con 122B parametros totales y 10B activos por token, pero no se proporcionan detalles sobre numero de capas, dimensiones, mecanismo de atencion ni funcion de activacion.

Tampoco se documentan datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento. La unica innovacion tecnica descrita es propia del runtime, no del modelo: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, y el runtime expone opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida frente a llama.cpp, pero ninguno tiene medicion registrada todavia en Strix Halo.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y maximo de 4.096 tokens de salida.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalties): "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Strix Halo: ejecutar un MoE de 122B con 10B activos cuantizado a IQ2_S en un Ryzen AI Max+ 395 usando `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`, aprovechando la memoria unificada del SoC para evitar depender de GPUs discretas.
- Servicio compatible con OpenAI en red local: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) contra `127.0.0.1:8080` sin adaptadores adicionales.
- Evaluacion comparativa de runtimes AMD: el paquete incluye gates de correccion frente a llama.cpp (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`), lo que lo hace adecuado como banco de pruebas para validar la fidelidad numerica de Loom en gfx1151.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola llamada.
- Prototipado de asistentes conversacionales multi-turno: la API de chat con historial de mensajes permite iterar sobre prompts y plantillas de conversacion, siempre con concurrencia 1 y hasta 4.096 tokens de respuesta.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom` facilita la distribucion del paquete en entornos que ya usan Lemonade como gestor de modelos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia" para este paquete, y que ninguno de los gates de correccion tiene ejecucion registrada.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada del SoC.
- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es IQ2_S de un MoE de 122B, lo que condiciona el requisito de memoria pero no se publica cifra concreta.
- GPUs recomendadas: unicamente Strix Halo / gfx1151 segun la model card; no se documentan otras GPU AMD ni NVIDIA.
- Cabe en GPU consumer: si, en el SoC Strix Halo con memoria unificada; no hay datos para GPUs discretas consumer.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`) y Lemonade. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir este paquete todavia; es necesario compilar `loom-serve` desde el commit `85a695125d5336f3c8181ad08d9732ee4263f94f` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponible; no hay mediciones registradas.
- Descarga del paquete: `loom-fetch huggingface:loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom:chat --output=Qwen3.5-122B-A10B`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom` | 122B totales / 10B activos | 40.960 tokens (preset Loom) | Sin mediciones registradas | MIT | Paquete Loom en HF; runtime draft, requiere compilar `loom-serve` |
| `bartowski/Qwen_Qwen3.5-122B-A10B-GGUF` | 122B totales / 10B activos | no disponible | No publicado en la informacion disponible | MIT (heredada) | GGUF en HF; ejecutable con llama.cpp y runtimes GGUF |
| Qwen3.5-122B-A10B (modelo upstream de Qwen) | 122B totales / 10B activos | no disponible | No publicado en la informacion disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Estado draft del runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Paquete sin validar: todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de fidelidad frente a llama.cpp.
- Rendimiento sin medir: no existen mediciones de latencia ni throughput para este paquete en gfx1151.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "not determined".
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la admite.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir cargas con multiples usuarios concurrentes.
- Contexto efectivo limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens por preset.
- Compatibilidad de hardware restringida a AMD gfx1151 (Strix Halo); no se documenta soporte para otras GPU.
- Cuantizacion IQ2_S: es una cuantizacion muy agresiva, con la perdida de calidad asociada que no se ha medido en este paquete.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia MIT declarada en el paquete; la licencia del modelo upstream de Qwen no se detalla en la informacion disponible, por lo que conviene verificar las condiciones antes de uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3.5-122B-A10B-loom
- Checkpoint GGUF base: https://huggingface.co/bartowski/Qwen_Qwen3.5-122B-A10B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
