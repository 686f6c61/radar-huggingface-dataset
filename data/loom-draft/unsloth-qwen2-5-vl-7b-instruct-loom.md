# loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen2.5-VL-7B-Instruct-UD-Q4_K_XL.gguf` de Unsloth, que a su vez es una cuantizacion del modelo Qwen2.5-VL-7B-Instruct de Alibaba. No es un modelo nuevo ni un fine-tuning: los pesos son los del checkpoint original sin modificar, y lo que aporta el repositorio es la traduccion de esos pesos a programas Loom ejecutables sobre GPUs AMD mediante el runtime `hrx-system` / `hrx-loom`.

El modelo subyacente es un transformer multimodal de 7.000 millones de parametros con capacidad de vision, disenado para instrucciones en lenguaje natural y tareas visuales. El paquete Loom, sin embargo, expone solo una parte de esas capacidades: la model card indica explicitamente que la entrada de imagen no esta soportada por Loom, aunque el modelo original si la tiene.

Su relevancia es acotada y experimental: se trata de un "draft runtime" generado con `loom-port` contra una revision concreta de `hrx-system`, y la propia card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin recompilar `loom-serve`. Ademas, las mediciones de rendimiento y las puertas de correccion en Strix Halo aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), empaquetado como programas Loom |
| Parametros totales | 7B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como `weights.loom` + `program/*.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena nada: `loom-port` (commit `40c6eb6cf9`) genera los programas Loom a partir del GGUF `Qwen2.5-VL-7B-Instruct-UD-Q4_K_XL.gguf` descargado de `unsloth/Qwen2.5-VL-7B-Instruct-GGUF` en la revision `68bb8bc`, sin intervencion de un LLM en el bucle de generacion. El modelo base es un transformer de Qwen2.5-VL con 7B de parametros y un proyector visual, aunque el runtime Loom no expone la ruta de imagen.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas del paquete mas alla del propio pipeline de generacion de kernels y de la integracion con `hrx-system` (revision `4804a0259e` con backports de runtime de `loom-port`).

## Capacidades

- Generacion de texto en estilo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable segun la model card del paquete.
- Razonamiento / thinking: no aplicable.
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soporta).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPUs AMD: el paquete expone un endpoint compatible con OpenAI, por lo que puede conectarse a clientes y frameworks existentes sin adaptadores, siempre que se ejecute sobre el runtime `hrx-loom` correcto.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, es adecuado para resumir o extraer informacion de contratos, informes o transcripciones que no caben en ventanas de 8k o 16k.
- Prototipado de inferencia en Strix Halo: sirve como banco de pruebas para validar el stack Loom frente a llama.cpp en hardware AMD Ryzen AI Max+ 395 (gfx1151), aunque las mediciones comparativas aun no estan registradas.
- Evaluacion de cuantizacion Q4_K_XL: permite medir el impacto de la cuantizacion dinamica de Unsloth en calidad de salida y velocidad en un runtime alternativo a llama.cpp.
- Generacion de texto en entornos sin GPU NVIDIA: al estar orientado a `amdgpu://`, cubre escenarios donde CUDA no esta disponible y se busca una alternativa basada en ROCm.
- Integracion en pipelines de evaluacion de runtimes: las puertas de correccion (`golden`, `kl`, `sampling`, `logits`, `decision`) lo convierten en un candidato para comparar fidelidad numerica frente a la implementacion de referencia de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 7B de parametros en Q4_K_XL, la estimacion habitual ronda los 4-5 GB de pesos, mas overhead de contexto y pools; la card no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags `strix-halo` y `amdgpu://`.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas sin recompilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue con llama.cpp, vLLM, Ollama o TGI: no disponibles para este paquete; el GGUF de origen si es compatible con llama.cpp, pero el paquete `.loom` no.
- Latencia y throughput: no disponibles; no hay mediciones registradas.
- Ajustes recomendados por la card: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` | 7B | 40.960 tokens | No en Loom (si en el base) | MIT | Loom (`weights.loom`, `model.json`) |
| `unsloth/Qwen2.5-VL-7B-Instruct-GGUF` | 7B | no disponible en la informacion | Si | MIT | GGUF, ejecutable con llama.cpp |
| Qwen2.5-VL-7B-Instruct (original) | 7B | no disponible en la informacion | Si | MIT (segun el paquete) | safetensors / GGUF |

La diferencia practica entre el paquete Loom y el GGUF de Unsloth no esta en los pesos, que son los mismos, sino en el runtime: Loom ofrece un endpoint OpenAI sobre `amdgpu://` con 40.960 tokens de contexto y concurrencia 1, mientras que el GGUF de origen se ejecuta con llama.cpp y conserva la entrada de imagen. No hay datos de rendimiento comparativo registrados.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`.
- Sin evidencia de correccion: todas las puertas de calidad (`golden`, `kl`, `compare`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured"; no hay validacion publicada frente a llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo.
- Vision no funcional: aunque el modelo base es multimodal, Loom no soporta entrada de imagen, por lo que el paquete solo sirve para texto.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens, lo que restringe su uso en produccion con carga concurrente.
- Tool calling, razonamiento y decodificacion especulativa marcados como "not applicable".
- Muestreo sin determinar: el comportamiento de temperature, top_k, seed y penalizaciones no esta confirmado.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 7B en cuantizacion Q4, es esperable un degradado respecto al modelo en precision completa, aunque no hay mediciones que lo respalden.
- Licencia MIT declarada en el paquete y en el modelo base; no se detallan restricciones adicionales, pero conviene verificar los terminos del checkpoint original de Qwen antes de uso comercial.
- Cero descargas y cero likes en el repositorio: no hay evidencia de uso en la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit concreto de `loom-port`: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
