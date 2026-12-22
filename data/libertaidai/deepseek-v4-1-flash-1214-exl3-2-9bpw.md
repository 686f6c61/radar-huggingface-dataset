# LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw es una cuantizacion EXL3 (trellis, codebook `mul1`) a 2,90 bits por peso del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por LibertAIDAI. El checkpoint ocupa 211,03 GB (196,54 GiB) repartidos en 45 shards safetensors y esta pensado para servirse con vLLM sobre el stack de exllamav3 (MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks). Su interes practico es reducir el peso de un MoE de ~105.000 millones de parametros hasta un tamano desplegable en un nodo de dos DGX Spark, con una perdida de perplejidad muy contenida frente al modelo sin cuantizar.

La cuantizacion sigue tensor a tensor el mapa de Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw, con una desviacion: seis modulos fijos (`indexer.wk` en capas 2/8/14/20 y `engram.wkv` en capas 1/14) se guardan sin cuantizar en FP16 porque exllamav3 1.6.7 los trata como fixed-bit. Las dos tablas Engram n-gram (`layers.1.engram.embed` y `layers.14.engram.embed`) no se incluyen en el repo y deben tomarse del checkpoint base 1214, ya que cambiaron respecto a versiones anteriores.

El modelo conserva la torre de vision en BF16, el drafter MTP/DSpark y los sesgos de enrutamiento para tokens de imagen (`gate.bias_vl`), por lo que mantiene capacidad multimodal y decodificacion especulativa. La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia DeepSeek V4.1, con atencion comprimida, indexer, modulos Engram y torre de vision) |
| Parametros totales | 105.474.030.930 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 trellis 2,90 bpw de media (expertos enrutados 2-3 bpw, experto compartido y atencion 4-6 bpw, head 6 bpw); modulos fijos, embeddings, normas y vision en BF16/FP16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 trellis + `suh`/`svh` fp16 + `mul1` int32), 45 shards, 211,03 GB (196,54 GiB) |
| Libreria | vllm |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`) |
| Tamano del repo | 233,8 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base, no un modelo entrenado desde cero; no se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La arquitectura del base es un transformer con mezcla de expertos (MoE): cada capa contiene 384 expertos enrutados (`ffn.experts.w1/w2/w3`, 1.152 matrices por capa) mas un experto compartido (`ffn.shared_experts`), un router con `gate.weight`, `gate.bias` y `gate.bias_vl` (sesgo de enrutamiento para tokens de imagen), y un bloque de atencion con `wq_a`, `wq_b`, `wkv`, `wo_a` (almacenado como 8 slices por grupo) y `wo_b`.

Elementos destacables del base que se conservan en la cuantizacion: un compresor de KV (`attn.compressor.wkv`/`wgate`) y un indexer (`attn.indexer.wq_b`, `indexer.wk`) en las capas 2, 8, 14, 20, 24, 28, 32 y 36, lo que sugiere un mecanismo de atencion dispersa o comprimida; dos tablas de lookup n-gram Engram en las capas 1 y 14 (FP8 con escalas de bloque E8M0, ~95 GiB cada una) que se usan sin cuantizar; streams mHC y attention sinks en FP32; y un drafter MTP/DSpark con cabezas `markov_head` y `confidence_head` para decodificacion especulativa. La torre de vision (`vision.*`, `aligner.*`) y los tokens especiales de imagen se copian sin cambios del checkpoint base.

La cuantizacion reparte el presupuesto de bits de forma no uniforme: expertos enrutados a 3 bpw (capas 18-22 a 2 bpw), experto compartido a 5 bpw en capas 0-10 y 30-39 y a 4 bpw en 11-28, atencion a 5 bpw (con `wq_a`/`wkv` de la capa 0 a 6 bpw), head de salida a 6 bpw y drafter MTP a 4 bpw en expertos y 6 bpw en densas.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: la evaluacion de perplejidad del autor usa un conjunto held-out de codigo (1,9606 frente a 1,9324 del base).
- Capacidad multimodal de vision: la torre de vision y el aligner se incluyen en BF16, con sesgo de enrutamiento especifico para tokens de imagen.
- Decodificacion especulativa mediante el drafter MTP/DSpark incluido en el repo.
- Atencion con compresor de KV e indexer, orientada a contextos largos (longitud exacta no disponible).
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un MoE de ~105.000 millones de parametros en un nodo de dos DGX Spark: el checkpoint esta disenado para el stack MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks sobre vLLM, con 196,54 GiB de pesos cuantizados mas las tablas Engram del base.
- Asistencia de codigo en produccion: el modelo mantiene buena fidelidad en codigo (perdida de perplejidad del +1,5 % frente al base) y el drafter MTP acelera la generacion autoregresiva en tareas de autocompletado y reescritura.
- Procesamiento de documentos con imagenes: al conservar la torre de vision en BF16, puede usarse para extraccion de informacion de capturas, formularios o diagramas en pipelines internos.
- Servicio conversacional multi-turno: el tag `conversational` y el formato vLLM permiten exponerlo como endpoint compatible con OpenAI en una infraestructura propia con licencia MIT.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de EXL3 a 2,9 bpw frente a la variante 3,5 bpw del mismo autor o frente a NVFP4.
- Investigacion sobre atencion comprimida y tablas Engram: al mantener intactos compresor de KV, indexer y tablas n-gram, sirve para experimentar con mecanismos de recuperacion de contexto largo.
- Fine-tuning ligero o adaptacion con LoRA sobre el modelo cuantizado: no disponible como caso confirmado; la informacion no detalla soporte de entrenamiento sobre EXL3.

## Benchmarks y rendimiento

Unica metrica publicada: perplejidad en dos conjuntos held-out de texto no publicado (32 secuencias x 2048 tokens, se puntuan los tokens 2-2048, 65.504 tokens por conjunto).

| Modelo | Tamano | Perplejidad codigo | Perplejidad prosa |
|---|---|---|---|
| 1214 base (upstream sin perdida, vLLM) | — | 1,9324 | 6,4898 |
| 1214 EXL3 2.9 (este repo) | 196,54 GiB | 1,9606 (+1,5 %) | 6,5082 (+0,3 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~196,54 GiB de pesos EXL3, mas ~190 GiB de las dos tablas Engram sin cuantizar (FP8, ~95 GiB cada una) tomadas del base, mas overhead de KV cache y activaciones.
- GPU recomendadas: el stack de referencia apunta a dos DGX Spark (arquitectura Grace Blackwell, memoria unificada) mediante MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks; no cabe en una GPU consumer ni en una A100/H100 de 80 GB.
- Cabe en consumer GPU: no.
- Opciones de despliegue: vLLM con soporte exllamav3 (libreria declarada `vllm`); llama.cpp, Ollama o TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles. El repo incluye drafter MTP/DSpark para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw (este repo) | ~105,5 B | EXL3 2,90 bpw | 196,54 GiB, 45 shards | MIT | 6 modulos fijos en FP16; Engram fuera del repo |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw | ~105,5 B | EXL3 3,5 bpw | no disponible | MIT | Mayor bitrate, presumiblemente menor perdida de perplejidad |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | ~105,5 B | NVFP4 | no disponible | MIT | Formato alternativo para GPUs Blackwell |
| Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw | ~105,5 B | EXL3 2,9 bpw | no disponible | no disponible | Referencia de layout tensor a tensor |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 105.474.030.930 | sin cuantizar | ~48 shards, ~400 GB+ | MIT | Perplejidad 1,9324 / 6,4898 |

## Limitaciones y advertencias

- Las tablas Engram (`model-00047-of-00048.safetensors` y `model-00048-of-00048.safetensors`, ~101,5 GB cada una) no estan en el repo y son obligatorias para servir el modelo; deben descargarse del base 1214 y verificarse por sha256. Las tablas de 1017 o de V4.1 original no son validas.
- Se necesita tambien `model.safetensors.index.json` y `config.json` del base para `engram_layer_ids` y `engram_num_embeddings`.
- Requiere exllamav3 1.6.7 o compatible; otros runtimes (llama.cpp, Ollama, TGI) no estan soportados segun la informacion disponible.
- La cuantizacion introduce una perdida medible de perplejidad (+1,5 % en codigo, +0,3 % en prosa); en tareas sensibles a precision puede ser mayor que en la metrica agregada.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card; al ser una cuantizacion de un modelo base, hereda los sesgos del original.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la del base.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las tablas Engram descargadas por separado.
- El checkpoint esta orientado a un stack muy concreto (vLLM + exllamav3 + dos DGX Spark); fuera de ese entorno el soporte puede ser limitado.
- No se publican datos de tool calling, agentes ni contexto maximo, por lo que no deben asumirse en produccion sin validacion previa.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Referencia de layout EXL3: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-EXL3-2.9bpw
- Stack de serving (2x DGX Spark): https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-EXL3-2x-DGX-Sparks
- Variante 3,5 bpw: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-EXL3-3.5bpw
- Variante NVFP4: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Variante 1017 EXL3 2.9: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw
