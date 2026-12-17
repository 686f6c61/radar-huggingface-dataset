# loom-draft/unsloth-Qwen3-Coder-Next-loom

## Resumen

`loom-draft/unsloth-Qwen3-Coder-Next-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3-Coder-Next-UD-Q4_K_XL.gguf` publicado por unsloth, derivado a su vez del modelo Qwen3-Coder-Next de Qwen. El paquete lo genera `loom-port` (commit `c78994a957`) a partir de los ficheros del GGUF, sin intervención de un LLM en el bucle, y está orientado a ejecutar el modelo sobre GPUs AMD mediante el runtime `hrx-system` de ROCm.

Su relevancia es acotada y experimental: se trata de un borrador de runtime (`loom-draft`) para la plataforma AMD Loom, con soporte previsto para el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). La model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0.0 GB en el momento de la consulta, y las mediciones de rendimiento y las puertas de corrección de Strix Halo figuran como "not yet re-measured".

Al ser un empaquetado de inferencia y no un modelo propio, los datos de arquitectura, entrenamiento y benchmarks del modelo subyacente (Qwen3-Coder-Next) no se detallan en la información disponible; la ficha recoge únicamente lo que el paquete documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Qwen3-Coder-Next; el paquete es un conjunto de programas `.loom` generados por `loom-port` sobre un GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF `Qwen3-Coder-Next-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como `weights.loom` y programas `program/*.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | unsloth/Qwen3-Coder-Next-GGUF @ `ce09c67` |
| Esquema de tarjeta | `loom-card/3` (generador `7742274`) |
| Tamaño del repo | 0.0 GB |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna del modelo Qwen3-Coder-Next ni sobre su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO, etc.); todos esos datos figuran como no disponibles en la información proporcionada. Lo que sí documenta la tarjeta es la cadena de generación del artefacto: `loom-port` en el commit `c78994a957`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime propios, transforma el GGUF `Qwen3-Coder-Next-UD-Q4_K_XL.gguf` en programas `.loom` y un fichero `weights.loom`.

El paquete incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), `info.json` (mediciones, evidencia de puertas y versiones) y `REPORT.md` (metodología de medición). Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) están definidas pero sin ejecución registrada en Strix Halo: la tarjeta indica explícitamente que un gate sin ejecución registrada no muestra evidencia.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`), con modelo invocable como `Qwen/Qwen3-Coder-Next`.
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida por preset.
- Tool calling: marcado como "not determined" (no determinado) en la tabla de características del paquete.
- Razonamiento / thinking: no aplicable según la tarjeta.
- Razonamiento con esfuerzo configurable (reasoning effort): no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de la pila Loom sobre AMD: el paquete sirve para probar el runtime `hrx-loom` y `loom-serve` en GPUs AMD con un modelo de código real, verificando que la API OpenAI responde y que el contexto de 40.960 tokens se sostiene en una única petición.
- Asistencia de código en local sobre Strix Halo: con un APU Ryzen AI Max+ 395 y el preset `max_tokens` de 4.096, se puede usar como asistente de autocompletado y explicación de código en un entorno de desarrollo sin GPU NVIDIA.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/unsloth-Qwen3-Coder-Next-loom` permite desplegar el paquete desde el gestor de modelos de Lemonade una vez que la versión de `hrx-loom` incluya el commit necesario.
- Reproducción de la cadena de portado: investigadores que trabajen en `loom-port` pueden usar este paquete como caso de prueba para comparar la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF (`golden`, `compare`, `kl`).
- Benchmarking de cuantización UD-Q4_K_XL en AMD: el paquete fija una cuantización concreta y permite medir latencia y throughput en gfx1151 una vez re-medido, comparando con llama.cpp en el mismo hardware.
- Servicio de chat de un solo hilo para prototipos: con concurrencia 1 y contexto de 40k, encaja en prototipos de agentes de código de un solo usuario donde no se requiere paralelismo.
- Validación de tool calling antes de producción: la puerta `agent` (bucle multi-turno de tool calling con renderizado exacto del prompt y reutilización de historial) está definida en el paquete, por lo que puede usarse para decidir si el modelo subyacente es apto para agentes antes de adoptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que los resultados de Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de corrección figuran como "not yet re-measured". Tampoco se proporcionan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible (no se publican parámetros totales ni tamaño del GGUF; el repo ocupa 0.0 GB en la consulta).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según la sección de rendimiento de la tarjeta.
- GPU recomendadas: no disponible; el runtime es específico de ROCm/AMD (`amdgpu://`).
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3-Coder-Next-loom`). La tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecución documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa cuantitativa; la información disponible no incluye parámetros, contexto ni resultados del modelo subyacente. A continuación se comparan únicamente los artefactos documentados:

| Aspecto | loom-draft/unsloth-Qwen3-Coder-Next-loom | unsloth/Qwen3-Coder-Next-GGUF | Qwen3-Coder-Next (modelo original) |
|---|---|---|---|
| Tipo de artefacto | Paquete Loom (`.loom` + `model.json`) | Checkpoint GGUF | Modelo base |
| Licencia | MIT | no disponible | no disponible |
| Contexto | 40.960 tokens (límite del paquete) | no disponible | no disponible |
| Hardware objetivo | AMD gfx1151 vía ROCm/hrx-system | no disponible | no disponible |
| Estado | Borrador (`loom-draft`), gates sin re-medir | Publicado | no disponible |
| Runtime | `loom-serve` (compilación desde commit) / Lemonade | llama.cpp y compatibles | no disponible |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; se requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) están sin ejecución registrada en Strix Halo; la tarjeta indica que un gate sin ejecución no muestra evidencia.
- El rendimiento en Strix Halo no está re-medido; no hay cifras de latencia ni throughput publicadas.
- Tool calling y muestreo figuran como "not determined"; no se garantiza su funcionamiento.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por preset.
- Sin soporte de visión, audio, razonamiento con esfuerzo configurable ni decodificación especulativa (marcados como no aplicables).
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe más allá de la del modelo subyacente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base no se detallan en la información proporcionada; conviene verificar la licencia de Qwen3-Coder-Next antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Coder-Next-loom
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/Qwen3-Coder-Next-GGUF
- Repositorio `loom-port` (commit de generación): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
