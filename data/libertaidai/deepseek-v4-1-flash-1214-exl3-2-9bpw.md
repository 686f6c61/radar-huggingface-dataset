# LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw es una cuantizacion EXL3 (formato trellis de ExLlamaV3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por LibertAIDAI. El modelo original es un transformer MoE (mixture of experts) de DeepSeek con 105.474.030.930 parametros totales en los metadatos del Hub, y esta version lo comprime a 2,90 bits por peso (bpw) sobre el tronco cuantizado, con la cabeza de salida a 6 bpw, reduciendo el peso a 196,54 GiB repartidos en 45 shards de safetensors.

La ficha es relevante porque demuestra que un modelo MoE de mas de 100.000 millones de parametros puede servirse en hardware de escritorio de gama alta (dos DGX Spark con tensor parallelism 2) manteniendo una perplexity muy cercana a la del modelo sin cuantizar: 1,9606 en codigo y 6,5082 en prosa, frente a 1,9324 y 6,4898 del base (un incremento del 1,5 % y del 0,3 % respectivamente). Incluye torre de vision en BF16 y un drafter MTP/DSpark para decodificacion especulativa.

El repositorio no es autocontenido: las dos tablas Engram (lookup tables de n-gramas en FP8, de unos 95 GiB cada una) no estan incluidas y deben descargarse del checkpoint base 1214, concretamente los shards 47 y 48, porque cambiaron en esta revision y no son compatibles con las de 1017 o V4.1 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con atencion comprimida por KV compressor, indexer, capas Engram y drafter MTP/DSpark |
| Parametros totales | 105.474.030.930 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis 2,90 bpw (tronco), 6 bpw (head), 3 bpw y 2 bpw (expertos enrutados), 5 bpw y 4 bpw (expertos compartidos), FP16/BF16/FP32 en modulos fijos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis: int16 + suh/svh fp16 + mul1 int32), 45 shards, 211,03 GB (196,54 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 384 expertos enrutados por capa, experto compartido, atencion con compresor de KV e indexer en capas concretas (2, 8, 14, 20, 24, 28, 32, 36), y dos capas Engram (1 y 14) que anaden tablas de lookup de n-gramas en FP8 con escalas de bloque E8M0. Esta cuantizacion EXL3 replica tensor a tensor el mapeo de Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw, con una unica desviacion: seis modulos fijos (`indexer.wk` en capas 2/8/14/20 y `engram.wkv` en capas 1/14) se almacenan sin cuantizar en FP16 porque exllamav3 1.6.7 los trata como fixed-bit. El resto de bitrates por tensor coincide con el mapa de Mia.

La distribucion de bits es heterogenea: expertos enrutados a 3 bpw (capas 18-22 a 2 bpw), experto compartido a 5 bpw en capas 0-10 y 30-39 y a 4 bpw en 11-28 (capa 29 con w1/w3 a 4 y w2 a 5), atencion a 5 bpw (capa 0 `wq_a`/`wkv` a 6 bpw), compresor de KV a 5 bpw, indexer a 5 bpw salvo `wk` en FP16, y head a 6 bpw. El drafter MTP/DSpark se conserva con expertos enrutados a 4 bpw y partes densas a 6 bpw. La torre de vision y el aligner se copian sin cambios del checkpoint base en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de proposito general en pipeline text-generation.
- Capacidades multimodales de vision: la torre de vision y el aligner estan incluidos en BF16, con `image_start/end/newline` y un sesgo de enrutamiento especifico para tokens de imagen (`gate.bias_vl`).
- Razonamiento y codigo: el autor reporta perplexity sobre conjuntos held-out de codigo y prosa, lo que indica evaluacion en ambos dominios.
- Decodificacion especulativa mediante el drafter MTP/DSpark incluido en el repositorio (cabezas `markov_head` y `confidence_head`).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de un MoE de 105.000 millones de parametros en dos DGX Spark con TP=2: el checkpoint sigue el layout del kit MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks y permite desplegar el modelo en hardware de escritorio de gama alta con vLLM en lugar de un nodo de centro de datos.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar la perplexity held-out frente al base lossless (1,9606/6,5082 frente a 1,9324/6,4898), sirve como referencia reproducible para medir el coste de EXL3 a 2,9 bpw en codigo y prosa.
- Generacion de codigo asistida con contexto largo: el modelo conserva el compresor de KV y el indexer del base, pensados para atencion eficiente en secuencias largas, y mantiene una degradacion de solo el 1,5 % en perplexity de codigo.
- Aplicaciones multimodales de vision-lenguaje: la torre de vision en BF16 permite tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos sin cuantizar la parte visual.
- Investigacion sobre arquitecturas MoE con memoria externa: las capas Engram con tablas de n-gramas en FP8 son un mecanismo poco comun que este checkpoint permite estudiar en la practica, siempre que se descarguen los shards 47 y 48 del base.
- Despliegue con decodificacion especulativa: el drafter MTP/DSpark incluido permite acelerar la generacion en vLLM/exllamav3 sin entrenar un modelo draft adicional.
- Fine-tuning o evaluacion de tecnicas de routing: los routers (`ffn.gate.weight`, `gate.bias`, `gate.bias_vl`) se conservan en FP16/FP32, lo que facilita analizar el comportamiento del enrutamiento de tokens de texto e imagen.

## Benchmarks y rendimiento

Unica metrica publicada: perplexity sobre dos conjuntos held-out de texto no publicado, 32 secuencias de 2048 tokens cada uno, puntuando los tokens 2-2048 (65.504 tokens por conjunto). El base se midio en un endpoint vLLM con `prompt_logprobs` y el checkpoint EXL3 con el forward de exllamav3 sobre los mismos tokens.

| Modelo | Tamano | code | prose |
|---|---|---|---|
| 1214 base (lossless upstream, vLLM) | no disponible | 1,9324 | 6,4898 |
| 1214 EXL3 2.9 (este repo) | 196,54 GiB | 1,9606 (+1,5 %) | 6,5082 (+0,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 196,54 GiB para los pesos EXL3, mas unos 190 GiB adicionales si se cargan las dos tablas Engram en FP8 (unos 95 GiB cada una) desde el checkpoint base, lo que situa el requisito total en torno a 390 GiB de memoria.
- GPU recomendadas: el kit de referencia es MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks con 2x DGX Spark y TP=2. No se dispone de datos de despliegue en A100, H100 o RTX 4090.
- GPU de consumo: no cabe en una GPU de consumo individual; requiere al menos dos nodos DGX Spark segun el kit de referencia.
- Opciones de despliegue: vLLM (libreria declarada) con el kit MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks y exllamav3 1.6.7 para el formato EXL3. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw | 105.474.030.930 | no disponible | PPL code 1,9606 / prose 6,5082 | MIT | Hugging Face, 877 descargas, 6 likes |
| Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face (layout de referencia) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | PPL code 1,9324 / prose 6,4898 | MIT | Hugging Face, revision 8108c1f477ea07125394e8be834696f6f9b13cfe |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | no disponible | no disponible | Hugging Face (otra cuantizacion del mismo base) |

## Limitaciones y advertencias

- El repositorio no es autocontenido: faltan las tablas Engram (`layers.1.engram.embed`, `layers.14.engram.embed`), que deben descargarse de los shards 47 y 48 del checkpoint base 1214 (101.535.150.936 y 101.537.926.640 bytes, con los sha256 indicados en la model card).
- Las tablas Engram de 1214 son nuevas y no deben sustituirse por las de 1017 o del V4.1 original; reutilizarlas produce resultados incorrectos.
- La cuantizacion introduce una degradacion medible de perplexity: +1,5 % en codigo y +0,3 % en prosa frente al base lossless.
- Seis modulos fijos (`indexer.wk` en capas 2/8/14/20 y `engram.wkv` en capas 1/14) se almacenan en FP16 sin cuantizar por una limitacion de exllamav3 1.6.7, lo que desvia este checkpoint del mapa de bits de Mia.
- El requisito de memoria total (pesos EXL3 mas tablas Engram) ronda los 390 GiB, muy por encima de una GPU individual.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben asumirse los del modelo base.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo base y las tablas Engram descargadas deben cumplir tambien su propia licencia.
- El numero de descargas (877) y likes (6) es bajo, por lo que el soporte de la comunidad y la validacion independiente son limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion de referencia (layout): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw
- Kit de despliegue 2x DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks
- Otra cuantizacion del mismo autor: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Version anterior EXL3 2.9: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw
