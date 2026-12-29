# DAGroup-PKU/RBA-MAGI-2-NVFP4

## Resumen

RBA-MAGI-2-NVFP4 es un checkpoint pre-cuantizado en NVFP4 del modelo de generacion conjunta de audio y video sand-ai/MAGI-2, publicado por DAGroup-PKU. Se trata de un transformer de 40 capas y 482.000 millones de parametros con arquitectura MoE (mezcla de expertos) destinado a text-to-video y generacion audiovisual conjunta. El checkpoint reduce el peso de 898,81 GiB en BF16 a 277,81 GiB (compresion de 3,24x), lo que permite inferencia sin offload en configuraciones de 8 GPU y tambien en una unica tarjeta de 96 GB en GPUs NVIDIA Blackwell (B300 SM100/SM103 y RTX PRO 6000 SM120).

La cuantizacion afecta unicamente a los expertos enrutados de las capas 2 a 37, mientras que los 784 tensores de alta sensibilidad (routers, atencion GQA con attention sinks, expertos compartidos, normas, embeddings, capas multimodales de frontera y conexiones residuales HyperConnection) se mantienen en BF16/FP32 exactos. El modelo requiere el motor de inferencia open source AI4AI-for-Anything/RBA-fast-magi-2 con backend especifico para SM100/SM103 o SM120.

Es relevante ahora porque la generacion audiovisual de muy gran escala era inviable en hardware consumer; la combinacion de cuantizacion FP4 nativa de tensor cores Blackwell y kernels especializados abre la posibilidad de ejecutar un modelo de 482B parametros en una sola RTX PRO 6000 de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Magi2Transformer), 40 capas, GQA 64:8 con attention sinks, expertos compartidos y HyperConnection mHC de 4 flujos |
| Parametros totales | 482.000 millones (segun el autor) |
| Parametros activos | no disponible (routing discreto Top-8 sobre 256 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escalas float8_e4m3fn por bloque de 16); tensores sensibles en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a la LICENSE y NOTICE del modelo base sand-ai/MAGI-2) |
| Formato de pesos | safetensors (37 shards, 277,81 GiB) |

## Arquitectura y entrenamiento

El modelo base MAGI-2 es un transformer de 40 capas orientado a generacion conjunta de audio y video, con modulos de atencion con GQA de 64 cabezas y 8 grupos de clave-valor, attention sinks, un bloque MoELayer con expertos compartidos y enrutamiento discreto Top-8 sobre 256 expertos por capa, y una conexion residual multistream HyperConnection (mHC) de 4 flujos. Las capas multimodales de frontera se situan en los indices 0, 1, 38 y 39.

En este checkpoint, las capas 2 a 37 contienen expertos enrutados MultiHeadMoE con matrices W_gate_up y W_down cuantizadas en NVFP4. La descompresion sigue la formula `w_hat = q * (float32(s) / 1024.0)`, con codigos E2M1 en `q` y escalas float8_e4m3fn por bloque de 16 elementos K en layout CuTe swizzled (32x4x4). Los kernels de la cuantizacion reproducen la equivalencia numerica de los tensor cores nativos Blackwell. No se dispone de informacion sobre el dataset de entrenamiento (tokens, composicion, uso de RLHF/DPO) del modelo base.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video).
- Generacion conjunta de audio y video (audio-video-generation).
- Control por multiples pasos de Euler (16 pasos mencionados en la descripcion de los modulos MoE).
- Capacidades multimodales de frontera preservadas gracias a las capas mm_layers en BF16/FP32.
- Codificador de texto externo: Qwen3.5-27B (cargado desde sand-ai/MAGI-2, no incluido en el checkpoint).
- Decodificadores VAE (turbo_vae, ear_vae, vae) cargados desde sand-ai/MAGI-2.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado de generacion audiovisual conjunta en laboratorios: ejecutar MAGI-2 en una unica RTX PRO 6000 de 96 GB (modo `in_memory` o `nvme_64g`) para evaluar calidad de video y audio sin necesidad de un cluster de gran escala.
- Servicio de generacion de video en produccion con 8x RTX PRO 6000: desplegar con `--kernel-backend pro6000` y particionado EP (8 particiones de 2 cabezas con 512 expertos cada una en cada shard de capa) para throughput alto sin offload.
- Investigacion sobre cuantizacion FP4 de modelos de difusion/transformers masivos: el checkpoint y los script de des-cuantizacion permiten auditar la fidelidad de NVFP4 frente a BF16 por capa (coseno > 0.9965, SNR > 21,6 dB en las capas 02, 19 y 37).
- Pipelines de video con sincronizacion labial: MAGI-2 genera audio y video conjuntamente, lo que elimina la desincronizacion tipica de pipelines separados de video y audio.
- Generacion de contenido creativo y storyboards: generar clips con audio iterando 16 pasos de Euler y variando el prompt textual a traves del codificador Qwen3.5-27B.
- Benchmarking de kernels NVFP4 en Blackwell: usar el checkpoint junto a RBA-fast-magi-2 para comparar rendimiento entre B300 SM100/SM103 y RTX PRO 6000 SM120 con los dos backends disponibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FVD, etc.) en la informacion disponible. El unico dato de rendimiento numerico es la fidelidad de reconstruccion de pesos de los expertos cuantizados frente al BF16 original:

| Capa | Tensor | Similitud coseno | Error L2 relativo | SNR | Auditoria bit-exact |
|---|---|---:|---:|---:|---|
| Capa 02 | W_gate_up / W_down | > 0,9965 | ~0,082 | > 21,6 dB | PASS |
| Capa 19 | W_gate_up / W_down | > 0,9965 | ~0,082 | > 21,6 dB | PASS |
| Capa 37 | W_gate_up / W_down | 0,996603 | 0,082359 | 21,686 dB | PASS |

## Requisitos de hardware

- VRAM: 277,81 GiB de pesos en 37 shards safetensors; requiere NVIDIA Blackwell (B300 SM100/SM103 o RTX PRO 6000 SM120).
- Configuracion recomendada: 8x RTX PRO 6000 con backend `pro6000`, inferencia sin offload.
- Configuracion de una tarjeta: 1x RTX PRO 6000 de 96 GB con `--dram-mode in_memory` (memoria de sistema como extension) o `--dram-mode nvme_64g` (64 GB DRAM + NVMe).
- B300: soporte nativo con `--kernel-backend b300`.
- No cabe en GPUs consumer (RTX 4090, 5090, etc.); el requisito minimo de arquitectura SM120/SM100/SM103 excluye tarjetas Ampere y Ada.
- Motor de inferencia: AI4AI-for-Anything/RBA-fast-magi-2 (unico motor documentado para este checkpoint). No se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Codificador de texto Qwen3.5-27B y VAE decoders cargados aparte desde sand-ai/MAGI-2 (requieren VRAM adicional no incluida en las cifras anteriores).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y cuantizacion | Licencia | Disponibilidad | Contexto |
|---|---|---|---|---|---|
| RBA-MAGI-2-NVFP4 (este) | 482B | safetensors NVFP4 (277,81 GiB) | no disponible (base sand-ai/MAGI-2) | HF (DAGroup-PKU) + motor RBA-fast-magi-2 | no disponible |
| sand-ai/MAGI-2 | 482B | safetensors BF16 (898,81 GiB) | LICENSE/NOTICE en el repo base | HF (sand-ai) | no disponible |
| Otros modelos de generacion audiovisual conjunta de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce error de reconstruccion controlado (coseno ~0,9966, SNR 21,69 dB) en los expertos enrutados; puede afectar sutilmente a la fidelidad respecto al modelo BF16 original en generaciones de alto detalle.
- Requiere hardware Blackwell (SM100/SM103/SM120); no es ejecutable en GPUs anteriores.
- Requiere un motor de inferencia especifico (RBA-fast-magi-2) y codificador Qwen3.5-27B y decodificadores VAE cargados aparte desde el repositorio base.
- Licencia no explicita en la model card; el checkpoint hereda los terminos de la LICENSE y NOTICE del modelo base sand-ai/MAGI-2, por lo que las restricciones comerciales deben verificarse en ese repositorio.
- No se han publicado datos de benchmarks, contexto, idiomas ni de sesgos o alucinaciones.
- El recuento de parametros del autor no ha sido verificado (tag `los recuentos de parametros no estan verificados`).
- Repositorio con 0 descargas y 1 like en el momento de la ficha: ecosistema de usuarios muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/DAGroup-PKU/RBA-MAGI-2-NVFP4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Motor de inferencia: https://github.com/AI4AI-for-Anything/RBA-fast-magi-2
