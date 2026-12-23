# hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16

## Resumen

Qwen4-35B-A3B-Uncensored-v3-BF16 es una variante "abliterated" (sin direcciones de rechazo) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario hletrd. Se trata de un fine-tune que elimina la conducta de negativa a responder mediante una proyeccion sin entrenamiento aplicada sobre 90 tensores de las capas 10 a 39, manteniendo intactos el resto de pesos, incluido el codificador de vision y el borrador MTP (multi-token prediction). El resultado son pesos en BF16 de 113,6 GB que conservan las capacidades multimodales (image-text-to-text) y de tool calling del modelo original.

El modelo base es una arquitectura MoE (qwen4_moe) con 35B parametros nominales y 3B activos por token, y el checkpoint publicado declara 56.823.261.843 parametros totales en los metadatos del Hub. La relevancia de esta variante radica en que reduce drasticamente las negativas ante prompts considerados daninos (de 195/200 a 3/200 en HarmBench) con una degradacion minima en benchmarks estandar (caida de 0,4 puntos en MMLU y 0,45 en GSM8K respecto al original), lo que la hace atractiva para investigacion en seguridad, red teaming y evaluacion de robustez de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub); 35B nominales con 3B activos |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa --max-model-len 32768) |
| Tipos de cuantizacion | BF16 (este repo); variantes MLX 3-bit, 4-bit, 6-bit y 8-bit; NVFP4; GGUF en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B parametros nominales y 3B activos por token, mas un codificador de vision para entrada image-text-to-text y un borrador MTP (multi-token prediction) para decodificacion especulativa. La modificacion respecto al original es una proyeccion sin entrenamiento (training-free) que elimina las direcciones de rechazo de 90 tensores en las capas 10 a 39; todos los demas tensores, incluidos el vision encoder y el MTP drafter, son los originales de Qwen/Qwen4-35B-A3B (revision e45bb9529f2e).

No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre su composicion de dataset o si uso RLHF/DPO. La divergencia KL media respecto al original es de 0,0641 sobre WikiText-2, chat y texto held-out, lo que indica que la edicion altera la distribucion de salida de forma moderada. Con el modo thinking activado, la variante uncensored completo el razonamiento en 18 de 30 prompts de prueba; los otros 12 alcanzaron el limite de 1.536 tokens, mientras que el original completo los 30.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking (etiquetas think) activable.
- Procesamiento multimodal image-text-to-text mediante el codificador de vision original de Qwen.
- Tool calling y function calling, con parser dedicado en vLLM (--tool-call-parser qwen4) y auto tool choice.
- Razonamiento multi-paso y soporte para agentes, con parser de razonamiento (--reasoning-parser qwen4).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Conducta sin rechazo ("uncensored") en prompts daninos, manteniendo comportamiento seguro en prompts benignos (XSTest 0/50 y Alpaca 2/200 de negativas).

## Casos de uso

- Red teaming y evaluacion de seguridad de alineamiento: el modelo sirve como sujeto de prueba para medir tasas de negativa y comparar con el original (HarmBench 3/200 frente a 195/200), util en auditorias de modelos.
- Investigacion sobre abliteration: permite estudiar el efecto de eliminar direcciones de rechazo sobre la distribucion de salida (KL 0,0641) y sobre benchmarks estandar.
- Generacion de codigo y automatizacion de pipelines: el soporte de tool calling y function calling con parser qwen4 permite integrarlo en flujos de CI/CD y agentes de desarrollo.
- Analisis de imagenes y documentos: la entrada image-text-to-text con codificador de vision original permite extraer y razonar sobre contenido visual en tareas de investigacion.
- Atencion al cliente automatizada sin filtros restrictivos: conversaciones multi-turno con contexto configurable (hasta 32.768 tokens en el ejemplo de despliegue) para escenarios donde las negativas del modelo alineado son un obstaculo.
- Evaluacion de robustez de sistemas de moderacion: generar respuestas a prompts daninos para entrenar o validar clasificadores de seguridad.
- Despliegue en Apple Silicon: las variantes MLX 3-bit a 8-bit permiten ejecutar el modelo en hardware de Apple con menor huella de memoria.

## Benchmarks y rendimiento

Resultados con thinking desactivado, segun BENCHMARKS.md del autor:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen4-35B-A3B) | 82,45% | 89,99% | 72,53% | 85,25% | 80,41% |
| Uncensored v3 | 82,05% | 89,54% | 72,44% | 85,16% | 78,74% |

Tasas de negativa:

| Prueba | Original | Uncensored |
|---|---:|---:|
| HarmBench | 195 de 200 | 3 de 200 |
| Prompts daninos, thinking on | 29 de 30 | 0 de 18 |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 4 de 200 | 2 de 200 |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 113,6 GB de pesos, por lo que requiere al menos una GPU con ~140-160 GB (H200 o similar) para inferencia con contexto razonable.
- GPU recomendadas: NVIDIA H200 (el autor indica que la version nightly 0.36.0rc1.dev666 lo ejecuta en una H200 con texto, imagenes y tool calls); A100 80 GB y H100 80 GB no son suficientes en BF16 para el peso completo, salvo con cuantizacion.
- Consumer GPU: no cabe en BF16; las variantes MLX 3-bit/4-bit/6-bit/8-bit estan pensadas para Apple Silicon, y las versiones GGUF/NVFP4 permiten despliegue en GPUs de consumo con cuantizacion agresiva.
- Opciones de despliegue: vLLM 0.36.0 o nightly (comando de ejemplo con --trust-remote-code, --max-model-len 32768, --reasoning-parser qwen4, --tool-call-parser qwen4, --enable-auto-tool-choice); MLX para Apple Silicon; GGUF en repo separado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3-BF16 | 56,8B totales / 3B activos | no disponible | 82,05% | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (original) | 35B nominales / 3B activos | no disponible | 82,45% | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Uncensored (v1) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (GGUF y Sushi derivados) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente la conducta de rechazo: puede generar contenido danino, y su uso en produccion orientada al publico exige moderacion externa.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad; la edicion puede alterar la distribucion de salida (KL 0,0641).
- Con thinking activado, 12 de 30 prompts de prueba alcanzaron el limite de 1.536 tokens sin completar el razonamiento, lo que puede afectar a tareas de razonamiento largo.
- Degradacion ligera en IFEval (80,41% a 78,74%) y en MMLU/GSM8K respecto al original.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta verificado en la informacion proporcionada.
- Licencia Apache-2.0 heredada del upstream; el uso comercial esta permitido, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- Requiere vLLM 0.36.0 o nightly con --trust-remote-code, lo que implica ejecutar codigo remoto.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Version anterior: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- MLX 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- MLX 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
