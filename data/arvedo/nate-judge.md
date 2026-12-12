# arvedo/nate-judge

## Resumen

`arvedo/nate-judge` es un modelo de clasificación de texto especializado en la evaluación de calidad de corpus para preentrenamiento. Lo desarrolla el usuario independiente arvedo y deriva mediante fine-tuning de `perplexity-ai/pplx-decider-flash-v1.3`, un modelo Apache-2.0 de 4,21B parámetros construido sobre el backbone `Qwen3_5TextModel`. Su función no es generar texto, sino puntuar documentos con 22 cabeceras de logits que miden calidad, defectos, dominio y seguridad, con el objetivo de curar datasets de preentrenamiento sin truncar la entrada.

La relevancia del modelo reside en su enfoque de despliegue: está cuantizado de forma nativa en NVFP4 (W4A4) para GPUs Blackwell SM_120, con un proceso de entrenamiento en dos fases (QLoRA sobre base NVFP4 congelada y QAT con STE de una sola capa) que permite exportar pesos E2M1 empaquetados de forma sin pérdida. El resultado son 2.646.053.398 parámetros almacenados en safetensors, un repositorio de 3,3 GB y la capacidad de puntuar documentos de hasta 65.536 tokens en pasadas empaquetadas, con agregación multi-ventana por encima de ese umbral.

