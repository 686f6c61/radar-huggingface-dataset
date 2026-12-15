# loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom` es un paquete de inferencia para AMD Loom (formato `.loom` y ficha `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-14B-Instruct-GGUF` en su cuantización `q4_k_m`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin intervención de un LLM en el proceso), pensada para ejecutar modelos sobre GPUs AMD mediante el runtime `hrx-loom` / `hrx-system`.

No es un modelo nuevo ni un fine-tuning: es una reempaquetado ejecutable del Qwen2.5-Coder-14B-Instruct original de Alibaba Qwen, orientado a servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) sobre hardware AMD, en concreto el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Su relevancia es de infraestructura: permite desplegar un modelo de código de 14B en GPUs AMD con un runtime alternativo a llama.cpp, aunque el propio paquete se marca como "draft runtime" y muchas métricas de rendimiento y correctitud aún no se han vuelto a medir.

El paquete fija un contexto de 40.960 tokens por petición, una concurrencia de 1 petición simultánea y un máximo de 4.096 tokens de salida por preset. La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), checkpoint GGUF Q4_K_M |
| Parametros totales | 14B (según el nombre del modelo base; no se detalla en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (según la ficha del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la ficha del paquete (el modelo base Qwen2.5-Coder es multilingüe, pero no se detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` y `weights.loom` |
| Modelo base | Qwen/Qwen2.5-Coder-14B-Instruct-GGUF (commit `d0a692e`) |
| Runtime | hrx-loom / loom-serve (ROCm/hrx-system), Lemonade |
| Concurrencia | 1 petición simultánea |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-14B-Instruct, un transformer decoder-only de 14.000 millones de parámetros de la familia Qwen2.5-Coder de Alibaba Qwen, ajustado para instrucciones y tareas de código. El paquete Loom no modifica los pesos: toma el GGUF `qwen2.5-coder-14b-instruct-q4_k_m.gguf` y genera programas `.loom` y un `model.json` mediante `loom-port` (commit `40c6eb6cf9`), construido contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del runtime.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica del paquete es de runtime, no de modelo: compilación de kernels para AMD (gfx1151), opción de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No aplica decodificación especulativa, modo de razonamiento ni entrada de imagen o audio según la tabla de características.

## Capacidades

- Generación de texto y código en el checkpoint base Qwen2.5-Coder-14B-Instruct (capacidades heredadas del modelo original).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por petición.
- Concurrencia limitada a 1 petición simultánea.
- Máximo de 4.096 tokens de salida por preset.
- Tool calling: estado "no determinado" en la ficha (`?`).
- Sampling (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Razonamiento / thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no detalladas en la ficha del paquete.

## Casos de uso

- Asistente de código en local sobre GPU AMD: servir Qwen2.5-Coder-14B-Instruct en un equipo con Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, exponiendo un endpoint compatible con OpenAI para integrarlo en editores o plugins de autocompletado y chat.
- Generación y revisión de código en pipelines internos: usar la API `/v1/chat/completions` para tareas de explicación, refactorización o generación de tests en un entorno controlado, aprovechando el contexto de 40.960 tokens para incluir varios ficheros en la petición.
- Evaluación de runtimes alternativos a llama.cpp: comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF (gates `golden`, `compare`, `kl`) en un entorno de pruebas con hardware AMD.
- Prototipado de asistentes conversacionales de un solo usuario: con concurrencia 1 y 4.096 tokens de salida, es adecuado para demos locales y uso personal, no para servicios con múltiples clientes simultáneos.
- Integración en Lemonade: `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom` permite desplegar el paquete desde el gestor de Lemonade en entornos compatibles.
- Banco de pruebas de kernels y corrección numérica: ejecutar los gates de `loom-benchmark` (`kernel_tests`, `logits`, `sampling`, `consistency`, `agent`) para validar la implementación de Loom sobre gfx1151 antes de adoptarla en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; para un modelo de 14B en Q4_K_M el peso ronda los 8-9 GB, pero no se confirma en la información proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la ficha.
- Compatibilidad con GPU consumer NVIDIA: no disponible (el paquete está orientado a AMD/ROCm).
- Runtime: `loom-serve` (hrx-loom 0.3.0 o build desde el commit `40c6eb6cf9` de `loom-port`), Lemonade.
- Nota de versión: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit indicado con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no medidos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen-Qwen2.5-Coder-14B-Instruct-loom (este) | 14B | 40.960 tokens | MIT | `.loom` / loom-serve, Lemonade | Paquete draft para AMD gfx1151; métricas sin medir |
| Qwen/Qwen2.5-Coder-14B-Instruct-GGUF | 14B | no disponible en la ficha | MIT | GGUF / llama.cpp | Checkpoint base sin modificar; referencia de comparación |
| Qwen2.5-Coder-14B-Instruct (safetensors) | 14B | no disponible en la ficha | MIT | safetensors / vLLM, TGI | Versión original del modelo; no empaquetada para Loom |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Paquete marcado como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; requiere compilar `loom-serve` desde un commit concreto.
- Todos los gates de correctitud y las mediciones de rendimiento en Strix Halo figuran como no medidos; no hay evidencia publicada de paridad con llama.cpp.
- Concurrencia limitada a 1 petición simultánea, lo que impide uso en servicios multiusuario.
- Máximo de 4.096 tokens de salida por preset, insuficiente para tareas de generación muy larga.
- Tool calling y sampling con estado "no determinado"; no se garantiza su funcionamiento.
- Sin soporte de razonamiento, decodificación especulativa, imagen ni audio.
- Idiomas soportados no detallados en la ficha del paquete.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-Coder-14B-Instruct; no se documentan en esta ficha.
- Licencia MIT declarada, pero conviene verificar los términos del modelo base Qwen2.5-Coder antes de uso comercial.
- Orientado a hardware AMD (gfx1151); no hay información sobre compatibilidad con otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-14B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web devueltos corresponden a Loom (loom.com) y Loom (loom.fr), que no guardan relación con el runtime AMD Loom; no se han incluido como enlaces relevantes.
