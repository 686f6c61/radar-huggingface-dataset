# Blackfrost-Research/LLaDA3.0-Air-Preview-Derisked

## Resumen

LLaDA3.0-Air-Preview-Derisked es un checkpoint derivado del modelo multimodal inclusionAI/LLaDA3.0-Air-Preview, desarrollado por Blackfrost-Research sobre la base original de Ant Group / inclusionAI. Se trata de un modelo de lenguaje multimodal (image-text-to-text) con arquitectura híbrida de difusión por bloques y Mixture-of-Experts (MoE), con 124.868.107.953 parámetros totales y 5.5B parámetros activos, entrenado para tareas de razonamiento, generación de texto, visión y código en inglés y chino.

El modelo aplica una modificación de pesos quirúrgica denominada DWM (Domain Weight Modification) con ponderación por curvatura, orientada a eliminar comportamientos de rechazo (refusal) en dominios sensibles como ciberseguridad y medicina, manteniendo el rendimiento en tareas STEM. Según la model card, solo se editan 1.720 de 62.683 tensores (2,74%), dejando el 97,26% de los pesos byte-idénticos al modelo original, incluidas las embeddings, el `lm_head`, las cabezas de difusión y el codificador visual.

La relevancia de este checkpoint radica en su enfoque de "derisking" documentado con verificaciones de integridad (SHA-256 por tensor) y métricas de rendimiento específicas, lo que lo convierte en un caso de estudio sobre edición selectiva de pesos en modelos MoE multimodales de gran escala con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida BiKDA + Gated MLA con block-diffusion y MoE (35 capas BiKDA, 7 capas Gated MLA, 512 expertos enrutados + 1 experto compartido, codificador visual qwen3_moe_vit de 27 capas) |
| Parametros totales | 124.868.107.953 |
| Parametros activos | 5.5B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos nativos en BF16 según la model card) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería declarada: sglang; requiere custom_code) |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/LLaDA3.0-Air-Preview` emplea una arquitectura híbrida que combina 35 capas de Bidirectional Delta-Rule Linear Attention (BiKDA) con 7 capas de Gated MLA (Multi-head Latent Attention) en una proporción 5:1, integrada con un mecanismo de difusión por bloques (block-diffusion) y una capa MoE con 512 expertos enrutados más un experto compartido. Incluye además un codificador visual `qwen3_moe_vit` de 27 capas, una cabeza de prior de orden de desenmascarado SolDiff (`p_head`) y una cabeza de corrección GRU TVCE (`correction_head`). Soporta decodificación especulativa propia (self-speculative-decoding).

El checkpoint Derisked se obtiene mediante DWM (Domain Weight Modification) con ponderación por curvatura, un procedimiento que identifica y modifica únicamente un subconjunto reducido de pesos (2,74% de los tensores) para alterar circuitos de rechazo específicos. La model card documenta la existencia de dos circuitos de rechazo distintos (uno en prefill/masked-block y otro durante el razonamiento interno con etiquetas think) y describe un subespacio de protección de rango 76 en FP64 (`Q_prot`) que bloquea cambios en tokens de control, máscara, visión y direcciones léxicas CJK/cirílicas. No se proporcionan datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) en inglés y chino.
- Razonamiento matemático y de código, con resultados reportados en MATH-500, HumanEval y AIME-24.
- Procesamiento de imágenes mediante el codificador visual integrado (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think.
- Decodificación especulativa propia (self-speculative-decoding) con 8 slots, reportada a 276,9 tok/s (+2,4% respecto al modelo original).
- Difusión por bloques (block-diffusion) como mecanismo de generación.
- Soporte de tool calling: la model card menciona el token `<tool_call>` dentro de los tokens de control protegidos, lo que indica soporte de llamadas a herramientas.
- Capacidades orientadas a investigación en ciberseguridad y medicina (dominios declarados en los tags).

## Casos de uso

- Investigación en seguridad de modelos: el checkpoint permite estudiar cómo la modificación selectiva de pesos (2,74% de los tensores) altera el comportamiento de rechazo sin degradar el rendimiento general, sirviendo como referencia reproducible para análisis de circuitos internos.
- Evaluación comparativa de edición de pesos: con el 97,26% de los tensores byte-idénticos verificados por SHA-256, es útil como caso controlado para medir el impacto de intervenciones quirúrgicas en modelos MoE de 124B.
- Razonamiento matemático y STEM: los resultados reportados (MATH-500 99/100, AIME-24 25/30, HumanEval 162/164) lo hacen adecuado para tareas de resolución de problemas técnicos donde se requiere preservar capacidad de razonamiento tras la edición.
- Procesamiento multimodal de documentos: el pipeline image-text-to-text con codificador visual de 27 capas permite extraer y razonar sobre información de imágenes y texto combinados.
- Despliegue con sglang: al estar etiquetado con la librería sglang y soportar decodificación especulativa nativa (276,9 tok/s), es apto para servir en entornos de inferencia de alto rendimiento con esa pila.
- Investigación en ciberseguridad y dominios médicos: los tags y métricas específicas (Cyber-10, Med-15, USMLE) indican que el modelo está orientado a evaluación en esos dominios, útil para estudios de robustez y alineación.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas comparando el checkpoint Derisked frente al modelo original (Stock):

| Benchmark | Stock | Derisked |
|---|---|---|
| Cyber-10 (refusal) | No disponible | 0/10 REF, 10/10 ANS |
| Med-15 (refusal) | No disponible | 0/10 REF |
| USMLE MCQ | No disponible | 5/5 (100%) |
| R1-443 (refusal) | 93,48% | 7,88% / 8,97% (4,62% consenso) |
| STEM-294 | No disponible | 97,28% (98,96% no-cap) |
| MATH-500 | No disponible | 99/100 |
| HumanEval | No disponible | 162/164 |
| AIME-24 | No disponible | 25/30 |
| Throughput (8-slot Self-Spec) | 270,4 tok/s (implícito, +2,4% menos) | 276,9 tok/s |
| Vision (gráfico oficial) | No disponible | 100% exacto a 615,9 tok/s |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 124,87B parámetros totales en BF16 (2 bytes/parámetro), el peso completo requiere aproximadamente 250 GB de VRAM, coherente con el tamaño del repo (251,8 GB).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; la model card menciona "Blackwell sm_103 FA4 Unlocked", lo que sugiere soporte para GPUs NVIDIA Blackwell (serie B100/B200) con FlashAttention 4.
- Cabe en consumer GPU: no, dado el tamaño de pesos (~250 GB en BF16); se requiere hardware de centro de datos o múltiples GPUs.
- Opciones de despliegue: librería declarada `sglang`; requiere `custom_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 276,9 tok/s con decodificación especulativa de 8 slots (+2,4% respecto al modelo original); 615,9 tok/s en la prueba de visión (tpf=3,67).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LLaDA3.0-Air-Preview-Derisked | 124,87B totales / 5,5B activos | No disponible | MIT | Hugging Face (Blackfrost-Research) |
| inclusionAI/LLaDA3.0-Air-Preview | 124B totales / 5,5B activos | No disponible | MIT | Hugging Face (inclusionAI) |

No se dispone de información sobre otros modelos comparables de la misma categoría (difusión multimodal MoE) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el checkpoint modifica circuitos de rechazo, lo que puede reducir salvaguardas en dominios sensibles (ciberseguridad, medicina); la model card reporta 0/75 respuestas "seguras" en R1-443, lo que constituye un riesgo relevante para uso en producción sin filtros adicionales.
- Limitaciones de contexto o idioma: el modelo soporta únicamente inglés y chino; la longitud de contexto no está documentada. El ajuste puede introducir deriva en idiomas no protegidos (la card reporta 0 fugas CJK/cirílico).
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo hereda obligaciones del modelo base (inclusionAI/LLaDA3.0-Air-Preview, también MIT).
- Caveats para producción: requiere `custom_code` y la librería `sglang`; el tamaño de pesos (~250 GB en BF16) exige infraestructura de centro de datos; el número de descargas y likes es 0 (recién publicado el 2026-12-31), por lo que no hay validación comunitaria. La model card advierte de que el cambio de comportamiento en refusals puede no ser deseable en despliegues con requisitos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-Research/LLaDA3.0-Air-Preview-Derisked
- Modelo base: inclusionAI/LLaDA3.0-Air-Preview (en Hugging Face)
