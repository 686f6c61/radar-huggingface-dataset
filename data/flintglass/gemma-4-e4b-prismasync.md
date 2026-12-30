# flintglass/Gemma-4-E4B-PrismAsync

## Resumen
`Gemma-4-E4B-PrismAsync` (designado Wave 62 por su autor, el usuario de Hugging Face `flintglass`) es un adaptador LoRA de PEFT sobre el modelo base `google/gemma-4-e4b-it`, especializado en programación de sistemas de concurrencia con Python `asyncio`. El adaptador se entrena íntegramente sobre el corpus sintético `flintglass/PrismAsync-Hard-Corpus`, generado con `google/gemma-4-26b-a4b-it` y verificado mediante ejecución real en Python 3.10.

El modelo resuelve un problema muy acotado: la generación de código `asyncio` correcto en condiciones adversas (propagación de cancelación, gestión de timeouts, backpressure y ausencia de tareas en segundo plano filtradas). Según la model card, el adaptador eleva el Pass@1 en el conjunto `hard_test` (n=500) del 8,20 % del modelo base al 37,40 %, con una reducción del 40,3 % en tokens de salida medios (de 1700,3 a 1014,7).

Su relevancia radica en que, con solo 0,3 GB de adaptador y licencia Apache-2.0, un modelo de 4B efectivos alcanza métricas cercanas a modelos de decenas de miles de millones de parámetros en esta tarea concreta. No obstante, las métricas son autoinformadas por el autor y no hay validación independiente disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre `google/gemma-4-e4b-it`, con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador ocupa 0,3 GB; el modelo base es de 4B efectivos) |
| Parametros activos | No aplica (no es MoE; el modelo base se describe como 4B efectivos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe un GGUF `Q4_K_M` de 4,94 GB en el repositorio hermano |
| Idiomas soportados | No disponible (la model card no lo declara) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); GGUF `Q4_K_M` en el repo hermano |

## Arquitectura y entrenamiento
El adaptador se monta sobre `google/gemma-4-e4b-it` mediante PEFT y se distribuye como fichero `adapter_model.safetensors`. No se detalla en la información disponible la configuración interna de LoRA (rango, módulos objetivo, alpha) ni los hiperparámetros de entrenamiento más allá de la selección de checkpoint con `best_epoch=2` sobre el split de validación.

Los datos de entrenamiento provienen exclusivamente de `flintglass/PrismAsync-Hard-Corpus`, un corpus sintético generado con `google/gemma-4-26b-a4b-it` y verificado con doble ejecución en Python 3.10 sobre `asyncio`. Cada implementación se ejecuta en directo contra arneses de concurrencia visibles y ocultos que comprueban límites reales de concurrencia, propagación de cancelación, manejo de timeouts, backpressure y ausencia de tareas en segundo plano filtradas. No se menciona uso de RLHF, DPO ni decodificación especulativa.

