# junafinity/DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm es una distribución de pesos completos publicada por junafinity (VeriSafe.Live) sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. El repositorio incluye los pesos íntegros del modelo del proveedor (475,26 GiB en 48 shards de safetensors) con dos modificaciones: una edición de terceros que elimina rechazos (abliterated), tomada de pqhaz/DeepSeek-V4.1-Flash-1017-heretic, escrita directamente en 38 tensores de atención, y un adaptador de bucle de profundidad recurrente propio que reejecuta las capas 24-35 en una segunda pasada por token (T=2).

El modelo tiene 763.205.315.794 parámetros totales y se sirve mediante el plugin de vLLM vllm-gwloop-dsv41. La arquitectura declarada es un transformer de 40 capas con la innovación "gated workspace": una entrada de workspace con condicionamiento por pasada, un mezclador entre pasadas antes de cada una de las 12 capas núcleo, LoRA por pasada en las capas 24-35 y LoRA en las capas coda 36-39. El adaptador suma 105.131.264 parámetros entrenados (paso 300 de su propio entrenamiento).

Es relevante ahora porque el propio autor documenta un resultado nulo honesto: en diez benchmarks el modelo bucleado no supera al modelo del proveedor cuando ambos dan una respuesta completa, y solo cambia la longitud de las respuestas. Se distribuye bajo licencia MIT (pesos) y Apache-2.0 (adaptador, plugin y configuración), con verificación de hashes SHA256 antes de servir y la posibilidad de desactivar el bucle (NUM_PASSES=1) o el overlay (WEIGHTS=vendor OVERLAY=0). El modelo es solo texto y solo inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 40 capas con bucle de profundidad recurrente (recurrent-depth loop adapter, método "gated workspace" v3.1) |
| Parametros totales | 763.205.315.794 |
| Parametros activos | no disponible (no se declara como MoE en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos del proveedor en MXFP4 / FP8 tal como se distribuyen; los 38 tensores reemplazados son FP8 E4M3; etiqueta 8-bit / fp8 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT (pesos); Apache-2.0 (adaptador de bucle, plugin y configuración) |
| Formato de pesos | safetensors (48 shards, 510.311.055.192 bytes / 475,26 GiB en 82 archivos); adaptador en archivo separado cargado por el plugin |

## Arquitectura y entrenamiento

El modelo base es un transformer de 40 capas. Sobre él, el adaptador de bucle aplica una segunda pasada (T=2) a las capas 24-35 por cada token, mediante un método de "gated workspace" que incorpora una entrada de workspace con condicionamiento por pasada, un mezclador entre pasadas antes de cada una de las 12 capas núcleo, LoRA por pasada en las capas 24-35 y LoRA en las capas coda 36-39. El adaptador tiene 105.131.264 parámetros entrenados y corresponde al paso 300 de un entrenamiento propio del autor; no se detalla en la información disponible la composición del dataset ni el número de tokens utilizados.

La segunda modificación es la eliminación de rechazos: 38 tensores de salida de atención (layers.{2..39}.attn.wo_b.weight, FP8 E4M3, 1.593.839.624 bytes) tomados sin cambios de pqhaz/DeepSeek-V4.1-Flash-1017-heretic en el commit 12d58ad0878b5008e80d720251adb969a0069412, ya escritos en los shards. El resto de pesos son los de DeepSeek byte a byte. El autor no realizó esta edición y advierte que no elimina todos los rechazos. No se documenta en la información proporcionada si hubo RLHF, DPO u otras fases de alineamiento en el modelo base, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, text only; la entrada de imagen no está disponible).
- Razonamiento y respuestas multi-turno, con el matiz de que el bucle modifica la longitud de las respuestas y su efecto depende de si el modo thinking está activo.
- Modo thinking: la información menciona explícitamente un escenario con thinking activado y otro desactivado, y el bucle ayuda bajo un límite de tokens ajustado con thinking desactivado y perjudica con thinking activado.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).
- Servicio mediante plugin de vLLM (vllm-gwloop-dsv41), con bucle conmutable (NUM_PASSES=1 lo desactiva).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Investigación sobre profundidad recurrente: el modelo sirve como runtime probado para estudiar el efecto de reejecutar capas 24-35 con un adaptador de bucle, comparando T=2 frente a NUM_PASSES=1 sobre el mismo checkpoint.
- Evaluación de ediciones abliterated: permite medir cuántos rechazos elimina el overlay de 38 tensores de atención en un modelo de 763.000 millones de parámetros, con los recuentos medidos documentados en la sección de evaluación de la model card.
- Generación de texto en inglés sin restricciones de contenido: para flujos de trabajo que requieren respuestas sin rechazos, con la advertencia de que el overlay no elimina todos ellos.
- Despliegue en infraestructura propia con vLLM: el repositorio incluye pesos completos y un plugin, de modo que un equipo con GPUs de clase servidor puede servir el modelo sin descargar nada de DeepSeek.
- Auditoría de integridad de pesos: el script config/serve.sh verifica SHA256SUMS, los hashes fijados y, por defecto, cada archivo de pesos contra WEIGHTS.sha256, lo que resulta útil en pipelines de cumplimiento.
- Comparación de longitudes de respuesta bajo límite de tokens: con thinking desactivado y un tope ajustado, el bucle produce respuestas más largas, lo que puede aprovecharse en tareas de resumen o redacción donde se necesita agotar el presupuesto de tokens.
- Servicio sin la edición de terceros: usando WEIGHTS=vendor OVERLAY=0 se obtiene el comportamiento del modelo del proveedor con el mismo runtime, útil para líneas base en experimentos.

