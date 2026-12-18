# loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom` es un paquete de inferencia para AMD Loom (`.loom` y una tarjeta `model.json`) generado con `loom-port` a partir del checkpoint GGUF sin modificar `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF` (cuantizacion `Q4_K_M`). No es un modelo nuevo: es un artefacto de despliegue que empaqueta los programas compilados para ejecutar ese GGUF en GPUs AMD, en concreto en Strix Halo, mediante el runtime `hrx-loom` y su servidor `loom-serve`.

El modelo subyacente es un Qwen3.5 de 4B de parametros, afinado por `mradermacher` sobre el checkpoint `SOMPOA-heresy-v2`, del que no se publican detalles de entrenamiento en la informacion disponible. La relevancia de este paquete es de infraestructura: ofrece una alternativa a llama.cpp ROCm con un servidor compatible con la API OpenAI (`/v1/chat/completions`) y unas cifras de rendimiento medidas en runners AMD Strix Halo a 85 W (70,0 tok/s de decodificacion en prompt corto y 2.796,4 tok/s de prefill con documento de 1k tokens).

Es un artefacto en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, el repo ocupa 0,0 GB y no incluye evidencia de validacion de correctitud (los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun el checkpoint base); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (tamano de contexto del preset) |
| Tipos de cuantizacion | Q4_K_M en el GGUF de origen; el paquete Loom sirve ese preset |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu), runtime `hrx-loom` / `loom-serve` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5-4B, un transformer de 4.000 millones de parametros. No hay informacion disponible sobre numero de capas, dimensiones de atencion, uso de atencion lineal o hibrida, ni sobre la composicion del dataset de entrenamiento o si se aplico RLHF/DPO. El checkpoint original es un afinado de `mradermacher` (`SOMPOA-heresy-v2`), pero la model card de este repo no documenta el proceso de fine-tuning.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` (generador, sin LLM en el bucle) compila los programas de inferencia contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime. El servidor `loom-serve` expone la API de chat y admite dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones en GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos (se miden prefill hasta 32k tokens).
- Capacidad de razonamiento y modo thinking: no determinada en la model card ("not determined"); el modelo upstream Qwen3.5 puede soportar etiquetas think, pero no hay confirmacion para este paquete.
- Tool calling / function calling: no determinado ("not determined").
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplica.
- Muestreo (sampling): no determinado.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplica.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servir un chat local en GPU AMD Strix Halo: el paquete arranca con `loom-serve` y expone un endpoint OpenAI, por lo que se puede conectar un cliente o un frontend existente sin cambiar el codigo de la aplicacion. Es adecuado cuando el objetivo es ejecutar el GGUF Q4_K_M en hardware AMD con un runtime propio.
- Procesamiento de documentos largos (hasta 32k tokens): las cifras de prefill (2.796,4 tok/s con 1k, 1.768,4 tok/s con 32k) permiten alimentar informes o contratos completos en una sola peticion, con 40.960 tokens de contexto disponibles.
- Prototipado de asistentes conversacionales de un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida, encaja en demos, pruebas internas y evaluacion de calidad del checkpoint `SOMPOA-heresy-v2` antes de adoptarlo en produccion.
- Resumen y extraccion de informacion sobre textos de hasta ~30k tokens: la ventana de contexto y el rendimiento de prefill sostenido (2.241,8 tok/s a 16k) hacen viable resumir documentos extensos en una pasada.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) en el mismo runner, por lo que sirve para reproducir y comprobar diferencias de rendimiento en Strix Halo.
- Integracion en Lemonade: la model card indica `lemonade pull loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom`, aunque advierte de que la version publicada de Lemonade aun no puede servir estos programas.
- Base para pipelines de generacion de codigo o matematicas: el backbone Qwen3.5-4B es generalista, pero no hay datos de benchmarks ni confirmacion de tool calling, asi que el uso en produccion para estas tareas requiere validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en AMD Strix Halo (DevLab Dispatch, limite de 85 W, mismo GGUF y mismos prompts, mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,0 | +5 % |
| Decode tok/s, contexto 2k | 67,0 | +2 % |
| Decode tok/s, contexto 32k | 50,4 | +1 % |
| Prefill tok/s, documento 1k | 2.796,4 | +58 % |
| Prefill tok/s, documento 2k | 2.805,1 | +50 % |
| Prefill tok/s, documento 8k | 2.650,7 | +41 % |
| Prefill tok/s, documento 16k | 2.241,8 | +30 % |
| Prefill tok/s, documento 32k | 1.768,4 | +18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1411` con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de la misma sesion +-3 %; medido el 2026-12-18 en un runner X2-LA03-S04-D04. La roofline no se calculo. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un GGUF Q4_K_M de 4B ocupa del orden de 2,5-3 GB de pesos, mas la memoria del pool de contexto; el preset usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo documentada: AMD Strix Halo (APU con memoria unificada), en runners AMD DevLab Dispatch.
- Compatibilidad con GPU consumer: no disponible; el runtime Loom se distribuye para `amdgpu://` y no se documenta soporte para NVIDIA ni para GPUs AMD discretas concretas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull ...`), y compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Latencia y throughput: 70,0 tok/s de decode en prompt corto, 50,4 tok/s a 32k de contexto, 2.796,4 tok/s de prefill a 1k y 1.768,4 tok/s a 32k, medidos a 85 W en Strix Halo con espera activa.
- Concurrencia: 1 peticion simultanea; no hay medicion de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SOMPOA-heresy-v2 (Loom, este paquete) | 4B | 40.960 tokens | 70,0 tok/s decode (Strix Halo, 85 W) | MIT | Repo Loom en HF; runtime en borrador |
| Qwen3.5-4B-SOMPOA-heresy-v2 (GGUF, mradermacher) | 4B | no disponible | Referencia llama.cpp ROCm en las mismas pruebas | MIT (segun este repo) | GGUF publico en HF |
| llama.cpp ROCm `b1411` sirviendo el mismo GGUF | 4B | 65.536 tokens configurados (`-c 65536`) | Base de comparacion: Loom +1 % a +5 % en decode y +18 % a +58 % en prefill | MIT (herramienta) | Publico |

No se dispone de datos de benchmarks de calidad ni de comparaciones con otros modelos de 4B (por ejemplo, variantes de Llama o Gemma) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port c78994a957` contra `ROCm/hrx-system 4804a0259e`; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence"; no hay verificacion token a token frente a la referencia de llama.cpp.
- Una sola peticion concurrente: no es adecuado para servir a varios usuarios simultaneamente sin encolar.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la soporta.
- Tool calling, modo thinking y muestreo sin determinar: no se puede asumir su funcionamiento en produccion.
- Sin datos de idiomas soportados ni de sesgos; el checkpoint es un fine-tuning de terceros (`SOMPOA-heresy-v2`) cuyos datos de entrenamiento no se documentan.
- Riesgo de alucinacion no evaluado: no hay benchmarks de calidad ni evaluaciones de fidelidad.
- Repo de 0,0 GB: conviene verificar que los artefactos `.loom` y `model.json` se descargan correctamente con `loom-fetch`.
- La licencia MIT se declara en este repo; no se confirma la licencia del checkpoint base `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF` en la informacion disponible.
- Las mediciones de rendimiento son de un unico entorno (Strix Halo a 85 W, runner concreto) y los propios autores indican que los runners varian entre sesiones.

## Enlaces

- Repo Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50204545798
