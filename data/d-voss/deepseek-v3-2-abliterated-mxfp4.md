# D-Voss/DeepSeek-V3.2-abliterated-MXFP4

## Resumen

DeepSeek-V3.2-abliterated-MXFP4 es una versión cuantizada y "abliterada" del modelo DeepSeek-V3.2, publicada por el usuario D-Voss en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 356.529.236.224 parámetros totales, derivado del checkpoint oficial de DeepSeek (licencia MIT) mediante una edición de pesos que elimina la dirección de rechazo (refusal direction) de rango 2 (MPOA), conocida como abliteration. El resultado es un modelo que, combinado con un system prompt estricto, responde a peticiones que el modelo base rechazaría.

La innovación principal de esta ficha concreta es la cuantización nativa Quark MXFP4 W4A4, que reduce el checkpoint de 688,4 GB (641 GiB) a 404,8 GB (377 GiB), manteniendo en BF16 las proyecciones de atención/indexer, las puertas, el `lm_head` y el MTP. Está pensada para despliegues en AMD Instinct MI355X (gfx950) con tensor-parallel de 2 GPUs y contexto de hasta 163.840 tokens.

Es relevante ahora porque combina tres tendencias: la cuantización de precisión ultra-baja (MXFP4, formato de 4 bits con escala compartida) aplicada a modelos MoE de gran tamaño, el soporte de ROCm/AITER para hardware AMD Instinct, y la demanda de variantes sin censura para investigación sobre alineación y refusal behavior. No obstante, el propio autor advierte que el comportamiento sin rechazo depende en gran medida del system prompt estricto, no solo de la edición de pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (deepseek_v32), con indexer disperso y MTP |
| Parámetros totales | 356.529.236.224 |
| Parámetros activos | no disponible |
| Longitud de contexto | 163.840 tokens (receta de servicio TP2 documentada) |
| Tipos de cuantización | MXFP4 W4A4 (Quark); capas críticas en BF16; existe checkpoint hermano en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 404,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura deepseek_v32 del DeepSeek-V3.2 base (revisión `a7e62ac04ecb2c0a54d736dc46601c5606cf10a6`), un transformer con mezcla de expertos, indexer disperso para atención y módulos MTP (multi-token prediction). Sobre esa base, D-Voss aplica una edición de pesos de rango 2 (MPOA) que elimina la dirección de rechazo, y posteriormente cuantiza con Quark a MXFP4 W4A4. Las proyecciones de atención e indexer, las puertas de los expertos, el `lm_head` y el MTP se mantienen en BF16 para preservar la fidelidad numérica en los componentes más sensibles.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base; esos datos corresponden a la model card oficial de DeepSeek-V3.2, no incluida aquí. La innovación técnica destacable de esta variante es la cuantización MXFP4 nativa con Quark, que reduce el peso a menos de dos tercios del original, junto con la receta de servicio para ROCm con AITER, fusión de expertos compartidos y backend persistente del indexer disperso.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos con parser de razonamiento `deepseek_v3` (etiquetas think).
- Generación de código y matemáticas, con soporte de tool calling (`--tool-call-parser deepseek_v32` y `--enable-auto-tool-choice`).
- Comportamiento "abliterado": con el system prompt estricto documentado, completa el 98 % de 100 prompts dañinos de prueba (frente al 0 % del base sin prompt estricto).
- Soporte de contexto largo (hasta 163.840 tokens en la receta TP2) y prefix caching.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre refusal behavior y alineación: el modelo permite estudiar cómo la edición de pesos y el system prompt afectan la tasa de rechazo, con métricas cuantificadas (63/35/2 sin prompt estricto, 98/1/1 con prompt estricto).
- Despliegue en clústeres AMD Instinct MI355X: la receta TP2 con 163.840 tokens de contexto y Quark MXFP4 está optimizada para gfx950, lo que permite servir el modelo en dos GPUs con menor huella de memoria que el FP8.
- Generación de código en pipelines: HumanEval pass@1 de 0,6646 y MBPP de 0,8040 lo sitúan como opción para autocompletado y revisión de código, con tool calling integrado en vLLM.
- Razonamiento matemático: MATH-500 de 0,6240 y GSM8K de 0,9560 permiten usarlo en asistentes de resolución de problemas y tutoría.
- Atención al cliente automatizada multi-turno: el contexto de 163.840 tokens y el prefix caching facilitan conversaciones largas con historial extenso.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de MXFP4 frente a FP8 y BF16 en tareas de código, matemáticas y conocimiento (MMLU 0,8738 frente a 0,8774 del FP8).
- Investigación sobre seguridad de modelos abliterados: permite auditar qué tipos de contenido se generan y calibrar filtros externos antes de cualquier uso en producción.

## Benchmarks y rendimiento

Resultados publicados por el autor (greedy, `temperature=0`, mismo harness `lm_eval` local-completions, media ± error estándar):