## Benchmarks y rendimiento

El autor declara que, en diez benchmarks, el modelo bucleado no supera al modelo del proveedor cuando ambos dan una respuesta completa, y que difiere en la longitud de sus respuestas. No se publican en la información disponible las cifras concretas por benchmark (MMLU, HumanEval, GSM8K u otros), por lo que no se presenta tabla numérica.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 475,26 GiB (510.311.055.192 bytes) en MXFP4 / FP8; el adaptador añade 105.131.264 parámetros. Se requiere un entorno multi-GPU de clase servidor.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el volumen de pesos, se necesita un nodo con varias GPUs de memoria alta (clase A100/H100 o superior).
- Consumer GPU: no cabe en GPUs de consumo; el tamaño de pesos supera con creces la VRAM de una RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: vLLM con el plugin vllm-gwloop-dsv41; el script config/serve.sh realiza la verificación de hashes antes de arrancar. No se documentan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. El bucle T=2 reejecuta 12 de las 40 capas por token, lo que incrementa el coste de cómputo respecto a una pasada simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm (este) | 763.205.315.794 | no disponible | Bucle T=2 en capas 24-35 + overlay de 38 tensores abliterated | MIT (pesos) / Apache-2.0 (adaptador) | Hugging Face, pesos completos en un solo repo |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible en la información | no disponible | Ninguna (modelo del proveedor) | no disponible | Hugging Face, revisión 08c8657f02291e11b6f6b63e0e16014f8e748518 |
| pqhaz/DeepSeek-V4.1-Flash-1017-heretic | no disponible en la información | no disponible | Eliminación de rechazos (origen del overlay) | no disponible | Hugging Face, commit 12d58ad0878b5008e80d720251adb969a0069412 |

Los datos de parámetros y contexto de los modelos comparables no se detallan en la información proporcionada; solo se confirma que comparten la misma base de 40 capas y el mismo formato de pesos.

## Limitaciones y advertencias

- Resultado nulo en capacidad: el propio autor afirma que la ganancia del bucle no está demostrada y que, en diez benchmarks, no supera al modelo del proveedor cuando ambos responden de forma completa.
- El bucle perjudica con thinking activado y ayuda con thinking desactivado bajo un límite de tokens ajustado; el efecto depende del régimen de uso.
- El overlay no elimina todos los rechazos; los recuentos medidos están en la sección de evaluación de la model card.
- La edición abliterated es de terceros (pqhaz) y no fue realizada por el autor de este repositorio; implica riesgos de contenido para uso en producción.
- Solo texto: la entrada de imagen no está disponible.
- Solo inglés: el idioma declarado es en, sin soporte multilingüe documentado.
- Riesgo de alucinación: no se documentan evaluaciones específicas de factualidad en la información disponible.
- Sesgos conocidos: no se documentan en la información proporcionada.
- Restricciones de licencia: los pesos son MIT y el adaptador, plugin y configuración son Apache-2.0, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base y del overlay de terceros.
- Requisito de infraestructura: 475,26 GiB de pesos exigen un nodo multi-GPU; no es desplegable en hardware de consumo.
- Integridad: servir sin ejecutar la verificación de hashes (SHA256SUMS y WEIGHTS.sha256) impide detectar corrupción o manipulación de los shards.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junafinity/DeepSeek-V4.1-Flash-1017-Uncensored-Looped-vllm
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Origen del overlay abliterated: https://huggingface.co/pqhaz/DeepSeek-V4.1-Flash-1017-heretic
- Sitio del autor (VeriSafe.Live): https://verisafe.live
- Release previo del método de bucle (Bonsai, mencionado en la model card): https://huggingface.co/junafinity/Inkling-2-Mini-Uncensored-MLX-oQ8
