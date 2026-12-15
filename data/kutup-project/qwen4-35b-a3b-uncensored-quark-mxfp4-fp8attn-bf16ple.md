# kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE

## Resumen

Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE es una cuantización híbrida del modelo Qwen4-35B-A3B en su variante "uncensored" (con los mecanismos de rechazo eliminados mediante ablación direccional sobre 78 tensores), publicada por kutup-project. Se trata de un modelo MoE multimodal (image-text-to-text) con 40.654.219.923 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 3.000 millones están activos por token según la nomenclatura A3B del modelo base.

La cuantización combina tres esquemas: expertos MoE en OCP MXFP4 (grupos de 32 con escalas e8m0), proyecciones de atención en FP8 E4M3 por canal con activaciones dinámicas por token, y embeddings PLE (Per-Layer N-gram Embeddings) mantenidos en BF16 exacto con 128 shards descargados a CPU. El objetivo declarado es servir contextos largos con baja latencia sobre AMD RDNA4 (gfx1201), en configuraciones de una o dos Radeon AI PRO R9700, usando el motor kutup-inference.

Es relevante porque ejemplifica una tendencia incipiente: cuantizaciones específicas para hardware AMD con formatos OCP MX y atención en FP8, manteniendo en BF16 los componentes sensibles a la precisión (router, gates, torre de visión, lm_head). El repositorio ocupa 64,9 GB en disco y requiere al menos 128 GB de RAM en host para la variante BF16PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas GatedDeltaNet + 10 capas Qwen Sparse Attention (QSA), con HyperConnection mixers y MTP |
| Parametros totales | 40.654.219.923 (metadatos del Hub) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; no disponible como dato explícito en la model card) |
| Longitud de contexto | no disponible (el script de ejemplo usa KV_MEM=15500000000 y CHUNK=4096, sin especificar la ventana máxima) |
| Tipos de cuantizacion | MXFP4 (expertos MoE, grupo 32, escalas e8m0), FP8 E4M3 por canal (atención), BF16 (PLE, router, gates, visión, lm_head, embed_tokens) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con 40 capas: 30 capas de GatedDeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention (QSA), lo que combina eficiencia en contexto largo con atención dispersa de alta capacidad. Cada capa MoE contiene 256 expertos enrutados más 1 experto compartido. La variante "uncensored" se obtiene mediante ablación direccional sobre 78 tensores del modelo original, eliminando los mecanismos de rechazo aprendidos durante el alineamiento.

La cuantización de kutup-project preserva en BF16 exacto los componentes críticos para la estabilidad: gates de decaimiento y beta de GDN (`in_proj_a`, `in_proj_b`, `conv1d`), el indexador de QSA (`index_qk_proj`), los mixers de HyperConnection, el router MoE y los gates del experto compartido, la torre de visión (`model.visual.*`), `mtp.*`, `lm_head` y `embed_tokens`. Los expertos MoE se cuantizan a MXFP4 con pesos estáticos y activaciones dinámicas; las 130 proyecciones de atención (GDN + QSA) pasan a FP8 E4M3 por canal con escalas FP32, más escalas escalares calibradas `self_attn.{k_proj,v_proj}.output_scale` para las 10 capas QSA. Los PLE (128 shards) se mantienen en BF16 con descarga a CPU (~41,0 GB de RAM de host) para evitar pérdida de precisión en los n-gram embeddings. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con arquitectura MoE híbrida.
- Procesamiento multimodal image-text-to-text (pipeline declarado en el Hub).
- Atención lineal (GatedDeltaNet) en 30 capas, orientada a contextos largos con coste subcuadrático.
- Atención dispersa (Qwen Sparse Attention) en 10 capas con indexador dedicado.
- Soporte de predicción multi-token (MTP) para decodificación especulativa.
- Capacidades de código, matemáticas y agentes: no verificadas explícitamente en la model card, pero heredadas del modelo base Qwen4-35B-A3B.
- Modelo "uncensored"/abliterated: sin los mecanismos de rechazo del alineamiento original.
- Soporte multilingüe: no disponible como dato explícito.

## Casos de uso

