# IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4 es una cuantizacion en NVFP4 (formato de 4 bits con escalado jerarquico) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por IteraCompute. Se trata de un VLM (vision-language model) de 29,6 mil millones de parametros con una ventana de contexto declarada de mas de 1 millon de tokens y un codificador visual ViT-G/14 de aproximadamente 1,8 mil millones de parametros. La cuantizacion reduce el peso del artefacto de 55,46 GiB en BF16 a 21,77 GiB, lo que permite ejecutarlo en una unica GPU de 24 GB (RTX 4090, RTX 3090, L4) o de 32 GB (RTX 5090).

El interes practico de esta ficha radica en que demuestra una cuantizacion selectiva: las 416 matrices lineales del decodificador se comprimen a NVFP4 (W4A16), mientras que el codificador visual, los adaptadores de vision, los embeddings de vocabulario (202.048 tokens), el `lm_head` y todas las LayerNorms y QK-norms se mantienen en BF16 nativo. El modelo esta liberado bajo licencia Apache 2.0 y soporta ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal (decodificador de 52 capas con atencion SWA local + global, mas codificador visual ViT-G/14) |
| Parametros totales | 29,6B (modelo base); el recuento de parametros del repo no esta verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (declarado); ejemplo de despliegue con `--max-model-len 131072` |
| Tipos de cuantizacion | NVFP4 W4A16 (`compressed-tensors`, `nvfp4-pack-quantized`); existe edicion MXFP4 separada |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 23,38 GB en disco) |

## Arquitectura y entrenamiento

El modelo base `MuseGlimmerForConditionalGeneration` (`muse_glimmer`) combina un codificador visual ViT-G/14 de ~1,8B parametros (50 capas, ancho 1536, `fc1=8960`) con un decodificador hibrido de 52 capas (`hidden_size=6656`, `intermediate_size=19968`, 32 cabezas Q y 2 cabezas KV). El decodificador repite un esquema `[Local 2048 SWA, Local, Local, Global]`, incorpora una puerta de atencion (`self_attn.gate_proj`) y aplica `final_logit_softcapping=20.0`. El vocabulario es de 202.048 tokens.

La cuantizacion de IteraCompute afecta a 416 matrices densas del decodificador (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `self_attn.gate_proj`, `mlp.{gate,up,down}_proj`), con escalado de dos niveles: E2M1 con grupo 16, escala de bloque FP8 E4M3 y escala global FP32. Se preservan en BF16 8,59 GiB correspondientes al `vision_tower`, `vision_adapter` (`fc1`/`fc2`), `vision_projection`, `embed_tokens`, `lm_head`, QK-norms y LayerNorms. La reconstruccion de pesos medida da un SQNR medio de 20,486 dB (minimo 20,43 dB, RMSE equivalente 9,46%) sobre 2.268 tensores de salida, verificado con auditoria SHA256 y sin NaN/Inf. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento y comprension visual mediante el codificador ViT-G/14 y los adaptadores de proyeccion.
- Soporte de contexto largo (mas de 1M de tokens declarados) gracias al esquema hibrido de atencion local y global.
- Capacidades multilingues limitadas a ingles y chino.
- Conversacion multi-turno (`conversational`).
- Compatibilidad con endpoints y despliegue en vLLM mediante `compressed-tensors`.
- No se menciona soporte de tool calling, function calling, modo thinking, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar informes, PDFs escaneados o capturas junto con texto de hasta 1M de tokens, lo que permite resumir o extraer datos de documentos muy largos en una sola pasada.
- Atencion al cliente con soporte visual: gestion de conversaciones multi-turno donde el usuario envia capturas o fotos de productos, con respuestas en ingles o chino.
- Descripcion y etiquetado de imagenes a escala: generacion automatica de captions y metadatos para catalogos o bases de datos de imagenes, aprovechando el codificador visual en BF16 para preservar calidad.
- Asistencia en accesibilidad: conversion de imagenes o graficos en descripciones textuales detalladas para usuarios con discapacidad visual.
- Analisis de graficos y tablas en entornos de investigacion: interpretacion de figuras cientificas y extraccion de valores en contexto largo, util para revision de literatura.
- Despliegue en infraestructura limitada: al caber en una RTX 4090 de 24 GB, es adecuado para prototipos y laboratorios con GPU consumer donde un VLM de 30B en BF16 no cabria.
- Moderacion o analisis de contenido sin filtros: al tratarse de una variante "uncensored", puede emplearse en tareas de investigacion sobre contenido sensible, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del autor declara una entrada sin resultados (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: 21,77 GiB de pesos en NVFP4 (23,38 GB en disco); con overhead de activaciones y KV cache, encaja en 24 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o L4 (24 GB); RTX 5090 o Blackwell (32 GB) para mayor margen.
- No cabe en GPUs consumer de 16 GB o menos con esta cuantizacion.
- Opciones de despliegue: vLLM (>=0.8.5) con `compressed-tensors`, kernels Marlin en Ampere/Ada/Hopper/Blackwell; Transformers (>=4.51.0). No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 29,6B | 1M+ | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (BF16) | 29,6B | 1M+ | BF16 | Apache 2.0 | Hugging Face |
| IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-MXFP4 | 29,6B | 1M+ | MXFP4 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de seguridad del modelo base; puede generar contenido inapropiado y requiere supervision en produccion.
- Riesgo de alucinacion inherente a los VLM, especialmente en descripcion de imagenes y contexto muy largo.
- Soporte linguistico limitado a ingles y chino; no se garantiza calidad en castellano.
- La cuantizacion NVFP4 introduce perdida de fidelidad (SQNR medio 20,486 dB, RMSE 9,46%); puede degradar tareas sensibles a precision numerica.
- Requiere hardware con soporte de kernels Marlin (Ampere o posterior); no funciona en GPUs mas antiguas.
- El recuento de parametros del repo no esta verificado; no debe inferirse VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede implicar responsabilidades legales segun la jurisdiccion.
- El modelo tiene muy pocas descargas (9) y ningun like, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Edicion MXFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-Uncensored-MXFP4
- Coleccion NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Sitio de IteraCompute: https://iteracompute.com/models/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/35_colab_muse_glimmer_1_5_30b_uncensored_nvfp4_mxfp4.ipynb
