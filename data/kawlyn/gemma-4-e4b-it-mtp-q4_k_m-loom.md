# Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom

## Resumen

Gemma 4 E4B-it (Q4_K_M + MTP) — RX 9070 XT / 8 GB RX 9060 Loom Package es un paquete de inferencia publicado por Kawlyn (usuario de Hugging Face) para ejecutar Gemma 4 E4B-it en GPU AMD con la pila Loom (`hrx-loom v0.3.0`). No es un modelo reentrenado: los pesos proceden de `unsloth/gemma-4-E4B-it-GGUF`, revisión `bfc15c382204943c3a8fff0c750b94ae2364d7a3`, complementados con un borrador de decodificación especulativa MTP (`mtp-gemma-4-E4B-it.gguf`, 98,7 MB).

El paquete resuelve un problema de ingeniería concreto: la inferencia de un modelo de 4B en cuantización Q4_K_M (4,98 GB) sobre GPU RDNA4 (gfx1201) con decodificación especulativa nativa (MTP, `draft_depth=3`) y streaming PLE. Incluye presets verificados para tarjetas de 16 GB (`chat-16gb`, contexto de 32K) y de 8 GB (`chat-8gb`, contexto de 8K), lo que permite desplegar el modelo tanto en RX 9070 XT como en RX 9060.

