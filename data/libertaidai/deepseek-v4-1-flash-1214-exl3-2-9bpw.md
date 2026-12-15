# LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw es una cuantización EXL3 (trellis, codebook `mul1`, escalas de canal de salida en modo `always`) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por LibertAIDAI. El checkpoint ocupa 211,03 GB (196,54 GiB) repartidos en 45 shards de safetensors y reduce los pesos del tronco a una tasa media de 2,90 bits por peso (bpw), con la cabeza de salida a 6 bpw. Su objetivo es permitir servir un modelo MoE de gran tamaño en hardware con memoria muy limitada, manteniendo una perplejidad muy cercana a la del modelo original.

La cuantización sigue tensor a tensor el mapa de Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw, con una única desviación: seis módulos fijos (`indexer.wk` en las capas 2/8/14/20 y `engram.wkv` en las capas 1/14) se almacenan sin cuantizar en FP16 porque exllamav3 1.6.7 los trata como fixed-bit. El checkpoint está pensado para el kit de despliegue vLLM MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks (2x DGX Spark, tensor parallelism 2).

Es relevante ahora porque DeepSeek-V4.1 introduce tablas Engram de búsqueda de n-gramas que en esta release 1214 han cambiado, y este repo no las incluye: deben descargarse de los shards 47 y 48 del repositorio base. La ficha describe únicamente lo que consta en la información proporcionada; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (deepseek_v41) con atención comprimida (KV compressor), indexer, capas Engram, streams mHC y drafter MTP/DSpark; torre de visión incluida |
| Parametros totales | 105.474.034.514 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis a 2,90 bpw medio en el tronco (expertos enrutados 3 bpw y 2 bpw en capas 18-22; experto compartido 4-5 bpw; atención 5-6 bpw; cabeza 6 bpw; drafter 4-6 bpw); módulos fijos en FP16; embeddings y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (45 shards, 211,03 GB / 196,54 GiB); matrices EXL3 como `trellis` int16 + `suh`/`svh` fp16 + `mul1` int32 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia DeepSeek V4.1 con 105.474.034.514 parámetros totales según los metadatos del Hub. La arquitectura incorpora varios componentes específicos que aparecen en el mapa de tensores del checkpoint: expertos enrutados (384 por capa, con matrices `w1`/`w2`/`w3`), un experto compartido por capa, atención con compresor de KV (`attn.compressor.wkv` y `wgate` en las capas 2, 8, 14 y 20), un indexer de atención (`attn.indexer.wq_b` y `wk`), capas Engram con proyección `engram.wkv` y tablas de n-gramas `engram.embed` (capas 1 y 14), streams mHC (`hc_attn_*`, `hc_ffn_*`), attention sinks, router con sesgo de enrutamiento para tokens de imagen (`gate.bias_vl`), torre de visión con aligner y un drafter MTP/DSpark de tres bloques.

