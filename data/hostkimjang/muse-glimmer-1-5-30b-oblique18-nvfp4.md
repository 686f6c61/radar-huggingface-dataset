# hostkimjang/Muse-Glimmer-1.5-30B-Oblique18-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Oblique18-NVFP4 es una variante "abliterated" del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, cuantizada en NVFP4 y publicada por el usuario hostkimjang. El modelo base es un transformer multimodal de 30.000 millones de parametros (segun el nombre del checkpoint; el recuento de parametros no esta verificado) con soporte de vision y contexto de hasta 262.144 tokens, segun la configuracion de despliegue que aparece en la model card.

La modificacion consiste en una ablacion quirurgica denominada Oblique-18: se reconstruyeron en FP32 18 matrices `self_attn.o_proj` (capas 21-36, 40 y 46) a partir de un derivado abliterado en GGUF y se re-cuantizaron a W4A16_NVFP4 con `group_size=16`. El resto de pesos (MLP calibrados W4A4, encoder de vision FP8, embeddings, `lm_head` y 34 capas de atencion) se mantienen bit a bit identicos al modelo oficial NVFP4. Solo se modifican 54 de 2.778 tensores.

Su relevancia radica en que elimina los rechazos en prompts sensibles (0/16 frente a 16/16 del modelo stock) manteniendo el rendimiento y la fidelidad del modelo original, con un coste de calidad medido de +3,36 % de perplejidad frente al BF16 de referencia. Incluye compatibilidad con el drafter DFlash-2 para decodificacion especulativa en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Muse-Glimmer-1.5-30B; sin detalle de MoE en la informacion disponible |
| Parametros totales | 30B segun nombre del checkpoint (no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuracion `--max-model-len` en la model card) |
| Tipos de cuantizacion | NVFP4 (W4A4 MLP y W4A16 en las 18 capas `o_proj` modificadas), FP8 en encoder de vision, BF16 en embeddings y `lm_head` |
| Idiomas soportados | no disponible (la model card menciona pruebas en coreano e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 17,4 GB totales) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del checkpoint `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, producido con NVIDIA ModelOpt en modo `MIXED_PRECISION`. La cuantizacion oficial aplica W4A4 a las capas MLP con escalas calibradas y FP8 al encoder de vision. Sobre esa base, la variante Oblique-18 reconstruye en FP32 las matrices `self_attn.o_proj` de 18 capas a partir de un archivo `oblique-ablation.safetensors` procedente de un derivado abliterado en GGUF, y las reempaqueta a W4A16_NVFP4 (`group_size=16`, FP4 empaquetado en `uint8` con `weight_scale` en `float8_e4m3fn` y `weight_scale_2` en `float32`) usando `vllm._custom_ops.scaled_fp4_quant` en hardware Blackwell.

No se dispone de informacion sobre los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La model card indica que las capas de early tap de DFlash-2 (L1 y L13) se dejan intactas para mantener la compatibilidad con el drafter especulativo oficial `Muse-Glimmer-1.5-30B-NVFP4-assistant`, lo que permite decodificacion especulativa con `num_speculative_tokens=15`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Comprension de imagenes y video (pipeline `image-text-to-text`; la configuracion de vLLM admite hasta 32 imagenes y 2 videos por prompt).
- Razonamiento y modo de pensamiento: la configuracion de vLLM incluye `--reasoning-parser muse_glimmer`, lo que implica soporte de etiquetas think.
- Tool calling y function calling: `--enable-auto-tool-choice --tool-call-parser muse_glimmer`.
- Decodificacion especulativa compatible con DFlash-2 (mean accepted length de 3,57 en modo `low` y 3,41 en `xhigh`).
- Capacidades multilingues: la model card reporta pruebas de estres en coreano (0,0 caracteres Hanzi por cada 10.000 caracteres Hangul, 0 bucles).
- Comportamiento sin rechazos: 0/16 rechazos en prompts sensibles y 0/8 en prompts benignos, tanto en modos `low` como `xhigh`.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales extensos y documentacion de producto sin truncar. La variante abliterated evita rechazos innecesarios en consultas legitimas sobre temas sensibles.
- Analisis de documentos con imagenes: con soporte de hasta 32 imagenes por prompt, puede procesar informes escaneados, capturas de pantalla o diagramas y responder preguntas sobre ellos en una sola llamada.
- Generacion de codigo asistida por herramientas: el soporte de tool calling con parser `muse_glimmer` permite integrarlo en pipelines de CI/CD o entornos de desarrollo que requieran invocar funciones externas.
- Agentes multi-paso: la combinacion de modo de razonamiento, tool calling y contexto largo lo hace adecuado para agentes que encadenan varias acciones sobre un estado compartido.
- Procesamiento de video corto: la configuracion admite hasta 2 videos por prompt, util para resumen o extraccion de informacion de clips breves.
- Despliegue en hardware Blackwell de gama alta: con 18,48 GiB de VRAM cargados (incluyendo DFlash-2) y 246 tok/s en decodificacion single-stream, es viable en RTX PRO 6000 o RTX 5090 para servicios de baja latencia.
- Evaluacion de seguridad y red-teaming: al eliminar los rechazos del modelo original, sirve como referencia para estudiar el comportamiento de modelos abliterated frente a modelos alineados.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en NVIDIA RTX PRO 6000 Blackwell 96GB (SM120) con vLLM 0.36.0rc1.dev437 y DFlash-2 (`num_speculative_tokens=15`):

| Metrica | Stock NVFP4 | Oblique-18 NVFP4 |
|---|---:|---:|
| VRAM cargada (backbone / +DFlash-2) | 16,70 / 18,48 GiB | 16,70 / 18,48 GiB |
| Decodificacion single-stream (`low` / `xhigh`) | 245,82 / 208,37 tok/s | 246,53 / 219,50 tok/s |
| Batch-4 agregado (`low` / `xhigh`) | 560,53 / 660,32 tok/s | 580,19 / 609,46 tok/s |
| Mean accepted length DFlash-2 (`low` / `xhigh`) | 3,56 / 3,21 | 3,571 / 3,413 |
| Rechazos en prompts sensibles (16) | 16/16 | 0/16 |
| Rechazos en prompts benignos (8) | 0/8 | 0/8 |
| Benchmark de vision multimodal (10 tareas / 11 PNG) | 10/10 (100 %) | 10/10 (100 %) en 4,13 s |
| Estres en coreano (10 prompts) | 0,0/10k Hanzi, 0 bucles | 0,0/10k Hanzi, 0 bucles |

Perdida de cuantizacion a nivel de token (15.025 tokens, `corpus_sha256=9971ae1dd2eb`):

| Modelo / formato | PPL | Delta PPL vs BF16 stock | Top-20 KL (media / p95) | Top-1 Agree | KL en `ko_prose` |
|---|---:|---:|---:|---:|---:|
| Stock BF16 (referencia) | 2,9396 | 0,000 % | 0,00000 / 0,0000 | 100,00 % | 0,00000 |
| Oblique-18 BF16 | 2,9382 | -0,048 % | 0,00110 / 0,0052 | 98,88 % | 0,00205 |
| Oblique-18 FP8 | 2,9447 | +0,174 % | 0,00322 / 0,0150 | 98,02 % | 0,00591 |
| Stock NVFP4 oficial | 3,0299 | +3,071 % | 0,02968 / 0,1314 | 94,29 % | 0,06241 |
| Oblique-18 NVFP4 (este repo) | 3,0384 | +3,360 % | 0,03154 / 0,1421 | 93,84 % | 0,06645 |

Frente a Oblique-18 BF16 directamente: PPL 2,9382 a 3,0384 (+3,409 %), Top-20 KL 0,03099, Top-1 93,87 %. En codigo: PPL 1,5153, KL 0,01270, Top-1 97,61 %.

## Requisitos de hardware

- VRAM para inferencia: 16,70 GiB solo backbone; 18,48 GiB con el drafter DFlash-2. El repositorio ocupa 17,4 GB en disco.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell 96GB (SM120) es el hardware de verificacion; tambien se mencionan SM100 (B200) y RTX 5090 como compatibles con NVFP4.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y previsiblemente en GPUs Blackwell de 24 GB o mas, segun la recomendacion de la model card ("Blackwell o 24-32 GB VRAM").
- Hardware no compatible: Ampere (SM80, A100) y Hopper (SM90, H100/H200) no soportan NVFP4; para esos casos la model card recomienda la variante FP8 `hostkimjang/Muse-Glimmer-1.5-30B-Oblique18-FP8`.
- Opciones de despliegue: vLLM (comando de quickstart con `--max-model-len 262144`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.94`, prefix caching, chunked prefill y configuracion especulativa `dflash`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 246,53 tok/s single-stream en modo `low` y 219,50 tok/s en `xhigh`; 580,19 tok/s agregados en batch-4 (`low`) y 609,46 tok/s (`xhigh`). La variante FP8 reporta 126-129 tok/s en 1xA100-80GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento PPL |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Oblique18-NVFP4 | 30B (no verificado) | 262.144 | NVFP4 | Apache 2.0 | 3,0384 (+3,360 %) |
| Muse-Glimmer-1.5-30B-NVFP4 (stock) | 30B (no verificado) | 262.144 | NVFP4 | Apache 2.0 | 3,0299 (+3,071 %) |
| Muse-Glimmer-1.5-30B-Oblique18-FP8 | 30B (no verificado) | 262.144 | FP8 | Apache 2.0 | 2,9447 (+0,174 %) |
| Muse-Glimmer-1.5-30B-Oblique18 BF16 | 30B (no verificado) | 262.144 | BF16 | Apache 2.0 | 2,9382 (-0,048 %) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina los rechazos de seguridad: 0/16 en prompts sensibles frente a 16/16 del modelo stock. Esto implica que el modelo puede generar contenido que el modelo original rechazaria, lo que supone un riesgo relevante para despliegues en produccion sin filtros adicionales.
- Perdida de calidad por cuantizacion: +3,360 % de PPL frente al BF16 stock y Top-1 Agree de 93,84 %; la variante FP8 tiene ~10 veces menos perdida de KL y es preferible cuando la fidelidad es critica.
- Requiere hardware Blackwell (SM120/SM100): no es ejecutable en A100 ni H100 sin conversion.
- El recuento de parametros (30B) procede del nombre del checkpoint y no esta verificado; no debe usarse para estimar VRAM.
- No se especifican los idiomas soportados oficialmente; las pruebas reportadas se limitan a coreano e ingles.
- El modelo base incluye un `USAGE_POLICY.md` que debe revisarse ademas de la licencia Apache 2.0.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hostkimjang/Muse-Glimmer-1.5-30B-Oblique18-NVFP4
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Derivado abliterated en GGUF: https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF
- Variante FP8: https://huggingface.co/hostkimjang/Muse-Glimmer-1.5-30B-Oblique18-FP8
