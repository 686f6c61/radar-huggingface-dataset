# loom-draft/tobil-qmd-query-expansion-1.7B-loom

## Resumen

`loom-draft/tobil-qmd-query-expansion-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `tobil/qmd-query-expansion-1.7B-gguf`, concretamente el fichero `qmd-query-expansion-1.7B-q4_k_m.gguf`. Lo publica el usuario `loom-draft` y su proposito es portar un modelo afinado para expansion de consultas (query expansion) al runtime Loom de AMD, orientado a GPUs ROCm como la Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo base se presenta como un afinado de Qwen3-1.7B (la orden de ejemplo de `loom-serve` usa el identificador `Qwen/Qwen3-1.7B` y el despliegue se llama `Qwen3-1.7B`), por lo que se trata de un transformer denso de aproximadamente 1.700 millones de parametros con una ventana de contexto configurada de 40.960 tokens en este paquete. Su relevancia es acotada pero clara: demuestra la cadena de herramientas `loom-port` para ejecutar GGUF cuantizados sobre ROCm sin reentrenar, y sirve como caso de prueba de un runtime experimental.

La publicacion esta marcada explicitamente como "Draft runtime": los programas se generaron con un commit de `loom-port` (`c78994a957`) contra una revision concreta de `ROCm/hrx-system` (`4804a0259e`) con backports propios, y ni `hrx-loom 0.3.0` ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde ese mismo commit. Ademas, todas las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B; detalles de capas no disponibles) |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF `qmd-query-expansion-1.7B-q4_k_m.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en programas Loom (`program/*.loom`, `weights.loom`) |
| Tamano del repositorio | 0,0 GB (segun la ficha de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Modelo base | `tobil/qmd-query-expansion-1.7B-gguf` @ `7816de0` |
| Hardware objetivo | AMD ROCm, gfx1151 (Strix Halo) |
| Descargas / likes | 67 / 0 |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo afinado: se indica unicamente que el checkpoint GGUF de origen es `tobil/qmd-query-expansion-1.7B-gguf` y que el paquete Loom se genera con `loom-port` "the generator alone, no LLM in the loop", es decir, sin reentrenamiento ni modificacion de pesos. El identificador de ejemplo `Qwen/Qwen3-1.7B` y el nombre del preset sugieren que la base es Qwen3-1.7B, un transformer denso con atencion causal estandar, pero no se aportan datos de numero de capas, dimensiones, cabezas de atencion ni de la composicion del dataset de afinado.

Tampoco se documentan datos de entrenamiento: no hay numero de tokens, composicion del corpus, ni si hubo RLHF, DPO o SFT. El proposito declarado del modelo base es la expansion de consultas, una tarea de recuperacion de informacion en la que el modelo reescribe o amplia una consulta del usuario en variantes mas ricas para mejorar la recuperacion en un motor de busqueda o un sistema RAG.

La innovacion tecnica relevante no esta en el modelo sino en el empaquetado: `loom-port` genera kernels y programas `.loom` especificos para el runtime `hrx-system` de AMD, con soporte de lectura de logits en host (`llm.logits`), decisiones (choice, score, noul probabilities), y un conjunto de puertas de verificacion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida contra llama.cpp token a token.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Expansion de consultas: tarea principal del afinado del modelo base, orientada a reescritura y ampliacion de queries para busqueda y RAG.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos de 1k-32k tokens segun las pruebas de referencia que menciona la tarjeta.
- Soporte de tool calling: no determinado ("not determined" en la tabla de caracteristicas).
- Modo de razonamiento / thinking: no determinado.
- Razonamiento multi-paso y agentes: no determinado; existe una puerta de verificacion `agent` para bucles de tool calling multi-turno, pero sin resultados registrados.
- Sampling: no determinado (la puerta `sampling` cubre temperature, top_k, seed, min_p y penalizaciones en paquetes que las tengan).
- Vision: no aplicable.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Expansion de consultas en buscadores internos: el modelo reescribe una consulta corta del usuario en varias formulaciones equivalentes para lanzarlas contra un indice elasticsearch o similar, mejorando el recall; su tamano de 1,7B y su contexto de 40.960 tokens permiten incluir el historial de la conversacion o fragmentos de documentos previos en la peticion.
- Pipeline RAG con reescritura de preguntas: antes de la recuperacion, el modelo reformula la pregunta del usuario usando el contexto de los turnos anteriores para resolver referencias anafoicas ("eso", "lo anterior") y generar terminos de busqueda adicionales.
- Generacion de variantes para evaluacion de recuperacion: en un banco de pruebas de IR, el modelo produce automaticamente N variantes por consulta para medir la sensibilidad del sistema de recuperacion a la formulacion.
- Prototipado en hardware AMD Strix Halo: desarrolladores que quieren ejecutar modelos GGUF sobre la Ryzen AI Max+ 395 con ROCm pueden usar este paquete como referencia de despliegue con `loom-serve` y Lemonade.
- Pruebas de conformidad de runtimes: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`) pensadas para verificar que un runtime Loom reproduce la salida de llama.cpp token a token, util en integracion continua de motores de inferencia.
- Servicio de chat ligero de un solo usuario: con 1 peticion concurrente y 4.096 tokens de salida maxima, encaja en un asistente local de uso personal o en una demo, no en un servicio multi-tenant.
- Etiquetado y normalizacion de consultas: clasificar y reescribir consultas de un catalogo o un helpdesk antes de pasarlas a un motor de busqueda o a un LLM mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 1,7B parametros en Q4_K_M, la huella de pesos ronda el orden de 1 GB, pero la tarjeta no publica cifras de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm; el paquete esta generado contra `ROCm/hrx-system` @ `4804a0259e`.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD de escritorio; el paquete Loom solo se ha generado para el backend ROCm/gfx1151.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/tobil-qmd-query-expansion-1.7B-loom`). Con la version publicada de `hrx-loom 0.3.0` y Lemonade los programas no se pueden servir todavia: hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas: el checkpoint GGUF original (`tobil/qmd-query-expansion-1.7B-gguf`) puede ejecutarse con llama.cpp, pero el paquete Loom no es portable a vLLM, TGI ni Ollama.
- Ajustes recomendados en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/tobil-qmd-query-expansion-1.7B-loom` | 1,7B | 40.960 tokens | Loom (ROCm, gfx1151) | MIT | Paquete draft, solo 1 peticion concurrente, sin mediciones |
| `tobil/qmd-query-expansion-1.7B-gguf` | 1,7B | no disponible | GGUF (llama.cpp) | MIT (segun el paquete derivado) | Checkpoint de origen, sin modificar |
| Qwen3-1.7B | 1,7B | no disponible en la informacion | safetensors / GGUF | no disponible en la informacion | Base probable del afinado, segun el identificador usado en los ejemplos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de un commit concreto de `loom-port` con backports sobre `ROCm/hrx-system`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos sin compilar `loom-serve` desde ese commit.
- Ausencia total de mediciones: rendimiento y todas las puertas de correccion estan sin re-medir en Strix Halo; no hay evidencia publicada de que la salida coincida con llama.cpp.
- Concurrencia limitada a 1 peticion: no es apto para servir a varios usuarios simultaneamente.
- Salida maxima de 4.096 tokens: insuficiente para tareas de generacion larga.
- Tool calling, razonamiento y sampling sin determinar: no se debe asumir soporte de function calling ni de modo thinking en produccion.
- Idiomas no especificados: no hay garantia de comportamiento fuera del idioma o idiomas del afinado.
- Modelo especializado en expansion de consultas: es un afinado de tarea concreta; su uso como asistente general no esta validado.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 1,7B afinado para reescritura de queries, puede introducir terminos no presentes en la consulta original.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom/ROCm cuyas condiciones no se detallan en la ficha.
- Repositorio de 0,0 GB segun Hugging Face: conviene verificar que los ficheros de pesos (`weights.loom`) se descargan correctamente con `loom-fetch`, que comprueba los sha256 de `model.json.lock`.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom de grabacion de video y la marca de ropa Loom), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/tobil-qmd-query-expansion-1.7B-loom
- Modelo base en Hugging Face: https://huggingface.co/tobil/qmd-query-expansion-1.7B-gguf
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de generacion: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
