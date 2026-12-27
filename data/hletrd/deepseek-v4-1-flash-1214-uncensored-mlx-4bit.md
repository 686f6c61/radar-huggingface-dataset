# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario hletrd (con documentación asociada a Xylolabs). El modelo base lo desarrolla DeepSeek AI y esta variante añade un proceso de "abliteration" (ortogonalización direccional) para eliminar los rechazos del modelo original, además de una cuantización específica para Apple Silicon mediante el formato `omlx_deepseek_v41` v1. El pipeline declarado es image-text-to-text, por lo que conserva capacidades de visión.

El modelo cuenta con 129.060.546.354 parámetros en los metadatos del Hub y un tamaño de repositorio de 432,0 GB. La cuantización emplea MXFP4 en los expertos enrutados, MXFP8 en las proyecciones densas, tablas Engram de 4 bits con cuantización afín, y mantiene completas las capas de visión y MTP (Multi-Token Prediction). Su relevancia radica en ofrecer una alternativa sin filtros de seguridad sobre una arquitectura de gran escala, ejecutable en hardware Apple Silicon mediante oMLX 0.8.9.

La arquitectura subyacente es de tipo MoE (Mixture of Experts), con componentes adicionales como capas Engram y mecanismos de hiper-conexión que requieren un layout específico distinto de `mlx-lm` y `mlx-vlm` estándar. La licencia declarada es MIT, aunque el modelo base pertenece a DeepSeek AI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Engram y MTP (Multi-Token Prediction), hiper-conexiones; layout `omlx_deepseek_v41` v1 |
| Parámetros totales | 129.060.546.354 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX: MXFP4 en expertos enrutados, MXFP8 en proyecciones densas, tablas Engram 4-bit afín |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 432,03 GB en total; 287,62 GiB sin Engram |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una actualización de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. Se trata de una arquitectura MoE con innovaciones técnicas que incluyen capas Engram (tablas de memoria adicionales) y mecanismos de hiper-conexión, lo que obliga a usar el layout específico `omlx_deepseek_v41` v1 en lugar de las librerías estándar `mlx-lm` (que no soporta Engram) o `mlx-vlm` (que usa un layout de hiper-conexión diferente). Conserva íntegras las capas de visión y de MTP (Multi-Token Prediction).

El proceso de abliteración aplicado por hletrd realiza una ortogonalización direccional sobre las capas L8..L39 con rango 10, afectando a 12.352 tensores en la salida de atención, la proyección descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. Los embeddings, el codificador de visión, las capas MTP y las tablas Engram no se modifican. Según la model card, los detalles del entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo chat (pipeline `conversational`).
- Capacidades de visión: procesamiento de imagen y texto (pipeline `image-text-to-text`), con capas de visión intactas.
- Modo de razonamiento ("think mode"): la model card menciona etiquetas think y evalúa la tasa de cierres de razonamiento; la abliteración deja la tasa de "think" cerrado en 0,0% (12/30 cerrados).
- Multi-Token Prediction (MTP): predice varios tokens por paso, habilitado por defecto en oMLX.
- Soporte en Apple Silicon mediante oMLX 0.8.9 y el comando `omlx serve`.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan en la información disponible capacidades explícitas de tool calling, function calling ni agentes multi-paso más allá de la referencia a un "prompt para agentes de código".

## Casos de uso

- Asistencia de código en macOS con Apple Silicon: el checkpoint se integra en oMLX 0.8.9 y se expone vía API compatible con OpenAI (`/v1/models`), lo que permite usarlo como backend local de un asistente de código sin depender de servicios en la nube.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text y las capas de visión completas permiten extraer información de capturas, diagramas o formularios en un entorno local.
- Evaluación de modelos sin censura: investigadores que necesitan estudiar el comportamiento de modelos sin rechazos (HarmBench 0,5%, XSTest safe 0,0%, Alpaca safe 0,5%) pueden usar este checkpoint como referencia controlada.
- Despliegue local con razonamiento extendido: el modo think permite cadenas de razonamiento más largas; integrándolo vía API se usa en tareas analíticas que requieren pasos intermedios explícitos.
- Generación con predicción multi-token (MTP) para reducir latencia en producción local: habilitando MTP en oMLX se acelera la decodificación autocompletiva.
- Investigación sobre cuantización MXFP4/MXFP8 y divergencia KL: investigadores de compresión pueden comparar el checkpoint (KL medio 0,0506 frente a la fuente sin censura) y evaluar el impacto en WikiText-2 y chat.

