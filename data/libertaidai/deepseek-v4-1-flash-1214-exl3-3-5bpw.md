# LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw es una cuantizacion EXL3 (formato trellis de ExLlamaV3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario LibertAIDAI. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con vision integrada, orientado a generacion de texto y conversacion, y pensado para servirse en vLLM con el soporte de EXL3 de exllamav3.

La cuantizacion reduce el tronco del modelo a 3,53 bits por peso (3,55 efectivos contando seis modulos fijados en FP16), lo que deja el checkpoint en 257,94 GB (240,22 GiB) repartidos en 46 shards de safetensors. Segun la model card, la perdida de calidad frente al modelo base es minima: la perplejidad en conjuntos held-out pasa de 1,9324 a 1,9402 en codigo (+0,4%) y de 6,4898 a 6,4914 en prosa (+0,02%).

Es relevante porque permite desplegar un modelo MoE de gran tamano (128.926.465.362 parametros en los metadatos del Hub) en infraestructura con menos memoria que el checkpoint original, manteniendo practicamente el mismo rendimiento medido en perplejidad. La licencia MIT del modelo base se mantiene en esta derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion comprimida (KV compressor), indexer, tablas Engram de n-gramas, torre de vision y cabezas MTP/DSpark; identificador de arquitectura `deepseek_v41` |
| Parametros totales | 128.926.465.362 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis con codebook `mul1` y escalas de canal de salida `always`; bitrate 3,53 bpw en el tronco (3,55 efectivos), cabeza de salida a 6 bpw; modulos fijos en FP16/BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis, 46 shards, 257,94 GB / 240,22 GiB) |

Detalle de grupos de tensores segun la model card:

| Grupo | Tensores | Almacenamiento |
|---|---|---|
| Expertos enrutados | `layers.N.ffn.experts.E.w1/w2/w3` (384 por capa) | EXL3 4 bpw en capas 0-9 y 30-39; 3 bpw en capas 10-29 |
| Experto compartido | `layers.N.ffn.shared_experts.w1/w2/w3` | EXL3 6 bpw |
| Atencion | `wq_a`, `wq_b`, `wkv`, `wo_a.slice.0..7`, `wo_b` | EXL3 6 bpw |
| Compresor KV | `attn.compressor.wkv` / `wgate` (capas 2, 8, 14, 20) | EXL3 6 bpw; `compressor.norm` en BF16 |
| Indexer | `attn.indexer.wq_b`; `indexer.wk` (capas 2, 8, 14, 20) | EXL3 6 bpw; `wk` sin cuantizar (FP16) |
| Proyeccion Engram | `layers.1/14.engram.wkv` | sin cuantizar (FP16); `q_weight` / `k_weight` en FP32 |
| Tablas Engram n-gram | `layers.1/14.engram.embed` | no incluidas en este repo |
| Cabeza de salida | `head` | EXL3 6 bpw |
| Drafter MTP/DSpark | expertos enrutados y densos | EXL3 6 bpw |
| Embedding de tokens | `embed` | BF16 |
| Router | `ffn.gate.weight` / `gate.bias` / `gate.bias_vl` | FP16 / FP16 / FP32 |
| Streams mHC y attention sinks | `hc_attn_*`, `hc_ffn_*`, `attn.attn_sink` | FP32 |
| Normas | pesos RMSNorm | BF16 |
| Cabezas DSpark | `mtp.2.markov_head.*`, `mtp.2.confidence_head.proj` | BF16 / FP16 |
| Torre de vision y aligner | `vision.*`, `aligner.*`, `image_start/end/newline` | BF16, copiados del checkpoint base |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura `deepseek_v41`. Segun los grupos de tensores descritos en la model card, incluye capas MoE con 384 expertos enrutados por capa mas un experto compartido, mecanismos de atencion con compresor KV e indexer en capas concretas (2, 8, 14, 20, 24, 28, 32 y 36), tablas Engram de busqueda de n-gramas en las capas 1 y 14, una torre de vision con aligner, y un drafter MTP/DSpark con tres bloques (`mtp.0-2`) para decodificacion especulativa.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos proceden del checkpoint base en la revision `8108c1f477ea07125394e8be834696f6f9b13cfe`. La cuantizacion sigue el mapa de bitrates 3.5 de la familia V4.1 y el layout EXL3 de Mia-AiLab, con una desviacion: seis modulos fijos (`indexer.wk` en capas 2/8/14/20 y `engram.wkv` en capas 1/14) se almacenan sin cuantizar en FP16 porque exllamav3 1.6.7 los trata como fixed-bit. Cada matriz EXL3 se guarda como `trellis` (int16), `suh`/`svh` (fp16) y `mul1` (marcador de codebook int32). No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tags `conversational` y `text-generation`).
- Razonamiento y codigo: la model card reporta perplejidad en conjuntos held-out de codigo y prosa, lo que indica evaluacion especifica en ambos dominios.
- Vision: la torre de vision y el aligner se incluyen en BF16, copiados del checkpoint base, y el router tiene un sesgo de enrutamiento especifico para tokens de imagen (`gate.bias_vl`).
- Decodificacion especulativa: incluye el drafter MTP/DSpark (`mtp.0-2`), lo que permite acelerar la generacion con prediccion de tokens.
- Memoria de n-gramas: las tablas Engram (`layers.1/14.engram.embed`) se usan sin cuantizar desde el checkpoint base, lo que aporta un mecanismo de recuperacion de n-gramas adicional a la atencion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con vLLM: el checkpoint esta empaquetado para el stack de vLLM con EXL3 (libreria declarada `vllm`, layout compatible con Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw), por lo que se puede servir directamente con el soporte EXL3 de exllamav3 sin reconvertir pesos.
- Inferencia en nodos con memoria limitada: al ocupar 240,22 GiB en lugar del tamano completo del modelo base, permite cargar el modelo en configuraciones de GPU de 80 GB agrupadas (por ejemplo, 4x A100/H100 de 80 GB) donde el checkpoint sin cuantizar no cabria.
- Generacion de codigo asistida: la cuantizacion mantiene la perplejidad de codigo en 1,9402 frente a 1,9324 del base (+0,4%), por lo que es adecuada para tareas de autocompletado y generacion de codigo donde la fidelidad al modelo original es critica.
- Analisis de imagenes y documentos: al incluir la torre de vision en BF16 y el sesgo de enrutamiento para tokens de imagen, el modelo puede procesar entradas multimodales (imagenes junto a texto) en flujos de extraccion de informacion o descripcion.
- Servicio de chat conversacional: el pipeline declarado es `text-generation` con tag `conversational`; el modelo puede atender conversaciones multi-turno siempre que se configure la ventana de contexto adecuada en el servidor (la longitud de contexto no esta documentada en la informacion disponible).
- Aceleracion de inferencia con drafter MTP: en escenarios de baja latencia, el drafter DSpark incluido permite decodificacion especulativa para reducir el tiempo por token en generacion autoregresiva.
- Evaluacion comparativa de cuantizaciones: al publicarse junto a las variantes 2.9 bpw y NVFP4 del mismo autor, sirve como referencia para medir el compromiso entre memoria y perplejidad en despliegues reales.