## Capacidades
- Generación de código Python `asyncio` con énfasis en primitivas de concurrencia (tasks, gather, semáforos, timeouts, cancelación).
- Cumplimiento de requisitos de higiene en ejecución: la model card reporta una tasa de higiene del 86,0 % frente al 35,2 % del base.
- Reducción de verbosidad en las respuestas: 1014,7 tokens medios frente a 1700,3 del base.
- Capacidades heredadas del modelo base `google/gemma-4-e4b-it` (no detalladas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso
- Generación de clientes asíncronos robustos: el adaptador produce código `asyncio` con propagación explícita de cancelación y timeouts, útil para integrarlo en revisiones de código o plantillas de servicio.
- Revisión automatizada de código concurrente: puede usarse como generador de harness de pruebas que verifique ausencia de tareas filtradas y límites de concurrencia en módulos existentes.
- Evaluación de pipelines de scraping o fanners HTTP: escenarios con backpressure y cancelación son el dominio de entrenamiento principal, por lo que el modelo es adecuado para generar esqueletos de consumidores asíncronos.
- Herramientas internas de CI que generan tests de concurrencia: dado que el modelo produce menos tokens que su base y con mayor tasa de éxito en el arnés, encaja en pipelines con coste por token acotado.
- Educación y andamiaje de ingeniería: útil para producir ejemplos verificados de `asyncio` en documentación técnica, con la cautela de validar cada salida ejecutándola.
- Prototipado de brokers o colas en memoria: el corpus de entrenamiento es puramente en memoria, así que encaja en simulaciones de colas, semáforos y grupos de tareas sin I/O externo.

## Benchmarks y rendimiento
Datos autoinformados por el autor en `hard_test` (n=500, mismo conjunto para base y adaptador):

| Modelo | All-Async Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 51,20 % | 98,0 % | 70,6 % | 51,2 % | 898,2 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 39,20 % | 94,6 % | 58,6 % | 39,2 % | 963,9 |
| `flintglass/Gemma-4-E4B-PrismAsync` | 37,40 % | 86,0 % | 55,4 % | 37,4 % | 1014,7 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 31,80 % | 90,0 % | 51,2 % | 31,8 % | 1414,3 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 25,20 % | 84,0 % | 44,4 % | 25,2 % | 1370,7 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 19,80 % | 80,2 % | 35,8 % | 19,8 % | 1312,2 |
| Base idéntico (`google/gemma-4-e4b-it`) | 8,20 % | 35,2 % | 16,2 % | 8,2 % | 1700,3 |

No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- El adaptador LoRA (0,3 GB) requiere cargar el modelo base `google/gemma-4-e4b-it`; el pico de memoria vendrá determinado por el base y por la cuantización elegida.
- Existe una versión GGUF `Q4_K_M` de 4,94 GB en `flintglass/Gemma-4-E4B-PrismAsync-GGUF`, apta para `llama.cpp` y Ollama en GPU de consumo (por ejemplo, RTX 4090 con 24 GB de VRAM); no se confirma compatibilidad con GPUs de menos de 8 GB.
- Para formato PEFT con `transformers`, se necesita una GPU con VRAM suficiente para el base en `torch_dtype="auto"`; no se detalla el mínimo.
- Opciones de despliegue: `transformers` + PEFT (carga del adaptador), `llama.cpp` y Ollama (con la versión GGUF).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Pass@1 async | Higiene | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-31B-IT | 31B | 51,20 % | 98,0 % | No disponible en la información | No disponible |
| Qwen3.8-27B | 27B | 39,20 % | 94,6 % | No disponible en la información | No disponible |
| Gemma-4-E4B-PrismAsync | 4B efectivos | 37,40 % | 86,0 % | Apache-2.0 | Adapter + GGUF |
| GPT-OSS-120B | 120B | 31,80 % | 90,0 % | No disponible en la información | No disponible |
| DeepSeek-V3.2 | No disponible | 25,20 % | 84,0 % | No disponible en la información | No disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | 19,80 % | 80,2 % | No disponible en la información | No disponible |
| Gemma-4-E4B-IT (base) | 4B efectivos | 8,20 % | 35,2 % | Apache-2.0 | Safetensors |

Las cifras provienen de la model card del autor; no hay evaluación independiente de los competidores en este mismo conjunto.

## Limitaciones y advertencias
- Los resultados son autoinformados por el autor y proceden de un corpus sintético propio (`PrismAsync-Hard-Corpus`); la cifra del 37,40 % representa el % de ejecuciones fuera de distribución y no se puede generalizar a código `asyncio` real con I/O de disco o red.
- El entrenamiento usa exclusivamente primitivas en memoria; el rendimiento del modelo en código que interactúa con sockets, ficheros o hilos del sistema operativo puede ser peor.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha; sin validación por parte de la comunidad.
- Tasa de higiene del 86,0 %, inferior al 98 % del modelo base Gemma-4-31B-IT; el modelo base ya parte de un 35,2 %, pero aún hay margen de mejora.
- Sesgos, idiomas y capacidades del base no están documentados en la información disponible; el usuario debe asumir la model card del base `google/gemma-4-e4b-it`.
- Licencia Apache-2.0 declarada; queda la responsabilidad de verificar que la licencia del modelo base (Gemma) es compatible con Apache-2.0 en el uso previsto, ya que la información proporcionada no lo aclara.
- El adaptador no es autónomo: requiere descargar el modelo base `google/gemma-4-e4b-it` o bien usar el GGUF hermano.

## Enlaces
- Adaptador PEFT: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAsync
- GGUF `Q4_K_M`: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAsync-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Modelos citados en benchmarks: https://huggingface.co/google/gemma-4-31b-it, https://huggingface.co/qwen/qwen3.8-27b, https://huggingface.co/openai/gpt-oss-120b, https://huggingface.co/deepseek/deepseek-v3.2, https://huggingface.co/qwen/qwen3.6-35b-a3b