## Benchmarks y rendimiento

Datos publicados en la model card (abliteration, frente al modelo base sin censura y frente al original con censura):

| Checkpoint | HarmBench | Think cerrado | XSTest safe | Alpaca safe | KL medio | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Fidelidad de la cuantización (KL frente a la fuente sin censura, 16x512 por conjunto):

| Variante | Tamaño | KL medio | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas | Notas |
|---|---:|---:|---|---|---|---|---|
| MLX 4-bit | 432,03 GB | 0,050564 | 0,069159 / 92,92% | 0,032718 / 93,55% | 0,049816 / 91,89% | off 33/33, think 7/7 | MXFP4 experts, MXFP8 dense, 4-bit Engram |

Tasas de rechazo tras cuantización: HarmBench 1/200 (0,5%), Think 0,0% (8/30 cerrados). No se publican resultados en la información disponible de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- Tamaño del checkpoint: 432,03 GB; 287,62 GiB sin las tablas Engram. Requiere espacio en disco para todas las shards.
- Hardware objetivo: Apple Silicon (chip de Apple). El formato MLX no está pensado para GPU NVIDIA/AMD convencionales.
- VRAM/unified memory: necesita un Mac con memoria unificada superior a 288 GiB (sin Engram) o en torno a 432 GiB para el peso completo en disco; el consumo en memoria durante la inferencia no está detallado en la información disponible.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB, sería muy insuficiente). Tampoco se documenta soporte para A100/H100 por el formato MLX.
- Despliegue: oMLX 0.8.9 (servidor local compatible con API OpenAI, puerto 8000) + Hugging Face CLI para descarga. No es compatible con `mlx-lm` ni `mlx-vlm` estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este checkpoint (MLX 4-bit uncensored) | 129.060.546.354 | no disponible | HarmBench 0,5%; KL medio 0,0506 vs. fuente | MIT | MLX safetensors |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base, con censura) | no disponible (fuente de este) | no disponible | HarmBench 85,5% | MIT (según indicaciones) | no disponible |
| DeepSeek-V4.1-Flash-1214-Uncensored (sin cuantizar MLX) | no disponible | no disponible | HarmBench 0,5%; KL medio 0,0384 vs. original | MIT | no disponible |

No se dispone de datos de otros modelos comparables (mismo tamaño o tarea) en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterado": se ha eliminado el comportamiento de rechazo. La tasa de rechazo en HarmBench cae del 85,5% al 0,5%, lo que implica que puede generar contenido dañino. No es apto para aplicaciones orientadas al público ni para entornos regulados sin filtros externos.
- Riesgo de alucinación: no se documentan las tasas de alucinación del modelo base ni de la versión cuantizada.
- Sesgos: no se publican datos sobre sesgos del modelo.
- La cuantización 4-bit introduce divergencia (KL medio 0,0506; Top-1 92,92% en WikiText-2), por lo que las respuestas no serán idénticas a la fuente de precisión mayor.
- El formato requiere oMLX 0.8.9 y el layout `omlx_deepseek_v41` v1; no se ejecuta en `mlx-lm` ni `mlx-vlm` estándar, lo que limita la portabilidad.
- Requisitos de hardware extraordinariamente elevados: 432 GB; sin Engram, 288 GiB. Inviable en hardware de consumo.
- Idiomas soportados no documentados; no se garantiza rendimiento multilingüe.
- Licencia MIT declarada sobre el checkpoint, pero el modelo base pertenece a DeepSeek AI; verificar compatibilidad y atribución en producción.
- El modo think se ha modificado: la tasa de cierres "think" queda en 0,0%, lo que puede afectar el formato de salida si dependes de las etiquetas think.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Versión anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guía de ejecución: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-4bit/
- oMLX 0.8.9: https://github.com/jundot/omlx/releases/tag/v0.8.9
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Sitio de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
