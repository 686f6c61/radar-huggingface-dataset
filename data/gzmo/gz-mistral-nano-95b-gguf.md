# gzmo/GZ-Mistral-Nano-95B-GGUF

## Resumen

GZ-Mistral-Nano-95B-GGUF es una cuantización GGUF de tipo IQ2_XXS publicada por el usuario gzmo a partir del checkpoint no censurado NemoChonk-Nano-95B-A7B-Uncensored-GGUF de AtomicChat, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y 7B parámetros activos por token, orientado a generación de texto en inglés.

El propósito declarado de esta cuantización es ejecutar un modelo de 95B con contexto de 131.072 tokens íntegramente en VRAM sobre dos GPU de 16 GiB (el autor cita 2× RTX 5070 Ti, 32,6 GiB totales). Para lograrlo combina expertos enrutados en IQ2_XXS con matrices compartidas en Q8_0, dejando unos 5,6 GiB de margen, y aprovecha que la arquitectura solo tiene 1 cabeza KV (MQA) y 8 de 72 capas con atención global para mantener la caché KV en q8_0 dentro de la GPU.

Es relevante ahora porque demuestra que un MoE de ~95B puede desplegarse en hardware de consumo de gama alta sin salir de VRAM, aunque con una compresión agresiva de 2 bits que degrada la calidad frente a cuantizaciones mayores. El repositorio se presenta como puntuación base verificada por SHA-256 previa a un futuro ajuste fino del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ2_XXS en expertos enrutados con matrices compartidas en Q8_0; caché KV en q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | other (personalizada; consultar términos del repositorio) |
| Formato de pesos | GGUF (`NemoChonk-Nano-95B-A7B-Preview-Uncensored-IQ2_XXS.gguf`, 28,95 GB / 26,96 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es un Transformer MoE de 95.192.439.439 parámetros totales con 7B parámetros activos por token. La arquitectura emplea atención con una sola cabeza KV (MQA) y solo 8 de sus 72 capas con atención global, lo que reduce drásticamente el tamaño de la caché KV: a 131.072 tokens en q8_0 la caché cabe entera en GPU. La cuantización IQ2_XXS se aplica a los expertos enrutados y las matrices compartidas se mantienen en Q8_0, presumiblemente para limitar la pérdida de calidad en las capas de uso más frecuente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. La model card indica que este archivo es una línea base verificada por SHA-256 previa a un ajuste fino posterior ("pre-finetune baseline"), y que el autor planea publicar checkpoints soberanos post-entrenados en el mismo repositorio. El autor reporta una integración en su pila "Sovereign Edge" con un rol de 4 niveles tipo Hydra (496/912 = 54,39%, +13,93 pp respecto al mejor modelo único), cuyo detalle no está documentado en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla Jinja (`--jinja`).
- Razonamiento y generación de código; el autor cita resultados en LiveCodeBench v5/v6 (157/342 = 45,91%) en el contexto de su sistema de enrutamiento, no como benchmark directo del modelo aislado.
- Capacidad de seguir conversaciones multi-turno de hasta 131.072 tokens de contexto.
- Compatible con endpoints y llama.cpp (etiqueta endpoints_compatible).
- El checkpoint está marcado como "uncensored": no aplica filtros de rechazo propios del modelo base.
- No se ha documentado soporte explícito de tool calling, function calling, agentes o capacidades multimodales (visión, audio) en la información disponible.

## Casos de uso

- **Autocompletado y generación de código en local**: el modelo soporta hasta 131.072 tokens de contexto y utiliza una caché KV mínima (MQA con 8/72 capas globales), por lo que encaja en un entorno de desarrollo donde se pegan ficheros completos o repositorios pequeños sin salir de dos GPU de 16 GiB.
- **Chat multi-turno en un único equipo**: con 2× RTX 5070 Ti y el comando `llama-server` proporcionado por el autor, se puede servir una conversación privada con contexto largo sin depender de la nube; el checkpoint no censurado evita rechazos en dominios creativos o técnicos.
- **Verificación de código con ejecución externa**: el autor lo recomienda explícitamente en su pila como "Coding" solo detrás de un verificador de ejecución (`bwrap` con tests públicos), un patrón útil para pipelines de evaluación automática donde la salida se valida antes de aceptarla.
- **Resumen y extracción sobre documentos largos de hasta 128K**: la ventana completa cabe en VRAM, así que resúmenes, búsqueda y Q&A sobre contratos, informes o transcripciones son viables en una sola pasada.
- **Prototipado de MoE en pipelines llama.cpp**: al ser un GGUF IQ2_XXS con imatrix, sirve como muestra técnica para estudiar el rendimiento y la latencia de un MoE de 95B/7B en hardware de consumo con `-sm layer`, `-dev CUDA0,CUDA1` y offload de embeddings a CPU.
- **Generación creativa sin restricciones**: el etiquetado "uncensored" es útil para escritura, juegos de rol o redacción técnica donde los filtros del modelo base introducirían rechazos innecesarios.

## Benchmarks y rendimiento

La información disponible no contiene benchmarks oficiales del modelo aislado. El autor cita resultados del sistema completo (GZ-Series Hydra con enrutamiento entre varios modelos), que no son directamente atribuibles a este checkpoint:

| Metrica | Valor | Contexto |
|---|---|---|
| LiveCodeBench v5/v6 | 157/342 = 45,91% | Rol Coding dentro de la pila Hydra del autor, con verificador `bwrap` |
| Rol Hydra 4 niveles | 496/912 = 54,39% | Sistema completo, +13,93 pp sobre mejor modelo único |
| MATH-500 | 78,24% | Atribuido a GZ-Muse-Glimmer-30B + DFlash-2, no a este modelo |
| AIME | 46,67% | Atribuido a GZ-Muse-Glimmer-30B + DFlash-2, no a este modelo |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) para este checkpoint en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 26,96 GiB de pesos; el autor indica que cabe en 2× 16 GiB con ~5,6 GiB de margen.
- GPU recomendadas: 2× RTX 5070 Ti (32,6 GiB totales) según la model card; cualquier combinación de dos GPU con ≥16 GiB cada una y soporte CUDA debería ser viable.
- Cabe en consumer GPU: sí, en el caso de dos GPU consumer de 16 GiB; en una sola GPU de 24 GiB no está verificado en la información disponible.
- Opciones de despliegue: `llama.cpp` (comando `llama-server` detallado en la model card con `-sm layer -ngl 999 -ts 1,1 -dev CUDA0,CUDA1 -ot token_embd.weight=CPU --flash-attn on -ctk q8_0 -ctv q8_0 --cache-ram 0`). No se documentan otros runners como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GZ-Mistral-Nano-95B-GGUF (este) | 95B totales / 7B activos | 131.072 | IQ2_XXS + Q8_0 | other | Hugging Face (gzmo) |
| AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF | 95B / 7B | No disponible | GGUF (varias) | No disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | No disponible | Pesos originales | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparados entre estos tres modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización IQ2_XXS implica ~2 bits por peso en los expertos enrutados; la pérdida de calidad respecto a los pesos originales puede ser significativa, aunque las matrices compartidas en Q8_0 mitigan parte del daño.
- El modelo solo estanca documentado en inglés; el rendimiento en castellano no está evaluado.
- Checkpoint "uncensored": no aplica filtros del modelo base, por lo que la salida puede contener contenido sensible y requiere supervisión en producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de veracidad ni benchmarks de QA.
- La licencia es "other" sin texto en la información disponible; es imprescindible revisar los términos en el repositorio antes de uso comercial.
- El autor advierte que este archivo es una línea base previa a ajuste fino, no una versión final; los resultados pueden cambiar en checkpoints posteriores.
- El rol de "Coding" que cita el autor está pensado para ejecutarse detrás de un verificador (`bwrap`); sin ese control, no se garantiza la corrección del código generado.
- Los datos de rendimiento citados (por ejemplo, 54,39%) corresponden al sistema de enrutamiento completo, no a este modelo ejecutado en solitario.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/GZ-Mistral-Nano-95B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización base: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Página del autor: https://www.gzmo.at
- Showcase Pareto: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Ko-fi del autor: https://ko-fi.com/gzmo_ai
