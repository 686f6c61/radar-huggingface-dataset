# JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-AWQ

## Resumen

Gemma 4 E4B Instruct es un modelo multimodal de tipo mixture-of-experts desarrollado por Google, que acepta entradas de texto, imagen y audio. Esta ficha cubre la variante cuantizada a 4 bits publicada por JW-Hubs bajo el esquema W4A16 (pesos INT4, activaciones BF16), generada con AutoAWQ y con el metodo AutoRound en modo RTN. El objetivo es reducir el peso del modelo (repo de 10,1 GB) manteniendo intactas las torres de vision y audio en BF16, de modo que las capacidades multimodales no se degraden.

La relevancia de esta publicacion es practica: permite servir un modelo multimodal con backbone de 42 capas y vocabulario de 262.144 tokens en GPUs de una sola tarjeta mediante vLLM, con API compatible con OpenAI y soporte de tool calling. Al no cuantizar las torres no linguisticas, se conserva la calidad de percepcion visual y auditiva, mientras que las capas lineales del LM (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `per_layer_input_gate`, `per_layer_projection`) pasan a INT4 con grupo de 128 y simetria.

La model card no detalla el numero de parametros totales ni activos del modelo base, ni la longitud de contexto nativa; solo se documenta la longitud maxima configurada en el ejemplo de despliegue (18.432 tokens). El modelo base es `google/gemma-4-E4B-it` y la licencia es Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (`Gemma4ForConditionalGeneration`): backbone de texto de 42 capas y 2560 de dimension oculta con atencion local/global mixta, torre de vision de 16 capas (768 dim) y torre de audio de 12 capas estilo conformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero la model card no publica el recuento) |
| Longitud de contexto | no disponible como spec nativa; el ejemplo de despliegue configura `--max-model-len 18432` |
| Tipos de cuantizacion | W4A16 (INT4 en pesos, BF16 en activaciones), grupo 128, simetrica; variantes AutoRound (RTN, `iters=0`) y AWQ; torres de vision, audio y proyectores multimodales en BF16/FP32 |
| Idiomas soportados | ingles y multilingue (segun tags del repo) |
| Licencia | Gemma |
| Formato de pesos | safetensors (libreria transformers); exportado tambien para vLLM |
| Vocabulario | 262.144 tokens |
| Muestras de calibracion | 256, longitud de secuencia 2048 |
| Hardware de cuantizacion | NVIDIA A100 80GB PCIe, PyTorch 2.10.0 + CUDA 12.8 |
| Tamano del repo | 10,1 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con tres torres: un backbone de texto `Gemma4TextModel` de 42 capas con 2560 de dimension oculta y atencion mixta local/global, una torre de vision `Gemma4VisionModel` de 16 capas y 768 dimensiones, y una torre de audio `Gemma4AudioModel` de 12 capas con capas de estilo conformer. El vocabulario es de 262.144 tokens. La model card no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La innovacion de esta publicacion es la cuantizacion selectiva: solo se cuantizan las capas lineales del modelo de lenguaje, mientras que las torres de vision y audio y los proyectores multimodales se mantienen en BF16 (o FP32) para preservar la calidad multimodal. Se usa AutoRound en modo RTN (`iters=0`) porque la optimizacion completa de AutoRound no es compatible con la arquitectura de Gemma 4; ademas, las capas con formas no divisibles por 32 se omiten durante la cuantizacion, con impacto menor en precision. La model card menciona soporte de decodificacion especulativa mediante el modelo asistente oficial `google/gemma-4-E4B-it-assistant` (MTP), aunque advierte de que la tasa de aceptacion puede ser menor con pesos INT4.

## Capacidades