La cuantización EXL3 se aplica con distintos bitrates por grupo de tensores: los expertos enrutados usan 3 bpw (2 bpw en las capas 18-22), el experto compartido 5 bpw en las capas 0-10 y 30-39 y 4 bpw en las 11-28, la atención 5 bpw (6 bpw para `wq_a`/`wkv` en la capa 0), el compresor de KV 5 bpw, el indexer 5 bpw salvo `wk` en FP16, la cabeza de salida 6 bpw y el drafter MTP 4 bpw en expertos y 6 bpw en densas. Los embeddings de tokens, las normas RMSNorm, la torre de visión y el aligner se mantienen en BF16; el router en FP16/FP32 y los streams mHC y attention sinks en FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de tipo base (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: el autor reporta perplejidad en un conjunto held-out de código (1,9606) y otro de prosa (6,5082).
- Capacidades multimodales: el checkpoint incluye torre de visión y aligner en BF16, copiados sin cambios del modelo base, y el router tiene un sesgo específico para tokens de imagen (`gate.bias_vl`).
- Decodificación especulativa: incluye el drafter MTP/DSpark (bloques `mtp.0-2`), lo que permite acelerar la generación.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (el Hub no lista idiomas).
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de gran tamaño en clústeres de 2x DGX Spark: el checkpoint está empaquetado para el kit vLLM MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks con tensor parallelism 2, de modo que se puede servir el modelo 1214 en dos nodos con memoria agregada limitada gracias a la tasa de 2,90 bpw.
- Evaluación de calidad de cuantización: el autor publica perplejidad en código y prosa frente al modelo base lossless, lo que permite usar este checkpoint para medir el impacto de EXL3 a 2,9 bpw antes de adoptarlo en producción.
- Servicio de generación de código asistida: el modelo conserva una perplejidad de código de 1,9606 (+1,5 % frente al base), adecuada para autocompletado y generación de código en entornos con restricciones de VRAM.
- Asistentes conversacionales de texto largo: la arquitectura incluye compresor de KV e indexer de atención, pensados para gestionar contexto extenso; el checkpoint mantiene esos módulos cuantizados a 5 bpw.
- Aplicaciones con entrada de imágenes: la torre de visión en BF16 permite procesar imágenes junto a texto, con enrutamiento específico para tokens visuales.
- Aceleración de inferencia con decodificación especulativa: el drafter MTP/DSpark incluido a 4-6 bpw permite reducir la latencia de generación en despliegues vLLM/exllamav3.
- Investigación sobre cuantización de MoE: el mapa de bitrates por grupo de tensores (expertos enrutados, experto compartido, atención, compresor, indexer, drafter) sirve como referencia reproducible para estudiar el efecto de distintos bpw por componente.

## Benchmarks y rendimiento

El autor publica únicamente perplejidad en dos conjuntos held-out no publicados (32 secuencias de 2048 tokens, 65.504 tokens puntuados por conjunto), comparando el modelo base 1214 servido en vLLM con este checkpoint medido con el forward de exllamav3:

| Modelo | Tamaño | Perplejidad código | Perplejidad prosa |
|---|---|---|---|
| 1214 base (lossless, vLLM) | — | 1,9324 | 6,4898 |
| 1214 EXL3 2.9 (este repo) | 196,54 GiB | 1,9606 (+1,5 %) | 6,5082 (+0,3 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 196,54 GiB (211,03 GB) en disco, por lo que se necesita memoria agregada superior a esa cifra más la sobrecarga de KV cache y activaciones.
- Además, las tablas Engram (`layers.1.engram.embed` y `layers.14.engram.embed`, FP8 con escalas E8M0, ~95 GiB cada una) no están en este repo y deben cargarse del modelo base, lo que añade unos 190 GiB adicionales de memoria.
- GPU recomendadas: el kit de referencia usa 2x DGX Spark con TP=2; no se han publicado requisitos para A100, H100 u otras GPU en la información disponible.
- Cabe en consumer GPU: no disponible; por el tamaño del checkpoint y de las tablas Engram no es viable en una GPU de consumo individual con la información proporcionada.
- Opciones de despliegue: vLLM con el kit MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks; el formato EXL3 apunta a exllamav3 1.6.7 como motor de cuantización. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw (este repo) | 105.474.034.514 totales | no disponible | EXL3 2,90 bpw, 196,54 GiB, 45 shards | MIT | `indexer.wk` y `engram.wkv` en FP16; tablas Engram no incluidas |
| Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw | no disponible | no disponible | EXL3 2,9 bpw | no disponible | Mapa de referencia; este repo lo replica tensor a tensor salvo los seis módulos fijos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | BF16/FP8 lossless, 48 shards | MIT | Incluye las tablas Engram actualizadas (shards 47 y 48) |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | NVFP4 | MIT (según repo) | Otra cuantización del mismo base 1214 |
| LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw | no disponible | no disponible | EXL3 2,9 bpw | MIT (según repo) | Release anterior 1017; sus tablas Engram no son compatibles con 1214 |

## Limitaciones y advertencias

- Las tablas Engram no están incluidas en este repositorio: hay que descargar `model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors` (más `model.safetensors.index.json` y `config.json`) del modelo base 1214. Las tablas de 1017 o de V4.1 original no deben reutilizarse porque cambiaron en la release 1214.
- Los hashes sha256 de los shards Engram se proporcionan en la model card para verificar la descarga.
- La cuantización introduce una pérdida medida de +1,5 % en perplejidad de código y +0,3 % en prosa frente al base lossless; en tareas sensibles a precisión puede haber degradación adicional no medida.
- Seis módulos (`indexer.wk` en capas 2/8/14/20 y `engram.wkv` en capas 1/14) se almacenan en FP16 sin cuantizar por una limitación de exllamav3 1.6.7; esto aumenta ligeramente el tamaño respecto al mapa Mia.
- El checkpoint está orientado a vLLM/exllamav3 y al kit de 2x DGX Spark; no se documenta compatibilidad con otros motores de inferencia.
- La licencia MIT del repo no exime de revisar los términos del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados, riesgo de alucinación ni longitud de contexto; estos aspectos deben evaluarse antes de llevar el modelo a producción.
- El número de descargas es 0 y el modelo se creó el 14 de diciembre de 2026, por lo que la validación comunitaria es mínima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización de referencia (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw
- Kit de despliegue vLLM: https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks
- Otra release del mismo autor (NVFP4): https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Otra release del mismo autor (1017 EXL3 2.9): https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw
