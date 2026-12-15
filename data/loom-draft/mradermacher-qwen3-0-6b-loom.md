# loom-draft/mradermacher-Qwen3-0.6B-loom

## Resumen

`loom-draft/mradermacher-Qwen3-0.6B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/Qwen3-0.6B-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tuning: es una reempaquetado del Qwen3-0.6B original para el runtime Loom, un stack de inferencia orientado a GPUs AMD (gfx1151, Strix Halo) que expone una API compatible con OpenAI. Lo publica la organizacion `loom-draft` y se genera con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el proceso.

El modelo subyacente, Qwen3-0.6B, es un transformer denso de 0,6 mil millones de parametros de la familia Qwen3 de Alibaba, con una ventana de contexto declarada en la tarjeta de 40.960 tokens por peticion y un limite de salida de 4.096 tokens. El paquete Loom esta marcado explicitamente como "draft runtime": requiere `loom-serve` compilado desde el mismo commit de `loom-port` porque la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

Su relevancia es acotada pero concreta: sirve como banco de pruebas para validar el stack Loom en hardware AMD Strix Halo con un modelo pequeno y barato, y como ejemplo de empaquetado reproducible (hashes sha256 fijados, gates de correccion frente a llama.cpp). No hay descargas ni likes registrados y el repositorio ocupa 0,0 GB segun la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B subyacente, segun el modelo base) |
| Parametros totales | 0,6 mil millones (0.6B, segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |
| Tamano del repo | 0,0 GB (segun metadata de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: la model card solo documenta el proceso de empaquetado. El checkpoint de partida es `Qwen3-0.6B.Q4_K_M.gguf` de `mradermacher/Qwen3-0.6B-GGUF` en la revision `c78cc72`, y el paquete se genera con `loom-port` en el commit `40c6eb6cf9625d77c28349cc395771493739cc54`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del propio `loom-port`. No se menciona RLHF, DPO, composicion del dataset ni numero de tokens de entrenamiento en la informacion disponible.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila los kernels de inferencia para la GPU objetivo (gfx1151) y verifica la correccion frente a llama.cpp mediante un conjunto de gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`). En la tarjeta todos los gates aparecen como "not yet re-measured" para Strix Halo, es decir, sin evidencia registrada en el momento de publicacion. El paquete incluye `model.json` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: marcado como "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: marcado como "not determined"; el campo `reasoning effort` figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen: "not applicable".
- Entrada o salida de audio: "not applicable".
- Muestreo (`temperature`, `top_k`, `seed`): marcado como "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Validacion de kernels en GPU AMD Strix Halo: el paquete sirve para ejecutar los gates de correccion de Loom (`golden`, `compare`, `kl`, `sampling`, `logits`) contra las referencias de llama.cpp sobre un GGUF Q4_K_M concreto, antes de portar modelos mayores.
- Desarrollo del runtime `loom-serve`: al ser un modelo de 0,6B con contexto de 40.960 tokens, permite iterar sobre el servidor HTTP, el pool de memoria (`--pool_backing=fixed`) y el modo de espera activa (`completion_spin_ns=4294967295`) sin consumir recursos significativos de GPU.
- Pruebas de integracion con Lemonade: el paquete esta pensado para `lemonade pull loom-draft/mradermacher-Qwen3-0.6B-loom`, de modo que sirve para verificar el flujo de descubrimiento y arranque de paquetes Loom en ese cliente.
- Chat ligero en local sobre iGPU: con 0,6B en Q4_K_M y una unica peticion concurrente, es adecuado para prototipos de asistente conversacional de baja latencia en equipos con Ryzen AI Max+ 395, siempre que se acepte el limite de un solo usuario.
- Banco de pruebas de cuantizacion: al fijar el checkpoint por sha256 y exponer `llm.logits`, permite comparar la distribucion del siguiente token frente a una ejecucion f32 del mismo GGUF en documentos de 1-2k tokens.
- Referencia reproducible en CI: los ficheros `model.json.lock`, `info.json` y `REPORT.md` permiten montar una comprobacion automatizada de que un cambio en `loom-port` no altera la salida greedy respecto a la referencia registrada.
- Evaluacion de empaquetado sin LLM en el bucle: sirve como caso de estudio de generacion determinista de programas `.loom` a partir de un GGUF, con trazabilidad de versiones (`loom-card/3`, generador `7742274`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todos los gates de correccion aparecen sin ejecucion registrada. Tampoco hay cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un checkpoint de 0,6B en Q4_K_M ocupa del orden de 0,4-0,5 GB de pesos, pero la tarjeta no publica mediciones de memoria del runtime Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con el dispositivo `amdgpu://`.
- Compatibilidad con GPU NVIDIA o consumer GPU de otras familias: no disponible; el paquete esta generado contra `ROCm/hrx-system` y el backend `amdgpu://`.
- Opciones de despliegue:
  - `lemonade pull loom-draft/mradermacher-Qwen3-0.6B-loom` (Lemonade; la tarjeta advierte de que la version publicada todavia no puede servirlo).
  - `loom-fetch huggingface:loom-draft/mradermacher-Qwen3-0.6B-loom:chat --output=Qwen3-0.6B` seguido de `loom-serve --model=Qwen3-0.6B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
  - `loom-serve` compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- `vLLM`, `llama.cpp`, `Ollama` y `TGI`: no se mencionan como opciones de despliegue de este paquete; el checkpoint GGUF de origen si es consumible por llama.cpp, pero el paquete `.loom` no.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen3-0.6B-loom` | 0,6B | 40.960 tokens (preset Loom) | `.loom` + `weights.loom` | MIT | Runtime draft, solo AMD gfx1151, 1 peticion concurrente |
| `mradermacher/Qwen3-0.6B-GGUF` | 0,6B | no disponible en la informacion | GGUF (Q4_K_M entre otras) | MIT (heredada) | Checkpoint de origen, consumible por llama.cpp |
| `Qwen/Qwen3-0.6B` | 0,6B | no disponible en la informacion | safetensors | MIT (heredada) | Modelo base original de la familia Qwen3 |

No hay datos de rendimiento comparativo en la informacion disponible, por lo que la comparativa se limita a formato, licencia y runtime.

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de `loom-port` `40c6eb6cf9` y no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade en su version publicada; es necesario compilar `loom-serve` desde ese mismo commit.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) figuran como "not yet re-measured" para Strix Halo.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Tool calling, modo thinking y parametros de muestreo aparecen como "not determined": no hay garantia documentada de su funcionamiento.
- Sin soporte de imagen, audio ni decodificacion especulativa en este paquete.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue mas alla de lo que declare el modelo base.
- Riesgo de alucinacion propio de un modelo de 0,6B: la ventana de 40.960 tokens no implica mayor fiabilidad factual.
- Licencia MIT declarada en el paquete, pero conviene verificar la licencia del checkpoint de origen y del modelo base antes de uso comercial en produccion.
- Tamano de repo de 0,0 GB en la metadata de Hugging Face, lo que sugiere que los ficheros pueden no estar completamente subidos o que la metadata no refleja el contenido real.
- Dependencia de hardware muy especifica (AMD gfx1151): no hay informacion sobre funcionamiento en otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-0.6B-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3-0.6B-GGUF
- Repositorio `loom-port` (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