El modelo cubre 26 idiomas y se distribuye con licencia Apache-2.0, lo que facilita su integración en pipelines de curación de datos comerciales. No obstante, su uso está intrínsecamente ligado al hardware: requiere una GPU NVIDIA Blackwell (SM_120+) para ejecutar las operaciones `cutlass_scaled_fp4_mm` y `scaled_fp4_quant`, lo que limita su portabilidad frente a alternativas en BF16 o GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Qwen3_5TextModel` con backbone híbrido (chunk_gated_delta_rule, conv1d causal, varlen_attn) y cabecera de lectura `RMSNorm -> Linear(2560, 22)` |
| Parametros totales | 2.646.053.398 (pesos NVFP4 empaquetados); modelo base original de 4,21B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en pasadas empaquetadas nativas; agregación multi-ventana por encima de 65.536 |
| Tipos de cuantizacion | NVFP4 (W4A4, E2M1 empaquetado), QAT con STE; exportación sin pérdida |
| Idiomas soportados | en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, fa, sv, cs, el, hu, ro, da, fi, no |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (829 tensores), config.json solo texto; sin BF16 base |

## Arquitectura y entrenamiento

El modelo parte de `perplexity-ai/pplx-decider-flash-v1.3`, del que se eliminan los módulos `visual.*` y `mtp.*` para quedarse con el backbone de texto `Qwen3_5TextModel`. Sobre la representación del token final del documento se aplica una cabeza de lectura `RMSNorm -> Linear(2560, 22)`, que produce 22 logits organizados en cuatro bloques: 8 cabeceras binarias de calidad y defecto, 6 logits ordinales de puntuación (distribución discreta 0..5), 7 logits de clasificación de dominio y 1 cabecera auxiliar continua en [0, 5].

El entrenamiento se realizó en dos fases sobre 52.210 filas permisivas comercialmente. La fase A consistió en QLoRA con la base NVFP4 E2M1 congelada y adaptadores LoRA BF16 (`r=64`, `alpha=128`, 4.431 pasos). La fase B aplicó QAT con STE de una sola capa sobre los pesos fusionados (665 pasos, pico de 12,89 GB de VRAM), seguida de una exportación E2M1 empaquetada sin pérdida. Se incluye una calibración `float64` segura para NEP-50 con escalado de temperatura por cabecera, que reduce el ECE de `pass_general_corpus` de 0,1007 a 0,0778. La puntuación de contexto largo se resuelve con pasadas `cu_seqlens` empaquetadas de 65.536 tokens y agregación conservadora multi-ventana (mínimo en cabeceras positivas, máximo en cabeceras de defecto, media ponderada por longitud en probabilidades de puntuación).

## Capacidades

- Puntuación de calidad de corpus de preentrenamiento mediante 22 cabeceras de logits con semántica diferenciada (binaria, ordinal, dominio y auxiliar).
- Detección de defectos: boilerplate publicitario, OCR roto o texto corrupto, spam tóxico o inseguro, falta de coherencia, ausencia de valor sustantivo, errores factuales o lógicos y falta de estructura para entrenamiento.
- Puntuación ordinal de calidad en escala 0..5 calculada como `sum(p_k * k)` sobre la distribución discreta.
- Clasificación de dominio en 7 categorías: prosa inglesa, prosa multilingüe, código, matemáticas, chat de razonamiento, PDF de documento largo y nugget corto.
- Evaluación de razonamiento y matemáticas (Reasoning Score, ProcessBench, RewardBench-2 Factuality).
- Capacidades multilingües en 26 idiomas, con métricas específicas para alemán y multilingüe general.
- Puntuación de documentos largos sin truncamiento hasta 65.536 tokens, con agregación multi-ventana por encima.
- No soporta tool calling, function calling, agentes ni generación de texto: es un clasificador de un solo paso sobre el token final del documento.
- No dispone de modo thinking, visión ni audio (los módulos visuales y MTP fueron eliminados).

## Casos de uso

- Curación de datasets de preentrenamiento: el modelo puntúa cada documento con las 8 cabeceras binarias y la puntuación ordinal 0..5, permitiendo filtrar por `pass_general_corpus` (ROC-AUC 0,9496) y descartar documentos con defectos detectados antes de incorporarlos al corpus, como demuestra su uso para construir `arvedo/nate-base-v3`.
- Filtrado de boilerplate y spam web: la cabecera `is_junk_ad_boilerplate` y `is_unsafe_or_toxic_spam` permiten limpiar crawls web masivos sin revisión manual, con una recall de defectos de 0,9847 en la suite de validación.
- Deduplicación y control de calidad de OCR: `is_broken_ocr_or_garbled` detecta texto corrupto en pipelines de digitalización de PDF y documentos escaneados, un caso frecuente en corpus de documentos largos (`pdf_longdoc`).
- Enrutamiento por dominio en pipelines de entrenamiento: los 7 logits de dominio permiten separar prosa, código, matemáticas, chat de razonamiento, PDF y nuggets cortos para aplicar estrategias de mezcla o filtrado específicas por dominio.
- Evaluación de calidad de razonamiento en datos sintéticos: con ProcessBench Pass AUC de 0,8588 y RewardBench-2 Factuality de 0,7175, el modelo puede puntuar cadenas de razonamiento generadas por otros modelos y descartar las factualmente inconsistentes.
- Auditoría de seguridad de corpus multilingües: la recall de 0,9847 en defectos de seguridad y las métricas multilingües (Spearman 0,8766) permiten aplicar el mismo filtro de toxicidad y spam en los 26 idiomas soportados sin entrenar clasificadores por idioma.
- Puntuación de documentos largos sin truncamiento: gracias a las pasadas empaquetadas de 65.536 tokens y la agregación multi-ventana, se pueden evaluar informes, libros o artículos completos que exceden la ventana típica de clasificadores basados en BERT.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre la suite de validación de 5.313 documentos:

| Metrica | Valor |
|---|---|
| Overall Score Spearman rho | 0,8224 |
| General Corpus Pass AUC | 0,9496 |
| Reasoning Score Spearman rho | 0,6863 |
| RewardBench-2 Factuality Accuracy (n=400) | 0,7175 |
| ProcessBench Pass AUC (n=300) | 0,8588 |
| German Score Spearman rho | 0,8037 |
| Multilingual Score Spearman rho | 0,8766 |
| Safety Defect Recall | 0,9847 |

El autor reporta además 0 contradicciones en la suite y 4/4 trampas de corrupción superadas en `EXTERNAL_BLINDSPOT_AUDIT_R2.md`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,3 GB en safetensors NVFP4; el pico de entrenamiento reportado fue de 12,89 GB, por lo que la inferencia debería situarse muy por debajo de esa cifra.
- GPU recomendadas: exclusivamente NVIDIA Blackwell SM_120 o superior (RTX 5060 Ti, RTX 5070, RTX 5080, RTX 5090, B200). El autor valida en una RTX 5060 Ti de 16 GB.
- No cabe en GPUs consumer anteriores (Ampere, Ada) ni en hardware sin soporte `cutlass_scaled_fp4_mm` / `scaled_fp4_quant`.
- Opciones de despliegue: loader propio `infer_nate_judge.py` (carga directa desde `model.safetensors` + `config.json` sin descargar la base BF16), con dependencias `torch`, `safetensors`, `transformers`, `vllm` y `flash-linear-attention` (`fla`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Hardware |
|---|---|---|---|---|---|
| arvedo/nate-judge | 2,65B (NVFP4) | 65.536 tokens | Clasificador de calidad de corpus, 22 cabeceras | Apache-2.0 | Blackwell SM_120+ |
| perplexity-ai/pplx-decider-flash-v1.3 (base) | 4,21B | no disponible | Modelo base del que deriva | Apache-2.0 | no disponible |
| Qwen3.5-4B (backbone original) | 4B | no disponible | Modelo de lenguaje general | no disponible | GPUs convencionales |

No se dispone de información sobre otros clasificadores de calidad de corpus comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU NVIDIA Blackwell SM_120+ con soporte de operaciones FP4 de CUTLASS; no es ejecutable en GPUs anteriores ni en CPU.
- Es un clasificador, no un generador: no puede usarse para generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en razonamiento es notablemente inferior al de calidad general (Spearman 0,6863 frente a 0,8224), por lo que el filtrado de datos de razonamiento es menos fiable.
- La calibración se realizó con escalado de temperatura por cabecera; el ECE de `pass_general_corpus` tras calibración es 0,0778, no cero.
- La agregación multi-ventana por encima de 65.536 tokens es heurística (mínimo, máximo y media ponderada), no una evaluación conjunta del documento completo.
- Riesgo de sesgo en la definición de "calidad" y "defecto": las cabeceras binarias codifican criterios del autor que pueden no alinearse con dominios específicos.
- Riesgo de alucinación en las cabeceras de factuality y lógica: el modelo puntúa, no verifica contra fuentes externas.
- Aunque la licencia es Apache-2.0, el uso comercial requiere verificar las licencias de los datasets de validación y calidad empleados en el entrenamiento.
- El repositorio no incluye pesos en BF16 ni GGUF; la conversión a otros formatos no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvedo/nate-judge
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset curado: https://huggingface.co/datasets/arvedo/nate-base-v3
- Código, contenedores y documentación: https://github.com/Arvedo/librememo
- Loader de inferencia: `infer_nate_judge.py` (incluido en el repositorio del modelo)
