# loom-draft/unsloth-Qwen3.6-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-27B-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `unsloth/Qwen3.6-27B-GGUF` (`Qwen3.6-27B-UD-Q4_K_XL.gguf`, revisión `82d411a`). El objetivo es ejecutar ese checkpoint sin modificar sobre GPU AMD mediante el runtime `hrx-loom` / `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`).

Es relevante porque demuestra la ruta de portabilidad de un modelo Qwen de 27B cuantizado a un stack de inferencia alternativo (ROCm/hrx-system) pensado para hardware AMD como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete es un borrador: procede de un commit concreto de `loom-port` (`40c6eb6cf9`) construido contra `hrx-system` `4804a0259e`, y ni `hrx-loom` 0.3.0 publicado ni Lemonade pueden servirlo todavía sin recompilar `loom-serve`.

El modelo subyacente es Qwen3.6-27B en cuantización UD-Q4_K_XL; el paquete Loom limita la petición a 40.960 tokens de contexto, 1 petición concurrente y 4.096 tokens de salida máxima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6-27B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, checkpoint base `Qwen3.6-27B-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | `hrx-loom` / `loom-serve` (ROCm/hrx-system), dispositivo `amdgpu://` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: es una traducción del grafo y los pesos del GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` a programas Loom generados por `loom-port` (`40c6eb6cf9`, "the generator alone, no LLM in the loop"). Los ficheros incluyen `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`; `model.json` y `model.json.lock` fijan los ficheros fuente con verificación sha256 en `loom-fetch`.

La arquitectura interna del Qwen3.6-27B (número de capas, atención, datos de entrenamiento, uso de RLHF/DPO) no se detalla en la información proporcionada. Lo que sí se documenta es la capa de ejecución: `loom-serve` con `--pool_backing=fixed` (reserva el pool de memoria por adelantado) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo). No hay decodificación especulativa ni "reasoning effort" (marcados como no aplicables).

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado" (las etiquetas think del modelo base no están verificadas en este runtime).
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Multilingüismo: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación de portabilidad a AMD: servir el Qwen3.6-27B cuantizado en UD-Q4_K_XL sobre GPU AMD (gfx1151) con `loom-serve` para medir si el stack Loom reproduce la salida de llama.cpp sobre el mismo GGUF.
- Integración con Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.6-27B-loom` permite incorporar el paquete a un flujo de servidor local; útil para prototipar clientes OpenAI-compatible sin cambiar el código de la aplicación.
- Asistente local de un solo usuario: con 40.960 tokens de contexto y 1 petición concurrente, encaja en escenarios de escritorio donde un único usuario mantiene conversaciones largas con documentos de hasta ~30k tokens.
- Validación de kernels y precisión: las puertas `kernel_tests`, `golden`, `compare` y `kl` de `loom-benchmark` permiten comprobar que los kernels generados coinciden con las implementaciones de referencia y que las probabilidades de siguiente palabra no se alejan más que llama.cpp de la matemática exacta en f32.
- Pruebas de agentes multi-turno con tool calling: la puerta `agent` (y `agent_think_off`) valida el renderizado exacto del prompt, la reutilización de historial y la validez de las llamadas a herramientas frente a llama.cpp, una vez que el estado "no determinado" se resuelva.
- Banco de pruebas de cuantización: comparar la distribución de primer token y el argmax a T=0 entre Loom y llama.cpp sobre el mismo GGUF para decidir si UD-Q4_K_XL es aceptable en producción.
- Reproducibilidad de builds: al fijar commits (`loom-port` `40c6eb6cf9`, `hrx-system` `4804a0259e`, checkpoint `82d411a`) y hashes sha256, el paquete sirve como artefacto auditable en pipelines de CI para detectar regresiones del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que las mediciones de rendimiento para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es un GGUF de 27B en UD-Q4_K_XL (aproximadamente 16-17 GB de pesos en Q4, estimación orientativa no confirmada en la información proporcionada), más el pool de memoria que `--pool_backing=fixed` reserva por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), dispositivo `amdgpu://`.
- Cabe en GPU de consumo: no hay datos confirmados; Strix Halo es un APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `40c6eb6cf9` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull`). `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlo todavía.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.6-27B-loom` | 27B | 40.960 tokens (preset) | `.loom` / `loom-serve` (AMD) | MIT | Borrador, sin mediciones |
| `unsloth/Qwen3.6-27B-GGUF` (base) | 27B | no disponible | GGUF / llama.cpp, Ollama, etc. | MIT (heredada) | Publicado |
| Qwen3.6-27B original | 27B | no disponible | safetensors / transformers, vLLM | MIT (heredada) | Publicado |

La diferencia clave frente al GGUF base es el runtime: el paquete Loom apunta a GPU AMD vía `hrx-loom`, mientras que el GGUF se sirve con llama.cpp u otros motores. No hay datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `40c6eb6cf9` con backports; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve`.
- Sin evidencia de corrección: todas las puertas de `loom-benchmark` están "not yet re-measured"; no hay garantía registrada de paridad con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo figuran como "no determinado".
- Sin visión: la entrada de imagen no está soportada por Loom aunque el modelo upstream sí la tenga.
- Concurrencia limitada a 1 petición; salida máxima de 4.096 tokens.
- Contexto efectivo limitado a 40.960 tokens por el preset, no necesariamente el máximo del modelo base.
- Idiomas soportados no documentados.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Repo de 0.0 GB según Hugging Face: los pesos pueden no estar materializados en el repositorio y descargarse vía `loom-fetch` desde el checkpoint fuente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-27B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Repositorio `loom-port` (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
