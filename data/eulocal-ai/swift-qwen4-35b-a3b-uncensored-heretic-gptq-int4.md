# EuLocal-Ai/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4 es una cuantización GPTQ de 4 bits (W4A16) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, un fine-tune sin censura del Swift-Qwen4-35B-A3B de ukisai, a su vez derivado de Qwen/Qwen4-35B-A3B. Lo publica EuLocal-Ai y está orientado a servir el modelo en GPU Ampere (RTX 3090, 3090 Ti, A5000, 4090) con 24 GB de VRAM o más, donde no hay tensor cores nativos de FP8/FP4.

El modelo es un transformer MoE con 35B de parámetros totales y 3B activos por token, y soporta entrada de imagen y texto (pipeline image-text-to-text). La cuantización cuantiza los expertos enrutados en INT4 asimétrico con grupo 128 sobre entradas rotadas con Hadamard, las capas densas en INT8 por canal y la tabla N-gram (PLE) en NVFP4 con descarga desde disco, de modo que el checkpoint cabe y se sirve en una sola RTX 3090 con vLLM parcheado para sm_86.

Su relevancia práctica está en que combina un MoE de 35B con decodificación especulativa (DFlash2 o la cabeza MTP integrada) y una caché KV de 4 bits, alcanzando entre 230 y 380 tok/s en un solo flujo sobre una 3090. Es un modelo "decensored", declarado por el autor como de uso exclusivamente de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con expertos enrutados en 40 capas, expertos compartidos, GDN y atención con indexador QSA |
| Parametros totales | 35B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según denominación del modelo; recuento no verificado) |
| Longitud de contexto | No disponible de forma explícita; la caché KV en `rtx_kv4` soporta un pool de ~505k tokens y en `fp8` de ~265k tokens |
| Tipos de cuantizacion | GPTQ INT4 asimétrico (grupo 128, entradas rotadas con Hadamard) en expertos enrutados; INT8 por canal en capas densas; NVFP4 en tabla N-gram (PLE); resto en BF16 |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ W4A16) |

## Arquitectura y entrenamiento

La arquitectura es un MoE de tipo qwen4_moe con 40 capas de expertos enrutados, expertos compartidos, GDN (atención lineal de tipo gated delta net) y un indexador de atención QSA. El checkpoint incluye una tabla N-gram (PLE) de 20B en NVFP4 (~11,5 GB) que se lee desde disco mediante `disk_offload`, sin consumo de VRAM ni RAM del host. El modelo base es un fine-tune "uncensored" y "heretic" de Swift-Qwen4-35B-A3B, que a su vez parte de Qwen/Qwen4-35B-A3B; no se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La cuantización se realizó con `gptq_convert.py` de chrizzn sobre los pesos BF16 del modelo base. Destaca el uso de decodificación especulativa con el drafter DFlash2 (INT8, incluido en el paquete) o, alternativamente, la cabeza MTP integrada (`SPEC=mtp2`). El checkpoint incluye su propio tokenizador tiktoken y codificador de chat, y soporta parsers nativos de qwen4 para tool calling y razonamiento.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto (desactivable con `chat_template_kwargs.enable_thinking=false`).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling mediante el parser nativo `qwen4`.
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento nativo.
- Capacidades multilingües limitadas a inglés y japonés.
- Decodificación especulativa con DFlash2 o cabeza MTP para acelerar la generación.
- Caché KV cuantizada en 4 bits (`rtx_kv4`) o FP8 para contextos largos.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imagen y texto, por lo que puede describir o analizar capturas, diagramas o documentos escaneados en un flujo de chat multi-turno sin depender de la nube.
- Generación de código con tool calling en pipelines de desarrollo: el parser nativo `qwen4` permite integrar llamadas a funciones y agentes de código en un servidor vLLM compatible con la API de OpenAI.
- Atención al cliente automatizada en inglés o japonés: con una caché KV de hasta ~505k tokens en `rtx_kv4`, puede mantener conversaciones largas con historial extenso en una sola GPU.
- Procesamiento de documentos largos con razonamiento: el modo de pensamiento y el contexto amplio permiten resumir, extraer y razonar sobre documentos extensos en una 3090.
- Investigación sobre alineación y seguridad: al ser un modelo "decensored" de uso de investigación, sirve para estudiar comportamientos sin filtros y comparar con el modelo base alineado.
- Despliegue en estaciones de trabajo con GPU Ampere: al caber en una RTX 3090 con 24 GB, es adecuado para prototipos y demos internas con vLLM y Docker.
- Aceleración de inferencia en producción con decodificación especulativa: el drafter DFlash2 incluido permite alcanzar 230-380 tok/s en un solo flujo, útil para aplicaciones interactivas sensibles a la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 24 GB (RTX 3090, 3090 Ti, A5000, 4090) gracias a la cuantización INT4/INT8 y a la descarga de la tabla N-gram desde disco.
- GPU recomendadas: RTX 3090, 3090 Ti, A5000 y 4090 (sm_86/Ada). El build está pensado para Ampere sin tensor cores FP8/FP4.
- Cabe en GPU de consumo: sí, en RTX 3090 y 4090 de 24 GB.
- RAM del host: ~32 GB, con ~11,5 GB fijados para la tabla N-gram.
- Disco: ~34 GB.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y los 13 parches sm86 del repositorio de chrizzn; TP1 únicamente en este build. No se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~230-380 tok/s en un solo flujo con DFlash2; ~120 tok/s de línea base sin los parches sm86.
- Multi-GPU (TP2/TP4) con DFlash2 no es fiable en este build por desincronización entre rangos de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4 | 35B totales / 3B activos | No disponible (pool KV ~505k en rtx_kv4) | 230-380 tok/s en 1x RTX 3090 | Apache-2.0 | Hugging Face, 62 descargas |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | No disponible | Hugging Face |

Los datos de rendimiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo "decensored" y "heretic": el autor lo declara de uso exclusivamente de investigación, con riesgo de generar contenido inapropiado o no alineado.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está garantizado.
- La cuantización INT4/INT8 puede degradar la calidad frente al checkpoint BF16 original.
- El despliegue requiere la imagen vLLM específica y 13 parches sm86; sin ellos el rendimiento cae a ~120 tok/s.
- TP2/TP4 con DFlash2 no es fiable en este build.
- La tabla N-gram consume ~11,5 GB de RAM del host y ~34 GB de disco.
- Licencia Apache-2.0, pero las restricciones del modelo base y del fine-tune deben revisarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/EuLocal-Ai/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GPTQ-INT4
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Swift original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantización y runtime sm86: https://github.com/ChriZzn/Qwen4-35B-A3B-RTX3090
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta alternativa multi-GPU: https://github.com/todiadiyatmo/rtx-3090-vllm-recipe-qwen4
- Issue de vLLM sobre desincronización multi-rango: https://github.com/vllm-project/vllm/issues/70528
