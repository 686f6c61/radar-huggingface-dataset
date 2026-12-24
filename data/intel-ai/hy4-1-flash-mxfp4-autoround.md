# intel-ai/Hy4.1-flash-MXFP4-AutoRound

## Resumen

Hy4.1-flash-MXFP4-AutoRound es una versión cuantizada con precisión mixta del modelo multimodal tencent/Hy4.1-flash, distribuida por intel-ai y generada con la herramienta auto-round de Intel mediante RTN (round-to-nearest) sin necesidad de datos de calibración. El checkpoint conserva la arquitectura MoE multimodal de texto e imagen del modelo original, con una decodificación especulativa integrada (DFly) y un total de 146.312.509.997 parámetros almacenados. La cuantización aplica MXFP4 (W4A8, con activaciones MXFP8 dinámicas y group_size 32) a los expertos enrutados de las 41 capas MoE y a las proyecciones de corrección de logits del drafter DFly, y MXFP8 (W8A8) a determinadas capas de atención, MLP del drafter y al head específico del drafter. El resto de parámetros (torre de visión, expertos compartidos, routers, normalizaciones, cálculos de capa 0, tablas Engram y proyecciones kv) permanecen en BF16/FP32.

Su relevancia radica en que ofrece el modelo en un formato compatible con compressed-tensors y listo para servir con vLLM usando backend MoE `humming`, atención `FLASHINFER_MLA_SPARSE_SM120` y caché KV en FP8, lo que facilita ejecutar cargas W4A8 reales en hardware SM120 manteniendo el esquema de cuantización del modelo original tencent/Hy4.1-flash-INT4. La cuantización se ha diseñado para ser on-par con la referencia, aplicando a cada módulo el mismo tipo de precisión reducida que el modelo oficial cuantizado de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con decodificación especulativa DFly y tablas Engram |
| Parametros totales | 146.312.509.997 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A8, activaciones MXFP8 dinámicas, group_size 32) en expertos enrutados MoE y proyecciones logit_correction; MXFP8 (W8A8, group_size 32) en atención, MLP del drafter y head del drafter; BF16/FP32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (otra; licencia personalizada de Tencent) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE multimodal de texto e imagen. Su arquitectura incluye al menos 41 capas MoE con expertos enrutados (con proyecciones fusionadas gate_up_proj y down_proj), expertos compartidos, routers, atención con proyecciones linealgate, o_proj y q_b_proj, un mecanismo de atención MLA (con proyecciones kv_a, kv_b, q_a) y un índice comprimido. Adicionalmente incorpora tablas Engram, una torre de visión (vit.*), adaptadores latentes para expertos enrutados (routed_expert_up_proj y routed_expert_down_proj) y un drafter DFly con capas propias (layers 0..4) que incluye su propio head (dfly_layers.lm_head) y una cabeza de confianza (confidence_head.proj) junto con mtp_fusion.eh_proj.

Esta versión cuantizada no ha sido entrenada adicionalmente: es una conversión de precisión mediante RTN modelo-libre con auto-round de Intel, siguiendo un mapeo módulo a módulo que replica el esquema del checkpoint tencent/Hy4.1-flash-INT4. La producción de pesos se realiza con el branch `hy41-onpar` parcheado de auto-round y genera un checkpoint en formato compressed-tensors con grupos `linear_mxfp8`, `moe_mxfp4` y `draft_mxfp8_dfly`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto multimodal: pipeline image-text-to-text, con procesamiento de texto e imagen.
- Razonamiento y conversación multi-turno: etiquetas de razonamiento soportadas mediante `--reasoning-parser hy_v4` en vLLM.
- Tool calling / function calling: soportado con `--tool-call-parser hy_v4` y `--enable-auto-tool-choice`.
- Decodificación especulativa integrada: drafter DFly con `num_speculative_tokens` configurable (7 en el ejemplo de la model card).
- Arquitectura MoE con expertos enrutados y expertos compartidos.
- Codificación cuantizada compatible con compressed-tensors, con activaciones MXFP8 dinámicas por grupo de 32.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue de inferencia multimodal en producción con vLLM sobre SM120: el checkpoint está preparado para servirse con `vllm serve`, backend MoE `humming`, atención `FLASHINFER_MLA_SPARSE_SM120` y caché KV `fp8_ds_mla`, lo que permite atender peticiones de imagen y texto en GPUs Blackwell con un esquema W4A8 verificado.
- Evaluación comparativa de cuantización MXFP4/MXFP8 frente a INT4/FP8: sirve como referencia para medir la degradación de precisión de MXFP4 W4A8 respecto al modelo original y al checkpoint INT4 de Tencent, módulo a módulo.
- Investigación en decodificación especulativa: el drafter DFly cuantizado en MXFP8 permite estudiar el impacto de la cuantización en la tasa de aceptación de tokens especulativos con `num_speculative_tokens` ajustable.
- Asistentes conversacionales con razonamiento y herramientas: la combinación de parsers `hy_v4` de razonamiento y tool calling con `--enable-auto-tool-choice` permite construir agentes que razonan y llaman a funciones en entornos de producción vLLM.
- Procesamiento de documentos con entrada de imagen: el pipeline image-text-to-text permite tareas de descripción, extracción o resumen sobre imágenes y texto en aplicaciones de accesibilidad o análisis documental.
- Investigación sobre ahorro de memoria en modelos MoE de gran tamaño: el esquema mixto mantiene en BF16 las partes sensibles (routers, expertos compartidos, torre de visión) y reduce a MXFP4/MXFP8 las partes de mayor coste, sirviendo para estudiar qué módulos admiten cuantización agresiva sin pérdida apreciable.
- Punto de partida para re-cuantización o experimentación: las recetas de `auto-round` con `layer_config` permiten reproducir o variar el esquema de cuantización por capa y comparar configuraciones.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación con todos los valores pendientes de publicar:

