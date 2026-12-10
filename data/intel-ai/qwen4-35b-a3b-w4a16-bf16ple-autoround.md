# intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound es una version cuantizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el equipo intel-ai. Se trata de un checkpoint de 4 bits (W4A16, group size 128, simetrico) generado con Intel AutoRound mediante redondeo RTN en modo model-free, que reduce el peso del repositorio de 113,65 GB en BF16 a 65,96 GB. El modelo base es un transformer hibrido con mezcla de expertos (MoE) de 40 capas, 256 expertos enrutados por capa, atencion lineal Gated DeltaNet combinada con atencion dispersa Qwen, una tabla de embeddings PLE de n-gramas de 20,48B parametros y una torre de vision, lo que lo convierte en un modelo image-text-to-text.

La relevancia de esta publicacion es practica: demuestra una receta de cuantizacion selectiva que mantiene en BF16 los componentes mas sensibles (tabla PLE, capa MTP, atencion lineal, router MoE, experto compartido, torre de vision, embeddings y LM head) y solo cuantifica las proyecciones de los expertos enrutados. Segun la model card, esto permite una recuperacion del 99,53% en PIQA, 99,31% en HellaSwag y 98,99% en MMLU respecto al original en BF16, con un ahorro de casi 48 GB de VRAM.

El checkpoint incluye metadatos de AutoRound que permiten a los cargadores resolver los expertos como WNA16 y la tabla PLE como embedding sin cuantizar. Esta pensado para servir con vLLM 0.34 aplicando un parche de compatibilidad local, y no ha sido validado para tensor parallelism mayor que 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaNet, atencion dispersa Qwen + indexer, hiper-conexiones, capa MTP y torre de vision (image-text-to-text) |
| Parametros totales | 28.920.654.483 (28,92B) segun safetensors; la model card describe el modelo base como 35B-A3B |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; los ejemplos de servicio usan max-model-len 4096 |
| Tipos de cuantizacion | W4A16 INT4 group size 128 simetrico (RTN, model-free, packing_format auto_round:auto_gptq) en expertos enrutados; BF16 en el resto de componentes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 94.312 tensores), 65,96 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas decodificadoras y 256 expertos enrutados por capa. Combina atencion lineal basada en Gated DeltaNet con atencion dispersa Qwen y un indexer, ademas de hiper-conexiones y un experto compartido. Incluye una tabla de embeddings PLE de n-gramas compuesta por 128 tablas `ngram_embedding.shard_*` de forma `[1250028, 128]`, que suman 20,48B parametros, y una torre de vision que habilita la entrada de imagenes junto con texto. Dispone tambien de una capa MTP (multi-token prediction) orientada a decodificacion especulativa.

Sobre el entrenamiento del modelo base no se proporciona informacion en la documentacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta esta ficha es el proceso de cuantizacion: AutoRound 0.17 aplica redondeo RTN en modo model-free con `--scheme W4A16`, ignorando explicitamente las capas `mtp`, `self_attn`, `linear_attn`, `shared_expert`, `mlp.gate`, `shared_expert_gate`, `hyper_connection`, las proyecciones y normas de PLE, `visual`, `embed_tokens` y `lm_head`. La tabla PLE se fija a 16 bits mediante una entrada en `layer_config`, y es necesario exportar `AR_MODEL_FREE_QUANTIZE_NGRAM_EMBEDDING=1` para que AutoRound considere dicha tabla. El resultado conserva metadatos (`quant_method: "auto-round"`, `extra_config`) que marcan la PLE como 16-bit.

## Capacidades

- Generacion de texto y razonamiento en language model only, con modo thinking desactivable (las evaluaciones se hicieron con thinking off).
- Procesamiento multimodal image-text-to-text gracias a la torre de vision conservada en BF16.
- Razonamiento matematico y resolucion de problemas tipo GSM8K (la variante con PLE en int4 alcanza 91,36 en GSM8K strict 5-shot).
- Comprension lectora y conocimiento general (PIQA, HellaSwag, MMLU).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capa MTP presente en BF16, aunque la model card indica que la decodificacion especulativa no fue validada en esta exportacion.

## Casos de uso

