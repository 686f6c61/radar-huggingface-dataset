# dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP es una conversion a formato MLX para Apple Silicon del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, publicada por el usuario dsif2012. Se trata de un modelo MoE hibrido de 95.000 millones de parametros totales con 7.000 millones activos, disenado para inferencia en texto sobre hardware Apple (Mac con chip de la serie M). La conversion preserva los 512 expertos enrutados por capa en MXFP4 nativo sin perdida, cuantiza las proyecciones densas a MXFP8 y conserva la cabeza MTP nativa de profundidad 3 para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un MoE de gran escala en memoria unificada de Mac sin degradar la fidelidad de los pesos: los expertos ya venian en MXFP4 de origen, por lo que recuantizarlos a 6 bits anadiria unos 22 GiB sin ganancia de calidad. El resultado ocupa 51,9 GiB en disco (13 shards, 1.546 tensores) y esta pensado para Mac de 96 GB o superiores (128 GB ideal). Es relevante porque permite inferencia local de un modelo de 95B con decodificacion especulativa nativa en equipos de escritorio Apple, algo poco habitual en esta categoria de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas GDP (`num_householder=3`) + 8 capas DSA (`topk=2048`, NoPE, MQA 16:1), 3-stream Wide Residual, 4 FFN densas squared-ReLU, 30 capas Latent MoE |
| Parametros totales | 95B (aproximado, segun nombre del modelo) |
| Parametros activos | 7B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, group_size=32, 4 bits), MXFP8 (proyecciones densas/GDP/DSA/LM-head, group_size=32, 8 bits), BF16 (embeddings y routers MoE) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (licencia "other") |
| Formato de pesos | safetensors (MLX), 13 shards, 1.546 tensores |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido MoE con dos tipos de capas de atencion: 32 capas GDP (Gated Delta Product, con `num_householder=3`) y 8 capas DSA (Deep Sparse Attention, con `topk=2048`, sin positional encoding y MQA con ratio 16:1). Incluye un bloque de 3-stream Wide Residual, 4 FFN densas con activacion squared-ReLU y 30 capas Latent MoE con 512 expertos enrutados, top-10 y dimension latente de 768. La cabeza MTP (Multi-Token Prediction) nativa tiene profundidad 3 y contiene una capa DSA mas una Latent MoE de 512 expertos en MXFP4.

El proceso de conversion parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (58,98 GiB, 60.861 tensores). Los expertos enrutados se reempaquetan sin perdida desde OCP MXFP4 (`uint8` E2M1 + `uint8` UE8M0) a `QuantizedSwitchLinear` de MLX con `mode="mxfp4"`, `group_size=32` y `bits=4`, con diferencia maxima absoluta de 0,0 frente a la referencia FP32. Las proyecciones densas, GDP, DSA y LM-head se cuantizan con `mx.quantize(..., group_size=32, bits=8, mode='mxfp8')`. Los embeddings y los routers MoE se mantienen en BF16. Se omiten los tensores del codificador de vision (`vision_encoder.*`, `patch_merger.*`, `vision_language_adapter.*`, unos 3,11 GiB) para inferencia solo de texto. El tokenizador es el original `tekken.json` con la plantilla de chat de Mistral V15, verificado con coincidencia token a token frente a `mistral_common` V15.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo solo texto (el codificador de vision fue omitido en esta conversion).
- Razonamiento y generacion de codigo, segun las capacidades heredadas del modelo base de Mistral.
- Decodificacion especulativa nativa mediante la cabeza MTP de profundidad 3 conservada bajo `mtp.*`, compatible con `oMLX`; `mlx-lm` la ignora automaticamente en `sanitize()`.
- Atencion dispersa DSA con `topk=2048` y MQA 16:1, que reduce el crecimiento de la KV cache en contextos largos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de escritorio: ejecutar un MoE de 95B (7B activos) en un Mac Studio de 96 o 128 GB con `mlx-lm` o `oMLX`, aprovechando la memoria unificada y el limite de GPU cableada de macOS (~75% de la RAM).
- Generacion de texto de larga duracion con contexto extenso: la atencion DSA con `topk=2048` y MQA 16:1 mantiene un crecimiento de KV cache muy reducido, lo que permite sesiones largas sin agotar la memoria.
- Decodificacion especulativa en produccion local: con `oMLX` y MTP activado se puede acelerar el decode respecto al modo baseline de `mlx-lm`, util para asistentes interactivos.
- Prototipado de agentes y pipelines de razonamiento: al ser un MoE con solo 7B activos, el coste por token es bajo en relacion con el total de parametros, adecuado para iterar en local antes de desplegar.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece variantes MXFP4+MXFP8 (51,9 GiB) y MXFP4+BF16 (55,7 GiB), lo que permite medir el impacto de la cuantizacion de las proyecciones densas en calidad y velocidad.
- Investigacion sobre arquitecturas hibridas GDP+DSA: el checkpoint permite estudiar el comportamiento de capas Gated Delta Product y Deep Sparse Attention en un modelo de escala 95B.
- Reproduccion de conversaciones con plantilla Mistral V15: el tokenizador `tekken.json` y la plantilla de chat verificados frente a `mistral_common` facilitan la integracion en aplicaciones que ya usan el ecosistema Mistral.

