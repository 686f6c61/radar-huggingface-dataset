# loom-draft/HuggingFaceBio-Carbon-8B-loom

## Resumen

`loom-draft/HuggingFaceBio-Carbon-8B-loom` es un paquete de ejecucion en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `HuggingFaceBio/Carbon-8B-GGUF` (`carbon-8b-q4_k_m.gguf`). Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), apuntando al ecosistema Loom de AMD sobre ROCm/hrx-system.

El modelo subyacente es Carbon-8B, un modelo de 8.000 millones de parametros cuantizado en Q4_K_M, orientado a ejecucion local en hardware AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 32.768 tokens por peticion, maximo de 4.096 tokens de salida y concurrencia de 1 peticion.

Es relevante ahora porque ilustra el estado incipiente del runtime Loom: el propio autor advierte de que se trata de un "draft runtime" generado desde un commit concreto de `loom-port`, no servible todavia por hrx-loom 0.3.0 publicado ni por Lemonade, y con todas las puertas de correccion y rendimiento pendientes de re-medicion. Es, por tanto, un artefacto experimental de portabilidad, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Carbon-8B, pesos en GGUF; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | HuggingFaceBio/Carbon-8B-GGUF @ `4a5102d` |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Carbon-8B en la documentacion proporcionada: no se indica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo RLHF/DPO. El paquete Loom no modifica el checkpoint: genera kernels y programas a partir del GGUF `carbon-8b-q4_k_m.gguf` mediante `loom-port`.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: Loom compila el GGUF a programas `.loom` ejecutables sobre ROCm/hrx-system, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye `llm_config.json`, `tokenizer.json`, `info.json` y `REPORT.md` con la metodologia de medicion. No consta decodificacion especulativa (marcada como "not applicable").

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de 32.768 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- Tool calling: estado "not determined" (no verificado en este paquete).
- Razonamiento / modo thinking: estado "not determined".
- Razonamiento con esfuerzo configurable (reasoning effort): estado "not determined".
- Sampling configurable: estado "not determined".
- Vision: no aplicable.
- Audio (entrada/salida): no aplicable.
- Decodificacion especulativa: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente local en equipos con AMD Strix Halo: el paquete esta pensado para ejecutarse en el Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, de modo que un desarrollador puede servir un chat compatible con OpenAI en local sin GPU NVIDIA.
- Prototipado de integraciones OpenAI-compatible: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente (SDK de OpenAI, frameworks de agentes) a `http://127.0.0.1:8080` para validar flujos antes de migrar a otro backend.
- Evaluacion de la cadena de herramientas Loom: util para quien quiera medir la fidelidad numerica de los kernels generados frente a llama.cpp mediante las puertas `golden`, `compare`, `kl` y `logits`, aunque en este paquete todas estan pendientes de re-medicion.
- Procesamiento de documentos de hasta 32k tokens en local: la ventana de 32.768 tokens permite resumir o extraer informacion de documentos medianos en un equipo de escritorio con GPU integrada AMD.
- Generacion de codigo en local (con reservas): un modelo de 8B en Q4_K_M es adecuado para autocompletado y asistencia de codigo en entornos sin acceso a la nube, siempre que se valide la calidad, ya que no hay benchmarks publicados.
- Experimentacion con cuantizacion Q4_K_M: permite comparar el comportamiento del mismo GGUF entre llama.cpp y el runtime Loom en el mismo hardware, usando el `REPORT.md` y las puertas de correccion como referencia.
- Despliegue en Lemonade: el autor documenta `lemonade pull loom-draft/HuggingFaceBio-Carbon-8B-loom`, si bien advierte de que la version publicada de Lemonade aun no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que los resultados para Strix Halo (gfx1151) "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay comparativa de rendimiento frente a llama.cpp con valores numericos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 8B en Q4_K_M ocupa del orden de 5 GB de pesos; el paquete no publica cifras de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta orientado a AMD (ROCm/hrx-system, `--device=amdgpu://`).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit de loom-port `c78994a957`), Lemonade (con la salvedad de que la version publicada aun no sirve estos programas) y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp estan pendientes.
- Nota de compilacion: hasta que una release de hrx-loom incluya la revision necesaria, hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de 8B, y no hay benchmarks publicados que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| HuggingFaceBio-Carbon-8B-loom (este) | 8B | 32.768 | MIT | Draft runtime, sin re-medir |
| HuggingFaceBio/Carbon-8B-GGUF (base) | 8B | no disponible | no disponible | Checkpoint GGUF de referencia |
| Alternativas 8B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con un commit concreto de `loom-port` y no los sirven hrx-loom 0.3.0 publicado ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de la cadena de verificacion estan pendientes de re-medicion, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni similares, ni mediciones de rendimiento en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento, sampling y esfuerzo de razonamiento figuran como "not determined".
- Concurrencia limitada a 1 peticion, lo que descarta escenarios de servidor con carga simultanea.
- Maximo de 4.096 tokens de salida por peticion, inferior a la ventana de contexto de 32.768.
- Sin soporte de vision ni audio (marcados como no aplicables).
- Idiomas soportados no disponibles; no se puede asumir un buen comportamiento multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al tratarse de un modelo de 8B cuantizado en Q4_K_M, conviene validar las salidas antes de usarlas en produccion.
- Licencia MIT: permisiva para uso comercial, pero el aviso de draft runtime y la ausencia de verificacion hacen desaconsejable su uso en produccion sin pruebas propias.
- Repositorio vacio en cuanto a tamano (0.0 GB) y sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/HuggingFaceBio-Carbon-8B-loom
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-8B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
