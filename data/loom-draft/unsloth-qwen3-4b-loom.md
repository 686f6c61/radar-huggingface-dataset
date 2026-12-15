# loom-draft/unsloth-Qwen3-4B-loom

## Resumen

`loom-draft/unsloth-Qwen3-4B-loom` es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen3-4B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-4B-GGUF`. No es un modelo nuevo ni un fine-tune: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutarse sobre GPUs AMD, en concreto Strix Halo (gfx1151).

El interés es de infraestructura más que de modelado: permite servir Qwen3-4B cuantizado en UD-Q4_K_XL mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve`, con 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida. El paquete se publica como borrador ("draft runtime"): requiere una compilación concreta de `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

El repositorio tiene 0 descargas y 0 likes, tamaño 0.0 GB y no incluye pesos en el propio repo (se descargan vía `loom-fetch` desde el repo de Unsloth). La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); empaquetado como programas Loom generados por `loom-port` |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Unsloth Dynamic 4-bit K-quant XL) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) + programas `.loom` y `weights.loom` generados |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3`, generador `7742274` |
| Checkpoint fuente | `unsloth/Qwen3-4B-GGUF` @ `22c9fc8`, archivo `Qwen3-4B-UD-Q4_K_XL.gguf` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer denso de 4.000 millones de parámetros de la familia Qwen3. La información proporcionada no detalla datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni innovaciones de arquitectura específicas de Qwen3; esos datos corresponden a la model card original de Qwen3-4B, no incluida aquí.

Lo específico de este paquete es la capa de ejecución: `loom-port` (commit `40c6eb6cf9`) traduce el GGUF a programas `.loom` y un `weights.loom`, generados contra ROCm/hrx-system `4804a0259e` con backports de runtime. El paquete incluye `model.json`/`model.json.lock` con hashes sha256 verificados por `loom-fetch`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`. El checkpoint GGUF no se modifica.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Hasta 4.096 tokens de salida por respuesta (límite del preset `max_tokens`).
- Tool calling: estado "no determinado" en la tabla de features del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Capacidades multilingües: no disponible en la información proporcionada.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat en GPUs AMD Strix Halo: desplegar Qwen3-4B cuantizado en UD-Q4_K_XL sobre un Ryzen AI Max+ 395 (gfx1151) usando `loom-serve` y consumirlo con cualquier cliente OpenAI-compatible apuntando a `http://127.0.0.1:8080/v1/chat/completions`. Adecuado porque el paquete está generado específicamente para ese target.
- Evaluación de la pila Loom frente a llama.cpp: el paquete define gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) pensados para comparar token a token y distribución de probabilidades contra una referencia de llama.cpp sobre el mismo GGUF. Útil para validar el runtime antes de adoptarlo.
- Prototipado de asistentes con contexto largo: con 40.960 tokens de ventana se pueden procesar documentos de decenas de miles de tokens (el gate `golden` contempla documentos de 1k-32k) en un único turno, sin trocear.
- Integración en Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-4B-loom` permite incorporar el paquete a un entorno Lemonade, aunque la model card advierte de que la versión publicada de Lemonade todavía no puede servirlo y hay que compilar `loom-serve` desde el commit indicado.
- Generación de texto por lotes de baja concurrencia: al soportar 1 petición concurrente, encaja en cargas secuenciales (procesado de documentos uno a uno, resúmenes, clasificación) más que en servidores de alta concurrencia.
- Entorno de desarrollo sin GPU NVIDIA: al estar orientado a `amdgpu://` (ROCm), sirve para equipos con GPU AMD donde no hay CUDA disponible.
- Validación de cuantización UD-Q4_K_XL: permite comparar el comportamiento de la cuantización dinámica de Unsloth frente a la referencia llama.cpp mediante los gates `compare` y `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados en Strix Halo (gfx1151) "no se han vuelto a medir todavía" y que todos los gates de corrección figuran como "not yet re-measured". Tampoco hay comparativa de rendimiento frente a llama.cpp con cifras.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), dispositivo `amdgpu://`; la model card no documenta otros targets.
- VRAM estimada: no disponible en la información proporcionada (el checkpoint es UD-Q4_K_XL de un modelo de 4B, pero no se indica el consumo medido).
- GPU recomendadas: Strix Halo (gfx1151) según la model card; no se mencionan A100, H100 ni RTX.
- Cabe en GPU de consumo: sí, el target declarado es una APU de consumo (Ryzen AI Max+ 395); no se confirman otras.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade (con la salvedad de que la versión publicada no puede servirlo). No se menciona vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; la model card remite a `REPORT.md` para las mediciones, pero no incluye cifras en el texto.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-4B-loom` | 4B | 40.960 tokens | GGUF + programas `.loom` | MIT | Runtime Loom para AMD Strix Halo; gates sin re-medir |
| `unsloth/Qwen3-4B-GGUF` | 4B | No disponible en la información | GGUF | No disponible en la información | Checkpoint fuente sin modificar; ejecutable con llama.cpp |
| Qwen3-4B original | 4B | No disponible en la información | Safetensors | No disponible en la información | Modelo base de la familia Qwen3 |

La única alternativa directamente comparable en la información disponible es el GGUF original de Unsloth, del que este paquete es una conversión. No hay datos de rendimiento para comparar ninguno de los tres.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `40c6eb6cf9` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía.
- Todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`, `vision`) figuran como "not yet re-measured": no hay evidencia registrada de corrección en Strix Halo.
- Rendimiento en Strix Halo sin re-medir: no hay cifras de latencia ni throughput.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de servidor de alta concurrencia.
- Límite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling, razonamiento/thinking y muestreo están marcados como "no determinado": no se garantiza su funcionamiento.
- Sin soporte de imagen, audio, decodificación especulativa ni reasoning effort (marcados como no aplicables).
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son los inherentes al modelo base Qwen3-4B, no evaluados aquí.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe más allá de lo que declare Qwen3-4B.
- Licencia MIT declarada en el paquete; el checkpoint base es de Unsloth/Qwen3 y sus términos propios no se detallan en la información proporcionada.
- Repositorio con 0 descargas, 0 likes y 0.0 GB: no incluye pesos; requiere `loom-fetch` para descargarlos desde el repo de Unsloth.
- El tag `strix-halo` y el comando de ejemplo usan `amdgpu://`: el paquete está orientado a AMD ROCm, no a CUDA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-4B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3-4B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Resultados de búsqueda web: todos corresponden a productos no relacionados (Loom.com, loom.fr, Atlassian Loom) y no son relevantes para este modelo.
