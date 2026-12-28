# Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom

## Resumen
Mellum2.1 12B-A2.5B Instruct es un modelo de generacion de texto de tipo Mixture-of-Experts (MoE) especializado en codigo, desarrollado por JetBrains. La variante empaquetada por Kawlyn que nos ocupa es una distribucion optimizada para la familia de GPUs AMD Radeon RX 9070 XT (gfx1201, RDNA4, 16 GB de VRAM) mediante el runtime propietario Loom (hrx-loom v0.3.0) y el servidor Lemonade.

El modelo combina una arquitectura MoE de 64 expertos con 8 activos, decodificacion especulativa NextN MTP con profundidad 3, attention de ventana deslizante 3:1 y escalado global de contexto mediante YaRN. Los pesos se sirven en formato GGUF cuantizados en MXFP4 (7,27 GB), lo que permite cargar el modelo dentro de los 16 GB de VRAM de una GPU consumer AMD.

Es relevante ahora porque demuestra una via alternativa al ecosistema CUDA para servir modelos MoE de codigo grandes en hardware consumer: con Loom + MTP se reportan incrementos de hasta +85,9 % en decode y hasta 1,99x en prefill respecto a llama.cpp ROCm no-MTP sobre la misma GPU. Tambien destaca por verificar tool calling Hermes end-to-end y pasar 90/90 tests de kernels GPU.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE con 64 expertos (8 activos), attention de ventana deslizante 3:1, decodificacion especulativa NextN MTP (d=3), escalado de contexto YaRN |
| Parametros totales | 12B (segun el nombre del modelo) |
| Parametros activos | 2.5B (segun el nombre del modelo) |
| Longitud de contexto | 65536 tokens (contexto configuración en el preset chat-16gb) |
| Tipos de cuantizacion | MXFP4 (pesos MXFP4_MOE, 7,27 GB); el base del que procede ofrece GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Mellum2.1-12B-A2.5B-Instruct-MTP-MXFP4_MOE.gguf`) |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE de 64 expertos con 8 activos por token, lo que da 12B parametros totales y 2,5B activos. Involucra tres cambios clave respecto a un transformer denso convencional: attention de ventana deslizante con ratio 3:1 (tres capas de ventana deslizante por cada capa de attention completa), escalado global de contexto con YaRN para extender el alcance hasta 65536 tokens, y un modulo NextN MTP (Multi-Token Prediction) empleado en inferencia como decodificacion especulativa con profundidad d=3.

Respecto al entrenamiento (tokens totales, composicion del dataset, uso de RLHF/DPO o SFT): no disponible en la informacion proporcionada. La cuantizacion MXFP4 proviene del paquete base `JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF` (commit `a7b59537ac5f9405d641b1dbef6ba3a6ba8c0ab1`, SHA-256 `b8161ff975c3e6168639e85fc6bba02af7c3b54c15d3bdef9e60312851400e74`). La contribucion del empaquetador Kawlyn es la adaptacion a AMD Loom: kernels nativos mxfp4/mxfp4 de MoE, soporte de MTP y SWA, 90/90 tests de kernel GPU aprobados con 57/59 kernels lanzados cubiertos.

## Capacidades
- Generacion de texto orientada a codigo (el autor etiqueta el modelo como coding MoE), con tasas de 258,0 tok/s en decode para el caso `code`.
- Razonamiento y generacion de texto general (caso `essay` a 218,2 tok/s).
- Decodificacion especulativa NextN MTP con profundidad d=3, activada por defecto en el preset `chat-16gb`.
- Tool calling formato Hermes verificado end-to-end en Lemonade Server.
- Modo thinking desactivable mediante etiquetas think; el autor reporta `thinking=never` en sus benchmarks.
- Multiples` prefills largos: 9,6K-11,7K tok/s en escenarios de 8K tokens, con contexto configurado de 65536.
- Multiplataforma de despliegue: Lemonade (`lemonade pull`) y Loom standalone (`loom-serve`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible / no anunciado.

## Casos de uso
- Autocompletado y asistencia de codigo en IDE sobre hardware AMD consumer: el modelo ofrece 258,0 tok/s en decode para codigo y TTFT de 24,6 ms, lo que permite completado interactivo en un RX 9070 XT sin GPU NVIDIA.
- Generacion de codigo en produccion con tool calling: al verificar el formato Hermes end-to-end en Lemonade Server, se puede integrar como motor de function calling en pipelines de CI/CD para generacion de parches, tests o revisiones automaticas.
- Agentes multi-paso con contextos largos: la ventana de 65536 tokens con YaRN y 9,6K-11,7K tok/s de prefill permite agentes que leen repositorios, ejecutan herramientas y mantienen historial extenso en una sola sesion.
- Chat tecnico y explicaciones de codigo: el caso `essay` a 218,2 tok/s soporta iteraciones de conversacion con explicaciones largas a bajo coste de latencia.
- Evaluacion local de modelos MoE en entornos de investigacion sin acceso a H100/A100: permite medir efectos de MTP d=3, SWA y MXFP4 frente a llama.cpp ROCm no-MTP en la misma RX 9070 XT.
- Servicio self-hosted de bajo coste: el servidor Lemonade permite servir el modelo via HTTP local (`127.0.0.1:8080`) con 8 workers y hasta 15 GB de memoria reservada, util para despachos, equipos o laboratorios con hardware AMD.
- Benchmarking y comparacion de kernels: los scripts y reportes publicados en el repositorio permiten reproducir los tests de kernels y comparar throughput de prefill/decode.

## Benchmarks y rendimiento
Comparativa del paquete Loom MTP (d=3) frente a `llama.cpp` ROCm build `b12973` sin MTP, sobre RX 9070 XT (gfx1201, 16 GB), preset `chat-16gb` (`ctx=65536, rows=4, prefill=1024, depth=3`):

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom decode (tok/s) | llama.cpp decode (tok/s) | Loom prefill (tok/s) | llama.cpp prefill (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| short | 48,9 | 218,1 | 90,3 | 81,2 | 408,7 | 91,7 |
| essay | 51,1 | 47,2 | 218,2 | 124,8 | 548,3 | 593,2 |
| code | 24,6 | 47,6 | 258,0 | 138,8 | 1384,8 | 714,6 |
| 1k_pp | 106,5 | 211,8 | 192,6 | 130,2 | 9588,7 | 4820,3 |
| 2k_dec | 203,1 | 369,5 | 180,5 | 134,5 | 10018,2 | 5507,3 |
| 8k_pp | 783,1 | 1124,5 | 174,6 | 125,1 | 10243,0 | 7132,9 |
| 8k_dec | 688,7 | 1061,1 | 181,9 | 130,2 | 11665,4 | 7571,7 |

Otros datos reportados:
- Tiempo de carga: 2,67 s con Loom frente a 4,12 s con llama.cpp (1,54x mas rapido).
- 90/90 tests de kernel GPU aprobados, con 57/59 kernels lanzados cubiertos (mxfp4/mxfp4 MoE nativo + MTP + SWA).
- Mejoras destacadas por el autor: +85,9 % en decode de codigo (258,0 tok/s), +74,8 % en decode de ensayo (218,2 tok/s), y 1,54x-1,99x en prefill largo (9,6K-11,7K tok/s).
- No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 16 GB de VRAM es el objetivo del paquete (RX 9070 XT). El servidor se lanza con `--memory_bytes=15000000000` (15 GB), `--weight_slab_bytes=64mib` y `--state_slab_bytes=4mib`. Los pesos GGUF MXFP4 ocupan 7,27 GB.
- GPU recomendada: AMD Radeon RX 9070 XT (gfx1201, RDNA4). El runtime Loom usa `--device='amdgpu://?completion_spin_ns=4294967295'`, es decir, fue calibrado para GPUs AMD consumer con 16 GB.
- Cabe en GPU consumer: si, en RX 9070 XT (16 GB). Cabe en otras GPUs AMD RDNA4 de 16 GB; para NVIDIA con vLLM/llama.cpp no hay datos del paquete Loom especifico, aunque el GGUF base podria servir con llama.cpp estandar.
- Opciones de despliegue: Lemonade Server (`lemonade pull Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom`), `loom-serve` standalone con `--model=./model.json --preset=chat-16gb --workers=8`. Se requiere mover el GGUF de `mtp/` a `./parameter/` para que coincida con `model.json`. Compatible comparativamente con llama.cpp ROCm build `b12973`.
- Latencia y throughput: TTFT entre 24,6 ms (code) y 783,1 ms (8K prefill); decode entre 90,3 tok/s (short) y 258,0 tok/s (code); prefill entre 408,7 tok/s (short) y 11665,4 tok/s (8k_dec). Carga del modelo en 2,67 s.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2.1 12B-A2.5B Instruct (Loom MTP-MXFP4) | 12B totales / 2,5B activos | 65536 (YaRN) | 258,0 tok/s decode code, 11665 tok/s prefill 8k en RX 9070 XT | apache-2.0 | Hugging Face (Kawlyn) + JetBrains GGUF base |
| Mellum2.1 12B-A2.5B Instruct GGUF base (JetBrains) | 12B totales / 2,5B activos | no disponible en la info | Referencia para este paquete | apache-2.0 | Hugging Face |
| llama.cpp ROCm build `b12973` (no-MTP) como runner | N/A (runtime) | 65536 | 138,8 tok/s decode code, 714,6 tok/s prefill code | depende del proyecto llama.cpp | GitHub / builds comunitarios |
| Otros modelos MoE de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de modelos comparables de la misma categoria (MoE de codigo de ~12B con ~2,5B activos) en la informacion disponible.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado ni reportado; como todo modelo generativo de codigo, puede producir APIs, funciones o imports inexistentes. Verificar en produccion.
- Limitaciones de contexto: la ventana configurada es de 65536 tokens pero el paquete se calibró con `prefill=1024` y `depth=3`; el rendimiento a contextos más largos no esta reportado.
- Limitaciones de idioma: el campo de idiomas no esta disponible; el modelo esta etiquetado como coding, por lo que el comportamiento en idiomas distintos del ingles no esta documentado.
- Restricciones de licencia: apache-2.0 en el modelo; `hrx-loom` es un runtime de terceros con su propia licencia que debe revisarse antes de uso comercial. El paquete requiere mover manualmente archivos del repo base y verificar el SHA-256.
- Caveats para produccion: el paquete esta fuertemente acoplado a RX 9070 XT / gfx1201 / RDNA4; los benchmarks no se han validado en otras GPUs. Requiere el runtime `hrx-loom v0.3.0` y el preset `chat-16gb`, y no se documenta soporte textual para servidores OpenAI-compatibles de terceros (vLLM/TGI). El número de descargas (30 al momento de la ficha) y la antiguedad del repo (creado 2026-12-25) implican madurez limitada.
- Tool calling: verificado solo en formato Hermes dentro de Lemonade Server; otros formatos o runtimes pueden requerir adaptaciones.
- Modo thinking: el modo `thinking=never` es el empleado en benchmarks; el comportamiento del modelo con las etiquetas think activas no se reporta.

## Enlaces
- Ficha del modelo en Hugging Face: https://huggingface.co/Kawlyn/mellum2.1-12b-a2.5b-instruct-mxfp4-mtp-loom
- Modelo base GGUF: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF (revision `a7b59537ac5f9405d641b1dbef6ba3a6ba8c0ab1`)
- Repositorio del autor (scripts y reportes): https://github.com/kawlyn/rx9070xt-loom-models
- Benchmarks interactivos y reporte: https://lemoncream.paniclab.org/
