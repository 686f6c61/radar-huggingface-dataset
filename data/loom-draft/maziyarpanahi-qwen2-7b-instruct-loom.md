# loom-draft/MaziyarPanahi-Qwen2-7B-Instruct-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen2-7B-Instruct-loom` es un paquete de despliegue para la plataforma Loom (de ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado Q4_K_M de Qwen2-7B-Instruct, en la version publicada por MaziyarPanahi. No es un modelo nuevo: es una reexportacion del mismo modelo base en un formato propietario de Loom (`.loom` y `model.json`) generada automaticamente con la herramienta `loom-port`, sin ningun LLM en el proceso de generacion.

El modelo subyacente es Qwen2-7B-Instruct, un transformer denso de 7.000 millones de parametros desarrollado por Alibaba Qwen, con 32.768 tokens de contexto, orientado a instrucciones y conversacion. La relevancia de este paquete concreto es que permite ejecutar ese modelo sobre GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395) mediante `loom-serve` o Lemonade, ofreciendo una API compatible con OpenAI.

El paquete lleva la etiqueta de "draft runtime": fue generado contra una revision concreta de `loom-port` (`40c6eb6cf9`) y de `hrx-system` (`4804a0259e`), y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado en `.loom` (`program/*.loom`, `weights.loom`), mas `tokenizer.json`, `llm_config.json`, `model.json` y `info.json` |
| Tamano maximo de salida | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Herramienta de generacion | `loom-port` commit `40c6eb6cf9` |
| Revision de `hrx-system` | `4804a0259e` |
| Checkpoint fuente | `MaziyarPanahi/Qwen2-7B-Instruct-GGUF` @ `8cd2893`, archivo `Qwen2-7B-Instruct.Q4_K_M.gguf` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente, Qwen2-7B-Instruct, es un transformer denso de 7.000 millones de parametros de la familia Qwen2 de Alibaba. Este paquete no modifica los pesos: el checkpoint GGUF Q4_K_M se toma tal cual de `MaziyarPanahi/Qwen2-7B-Instruct-GGUF` y se traduce a programas `.loom` mediante `loom-port`, una herramienta de generacion de kernels y runtime para Loom.

La innovacion tecnica de este paquete no esta en el modelo sino en la capa de ejecucion: `loom-port` genera kernels especificos para la GPU objetivo (en este caso gfx1151, Strix Halo) y un `model.json` con los ficheros fuente fijados por sha256, que `loom-fetch` verifica. El paquete incluye ademas un `REPORT.md` con la metodologia de medida y un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, entre otras) pensadas para comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF. En esta publicacion todas esas puertas aparecen como "not yet re-measured" en Strix Halo. No se dispone de datos sobre el entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens configurada en el preset.
- Soporte de un unico request concurrente (sin paralelismo).
- Tool calling: no aplicable segun la tabla de caracteristicas del paquete.
- Razonamiento o modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): marcado como "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede conectarse sin cambios en el codigo.
- Prototipado de aplicaciones de chat sobre GPU AMD: al estar empaquetado como `.loom` con kernels generados para gfx1151, permite validar cargas de trabajo de inferencia en hardware AMD sin depender de CUDA.
- Procesamiento de documentos de hasta 32k tokens: la ventana de contexto admite resumir, extraer informacion o responder preguntas sobre documentos largos en una sola peticion.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion disenadas para contrastar la salida de Loom con llama.cpp sobre el mismo GGUF (tokens greedy, top-5 log-probs, KL de probabilidades), lo que lo hace util como banco de pruebas para validar el runtime.
- Integracion en pipelines de generacion de texto por lotes con un solo hilo de ejecucion: dado que la concurrencia es de 1 peticion, encaja en flujos secuenciales donde la latencia por peticion importa mas que el throughput agregado.
- Entorno de desarrollo y pruebas de la herramienta `loom-port`: el paquete sirve como caso de referencia del generador, con `model.json.lock`, `info.json` y `REPORT.md` documentando versiones y medidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, entre otras) figuran sin medicion registrada.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es Q4_K_M de un modelo de 7B, pero no se publica el consumo medido.
- GPU recomendadas: no disponible; el paquete esta generado especificamente para gfx1151.
- Compatibilidad con GPU consumer: no disponible; el empaquetado `.loom` esta atado a la arquitectura AMD de destino.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen2-7B-Instruct-loom`) y descarga con `loom-fetch huggingface:loom-draft/MaziyarPanahi-Qwen2-7B-Instruct-loom:chat`.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponible; las medidas para Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MaziyarPanahi-Qwen2-7B-Instruct-loom (este) | 7B | 32.768 | `.loom` (GGUF Q4_K_M empaquetado) | MIT | Runtime Loom, GPU AMD gfx1151, borrador |
| MaziyarPanahi/Qwen2-7B-Instruct-GGUF | 7B | 32.768 | GGUF | MIT | Checkpoint fuente, ejecutable con llama.cpp |
| Qwen2-7B-Instruct (original) | 7B | 32.768 | safetensors | Qwen (no disponible en la informacion) | Modelo base de Alibaba Qwen |

La comparativa se limita a variantes del mismo modelo porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Paquete en estado de borrador: las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Sin evidencia de correccion registrada: todas las puertas de correccion aparecen como "not yet re-measured" en Strix Halo, por lo que no hay verificacion publicada frente a llama.cpp.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de trabajo con paralelismo real.
- Tool calling, modo de razonamiento, decodificacion especulativa, vision y audio estan marcados como no aplicables.
- El comportamiento del muestreo (temperature, top_k, seed) figura como "not determined".
- Sin datos de benchmarks ni de rendimiento medido.
- Riesgo de alucinacion y sesgos propios del modelo base: no se documentan en la informacion proporcionada.
- La licencia MIT del paquete no sustituye a las condiciones del modelo base; no se detallan restricciones adicionales en la informacion disponible.
- El paquete esta atado a la arquitectura AMD gfx1151 y a revisiones concretas de las herramientas; cambios de version pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen2-7B-Instruct-loom
- Checkpoint fuente: https://huggingface.co/MaziyarPanahi/Qwen2-7B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