Su relevancia actual es operativa: el autor reporta en RX 9070 XT entre 97 y 281 tok/s de decodificación y hasta 9,7K tok/s de prefill, frente a `llama.cpp` ROCm `b12973` con `draft-mtp`. Es un artefacto de empaquetado y optimización, no un lanzamiento de modelo nuevo, y así debe evaluarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4) via runtime Loom; decodificacion especulativa MTP |
| Parametros totales | 4B (designacion E4B del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (`chat-16gb`) / 8K (`chat-8gb`) |
| Tipos de cuantizacion | Q4_K_M (pesos principales) + Q8_0 (borrador MTP) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (4,98 GB + 98,7 MB de borrador MTP) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E4B-it, publicado por Google, en su variante instruct y en cuantizacion Q4_K_M producida por Unsloth. Sobre ese material, este repositorio aporta una capa de ejecución: la librería `hrx-loom`, el servidor `loom-serve` y el preset de configuración para GPUs AMD RDNA4 (gfx1201). No se documentan en la información disponible datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO, ya que son atribuibles al modelo base y quedan fuera del alcance de esta ficha.

La innovación técnica relevante es la decodificación especulativa multi-token prediction (MTP) con `draft_depth=3`, es decir, un borrador Q8_0 de 98,7 MB que propone hasta tres tokens por paso y que el modelo principal verifica. Se acompaña de streaming PLE y de parámetros de memoria explícitos (`memory_bytes`, `state_slab_bytes=4mib`, `weight_slab_bytes=64mib`, `completion_spin_ns=4294967295`, `workers=8`). El preset de 8 GB ajusta contexto, filas y buffer (`ctx=8192, rows=1, pf=512, d=3`).

## Capacidades

- Generación de texto en modo conversacional (variante instruct) y completado de prompts.
- Decodificación especulativa con MTP y profundidad de borrador configurable (`d`).
- Streaming PLE, orientado a reducir latencia percibida en el primer token.
- Servidor HTTP compatible con clientes tipo OpenAI mediante `loom-serve` (`--listen=127.0.0.1:8080`).
- Integración con Lemonade Server mediante `lemonade pull`.
- Despliegue declarativo por presets (`chat-16gb`, `chat-8gb`) con límites de memoria acotados.
- Soporte de tool calling, agentes y razonamiento extenso: **no disponible en la información proporcionada**.

## Casos de uso

- Servido local en estaciones de trabajo con RX 9070 XT: con `chat-16gb` (contexto de 32K) y `memory_bytes=15000000000`, el modelo ofrece hasta 281 tok/s en generación de código y 16,9 ms de TTFT en prompts cortos, adecuado para asistentes de edición locales.
- Despliegue en GPUs de 8 GB (RX 9060): con `chat-8gb` y `memory_bytes=7500000000` se obtiene un contexto de 8192 tokens dentro del presupuesto de VRAM, útil para asistentes de documentación y resúmenes de tamaño medio.
- Asistente de programación con prefill intensivo: el caso `code` reporta 1629,5 tok/s de prefill y 280,5 tok/s de decodificación, lo que reduce la espera al procesar repositorios o archivos largos.
- Procesado por lotes de documentos de hasta 8K tokens: el caso `8k_pp` sostiene 8500,2 tok/s de prefill y 828,4 ms de TTFT, viable para resumen y clasificación en cola.
- Retroalimentación interactiva de baja latencia (`short`: 16,9 ms de TTFT): chats con turnos cortos donde el tiempo hasta el primer token domina la experiencia.
- Servido compatible con API en local: `loom-serve --listen=127.0.0.1:8080 --workers=8` permite conectar aplicaciones y agentes propios a un endpoint HTTP sin depender de la nube.
- Evaluación comparativa de stacks de inferencia AMD: las métricas publicadas frente a `llama.cpp` ROCm `b12973` sirven para elegir runtime en despliegue propio, no para produccion sin validacion (ver advertencias).

## Benchmarks y rendimiento

Métricas publicadas por el autor en RX 9070 XT (Loom MTP `d=3` frente a `llama.cpp` ROCm `b12973` con `draft-mtp`):

| Caso | TTFT Loom (ms) | TTFT llama (ms) | Dec Loom (tok/s) | Dec llama (tok/s) | Prefill Loom (tok/s) | Prefill llama (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 16,9 | 177,7 | 97,1 | 28,7 | 1242,4 | 118,2 |
| `essay` | 17,6 | 595,7 | 198,7 | 93,7 | 1588,0 | 47,0 |
| `code` | 20,9 | 43,5 | 280,5 | 147,7 | 1629,5 | 781,0 |
| `1k_pp` | 120,6 | 184,9 | 178,5 | 93,1 | 8469,3 | 5522,8 |
| `2k_dec` | 222,8 | 337,4 | 172,4 | 83,4 | 9122,9 | 6024,9 |
| `8k_pp` | 943,6 | 1223,1 | 138,0 | 74,4 | 8500,2 | 6558,1 |
| `8k_dec` | 828,4 | 1155,7 | 183,6 | 93,1 | 9698,3 | 6951,8 |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: pesos de 4,98 GB (Q4_K_M) más 98,7 MB de borrador MTP; el preset de 16 GB fija `memory_bytes=15000000000` y el de 8 GB `memory_bytes=7500000000`.
- GPU objetivo: AMD RDNA4 / gfx1201, en concreto RX 9070 XT y RX 9060; `llama.cpp` ROCm sirve como referencia comparativa.
- No cabe en GPUs consumer de NVIDIA de forma documentada en esta ficha: no hay presets publicados para CUDA.
- Opciones de despliegue: `loom-serve` standalone (`--model=./model.json --preset=chat-16gb --device='amdgpu://?completion_spin_ns=4294967295' --memory_bytes=15000000000 --state_slab_bytes=4mib --weight_slab_bytes=64mib --listen=127.0.0.1:8080 --workers=8`) y Lemonade Server (`lemonade pull Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom`). vLLM, llama.cpp y Ollama no aparecen como opciones documentadas del paquete.
- Latencia y throughput: según las métricas del apartado anterior (16,9 ms de TTFT en `short`, 97,1 a 280,5 tok/s de decodificación, hasta 9698,3 tok/s de prefill). No hay datos de latencia para RX 9060.

## Comparativa con modelos similares

| Aspecto | Gemma 4 E4B-it Loom (Q4_K_M + MTP) | `unsloth/gemma-4-E4B-it-GGUF` (multiples cuants) | `llama.cpp` ROCm `b12973` con `draft-mtp` |
|---|---|---|---|
| Parametros | 4B | 4B | 4B (mismos pesos) |
| Cuantizacion | Q4_K_M + MTP Q8_0 | Q2_K a Q8_0 | la que admite llama.cpp |
| Contexto | 32K / 8K por preset | segun runtime | segun runtime (se ha usado hasta 8K) |
| Throughput (RX 9070 XT) | 97,1–280,5 tok/s dec | no disponible | 28,7–147,7 tok/s dec |
| Prefill (RX 9070 XT) | 1242,4–9698,3 tok/s | no disponible | 47,0–6951,8 tok/s |
| Licencia | apache-2.0 | apache-2.0 | no aplica (motor) |
| Disponibilidad | repo HF de Kawlyn, `loom-serve`, Lemonade | Hugging Face | proyecto llama.cpp |

La comparativa es de stacks de inferencia, no de modelos distintos: los tres comparten los mismos pesos. No hay modelos alternativos de arquitectura comparable en la información disponible.

## Limitaciones y advertencias

- Modelo de empaquetado, no de entrenamiento: cualquier mérito del modelo subyacente (Gemma 4 E4B-it) proviene de Google y Unsloth, y cualquier fallo de calidad recae en los mismos pesos.
- Las métricas son de plataforma específica: RX 9070 XT, `hrx-loom v0.3.0`, `draft_depth=3`, con `completion_spin_ns=4294967295` (sondeo de CPU ocupado). No representan comportamientos en GPU NVIDIA ni en configuraciones distintas.
- No se publican datos de benchmarks de calidad ni estimaciones de VRAM para el preset de 8 GB, solo para RX 9070 XT.
- La interfaz de `hrx-loom` es propia y de una versión concreta: `loom-serve` requiere `model.json` generado por el propio flujo (`--model=./model.json`), lo que introduce dependencia de este formato.
- El paquete descarga los pesos reales desde otra revisión (`bfc15c382204943c3a8fff0c750b94ae2364d7a3`), por lo que `hf download` necesita ese hash y una conexión activa incluso con el repo localizado.
- Se desconoce el tratamiento de tool calling, agentes, sesgos o riesgo de alucinación: la documentación no los aborda y deben verificarse contra la model card original de Gemma 4.
- Licencia `apache-2.0` declarada, sin condiciones adicionales visibles en la información disponible.
- Cualquier uso en producción requiere validación propia de calidad (evaluaciones internas), porque el paquete acredita velocidad, no precisión.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Kawlyn/gemma-4-e4b-it-mtp-q4_k_m-loom
- Modelo base (pesos): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF (revisión `bfc15c382204943c3a8fff0c750b94ae2364d7a3`)
- Repositorio y dashboard interactivo: https://kawlyn.github.io/rx9070xt-loom-models/
