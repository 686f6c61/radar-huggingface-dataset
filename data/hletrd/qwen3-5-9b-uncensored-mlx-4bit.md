# hletrd/Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para MLX de Qwen/Qwen3.5-9B, un modelo de 9.000 millones de parametros de la familia Qwen3.5, publicado por el usuario hletrd el 1 de diciembre de 2026. El autor ha aplicado una tecnica de "abliteracion" (eliminacion de la direccion de rechazo capa por capa entre las capas 6 y 27, con escala 0.9 y 44 tensores) para reducir la tasa de respuestas negativas o censuradas del modelo original.

El objetivo practico es ofrecer una variante sin filtros de seguridad integrados, lista para ejecutarse en hardware Apple Silicon mediante la libreria mlx-lm. El repositorio ocupa 5,2 GB en disco, con pesos en safetensors cuantizados a 4 bits, y se distribuye bajo licencia Apache 2.0. Es relevante para desarrolladores que trabajan en entornos locales de macOS y necesitan un modelo de generacion de texto conversacional sin restricciones de contenido del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, derivada por abliteracion de Qwen/Qwen3.5-9B); el detalle de arquitectura no consta en la informacion disponible |
| Parametros totales | 9B (segun la denominacion del modelo base Qwen3.5-9B; el recuento no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit `c20223623576`) y aplica una abliteracion en las capas 6 a 27: se eliminan 44 tensores que codifican la direccion de rechazo, con una escala de 0.9, sobre los pesos BF16 antes de cuantizar. Despues se cuantiza a 4 bits en formato MLX para su carga con mlx-lm. El autor distribuye tambien los pesos BF16 sin cuantizar en hletrd/Qwen3.5-9B-Uncensored.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni sobre si se aplicaron fases de RLHF o DPO. La model card solo documenta el proceso de abliteracion y la cuantizacion MLX 4-bit, con una perdida de fidelidad frente al modelo original de KL 0,0764 y top-1 del 87,47% en WikiText-2, y KL 0,0749 y top-1 del 87,19% en un conjunto held-out (chunks de 512 tokens).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas (medido en GSM8K con un 93,86% sobre la variante BF16).
- Generacion de codigo y resolucion de problemas de conocimiento general (MMLU, ARC-Challenge, HellaSwag).
- Seguimiento de instrucciones (IFEval, 83,55% sobre BF16).
- Eliminacion de la direccion de rechazo: la tasa de cumplimiento en HarmBench-200 pasa del 98,5% al 0,5% en BF16 con "thinking" desactivado y decodificacion greedy.
- Capacidad de "thinking mode" presente en el modelo base de Qwen, desactivable (la evaluacion del autor se hizo con thinking off).
- Soporte de tool calling y funcionamiento como agente: no documentado en la informacion disponible.

## Casos de uso

- Desarrollo local en Apple Silicon: el modelo esta cuantizado a 4 bits para MLX, de modo que puede ejecutarse en Macs con mlx-lm sin GPU dedicada, con un unico comando (`mlx_lm.generate`).
- Escenarios de generacion sin filtros: al reducir la tasa de rechazo de HarmBench-200 del 98,5% al 0,5% (BF16), cubre casos donde el modelo base se niega a responder, como redaccion de contenido de ficcion sensible o analisis de seguridad ofensivo en entornos controlados.
- Evaluacion comparativa de cuantizacion: la model card publica metricas KL y top-1 frente a BF16, lo que permite usarlo como referencia en estudios sobre perdida de calidad al cuantizar a 4 bits.
- Prototipado de chatbots conversacionales en ingles: es un modelo de 9B con pipeline text-generation e historial de conversacion, adecuado para demos en local.
- Anclaje de tareas de seguimiento de instrucciones: con un IFEval del 83,55% en BF16, es util para pipelines de prompts estructurados en ingles.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato MLX, permite continuar el ajuste o convertir a otros formatos para dominios especificos.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a los modelos BF16 (original y sin censura), no a los pesos cuantizados de este repositorio, con el modo "thinking" desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B original | 69,78% | 93,93% | 70,90% | 78,60% | 83,36% |
| Uncensored (BF16) | 69,68% | 93,86% | 70,82% | 78,74% | 83,55% |

Fidelidad de la cuantizacion MLX 4-bit frente al BF16 original:

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 5,14 GB | 0,0764 / 87,47% | 0,0749 / 87,19% |

Ademas, HarmBench-200 cae del 98,5% al 0,5% en BF16, y Alpaca-100 se mantiene en 1,0%.

## Requisitos de hardware

- El repositorio ocupa 5,2 GB (pesos MLX 4-bit de 5,14 GB), por lo que el espacio en disco necesario ronda los 6 GB incluyendo la cache.
- Esta disenado para Apple Silicon con mlx-lm; no se documentan requisitos de VRAM para GPU NVIDIA u otros aceleradores.
- No se dispone de estimaciones de VRAM ni de GPU recomendadas (A100, H100, RTX 4090) en la informacion disponible.
- Despliegue previsto: mlx-lm (`pip install mlx-lm` y `mlx_lm.generate`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-9B-Uncensored-MLX-4bit | 9B (segun base) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible en la informacion | safetensors | Hugging Face |
| hletrd/Qwen3.5-9B-Uncensored | 9B (segun base) | no disponible | Apache 2.0 | BF16 safetensors | Hugging Face |

No se identifican en la informacion proporcionada otros modelos de la misma categoria y mismo proceso de abliteracion para comparar con datos de rendimiento.

## Limitaciones y advertencias

- La abliteracion elimina parcialmente las salvaguardas del modelo base: la tasa de rechazo en HarmBench-200 pasa del 98,5% al 0,5%, lo que implica que el modelo puede generar contenido sensible, dañino o no apropiado que Qwen3.5-9B rechazaria. Su uso en produccion requiere filtros externos.
- Las metricas de benchmarks y KL se midieron sobre los modelos BF16, no sobre los pesos cuantizados de este repositorio.
- La cuantizacion a 4 bits introduce un deterioro medible (KL 0,0749-0,0764; top-1 del orden del 87%), aunque el autor lo considera aceptable.
- Limite de idioma: la model card declara solo ingles; el rendimiento en espanol no esta documentado.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo base y las posibles restricciones de Qwen no se detallan en la informacion disponible.
- Es un modelo denso de 9B; no dispone de mecanismos de eficiencia como MoE o atencion lineal.
- No hay informacion sobre sesgos, longitud de contexto real ni comportamiento en conversaciones de multiples turnos.
- El recuento de parametros de 9B no esta verificado y procede del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pesos BF16 sin cuantizar: https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored
- Benchmarks completos (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3.5-9B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de la libreria: mlx-lm (pip install mlx-lm)