| Benchmark | MXFP4 / MXFP8 |
|---|---:|
| PIQA | TBD |
| HellaSwag | TBD |
| MMLU | TBD |
| GSM8K | TBD |

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 217,9 GB, que es una estimación del tamaño de pesos y no de la VRAM total necesaria; la VRAM real depende de la caché KV, activaciones y número de tokens especulativos. No disponible una cifra cerrada.
- Configuración de referencia de la model card: tensor parallel 8 con expert parallel habilitado; no se indica el tipo exacto de GPU, aunque las notas citan SM120 (arquitectura Blackwell) como plataforma objetivo.
- GPUs recomendadas: hardware SM120 para las notas de parches y backends; no disponible una lista de GPUs alternativas.
- Uso en GPU de consumo: no disponible; con 146.312.509.997 parámetros almacenados y un repo de 217,9 GB no es un candidato realista para GPUs de consumo única.
- Opciones de despliegue: vLLM (docker image `vllm/vllm-openai:hy41-flash`, vllm v0.1.dev28226+gfb3ddf7fb) con backend MoE `humming`, atención `FLASHINFER_MLA_SPARSE_SM120`, caché KV `fp8_ds_mla` y decodificación especulativa DFly; requiere aplicar los parches incluidos en `patches/`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| intel-ai/Hy4.1-flash-MXFP4-AutoRound | 146,3 B (total) | MXFP4 W4A8 + MXFP8 W8A8 mixto | no disponible | tencent-hy-license | Cuantización RTN modelo-libre de auto-round; parches vLLM para SM120 |
| tencent/Hy4.1-flash | no disponible | BF16/FP32 | no disponible | tencent-hy-license | Modelo base original multimodal |
| tencent/Hy4.1-flash-INT4 | no disponible | INT4 + blockwise FP8 | no disponible | tencent-hy-license | Referencia oficial cuyo esquema se replica módulo a módulo |

No se dispone de datos de contexto, parámetros activos ni benchmarks de los modelos base y de referencia en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo hereda las capacidades, sesgos y comportamiento de seguridad del checkpoint base; no se han realizado evaluaciones nuevas.
- Los benchmarks de la model card están sin publicar (TBD), por lo que no hay evidencia numérica de la calidad del checkpoint cuantizado.
- La licencia `tencent-hy-license` es distinta de las licencias open source estándar; es necesario revisar sus términos antes de uso comercial.
- El despliegue requiere parches específicos de vLLM (`patches/vllm_0001` a `vllm_0003`) y configuraciones exactas (`humming`, `FLASHINFER_MLA_SPARSE_SM120`, `fp8_ds_mla`); una configuración incorrecta puede provocar fallback de cuantización de activaciones o ejecución no equivalente a W4A8. Se recomienda `VLLM_STRICT_QUANT_SCHEME=1` para prohibir fallbacks.
- La cuantización MXFP4 en expertos enrutados implica pérdida de precisión respecto al original; no hay mediciones publicadas del impacto.
- Riesgo de alucinación y sesgos propios de modelos de lenguaje de gran escala: no cuantificados en la información disponible.
- No se indica el soporte de idiomas, la longitud máxima de contexto ni el número de parámetros activos, lo que limita la planificación de recursos y la evaluación de casos de uso concretos.
- La cuantización es de tipo RTN (sin calibración), lo que puede ser subóptima frente a métodos con datos de calibración; no hay comparativas publicadas en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Hy4.1-flash-MXFP4-AutoRound
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Referencia cuantizada: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Herramienta auto-round: https://github.com/intel/auto-round
