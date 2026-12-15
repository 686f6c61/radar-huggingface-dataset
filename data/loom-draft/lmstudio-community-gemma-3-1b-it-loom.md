# loom-draft/lmstudio-community-gemma-3-1b-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-3-1b-it-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema `hrx-system`/`hrx-loom`) que empaqueta el checkpoint GGUF `gemma-3-1b-it-Q4_K_M.gguf` de `lmstudio-community/gemma-3-1b-it-GGUF`, a su vez derivado del modelo `google/gemma-3-1b-it` de Google. No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato que traduce los pesos GGUF a programas `.loom` y un `model.json` mediante la herramienta `loom-port` (generador automático, sin LLM en el bucle).

El interes practico es la ejecucion de Gemma 3 1B en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395 "Strix Halo") a traves de una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador ("draft runtime"): los programas se generaron contra una revision concreta de `ROCm/hrx-system` (`4804a0259e`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin compilar `loom-serve` desde el mismo commit de `loom-port` (`40c6eb6cf9`).

El repositorio tiene 0 descargas y 0 likes, tamano de repo 0.0 GB y fue creado el 2026-12-15. La licencia declarada es MIT, heredada del empaquetado, aunque el modelo base Gemma tiene sus propios terminos de uso que deben verificarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B); empaquetado como programas `.loom` |
| Parametros totales | no disponible (el checkpoint base es Gemma 3 1B, ~1.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete); licencia del modelo base Gemma no especificada en la ficha |
| Formato de pesos | GGUF de origen, convertido a `weights.loom` + `program/*.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B en su variante instruct (`gemma-3-1b-it`), un transformer decoder-only de aproximadamente 1.000 millones de parametros distribuido por Google. El paquete no modifica los pesos: `loom-port` toma el GGUF `gemma-3-1b-it-Q4_K_M.gguf` (commit `a029b19` de `lmstudio-community/gemma-3-1b-it-GGUF`) y genera kernels y programas Loom junto con un `model.json` que fija los ficheros fuente con comprobacion sha256 mediante `loom-fetch`.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento. Tampoco se documentan innovaciones tecnicas del runtime Loom mas alla de la traduccion de grafo a programas `.loom` y de los parametros de ejecucion expuestos en la tarjeta: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI.
- Ventana de contexto de 32.768 tokens por peticion, adecuada para documentos de hasta 1k-32k tokens segun los propios tests de correctitud del paquete.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: no aplicable segun la tabla de caracteristicas del autor.
- Razonamiento / modo thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Muestreo (temperature, top_k, seed): estado "no determinado" en la tarjeta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de inferencia en GPUs AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI sobre gfx1151 sin pasar por llama.cpp, util para validar el runtime Loom en hardware Ryzen AI Max+ 395 antes de adoptar versiones estables.
- Asistentes conversacionales ligeros en local: con 32.768 tokens de contexto y un modelo de ~1B en Q4_K_M, encaja en escenarios de chat de un solo usuario donde la huella de memoria y la latencia importan mas que la calidad punta.
- Evaluacion comparativa de runtimes: la tarjeta define gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) frente a llama.cpp sobre el mismo GGUF, lo que sirve para medir fidelidad numerica de Loom en un modelo pequeno antes de portar modelos mayores.
- Resumen y extraccion sobre documentos de hasta ~32k tokens: la ventana de contexto permite procesar contratos, informes o hilos largos en una sola peticion, siempre que la tarea tolere la calidad de un modelo de 1B.
- Integracion en pipelines de CI para pruebas de regresion del runtime: los gates de correctitud y el `REPORT.md` con comandos y valores medidos permiten automatizar comprobaciones de que una nueva revision de `hrx-loom` no rompe la salida greedy respecto a la referencia de llama.cpp.
- Servicio de chat interno de baja concurrencia: con 1 peticion concurrente y API estandar, es adecuado para demos, entornos de desarrollo o herramientas internas de un solo usuario, no para atencion al cliente multi-turno concurrente.
- Banco de pruebas para cuantizacion Q4_K_M: al fijar el checkpoint exacto y el commit de origen, sirve para reproducir diferencias de calidad entre Q4_K_M y otras cuantizaciones en un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del checkpoint base, Gemma 3 1B en Q4_K_M ocupa del orden de 0,8-1 GB de pesos, pero el paquete no publica cifras de memoria del runtime Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-3-1b-it-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este paquete `.loom`; el GGUF original si puede ejecutarse con llama.cpp, pero no es el artefacto publicado aqui.
- Latencia y throughput: no disponibles; la tarjeta no incluye mediciones en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-3-1b-it-loom` | ~1B (Gemma 3 1B) | 32.768 tokens | `.loom` / `loom-serve`, Lemonade | MIT (paquete) | Borrador, 0 descargas |
| `lmstudio-community/gemma-3-1b-it-GGUF` | ~1B | 32.768 tokens (segun configuracion del modelo base) | GGUF / llama.cpp, LM Studio | Licencia Gemma | Publicado, checkpoint de origen |
| `google/gemma-3-1b-it` | ~1B | 32.768 tokens (segun configuracion del modelo base) | safetensors / transformers | Licencia Gemma | Publicado por Google |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria. No hay cifras de benchmarks que permitan comparar calidad frente a alternativas de ~1B.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` (`4804a0259e`) y no los sirven las versiones publicadas de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correctitud: todos los gates de la tarjeta figuran como "not yet re-measured", por lo que no hay prueba registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no hay datos de latencia ni throughput.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas multi-usuario.
- Tool calling, modo thinking, decodificacion especulativa, vision y audio marcados como no aplicables.
- Estado del muestreo "no determinado": no se garantiza el comportamiento de temperature, top_k o seed.
- Riesgo de alucinacion propio de un modelo de ~1B en Q4_K_M, acentuado en tareas de razonamiento o de conocimiento factual; no hay evaluaciones publicadas en esta ficha que lo cuantifiquen.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia: el paquete declara MIT, pero el modelo base Gemma tiene terminos de uso propios de Google que deben revisarse antes de cualquier uso comercial; la ficha no aclara como se combinan ambas.
- Repositorio sin traccion (0 descargas, 0 likes, 0.0 GB declarados) y creado el 2026-12-15: no hay evidencia de uso en produccion.
- Los resultados de busqueda web devueltos corresponden a productos homonimos (Loom de grabacion de pantalla, Loom de moda), no al runtime AMD Loom, y no aportan informacion tecnica relevante.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-3-1b-it-loom
- Checkpoint GGUF de origen: https://huggingface.co/lmstudio-community/gemma-3-1b-it-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
