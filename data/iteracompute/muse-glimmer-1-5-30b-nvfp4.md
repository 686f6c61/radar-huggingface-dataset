# IteraCompute/Muse-Glimmer-1.5-30B-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y cuantizado por IteraCompute. Se trata de un modelo de visión-lenguaje (VLM) de 29.600 millones de parámetros con una ventana de contexto superior a 1 millón de tokens, pensado para tareas de razonamiento multimodal de contexto largo.

La versión NVFP4 reduce el peso del artefacto de 55,46 GiB (BF16) a 21,77 GiB, una compresión del 60,7 %, lo que permite ejecutar el modelo en una única GPU de 24 GB (RTX 4090, RTX 3090 o L4) o de 32 GB (RTX 5090), cuando la versión original requería 2x48 GB o una H100/A100 de 80 GB. La cuantización emplea `compressed-tensors` con pesos E2M1 de grupo 16 y escalas FP8 E4M3, manteniendo en BF16 nativo la torre de visión, los conectores y las capas de normalización.

Es relevante porque demuestra que un VLM de casi 30B con contexto de 1M+ puede desplegarse en hardware de consumo sin cuantizar las activaciones (W4A16 en lugar de W4A4), lo que amplía la compatibilidad a las arquitecturas Ampere, Ada, Hopper y Blackwell mediante kernels Marlin FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal (decoder de 52 capas con atención SWA local + global, más torre de visión ViT-G/14) |
| Parametros totales | 29,6B (según la model card; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, grupo 16, escala de bloque FP8 E4M3 y escala global FP32) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, 23,38 GB; 21,77 GiB) |

## Arquitectura y entrenamiento

El modelo base, `MuseGlimmerForConditionalGeneration` (tipo `muse_glimmer`), combina un codificador de percepción ViT-G/14 de aproximadamente 1,8B de parámetros (50 capas, anchura 1536, fc1 de 8960) con un decoder híbrido de 52 capas de `hidden_size=6656` e `intermediate_size=19968`. El decoder usa 32 cabezas de consulta y 2 cabezas KV, con un patrón de atención que repite `[Local 2048 SWA, Local, Local, Global]`, una puerta de salida de atención (`self_attn.gate_proj`), `final_logit_softcapping=20.0` y un vocabulario de 202.048 tokens.

La cuantización de IteraCompute protege en BF16 nativo todos los componentes sensibles: la torre de visión completa, `vision_adapter` (fc1/fc2, 6144→4096→4096), `vision_projection` (4096→6656), los embeddings del vocabulario, `lm_head`, QK-norms y todas las LayerNorms (8,59 GiB en total). Las 416 matrices lineales densas del decoder (13,18 GiB empaquetadas) se comprimen a NVFP4. La fidelidad de reconstrucción de pesos medida es de 20,486 dB de SQNR medio (mínimo 20,43 dB, RMSE equivalente del 9,46 %).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Comprensión de imágenes mediante el codificador de percepción ViT-G/14.
- Contexto extremadamente largo (1M+ tokens), adecuado para documentos extensos y múltiples imágenes.
- Conversación multi-turno.
- Capacidades bilingües en inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar informes de cientos de páginas con figuras intercaladas gracias a su ventana de 1M+ tokens, manteniendo el contexto completo sin truncar.
- Atención al cliente multimodal: gestión de conversaciones multi-turno en inglés o chino donde el usuario adjunta capturas o fotos de producto, con el modelo respondiendo en el mismo hilo.
- Extracción de información de facturas y formularios: el pipeline image-text-to-text permite convertir imágenes de documentos en datos estructurados, aprovechando la torre de visión en BF16 sin pérdida de precisión.
- Despliegue en estación de trabajo con GPU de 24 GB: al caber en una RTX 4090 o RTX 3090, es viable para prototipado local de aplicaciones VLM sin depender de clústeres.
- Asistencia sobre bases de código con diagramas: el contexto de 1M+ tokens permite incluir repositorios completos junto con diagramas de arquitectura para preguntas de razonamiento técnico.
- Servicio de inferencia con vLLM: la compatibilidad con `compressed-tensors` y los kernels Marlin FP4 permite servir el modelo en producción sobre GPUs Ampere, Ada, Hopper o Blackwell con un único nodo.
- Moderación de contenido visual: clasificación y descripción de imágenes en flujos de revisión automatizada, con el modelo respondiendo en inglés o chino según el caso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada para el modelo con la lista `results` vacía.

Como métrica de fidelidad de la cuantización (no de rendimiento de tarea), la model card reporta un SQNR medio de reconstrucción de pesos de 20,486 dB (mínimo 20,43 dB, RMSE equivalente del 9,46 %) sobre 2.268 tensores de salida frente al modelo base BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 21,77 GiB (23,38 GB); con overhead de activaciones y KV cache, el objetivo mínimo declarado es una GPU de 24 GB.
- GPU recomendadas: RTX 4090, RTX 3090 o L4 (24 GB); RTX 5090 o Blackwell (32 GB); el modelo base BF16 requería 2x48 GB o 1x80 GB (H100/A100).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090.
- Opciones de despliegue: vLLM (>=0.8.5) con `compressed-tensors`, y Transformers (>=4.51.0). Kernels Marlin FP4 para Ampere, Ada, Hopper y Blackwell.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4 (este) | 29,6B | 1M+ | NVFP4 W4A16 (21,77 GiB) | Apache 2.0 | Hugging Face (IteraCompute) |
| Muse-Glimmer-1.5-30B (base BF16) | 29,6B | 1M+ | BF16 (55,46 GiB) | Apache 2.0 | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-MXFP4 | 29,6B | 1M+ | MXFP4 (OCP) | Apache 2.0 | Hugging Face (IteraCompute) |
| Versión upstream W4A4 (modelopt) | 29,6B | 1M+ | W4A4 | Apache 2.0 | No disponible en detalle |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única diferencia cuantificada es el tamaño del artefacto y la compatibilidad de kernels.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un VLM de propósito general, cabe esperar el riesgo habitual en tareas de descripción de imágenes y razonamiento de contexto largo.
- Limitaciones de idioma: solo se declaran inglés y chino; el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base de Meta.
- La cuantización NVFP4 introduce una pérdida de fidelidad de pesos medida (SQNR de 20,49 dB); no se han publicado evaluaciones de tarea que cuantifiquen el impacto en precisión.
- El recuento de parámetros de 29,6B no está verificado por la plataforma y no debe usarse para inferir el tamaño de pesos ni la VRAM.
- El modelo base tiene `final_logit_softcapping=20.0`; las capas de normalización y el vocabulario se mantienen en BF16 precisamente para preservar la estabilidad en contextos largos, por lo que no deben cuantizarse en despliegues propios.
- La compatibilidad de kernels FP4 depende de la arquitectura de GPU; en hardware sin soporte Marlin FP4 el rendimiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Edición MXFP4: https://huggingface.co/IteraCompute/Muse-Glimmer-1.5-30B-MXFP4
- Colección NVFP4 y MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/34_colab_muse_glimmer_1_5_30b_nvfp4_mxfp4.ipynb