## Benchmarks y rendimiento

Medidos en un Apple Mac Studio M5 Max con 128 GB de RAM ejecutando `Uncensored-MXFP4-MXFP8-MTP` (con otros servicios locales residentes durante las pruebas):

| Motor / modo | Contexto | Prefill | Decode | Memoria Metal pico |
|---|---|---:|---:|---:|
| `mlx-lm` (baseline, PR #2203) | Corto | 105,8 tok/s | 72,8 tok/s | 50,3 GiB (54,0 GB) |
| `oMLX` (PR #6564, `mtp_enabled=False`) | Corto | no disponible | 69,2 tok/s | 50,4 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 51,9 GiB en disco para la variante MXFP4+MXFP8; pico de memoria Metal medido de 50,3-50,4 GiB.
- Mac recomendado: 96 GB o superior; 128 GB ideal. Se asume el limite de GPU cableada por defecto de macOS (~75% de la RAM: 96 GB da ~72 GB y 128 GB da ~96 GB).
- Variante MXFP4+BF16: 55,7 GiB en disco, tambien para 96 GB+ (128 GB ideal).
- No cabe en GPUs consumer de 24 GB ni en Mac de 48 o 64 GB; para esos equipos el autor publica builds `oQ2e` (~36 GiB, 48/64 GB) y `oQ3e` (~47 GiB, 64 GB) con vision y MTP nativo.
- Opciones de despliegue: `mlx-lm` (requiere el PR ml-explore/mlx-lm#2203) y `oMLX` (requiere el PR jundot/omlx#6564, con decodificacion especulativa MTP nativa y rollback de estado GDP sin recomputo).
- Throughput medido: 72,8 tok/s de decode en `mlx-lm` y 69,2 tok/s en `oMLX` sin MTP; prefill de 105,8 tok/s en `mlx-lm` a contexto corto.
- Tiempo de conversion: ~92 s en un M5 Max mediante mmap en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP (este) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face, MLX | Solo texto, MTP nativo, 51,9 GiB |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face, MLX | Variante con densas en BF16, 55,7 GiB, techo de fidelidad sin perdida |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 95B / 7B activos | no disponible | mistral-5-ecosystem-open-weight | Hugging Face, oMLX | Build oficial con vision Pixtral y MTP, ~54 GiB, 96/128 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible | no disponible | Hugging Face | 58,98 GiB, 60.861 tensores, incluye codificador de vision |

## Limitaciones y advertencias

- El modelo es solo texto: se omitieron los tensores del codificador de vision, por lo que no admite entrada de imagenes.
- Requiere versiones especificas de las librerias: `mlx-lm` con el PR #2203 o `oMLX` con el PR #6564; sin ellas la arquitectura `nemochonk` no se carga.
- La licencia `mistral-5-ecosystem-open-weight` es una licencia "other" con condiciones propias; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de seguridad, sesgos o tasas de alucinacion.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- Los datos de rendimiento se midieron en un M5 Max de 128 GB con otros servicios residentes, por lo que las cifras pueden variar en otros equipos.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de 95B/7B procede del nombre del modelo y de la model card.
- La cabeza MTP solo se aprovecha en `oMLX`; en `mlx-lm` se ignora, por lo que no hay ganancia de decodificacion especulativa en ese motor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Uncensored MXFP4+MXFP8: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Variante Uncensored MXFP4+BF16: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Variante Preview MXFP4+BF16: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- Build oQ4e con vision y MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Build oQ3e con vision y MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Build oQ2e con vision y MTP: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Coleccion de 6 modelos: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de soporte en oMLX: https://github.com/jundot/omlx/pull/6564
- Repositorio oMLX: https://github.com/jundot/omlx
