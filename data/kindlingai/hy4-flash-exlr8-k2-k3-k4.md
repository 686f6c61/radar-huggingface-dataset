# kindlingai/Hy4-flash-exlr8-k2-k3-k4

## Resumen

Hy4-flash EXLR8 (K2/K3/K4 + Native Vision + Engram + DFly2) es una receta de cuantización del modelo base tencent/Hy4-flash, publicada por KindlingAI (Matt Mastracci, Chuck, Steve y Bertholomus AI). Se distribuye como pesos "exlr8" (trellis-codebook) preparados para el motor de inferencia propio de KindlingAI, llamado gr8, y para el runtime Tessera. El objetivo declarado es servir el modelo base con contexto completo de 1.048.576 tokens en una sola GPU RTX PRO 6000 (96 GB, sm_120a), una DGX Spark / GB10 (128 GB, sm_121a) o dos DGX Spark en tensor-parallel 2.

El modelo base es un transformer MoE multimodal (image-text-to-text) con torre de visión nativa HYV4Flash en BF16, 41 capas MoE con 512 expertos enrutados más un experto compartido, y un sistema de memoria externa en NVMe denominado Engram (4 capas en FP8-E4M3FN con escalas BF16). La receta ofrece múltiples "width manifests" (k4, k3, k2 y perfiles intermedios bit375, bit350, bit325, bit275, bit250) que permiten intercambiar calidad por VRAM.

La relevancia actual del modelo reside en su enfoque de despliegue: cuantización multi-ancho con codebooks trellis, pesos densos preempaquetados en MXFP8, decodificación especulativa DFly2 y KV cache en FP8 o INT4, todo orientado a exprimir un millón de tokens de contexto en hardware de una sola máquina. La licencia es la Tencent Hy License, Version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de visión nativa HYV4Flash, 41 capas MoE y memoria Engram en NVMe |
| Parametros totales | no disponible |
| Parametros activos | 512 expertos enrutados + 1 experto compartido por capa MoE (número de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXLR8 v2 trellis-codebook multi-ancho (k4, k3, k2, bit375, bit350-v2, bit350, bit325-v2, bit325, bit275, bit250); densos en MXFP8; Engram en FP8-E4M3FN; KV en FP8 o INT4 |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-1.0) |
| Formato de pesos | safetensors (shards trellis pmcgx, MXFP8, BF16/F32), manifiestos JSON, tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal. La receta distribuye 41 capas MoE, cada una con 512 expertos enrutados y un experto compartido, cuantizados mediante codebooks trellis EXLR8 v2 en cuatro anchos (k2, k3, k4). Los pesos densos (351 matrices más lm_head y 44 proyecciones del drafter) se almacenan preempaquetados en OCP MXFP8, mientras que los tensores sensibles a precisión (embed_tokens, kv_b_proj, routers mlp.gate.weight, hyper-connections hc_fn/hc_head_fn, indexer key_{gate,value}_projection, confidence_head, mtp_fusion.gate, normas y sesgos) permanecen en BF16/F32. La torre de visión HYV4Flash de 27 capas se mantiene en BF16 con merger/projector.

El sistema Engram añade 4 capas de memoria externa en NVMe (L001, L011, L021, L031) almacenadas en FP8-E4M3FN con escalas BF16, lo que permite ampliar capacidad efectiva sin cargar todo en VRAM. La decodificación especulativa DFly2 (con 44 proyecciones lineales del drafter) y el soporte de tensor-parallel TP=2 con CUDA Graphs completan las innovaciones técnicas. La calibración de la cuantización usó 2.000.896 tokens sin solapamiento con el conjunto de evaluación de 64 documentos retenidos (131.008 tokens). No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión nativa HYV4Flash de 27 capas.
- Razonamiento de múltiples pasos y uso como agente, con dialecto de chat Hy4 y llamadas a herramientas estructuradas (structured tool calls).
- Decodificación especulativa DFly2 para acelerar la generación.
- Memoria externa Engram en NVMe para ampliar capacidad efectiva.
- Soporte de tensor-parallel (TP=2) para despliegue en dos DGX Spark.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin troceado, usando el perfil k4 en una RTX PRO 6000.
- Asistentes de código en producción: el soporte de tool calling estructurado y el dialecto de chat Hy4 permiten integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y explicación de diffs.
- Agentes autónomos multi-paso: la combinación de razonamiento multi-paso, llamadas a herramientas y contexto largo lo hace adecuado para orquestación de tareas con estado persistente.
- Procesamiento multimodal de documentos: la torre de visión nativa permite extraer información de capturas, diagramas y documentos escaneados junto con el texto asociado.
- Despliegue en hardware de borde o sobremesa: los perfiles k3 y k2 caben en una DGX Spark (128 GB) y permiten servir varias sesiones de 1M de contexto, útil para prototipos y entornos sin centro de datos.
- Investigación sobre cuantización: los 11 manifiestos de ancho y la tabla de perplejidad publicada permiten estudiar el compromiso calidad/VRAM de forma reproducible.
- Servicio de atención al cliente con historial largo: el KV cache en FP8 o INT4 y el contexto de 1M permiten mantener conversaciones con historial extenso sin truncar.