- Servicio de inferencia multimodal en una sola GPU H200 de 141 GB: el checkpoint de 62 GiB en dispositivo deja espacio para cache KV con `max-model-len 4096`, lo que permite desplegar un endpoint image-text-to-text sin recurrir a tensor parallelism.
- Asistente de documentacion tecnica con imagenes: al conservar la torre de vision en BF16, puede responder preguntas sobre capturas, diagramas o tablas incluidas en manuales, manteniendo la calidad del encoder visual intacta frente a la cuantizacion.
- Evaluacion comparativa de recetas de cuantizacion: sirve como referencia reproducible (PIQA 79,87, HellaSwag 64,81, MMLU 81,15) para medir el impacto de cuantizar solo expertos frente a cuantizar tambien la tabla PLE.
- Razonamiento sobre conocimiento general en entornos con VRAM limitada: la recuperacion del 98,99% en MMLU respecto a BF16 lo hace adecuado para tareas de clasificacion y QA donde no se dispone de 113 GB de memoria.
- Prototipado de pipelines de vision-lenguaje en investigacion: el formato safetensors con metadatos AutoRound permite cargarlo con transformers y vLLM 0.34 (con el parche de compatibilidad) para experimentos academicos.
- Despliegue en infraestructura Intel con Neural Compressor y AutoRound: encaja en flujos de optimizacion ya existentes en el ecosistema Intel para servir modelos MoE en produccion.
- Base para ajuste fino o destilado sobre un modelo cuantizado: util cuando se quiere partir de un checkpoint ligero y mantener la tabla PLE y el router en precision completa.

## Benchmarks y rendimiento

Evaluacion con lm-evaluation-harness 0.4.13 sobre vLLM 0.34, una H200 de 141 GB, TP=1, `language_model_only=true`, `max_model_len=4096`, thinking off, datasets completos, seed 42. Baseline BF16 medido con los mismos ajustes.

| Benchmark | BF16 | Este modelo (expertos W4A16, PLE BF16) | Recuperacion |
|---|---:|---:|---:|
| PIQA (acc) | 80,25 | 79,87 | 99,53% |
| HellaSwag (acc) | 65,26 | 64,81 | 99,31% |
| MMLU (acc) | 81,98 | 81,15 | 98,99% |
| GSM8K (strict, 5-shot) | 93,18 | No medido para esta variante | — |

Como referencia, la misma receta con la tabla PLE tambien en int4 obtiene PIQA 80,52, HellaSwag 64,96, MMLU 80,97 y GSM8K 91,36, es decir, cuantizar la PLE cuesta poco en MMLU pero aproximadamente 1,8 puntos en GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 62 GiB en dispositivo para los pesos cuantizados (65,96 GB de checkpoint), mas cache KV; la model card indica que con KV cache no cabe en una tarjeta de 141 GB compartida con otras cargas.
- GPU recomendadas: H200 141 GB validada (TP=1); no se ha validado para TP > 1.
- GPU de consumo: no disponible; por tamano (62 GiB) no cabe en RTX 4090 (24 GB) ni en GPUs consumer habituales sin offloading o cuantizacion adicional.
- Opciones de despliegue: vLLM 0.34 con el parche local `patches/evaluate/vllm_qwen4_moe_mxfp8_ple.patch` (alias Qwen4Moe a Qwen4Exp y pad de hiper-conexion); requiere `--moe-backend marlin`, `--language-model-only` y `--dtype bfloat16`; para arranque estable se recomienda `--enforce-eager` y `--no-enable-prefix-caching`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Solo se ha validado PLE residente en dispositivo (`pinned=False`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (28,92B en safetensors) | No disponible | BF16 (113,65 GB) | Apache 2.0 | Hugging Face |
| intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound | 28,92B | No disponible | W4A16 expertos + PLE BF16 (65,96 GB) | Apache 2.0 | Hugging Face |
| Misma receta con PLE int4 | 28,92B | No disponible | W4A16 expertos + PLE int4 | Apache 2.0 | Referenciada en la model card, sin repositorio publico indicado |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo puede generar contenido factualmente incorrecto; no debe usarse como fuente de verdad.
- Riesgo de salidas sesgadas u ofensivas heredado del modelo base y de sus datasets de ajuste; se recomienda realizar pruebas de seguridad antes de desplegar.
- La decodificacion especulativa via MTP no esta soportada por esta exportacion: la capa se conserva en BF16 pero no fue validada.
- No validado para TP > 1 con esta exportacion.
- Solo se ha validado PLE residente en dispositivo (`pinned=False`).
- vLLM 0.34 no registra `Qwen4MoeForConditionalGeneration` ni incluye el shim de padding de hiper-conexiones; sin el parche de compatibilidad el servicio falla al arrancar.
- La evaluacion GSM8K no se realizo para esta variante por falta de una GPU de 141 GB libre.
- La licencia Apache 2.0 no constituye asesoramiento legal; consultar antes de uso comercial.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas cubiertos por el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-BF16PLE-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound: https://arxiv.org/abs/2309.05516