- Generacion de texto y razonamiento en ingles y otros idiomas (multilingue).
- Comprension de imagenes: pipeline `image-text-to-text`, con control del presupuesto de tokens visuales por imagen mediante `max_soft_tokens` (de 70 a 1120).
- Comprension de audio: torre de audio conformer integrada y no cuantizada.
- Tool calling y function calling: el despliegue en vLLM soporta `--enable-auto-tool-choice` con parser `gemma4`.
- Modo thinking: la plantilla de chat admite `enable_thinking` (el ejemplo lo desactiva por defecto).
- API compatible con OpenAI para integracion en aplicaciones existentes.
- Decodificacion especulativa opcional con el modelo asistente oficial (sujeta a menor tasa de aceptacion por la cuantizacion INT4).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto enviadas por el usuario junto con texto, gracias a la torre de vision no cuantizada y a un contexto configurable de hasta 18.432 tokens.
- Analisis de documentos y graficos: con `max_soft_tokens` en 280 o 560 se obtiene detalle medio-alto para leer tablas, diagramas y documentos densos, adecuado para extraccion de datos estructurados.
- Transcripcion y analisis de audio: la torre de audio en BF16 permite clasificar, resumir o responder preguntas sobre grabaciones sin depender de un servicio externo.
- Agentes con herramientas: el soporte de tool calling con parser `gemma4` en vLLM permite construir agentes que consulten APIs, bases de datos o sistemas internos en varios pasos.
- Asistente de codigo en pipelines: la generacion de texto y el function calling permiten integrarlo en flujos de CI/CD para revisiones automatizadas o generacion de parches, siempre con validacion humana.
- Despliegue en una sola GPU: el peso de 10,1 GB en INT4 hace viable servir el modelo en una GPU de 24 GB (por ejemplo, RTX 4090) para prototipos y entornos de desarrollo con vLLM.
- Moderacion de contenido multimodal: clasificacion de imagenes y texto combinados en un unico paso, aprovechando que ambas torres conservan su precision original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 10,1 GB en INT4; con cache KV y overhead de vLLM se recomienda un minimo de 16-24 GB de VRAM para el contexto configurado de 18.432 tokens.
- GPU recomendadas: A100 80GB (usada para la cuantizacion), H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para el modelo, con margen limitado para contextos largos.
- Cabe en GPU consumer: si, en tarjetas de 24 GB; en tarjetas de 16 GB requeriria reducir `--max-model-len` o el tamano de lote.
- Despliegue: vLLM v0.19.1 o superior (imagen Docker `vllm/vllm-openai:gemma4` recomendada), con `--quantization autoround`, `--enable-chunked-prefill` y `--enable-prefix-caching`. La model card no documenta otros motores como llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen del hardware, del `max_soft_tokens` y del uso de decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Gemma 4 E4B it W4A16 AWQ (esta ficha) | no disponible (MoE) | 18.432 en despliegue de ejemplo | texto, imagen, audio | W4A16 INT4 | Gemma |
| google/gemma-4-E4B-it (original) | no disponible (MoE) | no disponible | texto, imagen, audio | BF16 | Gemma |
| JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound | no disponible (MoE) | 18.432 en despliegue de ejemplo | texto, imagen, audio | W4A16 INT4 (RTN) | Gemma |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada. Las dos variantes cuantizadas de JW-Hubs difieren solo en el metodo (AutoRound RTN frente a AWQ); la model card no publica diferencias de precision entre ambas.

## Limitaciones y advertencias

- La cuantizacion usa RTN (`iters=0`) en lugar de la optimizacion completa de AutoRound por restricciones de la arquitectura de Gemma 4, lo que puede reducir la precision frente a una cuantizacion optimizada.
- Las capas con formas no divisibles por 32 se omiten en la cuantizacion, con impacto menor pero no nulo.
- La tasa de aceptacion de la decodificacion especulativa con el modelo asistente puede ser menor que con el modelo original sin cuantizar.
- La model card solo garantiza ingles y "multilingue" sin detallar el rendimiento por idioma; el castellano no esta verificado explicitamente.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google, que deben revisarse antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad.
- La model card esta incompleta (corta a mitad de frase en la seccion de agradecimientos) y no documenta parametros totales, activos ni contexto nativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound-AWQ
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante AutoRound: https://huggingface.co/JW-Hubs/gemma-4-E4B-it-W4A16-AutoRound
- AutoRound (Intel): https://github.com/intel/auto-round
- AutoAWQ: https://github.com/AutoAWQ/AutoAWQ
- Proyecto gemma4-vllm (mencionado en la model card): no disponible como URL directa en la informacion proporcionada