## Benchmarks y rendimiento

La model card publica métricas de perplejidad y NLL sobre 64 documentos retenidos (131.008 tokens) para los distintos manifiestos:

| Manifiesto / perfil | BPW enrutado / compartido | Denso / KV | VRAM pesos (TP=1) | NLL medio (64 filas) | Perplejidad |
|---|---|---|---:|---:|---:|
| k4 (MXFP8 + FP8-KV) | 4,00 / K4 | MXFP8 / FP8 | 77,39 GiB (+0,87 GiB visión) | 3,3035 | 27,21 |
| k4 (MXFP8 + INT4-KV) | 4,00 / K4 | MXFP8 / INT4 | 77,39 GiB (+0,87 GiB visión) | 3,3165 | 27,56 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 77,39 GiB de pesos en el perfil k4 (TP=1) más 0,87 GiB de visión; el repositorio completo ocupa 245,49 GiB, pero gr8 y tesserax descargan solo los shards del manifiesto y ancho TP elegidos.
- GPU recomendadas: 1× NVIDIA RTX PRO 6000 (96 GB, sm_120a) para 1×1M en k4; 1× NVIDIA DGX Spark / GB10 (128 GB, sm_121a) para 3-4×1M en k4; 2× DGX Spark (TP=2) para 8×1M en k4.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU de consumo; los perfiles k3 y k2 reducen VRAM pero no se especifican cifras concretas para esas GPU.
- Opciones de despliegue: motor gr8 (build bertholomus/gr8, rama feat/hy4-vision en el commit 8c78640c, imagen pública ghcr.io/bertholomus/gr8:beta-hy4-vision-8c78640c), Tessera, y la receta Docker Compose de bertholomus/hy4-flash-exlr8-gr8. El gr8 estándar v1.5.0+ solo sirve texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-flash EXLR8 (esta ficha) | MoE 512 expertos + 1 compartido (total no disponible) | 1.048.576 | Tencent Hy 1.0 | Hugging Face, motor gr8/Tessera |
| tencent/Hy4-flash (base) | MoE (total no disponible) | no disponible | Tencent Hy 1.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se documentan evaluaciones específicas.
- Limitaciones de idioma: los idiomas soportados no están disponibles.
- Restricciones de licencia: la Tencent Hy License, Version 1.0 puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Dependencia de un motor específico: la receta está pensada para gr8 y Tessera; el gr8 estándar v1.5.0+ solo sirve texto, por lo que la visión requiere el build concreto indicado.
- Complejidad operativa: el despliegue implica descarga selectiva de shards, manifiestos de ancho, memoria Engram en NVMe y posible tensor-parallel; no es un reemplazo directo de transformers.
- Perfiles de cuantización: los perfiles k3 y k2 sacrifican calidad (no se publican sus cifras de perplejidad en la información disponible) y el KV en INT4 reduce ligeramente la calidad (perplejidad 27,56 frente a 27,21 con FP8).
- Reproducibilidad: la revisión e423a8517d2ea804d40bece8ec4929e6ff7f73b9 es necesaria para cargadores Apple Silicon/Metal o weight_dtype=None que requieran densos en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Hy4-flash-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Organización KindlingAI en GitHub: https://github.com/kindlingai
- Motor gr8: https://github.com/kindlingai/gr8
- Runtime Tessera: https://github.com/kindlingai/tessera
- Fork de gr8 con soporte Hy4 visión: https://github.com/bertholomus/gr8
- Receta Docker Compose: https://github.com/bertholomus/hy4-flash-exlr8-gr8
- Imagen de contenedor: ghcr.io/bertholomus/gr8:beta-hy4-vision-8c78640c