- Servicio de inferencia multimodal en hardware AMD RDNA4: el modelo está optimizado para una o dos Radeon AI PRO R9700 (gfx1201) con el motor kutup-inference, permitiendo desplegar un MoE de ~40B en ~23,9 GB de VRAM de pesos.
- Procesamiento de documentos largos con imágenes: la combinación de GatedDeltaNet y QSA reduce el coste de atención en contextos extensos, adecuada para análisis de informes con figuras o capturas.
- Generación de código asistida en local: el modelo base Qwen4-35B-A3B está orientado a tareas de código; la variante cuantizada mantiene BF16 en `lm_head`, `embed_tokens` y router, preservando la fidelidad de generación.
- Investigación sobre seguridad y alineamiento: al ser una variante abliterated, sirve para estudiar cómo la ablación direccional afecta al comportamiento del modelo y para evaluar mecanismos de moderación externos.
- Despliegue con presupuesto de VRAM ajustado: con ~23,9 GB de pesos en GPU y descarga de PLE a CPU, encaja en estaciones de trabajo con 128 GB de RAM de host y GPUs de 24-32 GB.
- Evaluación de cuantización MXFP4 en MoE: comparar la variante FP8Attn-BF16PLE frente a FP8Attn-FP8PLE y MXFP4 puro permite medir el impacto de cada esquema en calidad y velocidad.
- Inferencia con contexto largo y KV cache calibrada: las escalas FP8 calibradas en QSA permiten reducir el tamaño del KV cache, útil en tareas de resumen de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para pesos: ~23,9 GB (variante FP8Attn-BF16PLE y FP8Attn-FP8PLE); ~25,1 GB para la variante MXFP4 con atención y PLE en BF16 exacto.
- RAM de host: ~41,0 GB para los 128 shards PLE en BF16; el autor recomienda hosts con ≥128 GB de RAM.
- Disco: 64,9 GB (variante BF16PLE); 44,4 GB (FP8PLE); 66,2 GB (MXFP4 puro).
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, RDNA4), en configuración de 1 o 2 tarjetas con tensor parallelism (TP=2).
- GPU NVIDIA: no disponible; el modelo está calibrado para gfx1201 y el motor kutup-inference.
- Despliegue: kutup-inference (`serve.sh`) con variables `MODEL`, `KV_MEM` y `CHUNK`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE (este) | 40,65B totales / ~3B activos | no disponible | MXFP4 + FP8 + BF16 PLE | Apache 2.0 | Hugging Face, 64,9 GB |
| Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE | 40,65B totales / ~3B activos | no disponible | MXFP4 + FP8 + FP8 PLE | Apache 2.0 | Hugging Face, 44,4 GB |
| Qwen4-35B-A3B-Uncensored-Quark-MXFP4 | 40,65B totales / ~3B activos | no disponible | MXFP4 + BF16 exacto | Apache 2.0 | Hugging Face, 66,2 GB |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base sin cuantizar) | 40,65B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 40,65B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de los mecanismos de rechazo implica que puede generar contenido dañino o inapropiado; el autor recomienda añadir capas de moderación en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta cuantización; la cuantización MXFP4 de expertos puede degradar ligeramente tareas sensibles a precisión.
- Dependencia de hardware: calibrado para AMD gfx1201 (RDNA4); el rendimiento en NVIDIA u otras arquitecturas no está garantizado.
- Requisito de RAM elevado: la variante BF16PLE necesita ~41 GB de RAM de host solo para los PLE, más el resto del sistema; en máquinas con 64 GB conviene usar la variante FP8PLE.
- Contexto máximo no documentado: aunque el ejemplo usa KV_MEM de 15,5 GB, no se especifica la ventana de contexto soportada.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0 heredada, pero con términos de seguridad y descargo del modelo base OpenUncensored; revisar antes de uso comercial.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval u otros que permitan comparar calidad frente al modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-BF16PLE
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4-FP8Attn-FP8PLE
- Variante MXFP4 pura: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Uncensored-Quark-MXFP4
- Motor de inferencia: https://github.com/kutup-project/kutup-inference
