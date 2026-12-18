# loom-draft/empero-ai-Qwen3.8-2B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-2B-Distill-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `empero-ai/Qwen3.8-2B-Distill-GGUF`, concretamente el archivo `Qwen3.8-2B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con `loom-port`, una herramienta que traduce el GGUF a programas ejecutables para el runtime `hrx-loom` sobre GPUs AMD (ROCm), sin ningun LLM en el bucle de generacion.

El modelo subyacente es un Qwen3.8 de 2.000 millones de parametros en version "Distill", cuantizado a Q4_K_M, y el paquete esta etiquetado para Strix Halo (APU AMD con memoria unificada). Su relevancia es de nicho pero concreta: permite servir un modelo de 2B en hardware AMD con un backend alternativo a llama.cpp, con mejoras medidas de hasta el 64 % en prefill y del 2-5 % en decode frente a llama.cpp ROCm `b1410` en el mismo equipo.

El repositorio tiene un tamano de 0,0 GB (los pesos no se alojan aqui, solo los artefactos Loom), 62 descargas y 0 likes en el momento de la consulta, y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8; detalles internos no disponibles) |
| Parametros totales | 2B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base soporta hasta 65.536 en llama.cpp con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.8-2B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Backend | `hrx-loom` / `loom-serve` sobre ROCm (AMD) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: es una recompilacion del GGUF `Qwen3.8-2B-Q4_K_M.gguf` a programas `.loom` mediante `loom-port` (commit `c78994a957`), construidos contra `ROCm/hrx-system` (`4804a0259e`) con backports de runtime propios. El modelo base es un Qwen3.8 de 2B en variante "Distill", pero la model card no documenta arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base `empero-ai/Qwen3.8-2B-Distill-GGUF` y no se reproducen aqui.

