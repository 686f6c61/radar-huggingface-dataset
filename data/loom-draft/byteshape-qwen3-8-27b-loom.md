# loom-draft/byteshape-Qwen3.8-27B-loom

## Resumen

`loom-draft/byteshape-Qwen3.8-27B-loom` es un paquete de ejecucion para el runtime AMD Loom del checkpoint GGUF `byteshape/Qwen3.8-27B-GGUF` (concretamente la cuantizacion `Qwen3.8-27B-IQ4_XS-3.84bpw.gguf`). No es un modelo nuevo ni un fine-tuning: es un artefacto generado con la herramienta `loom-port` (commit `c78994a957`) que traduce los pesos y programas del GGUF a programas `.loom` y una tarjeta `model.json`, pensados para ejecutarse sobre GPU AMD via ROCm/hrx-system.

El modelo subyacente es Qwen3.8-27B, un transformer de 27.000 millones de parametros de la familia Qwen3.8, distribuido en formato GGUF con cuantizacion IQ4_XS de aproximadamente 3,84 bits por peso. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`) y esta orientado al hardware AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con 40.960 tokens de contexto por peticion y 1 peticion concurrente.

Su relevancia es acotada pero tecnica: demuestra la portabilidad de un checkpoint GGUF de 27B a un runtime alternativo a llama.cpp sobre GPU AMD integrada, con verificacion de correctitud por gates (kernel_tests, golden, kl, agent, sampling, etc.). El estado es de borrador: el runtime publicado (hrx-loom 0.3.0) y Lemonade aun no pueden servir estos programas, y la mayoria de gates no tienen mediciones registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); no se detalla en la informacion disponible |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | IQ4_XS, 3,84 bits por peso (`Qwen3.8-27B-IQ4_XS-3.84bpw.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); programas `.loom` y `weights.loom` en este paquete |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Strix Halo (gfx1151), ROCm/hrx-system |
| Tamano del repo | 0,0 GB (sin pesos descargados en el repo) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El checkpoint base es un transformer de la familia Qwen3.8 con 27.000 millones de parametros, cuantizado a IQ4_XS (3,84 bpw) en formato GGUF. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento; tampoco se especifica si la arquitectura emplea atencion lineal, decodificacion especulativa u otras innovaciones. La model card del paquete Loom marca la decodificacion especulativa como "not applicable".

Lo especifico de este repositorio es la capa de ejecucion: `loom-port` genera, a partir del GGUF sin modificar, un conjunto de programas `.loom`, un `weights.loom`, un `tokenizer.json`, un `llm_config.json` y un `model.json` con hashes SHA-256 de los ficheros fuente. El paquete se construyo contra ROCm/hrx-system `4804a0259e` con backports de runtime de loom-port, y el servidor `loom-serve` se arranca con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado). La model card indica que la vision del modelo original existe aguas arriba, pero Loom no la soporta.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Soporte de tool calling: marcado como "not determined" en la model card (sin verificar).
- Razonamiento / modo thinking: marcado como "not determined"; el esfuerzo de razonamiento tambien sin determinar.
- Muestreo (temperature, top_k, seed, penalizaciones): marcado como "not determined".
- Vision / entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Audio: no aplicable.
- Multilingue: no disponible en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Asistente conversacional local sobre GPU AMD integrada: el paquete permite servir un modelo de 27B en un Ryzen AI Max+ 395 con 40.960 tokens de contexto, util para prototipos de chat en equipos sin GPU dedicada de gran VRAM.
- Evaluacion de portabilidad de GGUF a runtimes alternativos: sirve para comparar la salida de Loom frente a llama.cpp sobre el mismo checkpoint mediante los gates `golden`, `compare` y `kl`.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o consultar documentos de decenas de miles de tokens en una sola peticion, aunque limitado a una peticion concurrente.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/byteshape-Qwen3.8-27B-loom` como via de despliegue, pensada para entornos de escritorio con backend AMD.
- Desarrollo de kernels y validacion numerica: los gates `kernel_tests`, `logits` y `decision` permiten verificar que los kernels generados reproducen la matematica exacta del modelo en f32.
- Pruebas de agentes multi-turno: el gate `agent` contempla un bucle de tool calling multi-turno con reutilizacion de historial y renderizado exacto del prompt, aunque el soporte de tool calling en el propio paquete esta sin determinar.
- Benchmarking de inferencia en Strix Halo: la model card incluye una seccion de rendimiento frente a llama.cpp (aunque las mediciones para este paquete aun no se han repetido).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de gates de correctitud (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision), pero todos figuran como "not yet re-measured" para Strix Halo. Tampoco hay mediciones de rendimiento frente a llama.cpp para este paquete.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm/hrx-system.
- VRAM estimada: no disponible de forma explicita; el checkpoint IQ4_XS de 27B a 3,84 bpw ocupa del orden de 13 GB en pesos, mas overhead de contexto y pool fijo.
- GPU consumer: el paquete esta pensado para GPU integrada AMD Strix Halo; no se indica soporte para NVIDIA ni para RTX 4090.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 via pipx) o Lemonade; el runtime publicado aun no sirve estos programas, por lo que hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Ajustes de ejecucion: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (pool de memoria reservado por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| byteshape-Qwen3.8-27B-loom (este) | 27B | 40.960 tokens | `.loom` + GGUF IQ4_XS | MIT | Runtime AMD Loom, borrador, 1 peticion concurrente |
| byteshape/Qwen3.8-27B-GGUF | 27B | no disponible | GGUF (IQ4_XS 3,84 bpw) | MIT (segun este paquete) | Checkpoint base, ejecutable con llama.cpp |
| Qwen3.8-27B (upstream) | 27B | no disponible | no disponible | no disponible | Modelo original; incluye vision segun la model card |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de loom-port `c78994a957` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Correctitud sin verificar: todos los gates de correctitud figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo estan marcados como "not determined".
- Vision no soportada por Loom, aunque el modelo original si la tiene.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens por peticion, lo que puede truncar respuestas largas.
- Contexto limitado a 40.960 tokens por peticion, inferior a lo que suelen ofrecer los modelos Qwen de ultima generacion.
- Dependencia de hardware AMD Strix Halo y del stack ROCm/hrx-system; no se documenta soporte en otras GPU.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB: los pesos no estan alojados en este repo, se obtienen via `loom-fetch` desde el checkpoint base.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/byteshape-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/byteshape/Qwen3.8-27B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
