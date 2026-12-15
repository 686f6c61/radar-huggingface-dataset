# loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom

## Resumen

`loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom` es un paquete de despliegue para el runtime AMD Loom (ecosistema `hrx-system` / `hrx-loom`) que empaqueta el checkpoint GGUF `orcarouter_Qwen3.8-27B-Uncensored-Q4_K_M.gguf`, publicado originalmente por bartowski. No es un modelo entrenado desde cero: es una conversión de formato que traduce los pesos GGUF a programas `.loom` y un `model.json` mediante la herramienta `loom-port`, sin intervención de un LLM en el proceso de generación.

El interés del repositorio es de infraestructura más que de modelado: permite ejecutar un modelo de 27B cuantizado en Q4_K_M sobre GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395) a través de `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador ("draft runtime") y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo.

La relevancia actual es limitada pero específica: cubre el nicho de inferencia local en hardware AMD Strix Halo con una alternativa a llama.cpp, con ventana de contexto de 40.960 tokens por petición y concurrencia de una sola petición. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño declarado es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Qwen3.8-27B; no se detalla en la model card) |
| Parametros totales | 27B (según el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Runtime | hrx-loom / loom-serve (borrador, commit `40c6eb6cf9` de loom-port) |
| Hardware objetivo | AMD gfx1151 (Strix Halo, Ryzen AI Max+ 395) |
| Modelo base | `bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre número de tokens, composición del dataset, RLHF, DPO ni innovaciones técnicas del checkpoint original. Toda la información técnica disponible corresponde al empaquetado Loom, no al modelo.

El empaquetado se generó con `loom-port` en el commit `40c6eb6cf9`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports del runtime. El resultado son programas `.loom` generados (kernels) más `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` con bloqueo de hashes sha256 y un `REPORT.md` con la metodología de medición. La decodificación especulativa no aplica en este paquete. El checkpoint GGUF no se modifica: se traduce, no se reentrena.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Concurrencia de una sola petición simultánea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Decodificación especulativa: no aplica.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Strix Halo: ejecutar un modelo de 27B cuantizado en Q4_K_M sobre un Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, usando `--device=amdgpu://?completion_spin_ns=4294967295` para espera activa de finalizaciones GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. Es el escenario para el que se publica el paquete.
- Evaluación comparativa frente a llama.cpp: el paquete incluye gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) pensados para medir la fidelidad de Loom frente a la referencia de llama.cpp sobre el mismo GGUF. Útil para equipos que validan un runtime alternativo antes de adoptarlo.
- Sustitución de backend en aplicaciones con cliente OpenAI: cualquier cliente que apunte a `http://127.0.0.1:8080/v1/chat/completions` con el modelo `orcarouter/Qwen3.8-27B-Uncensored` puede redirigirse a Loom sin cambiar el código de aplicación, siempre que no dependa de tool calling ni de razonamiento extendido (estados no determinados).
- Procesamiento de documentos largos de hasta 40.960 tokens: la ventana permitida cubre documentos de decenas de miles de tokens en una sola petición, adecuada para resumen o extracción sobre textos extensos, con la limitación de una única petición concurrente.
- Prototipado de pipelines de agentes en hardware AMD: el gate `agent` (bucle multi-turno con tool calling, renderizado exacto del prompt y reutilización de historial) existe en el conjunto de pruebas, aunque su estado es "no re-medido"; sirve como banco de pruebas para validar agentes antes de llevarlos a producción.
- Integración con Lemonade: el paquete se puede traer con `lemonade pull loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom`, lo que facilita su inclusión en flujos de trabajo que ya usan Lemonade como gestor de modelos, con la advertencia de que la versión publicada de Lemonade aún no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Un gate sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint es de 27B en Q4_K_M, pero la model card no publica cifras de memoria.
- GPU objetivo declarada: AMD gfx1151, es decir, Ryzen AI Max+ 395 "Strix Halo" (APU con memoria unificada).
- GPU recomendadas: no disponible. No se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete está orientado a Strix Halo; no se declara soporte para otras GPU de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, con la salvedad de que hay que compilarlo desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles. La model card indica que las mediciones de rendimiento no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom` | 27B | 40.960 tokens | Paquete Loom (`.loom`, `weights.loom`) | MIT | Publicado en HF, 0 descargas, runtime en borrador |
| `bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF` | 27B | no disponible | GGUF (Q4_K_M entre otras) | MIT (heredada) | Checkpoint base del paquete |
| llama.cpp sobre el mismo GGUF | 27B | no disponible | GGUF | MIT | Runtime de referencia usado en los gates |

La comparación con otros modelos de 27B de la misma categoría (por ejemplo, familias Qwen de 27B no censuradas) no está disponible en la información proporcionada: no hay datos de benchmarks ni de especificaciones del checkpoint original más allá del nombre.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` en el commit `40c6eb6cf9` contra `ROCm/hrx-system` en `4804a0259e`; las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todos los gates de corrección figuran como "not yet re-measured"; un gate sin ejecución registrada no aporta evidencia de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento, esfuerzo de razonamiento, audio y muestreo: estados "no determinado". No se debe asumir su funcionamiento en producción.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la tiene.
- Concurrencia limitada a una petición simultánea, lo que descarta despliegues con múltiples usuarios concurrentes.
- Salida máxima de 4.096 tokens por petición (preset `max_tokens`), inferior al contexto de 40.960 tokens.
- Riesgo de alucinación y sesgos: no disponible; la model card no documenta evaluación de sesgos ni tasas de alucinación.
- La etiqueta "Uncensored" del checkpoint base sugiere un ajuste que reduce las negativas del modelo; no hay documentación en la información proporcionada sobre qué comportamientos se han modificado ni sobre riesgos asociados.
- Licencia MIT declarada en el paquete, pero la model card no detalla restricciones adicionales del checkpoint base.
- Idiomas soportados: no disponibles.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-15 (ambas marcas con un segundo de diferencia), lo que indica un paquete recién publicado y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-orcarouter_Qwen3.8-27B-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/orcarouter_Qwen3.8-27B-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