La innovacion tecnica relevante es el propio runtime: `loom-serve` compila y ejecuta kernels generados para AMD, con dos opciones de despliegue destacadas: `completion_spin_ns=4294967295`, que activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria del preset de forma fija en lugar de crecer de forma elastica. El paquete es un "draft runtime": la version publicada `hrx-loom 0.3.0` y Lemonade todavia no pueden servirlo; es necesario compilar `loom-serve` desde el mismo commit de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion en el preset Loom, con pruebas de prefill hasta 32k tokens.
- Salida limitada a 4.096 tokens por peticion (`max_tokens` del preset).
- Tool calling: estado "not determined" en la model card.
- Razonamiento / modo thinking: estado "not determined" en la model card.
- Razonamiento con esfuerzo configurable: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta disenado para ejecutarse en memoria unificada de Strix Halo con `loom-serve --device=amdgpu://`, ofreciendo 137,4 tok/s de decode en prompt corto y 102,8 tok/s con 32k de contexto a 85 W, lo que permite asistentes interactivos locales sin GPU dedicada.
- Procesamiento de documentos largos en local: el prefill de 6.736 tok/s para 1k y 4.201 tok/s para 32k permite resumir o extraer informacion de documentos de decenas de miles de tokens en pocos segundos, con una ventana de 40.960 tokens.
- Comparativa de backends de inferencia en ROCm: util como banco de pruebas para evaluar Loom frente a llama.cpp ROCm `b1410` con el mismo GGUF y los mismos prompts; la model card documenta la metodologia (mediana de 6 sesiones, runners DevLab Dispatch Strix Halo a 85 W).
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede sustituir a un endpoint compatible con OpenAI en scripts o herramientas existentes que solo necesiten un modelo de 2B y una peticion concurrente.
- Prototipado de aplicaciones sobre Lemonade: el paquete se instala con `lemonade pull loom-draft/empero-ai-Qwen3.8-2B-Distill-loom`, lo que facilita probar el modelo en el ecosistema Lemonade (con la salvedad del draft runtime).
- Evaluacion de cuantizacion Q4_K_M en 2B: sirve para medir el equilibrio calidad/velocidad de un 2B a 4 bits en hardware AMD, con 4.096 tokens de salida por peticion para tareas de generacion acotada.
- Pruebas de regresion de kernels: el paquete define gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) que permiten validar los kernels generados frente a implementaciones de referencia y frente a la salida de llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D05), limite de potencia 85 W, Linux, `hrx-loom` build desde `loom-port c78994a957`, comparado con llama.cpp ROCm `b1410` sobre el mismo GGUF y los mismos prompts. Valores: mediana de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan) con una banda de ruido de +-3 %.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 137,4 | +5 % |
| Decode tok/s, contexto 2k | 131,1 | +4 % |
| Decode tok/s, contexto 32k | 102,8 | +2 % |
| Prefill tok/s, documento 1k | 6.736,4 | +59 % |
| Prefill tok/s, documento 2k | 6.438,0 | +64 % |
| Prefill tok/s, documento 8k | 6.484,4 | +63 % |
| Prefill tok/s, documento 16k | 5.375,2 | +42 % |
| Prefill tok/s, documento 32k | 4.201,7 | +24 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Gates de correctitud declarados en la model card: `kernel_tests`, `golden`, `compare` y `kl`, todos con resultado "no evidence" en el momento de la publicacion. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 2B ocupa aproximadamente 1,5-1,8 GB de pesos; el preset Loom reserva un pool de memoria fijo con `--pool_backing=fixed`, cuyo tamano no se detalla.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo `amdgpu://` en `loom-serve`. Los benchmarks se ejecutaron en runners DevLab Dispatch Strix Halo a 85 W.
- Cabe en GPU consumer: si, en GPUs AMD con ROCm y al menos ~2-3 GB de memoria disponible; no se documenta soporte para NVIDIA en este paquete.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port c78994a957` con Bazel) y Lemonade (`lemonade pull`), con la limitacion de que `hrx-loom 0.3.0` y Lemonade publicados no sirven aun estos programas.
- Latencia y throughput: 137,4 tok/s de decode en prompt corto, 102,8 tok/s a 32k de contexto; prefill entre 4.201 y 6.736 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea; no hay medicion de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-2B-Distill-loom` | 2B (Q4_K_M) | 40.960 (Loom) | `.loom` / `loom-serve` (ROCm) | MIT | 137,4 tok/s decode; 6.736 tok/s prefill 1k en Strix Halo |
| `empero-ai/Qwen3.8-2B-Distill-GGUF` | 2B (Q4_K_M) | hasta 65.536 con llama.cpp | GGUF / llama.cpp | no disponible en la informacion | Referencia de comparacion: Loom le supera entre +2 % y +64 % segun metrica |
| llama.cpp ROCm `b1410` sirviendo el mismo GGUF | 2B (Q4_K_M) | 65.536 (`-c 65536`) | GGUF / llama.cpp | no disponible | Base de comparacion en los benchmarks de la model card |

No se dispone de datos de otros modelos de 2B comparables (por ejemplo, variantes Qwen de 2B de otras familias) en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete en estado de draft runtime: `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Solo 1 peticion concurrente y maximo de 4.096 tokens de salida por peticion en el preset; no es adecuado para cargas de alta concurrencia.
- Contexto efectivo limitado a 40.960 tokens en Loom, inferior a los 65.536 que admite llama.cpp con el mismo GGUF.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling y modo de razonamiento sin determinar; no asumir su funcionamiento en produccion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence"; no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Rendimiento medido unicamente en Strix Halo a 85 W con runners DevLab que varian entre sesiones; los margenes inferiores al 3 % se consideran empate.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de un modelo de 2B cuantizado a Q4_K_M, la precision en tareas de razonamiento y conocimiento factual es limitada.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Licencia MIT declarada, pero la informacion sobre la licencia del modelo base `empero-ai/Qwen3.8-2B-Distill-GGUF` no esta disponible en esta ficha; conviene verificarla antes de uso comercial.
- El repositorio ocupa 0,0 GB: los pesos no se alojan aqui, solo los artefactos Loom, por lo que la descarga depende del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-2B-Distill-loom
- Modelo base GGUF: https://huggingface.co/empero-ai/Qwen3.8-2B-Distill-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50072172901
