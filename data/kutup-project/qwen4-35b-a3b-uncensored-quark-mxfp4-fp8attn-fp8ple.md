# kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE

## Resumen

Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE es una cuantizacion hibrida del modelo Qwen4-35B-A3B, publicado por el usuario kutup-project sobre el derivado sin rechazos OpenUncensored/Qwen4-35B-A3B-Uncensored. Combina pesos MoE en OCP MXFP4 (grupos de 32 con escalas e8m0), proyecciones de atencion en FP8 E4M3 por canal con activaciones dinamicas por token, y embeddings PLE (Per-Layer N-gram Embeddings) en FP8 E4M3 con descarga a RAM de host. El resultado ocupa aproximadamente 44,4 GB en disco y unos 23,9 GB de VRAM para los pesos, pensado para servir contexto largo de forma rapida en GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700).

El modelo base tiene 40.654.219.923 parametros (segun metadatos del Hub) con arquitectura MoE de 40 capas y 256 expertos enrutados mas 1 compartido por capa, aunque solo 3B estan activos por token. Es relevante porque demuestra una receta de cuantizacion mixta que preserva en BF16 exacto las partes sensibles (gates GDN, indexador QSA, router MoE, torre de vision, lm_head, embeddings) mientras comprime agresivamente los expertos MoE y la atencion, habilitando despliegue en GPUs de consumo profesional con 64 GB de RAM de host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con 30 capas GatedDeltaNet y 10 capas Qwen Sparse Attention (QSA), mas torre de vision y modulo MTP |
| Parametros totales | 40.654.219.923 (segun metadatos del Hub) |
| Parametros activos | ~3B (denominacion A3B; dato exacto no disponible) |
| Longitud de contexto | No disponible (el script de ejemplo usa KV_MEM=15.500.000.000 y CHUNK=4096) |
| Tipos de cuantizacion | MoE en OCP MXFP4 (group_size=32, escala e8m0); atencion en FP8 E4M3 por canal; PLE en FP8 E4M3; resto en BF16 exacto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 44,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored (derivado de Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

La arquitectura es un MoE hibrido con 40 capas: 30 capas de GatedDeltaNet (atencion lineal recurrente) y 10 capas de Qwen Sparse Attention (QSA), con 256 expertos enrutados y 1 compartido por capa. Incluye una torre de vision (model.visual.*) para entrada image-text-to-text, un modulo MTP (multi-token prediction) y un mecanismo denominado HyperConnection mixers. El derivado OpenUncensored aplica una ablacion direccional de 78 tensores para eliminar el comportamiento de rechazo (refusal-removed).

La cuantizacion de kutup-project mantiene en BF16 exacto los componentes criticos: gates de decaimiento y beta de GDN (in_proj_a, in_proj_b, conv1d), indexador QSA (index_qk_proj), mixers HyperConnection, router MoE y gates del experto compartido, torre de vision, mtp.*, lm_head y embed_tokens. Los expertos MoE se cuantizan a MXFP4 con pesos estaticos y activaciones dinamicas; las 130 proyecciones GDN+QSA usan FP8 E4M3 por canal con escalas de peso FP32 y activaciones FP8 dinamicas por token; las 10 capas QSA anaden escalas escalares calibradas output_scale para k_proj y v_proj. Los PLE (128 shards) se almacenan en FP8 E4M3 con una unica escala global FP32 y se descargan a RAM de host fijada (~19 GiB por worker mediante Qwen4ExpPLEFp8EmbeddingMethod). No se detallan datos de entrenamiento ni procesos de RLHF/DPO adicionales en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de ~40,6B parametros con ~3B activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16 exacto.
- Atencion de contexto largo mediante KV_MEM configurable (ejemplo con 15,5 GB de memoria KV) y arquitectura hibrida GDN+QSA.
- Modo "uncensored": el derivado base elimina el comportamiento de rechazo mediante ablacion direccional de 78 tensores.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modulo MTP sugiere decodificacion especulativa.
- Prediccion multi-token (MTP) para acelerar la generacion.

## Casos de uso

- Servicio de inferencia de contexto largo en GPUs AMD RDNA4: el modelo esta optimizado para Radeon AI PRO R9700 con el servidor kutup-inference; se usa con TP=2 y KV_MEM de 15,5 GB para servir conversaciones con ventanas de contexto extensas.
- Asistentes multimodales en local: la torre de vision en BF16 permite procesar imagenes junto con texto en entornos sin acceso a la nube, con un footprint de ~23,9 GB de VRAM mas ~19 GiB de RAM de host.
- Investigacion sobre cuantizacion mixta: sirve como referencia reproducible de receta MXFP4 + FP8 por canal + FP8 PLE, con variantes comparables (BF16PLE, MXFP4 exacto) para estudiar el impacto en fidelidad.
- Evaluacion de modelos sin rechazos: util para estudiar comportamiento de modelos abliterated en tareas de red teaming y analisis de sesgos, con la advertencia de anadir capas de moderacion en produccion.
- Despliegue en estaciones con 64 GB de RAM de host: la variante FP8PLE reduce el tamano en disco a 44,4 GB frente a 64,9 GB de la variante BF16PLE, encajando en maquinas con menos memoria.
- Generacion de codigo y tareas tecnicas: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo y razonamiento; la cuantizacion preserva lm_head, embeddings y router en BF16 para mantener fidelidad en estas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~23,9 GB (segun la tabla de variantes de la model card).
- RAM de host: ~19 GiB fijada por worker para los PLE en FP8, con 44,4 GB de disco.
- GPU objetivo: AMD RDNA4 gfx1201, 1x o 2x Radeon AI PRO R9700; el script de ejemplo usa TP=2.
- GPU NVIDIA: no se mencionan; la cuantizacion MXFP4 y FP8 esta orientada a RDNA4 y al servidor kutup-inference.
- Cabe en GPU de consumo: no disponible; el modelo esta disenado para GPUs profesionales Radeon AI PRO R9700.
- Opciones de despliegue: kutup-project/kutup-inference (serve.sh con variables MODEL, KV_MEM y CHUNK); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | VRAM pesos | Disco | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE (este) | ~40,6B totales / ~3B activos | No disponible | MXFP4 + FP8 atencion + FP8 PLE | ~23,9 GB | 44,4 GB | Apache 2.0 |
| Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE | ~40,6B totales / ~3B activos | No disponible | MXFP4 + FP8 atencion + BF16 PLE | ~23,9 GB | 64,9 GB | Apache 2.0 |
| Qwen4-35B-A3B-Uncensored-Quark-MXFP4 | ~40,6B totales / ~3B activos | No disponible | MXFP4 + BF16 atencion + BF16 PLE | ~25,1 GB | 66,2 GB | Apache 2.0 |

Las tres variantes comparten arquitectura y modelo base; difieren en el nivel de cuantizacion de atencion y PLE, con un compromiso entre fidelidad y tamano en disco/RAM.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): el comportamiento de rechazo se ha eliminado mediante ablacion direccional de 78 tensores, por lo que puede generar contenido inapropiado; la model card recomienda anadir capas de moderacion y seguridad en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para esta cuantizacion concreta.
- La cuantizacion MXFP4 en expertos MoE y FP8 en atencion puede degradar la precision respecto al modelo en BF16; la variante BF16PLE esta pensada para maxima fidelidad.
- Requiere hardware AMD RDNA4 (gfx1201) y el servidor kutup-inference; no se documenta compatibilidad con ecosistemas NVIDIA (vLLM, TGI, llama.cpp).
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto no disponible; el ejemplo usa 15,5 GB de KV, lo que implica requisitos de VRAM adicionales no cuantificados.
- Licencia Apache 2.0 heredada del modelo base, con los terminos de seguridad y descargo de OpenUncensored/Qwen4-35B-A3B-Uncensored.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE
- Modelo base sin rechazos: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante BF16PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE
- Variante MXFP4 exacta: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4
- Servidor de inferencia: https://github.com/kutup-project/kutup-inference