## Benchmarks y rendimiento

La model card solo publica perplejidad en dos conjuntos held-out de texto no publicado (32 secuencias de 2048 tokens, 65.504 tokens evaluados por conjunto):

| Modelo | Tamano | Perplejidad codigo | Perplejidad prosa |
|---|---|---|---|
| 1214 base (upstream sin perdida, vLLM) | — | 1,9324 | 6,4898 |
| 1214 EXL3 3.5 (este repo) | 240,22 GiB | 1,9402 (+0,4%) | 6,4914 (+0,02%) |
| 1214 EXL3 2.9 (variante hermana) | 196,54 GiB | 1,9606 (+1,5%) | 6,5082 (+0,3%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 240,22 GiB (257,94 GB) en disco; a ello hay que sumar las tablas Engram del modelo base, que no estan incluidas en este repo y ocupan aproximadamente 95 GiB cada una (dos tablas, en FP8 con escalas E8M0), mas la memoria de activaciones y KV cache.
- GPU recomendadas: no se especifican en la informacion disponible; por el tamano del checkpoint, el despliegue requiere multiples GPU de datacenter (por ejemplo, grupos de A100 o H100 de 80 GB).
- GPU de consumo: no cabe en GPUs de consumo individuales (RTX 4090 de 24 GB u similares) por el tamano del checkpoint y de las tablas Engram.
- Opciones de despliegue: vLLM con soporte EXL3 (libreria declarada `vllm`; el checkpoint sigue el layout de Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw y apunta al stack vLLM de MiaAI-Lab). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card menciona que el drafter MTP/DSpark esta incluido, lo que habilita decodificacion especulativa, pero no aporta cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw (este repo) | 128.926.465.362 (metadatos Hub) | no disponible | Perplejidad held-out: 1,9402 codigo / 6,4914 prosa | MIT | Hugging Face, 31 descargas, 1 like |
| DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw (LibertAIDAI) | no disponible | no disponible | Perplejidad held-out: 1,9606 codigo / 6,5082 prosa; 196,54 GiB | MIT (derivada del base) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-NVFP4 (LibertAIDAI) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT (derivada del base) | Hugging Face |
| DeepSeek-V4.1-Flash-1017-EXL3-3.5bpw (LibertAIDAI) | no disponible | no disponible | no disponible en la informacion proporcionada | MIT (derivada del base) | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible en la informacion proporcionada | no disponible | Perplejidad held-out: 1,9324 codigo / 6,4898 prosa | MIT | Hugging Face |
| Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |

## Limitaciones y advertencias

- Las tablas Engram no estan incluidas en este repositorio: hay que descargar los shards 47 y 48 del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (unos 101,5 GB cada uno) junto con `model.safetensors.index.json` y `config.json`. Las tablas de las versiones 1017 o V4.1 original no deben reutilizarse porque cambiaron en la release 1214.
- El repositorio ocupa 257,94 GB y requiere almacenamiento y ancho de banda considerables solo para la descarga, ademas de los shards adicionales del base.
- La cuantizacion introduce una perdida medible de perplejidad (+0,4% en codigo y +0,02% en prosa frente al base); en tareas sensibles a la fidelidad exacta conviene validar con evaluaciones propias.
- Seis modulos se dejan sin cuantizar en FP16 por una limitacion de exllamav3 1.6.7 (trata `indexer.wk` y `engram.wkv` como fixed-bit); otras versiones de exllamav3 pueden requerir ajustes.
- La longitud de contexto, los idiomas soportados, los parametros activos y el soporte de tool calling o agentes no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada; al ser una derivada cuantizada del modelo base, hereda los del base, que no se detallan aqui.
- Restricciones de licencia: el modelo se publica bajo MIT, la misma licencia que el base; no se indican restricciones adicionales para uso comercial, pero conviene revisar los terminos del repositorio base.
- El numero de descargas (31) y likes (1) es muy bajo, por lo que el checkpoint tiene poca validacion comunitaria frente a otras variantes.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante hermana EXL3 2.9 bpw: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Variante NVFP4: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante 1017 EXL3 3.5 bpw: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-3.5bpw
- Kit EXL3 de referencia (Mia-AiLab): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw
