# loom-draft/tobil-qmd-query-expansion-1.7B-loom

## Resumen

`loom-draft/tobil-qmd-query-expansion-1.7B-loom` es un paquete Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `tobil/qmd-query-expansion-1.7B-gguf`, concretamente el fichero `qmd-query-expansion-1.7B-q4_k_m.gguf`. El autor del paquete es `loom-draft`, y el modelo base procede del usuario `tobil` de Hugging Face. El paquete esta pensado para servir el modelo sobre hardware AMD mediante `loom-serve` y la pila ROCm/hrx-system, con soporte experimental para la APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151).

El modelo subyacente es un Qwen3 de 1.7B de parametros, segun se deduce del identificador del checkpoint y del nombre de modelo usado en los ejemplos (`Qwen/Qwen3-1.7B`), especializado en expansion de consultas (query expansion), es decir, reescribir o ampliar una consulta de busqueda para mejorar la recuperacion. El paquete Loom no modifica los pesos: los programas generados implementan la inferencia sobre el GGUF original y exponen una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada pero tecnica: es un ejemplo temprano del ecosistema Loom para ejecutar GGUF en GPUs AMD sin pasar por llama.cpp, con ventana de contexto de 40.960 tokens por peticion y una concurrencia de 1 peticion simultanea. El paquete se marca explicitamente como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, segun el identificador del checkpoint y el nombre de modelo `Qwen/Qwen3-1.7B`; no detallada en la informacion disponible) |
| Parametros totales | 1,7B (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (fichero `qmd-query-expansion-1.7B-q4_k_m.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas Loom (`.loom`) y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Backend | ROCm/hrx-system con `loom-serve` (AMD) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: es un port generado automaticamente con `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (commit `4804a0259e`) a partir del GGUF `qmd-query-expansion-1.7B-q4_k_m.gguf` del repositorio `tobil/qmd-query-expansion-1.7B-gguf` (revision `7816de0`). El proceso de generacion no usa un LLM en el bucle, segun la model card. Los artefactos incluyen `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` con bloqueo de hashes sha256 e `info.json` con las mediciones.

La arquitectura del modelo subyacente corresponde a la familia Qwen3 de 1,7B parametros, un transformer denso; la informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El checkpoint esta afinado para expansion de consultas, una tarea de reescritura de queries orientada a motores de recuperacion. Las innovaciones tecnicas destacables del paquete Loom son la generacion de kernels y programas especificos para el dispositivo AMD, el soporte de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y expansion de consultas (tarea principal del checkpoint).
- API compatible con OpenAI para chat completions.
- Ventana de contexto de 40.960 tokens por peticion.
- Maximo de 4.096 tokens de salida por peticion.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado" en la model card.
- Sampling (temperature, top_k, seed): estado "no determinado" en la model card.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Expansion de consultas en motores de busqueda: el modelo reescribe una consulta corta del usuario en variantes mas ricas para mejorar el recall de un sistema de recuperacion (BM25, busqueda vectorial o hibrida). Su ventana de 40.960 tokens permite pasar documentos o historial de consultas como contexto.
- Reescritura de queries en pipelines RAG: antes de la recuperacion, el modelo amplia la pregunta del usuario con sinonimos y terminos relacionados; se integra via API compatible con OpenAI en el flujo de preprocesado.
- Servicio local en APU AMD Strix Halo: el paquete esta generado para gfx1151 y se sirve con `loom-serve`, lo que permite ejecutar el modelo en un Ryzen AI Max+ 395 sin GPU dedicada, con memoria de pool fija para evitar crecimiento elastico.
- Prototipado de inferencia GGUF sobre ROCm: util para evaluar el ecosistema Loom frente a llama.cpp en el mismo GGUF, con puertas de correccion (kernel_tests, golden, compare, kl, sampling, logits) definidas aunque aun sin mediciones registradas.
- Indexacion y enriquecimiento de catalogos: dado un titulo o descripcion breve, el modelo genera terminos de busqueda alternativos para alimentar un indice; el limite de 4.096 tokens de salida es suficiente para lotes de expansiones.
- Integracion en asistentes de documentacion tecnica: el modelo puede reformular preguntas ambiguas de desarrolladores en consultas precisas antes de buscar en la documentacion, con el contexto de 40k tokens para incluir fragmentos previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 1,7B en Q4_K_M ocupa del orden de 1-1,5 GB de pesos, pero la informacion proporcionada no da cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags `strix-halo` y la seccion de rendimiento.
- Compatibilidad con GPU consumer: el paquete esta orientado a AMD via ROCm/hrx-system; no se indica soporte para NVIDIA ni para GPUs consumer AMD concretas.
- Despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/tobil-qmd-query-expansion-1.7B-loom`), aunque la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Opciones de despliegue alternativas (llama.cpp, vLLM, Ollama, TGI): no disponibles para este paquete; el GGUF base podria usarse con llama.cpp, pero no se documenta en la informacion proporcionada.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/tobil-qmd-query-expansion-1.7B-loom` | 1,7B | 40.960 tokens | Paquete Loom (GGUF Q4_K_M) | MIT | Runtime draft para AMD Strix Halo; sin mediciones |
| `tobil/qmd-query-expansion-1.7B-gguf` | 1,7B | no disponible | GGUF | MIT (heredada) | Checkpoint base sin empaquetar; ejecutable con llama.cpp |
| Qwen3-1.7B | 1,7B | no disponible en la informacion | safetensors / GGUF | no disponible en la informacion | Modelo generalista de la misma familia; no especializado en expansion de consultas |

No hay datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin mediciones de rendimiento ni de correccion: todas las puertas de correccion y la comparativa frente a llama.cpp en Strix Halo aparecen como no re-medidas, por lo que no hay evidencia registrada de calidad.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico paralelo.
- Maximo de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Tool calling, razonamiento y sampling sin determinar en la model card.
- Idiomas soportados no disponibles; el modelo base es Qwen3, pero no se documenta cobertura linguistica del checkpoint afinado.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo de 1,7B afinado para expansion de consultas, su uso fuera de esa tarea no esta validado.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes (ROCm/hrx-system, loom-port) cuyas licencias no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los artefactos no estan subidos o son de muy reciente creacion (fecha 2026-12-15).
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al ecosistema Loom de AMD; no aportan informacion tecnica relevante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/tobil-qmd-query-expansion-1.7B-loom
- Checkpoint base: https://huggingface.co/tobil/qmd-query-expansion-1.7B-gguf
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