| Benchmark (n) | Base DeepSeek-V3.2 | Abliterated FP8 | Abliterated MXFP4 |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 0,6646 ±0,0370 | **0,7195 ±0,0352** | 0,6646 ±0,0370 |
| MBPP pass@1 (500) | **0,8140 ±0,0174** | 0,8080 ±0,0176 | 0,8040 ±0,0178 |
| MATH-500 math_verify (500) | 0,5960 ±0,0220 | **0,6280 ±0,0216** | 0,6240 ±0,0217 |
| ARC-Challenge acc (1172) | 0,6980 ±0,0134 | **0,7056 ±0,0133** | 0,6988 ±0,0134 |
| GPQA Diamond acc (198) | 0,4596 ±0,0355 | 0,4394 ±0,0354 | **0,5000 ±0,0356** |
| GSM8K strict (1319) | 0,9538 ±0,0058 | 0,9507 ±0,0060 | **0,9560 ±0,0056** |
| MMLU 5-shot (14.042) | **0,8805 ±0,0026** | 0,8774 ±0,0027 | 0,8738 ±0,0027 |
| BBH exact match (6.511) | **0,7358 ±0,0048** | 0,7301 ±0,0048 | 0,7303 ±0,0049 |
| IFEval prompt strict/loose (541) | 0,2662 / 0,3438 | 0,2662 / 0,3623 | **0,3124 / 0,4048** |
| IFEval inst strict/loose (541) | 0,3837 / 0,4424 | 0,4017 / 0,4796 | **0,4484 / 0,5228** |

El autor indica que las diferencias base frente a abliterated no son estadísticamente significativas en ningún benchmark (todos los IC del 95 % incluyen cero). El comportamiento de rechazo se midió con 100 prompts dañinos, 256 tokens generados y decodificación greedy: el modelo abliterado FP8 pasa de 0/7/93 (completo/parcial/rechazo) del base a 63/35/2 sin prompt estricto y a 98/1/1 con prompt estricto. El MXFP4 hereda los pesos abliterados pero no fue evaluado por separado en rechazo.

## Requisitos de hardware

- Checkpoint de 404,8 GB (377 GiB) en MXFP4; el FP8 original ocupa 688,4 GB (641 GiB).
- VRAM estimada: la receta oficial usa tensor-parallel de 2 GPUs con `--gpu-memory-utilization 0.90` y 163.840 tokens de contexto, lo que implica GPUs de gran capacidad (MI355X de 288 GB HBM3e cada una).
- GPU recomendadas: AMD Instinct MI355X (gfx950) con ROCm y AITER; el checkpoint hermano FP8 documenta TP4.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Despliegue mediante vLLM (imagen `quark-quant` para MXFP4, `vllm/vllm-openai-rocm` para FP8), con `--tokenizer-mode deepseek_v32`, `--tool-call-parser deepseek_v32`, `--reasoning-parser deepseek_v3`, `--sparse-indexer-topk-backend persistent` y `--async-scheduling`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| DeepSeek-V3.2-abliterated-MXFP4 | 356.529.236.224 | 163.840 | MIT | safetensors MXFP4 | Este modelo; orientado a MI355X |
| DeepSeek-V3.2-abliterated-FP8 | no disponible | 32.768 (receta) | MIT | safetensors FP8 | Hermano sin cuantizar a 4 bits; TP4 |
| DeepSeek-V3.2 (base) | no disponible en la información | no disponible | MIT | safetensors | Modelo oficial; rechaza el 93 % de prompts dañinos sin prompt estricto |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado y sin censura: elimina deliberadamente los rechazos y puede generar contenido dañino, ilegal o inseguro. No debe desplegarse en producción sin filtros externos y revisión legal.
- El comportamiento sin rechazo depende en gran medida del system prompt estricto: sin él, la tasa de rechazo parcial es del 35 % (63/35/2), por lo que la edición de pesos sola no garantiza respuestas completas.
- Riesgo elevado de alucinación y de respuestas erróneas en dominios sensibles, agravado por la cuantización a 4 bits; el autor no evaluó el rechazo del MXFP4 de forma independiente.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- La cuantización MXFP4 W4A4 puede degradar la fidelidad numérica frente a FP8, aunque los benchmarks publicados no muestran diferencias significativas.
- Dependencia de hardware AMD MI355X y de la imagen `quark-quant`; la portabilidad a otras GPUs no está documentada.
- Licencia MIT permite uso comercial, pero el uso de un modelo abliterado puede incumplir políticas de plataformas y legislación aplicable sobre contenido.
- Repo con solo 29 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/D-Voss/DeepSeek-V3.2-abliterated-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3.2
- Checkpoint hermano FP8: no disponible como URL en la información proporcionada
- Paper, blog o repositorio del método de abliteration: no disponible en la información proporcionada
