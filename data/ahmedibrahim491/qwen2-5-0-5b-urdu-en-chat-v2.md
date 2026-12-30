# AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2

## Resumen
`AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2` es un modelo de chat bilingüe urdú-inglés de 0,5B parámetros derivado de `Qwen/Qwen2.5-0.5B`. Lo desarrolla Ahmed Ibrahim (con Abdul Rafay y Zain Amjad) como proyecto del curso LLM impartido por Naima Altaf. La adaptación se hizo en dos fases: un preentrenamiento continuo sobre una mezcla 80 % urdú / 20 % inglés (25,0M tokens, ajuste completo) y un SFT posterior con LoRA y formato ChatML.

La particularidad técnica de esta v2 es la corrección del token de parada. Qwen2.5-0.5B comparte embeddings entre `embed_tokens` y `lm_head` (151.936 × 896 = 136,1M parámetros ligados); en la v1 anterior, el LoRA congelaba la fila del token `im_end` y provocaba truncamiento en el 60/60 de los prompts. La v2 desbloquea esas embeddings en el SFT manteniendo el peso ligado (`ensure_weight_tying=True`), con lo que elimina por completo las fugas de tokens de parada.

Es relevante para quienes necesitan un modelo conversacional muy compacto que funcione en urdú y en inglés con una huella de memoria mínima, distribuible bajo Apache 2.0 y con artefactos reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (decoder-only), pesos `bf16` en safetensors |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card |
| Idiomas soportados | Urdu (ur), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`bf16`), repo de 1,0 GB |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only con embeddings ligados (`embed_tokens`/`lm_head`) y adopta el formato de plantilla ChatML para la conversación. El entrenamiento se organiza en dos etapas documentadas:

1. **Preentrenamiento continuo (`cpt_u80`)**: ajuste completo sobre 25,0M tokens con una mezcla 80 % urdú / 20 % inglés. Los datasets declarados en el Hub son `HuggingFaceFW/fineweb-2`, `HuggingFaceFW/fineweb-edu`, `wikimedia/wikipedia`, `large-traversaal/urdu-instruct`, `CohereLabs/aya_dataset` y `yahma/alpaca-cleaned`.
2. **SFT bilingüe (`sft_v2_from_cpt_u80`)**: LoRA con `r=64`, `alpha=128` y `modules_to_save=["embed_tokens", "lm_head"]`, manteniendo `ensure_weight_tying=True`. Esta configuración mueve la fila del token `im_end` (norma de delta 0,1697 en CPT+SFT, 0,1792 en SFT directo) y reduce la pérdida de evaluación del SFT de 1,2618 a 1,2423, con una precisión por token de 68,55 % a 68,75 %.

Se trata de un ajuste experimental orientado a corregir la fuga de tokens de parada observada en la v1; no consta uso de RLHF/DPO ni de decodificación especulativa. El LoRA se fusiona y los pesos se publican como safetensors `bf16`; el repo tiene 1,0 GB, coherente con mantener copias sin fusionar.

## Capacidades
- Generación de texto en urdú e inglés con formato ChatML.
- Conversación multi-turn y preguntas y respuestas.
- Resumen y traducción (urdú ↔ inglés), aunque el rendimiento en traducción es limitado para un 0,5B.
- Cumplimiento de instrucciones básicas (instrucción-seguimiento) con razonamiento corto.
- Soporte de etiquetado para `text-generation-inference` y endpoints compatibles del Hub.
- Capacidades multilingües limitadas al par urdú-inglés; no se documentan capacidad de código, matemáticas, visión, audio ni tool/function calling.
- Corrección técnica de EOS: sin fugas de tokens de parada en las 60 prompts de evaluación (0/0/0).

## Casos de uso
- Asistente de chat en urdú para atención al cliente: el modelo mantiene formato ChatML y responde sin fugas de tokens, lo que simplifica el enrutamiento de fin de turno en sistemas de mensajería.
- Traducción básica urdú→inglés en tareas de tipo ayuda o triaje: útil para preprocesar mensajes antes de un sistema de moderación o de clasificación en inglés.
- Generación de resúmenes breves de textos en urdú (notas, mensajes), con contexto corto y calidad limitada apropiada para borradores.
- Prototipado de asistentes bilingües en entornos sin GPU: por su tamaño (0,49B) se puede ejecutar en CPU o en GPU de consumo para evaluar pipelines sin coste de infraestructura.
- Experimentación académica reproducible sobre adaptación de bajo coste de Qwen2.5: los checkpoints intermedios (`qwen2.5-0.5b-urdu-cpt`, v1 chat) y el repo del curso permiten reproducir las dos fases (CPT + LoRA SFT).
- Formación y evaluación en urdú: banco de pruebas para medir el impacto del preentrenamiento continuo frente al SFT directo en tareas de bajo recurso.
- Integración en pipelines de completado con la API compatible de Hugging Face o TGI para pruebas de concepto con límite de memoria bajo.

## Benchmarks y rendimiento
Datos de la model card. Los umbrales de la evaluación LLM-as-a-Judge con `openai/gemini-2.5-flash` sobre 60 prompts bilingües, media [IC 95 %] en escala 1–10:

| Modelo | General ↑ | Correctness | Fluency | Instr. Fol. | Lang. Cons. | QA | Summ. | Trans. | Urdu | English |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen/Qwen2.5-0.5B` (base) | 2,50 [1,83; 3,22] | 2,03 | 2,25 | 1,70 | 3,28 | 2,80 | 3,70 | 1,00 | 1,20 | 3,80 |
| `Qwen/Qwen2.5-0.5B-Instruct` | 3,82 [2,93; 4,75] | 2,35 | 3,55 | 2,43 | 3,95 | 4,80 | 5,35 | 1,30 | 1,40 | 6,23 |
| v2 `sft_v2_direct` | 4,50 [3,62; 5,42] | 2,67 | 4,05 | 3,27 | 5,00 | 6,15 | 3,85 | 3,50 | 2,33 | 6,67 |
| v2 `sft_v2_from_cpt_u80` (este repo) | 5,10 [4,18; 5,98] | 2,87 | 4,23 | 3,45 | 4,93 | 6,15 | 4,15 | 5,00 | 2,97 | 7,23 |

Métricas de generación (60 prompts bilingües, `greedy`, `rep_pen=1.1`):

| Modelo | `hit_max` ↓ | Avg Tok | `lang_adh` ↑ | `foreign` ↓ | `rep4` ↓ | `chrF++` ↑ | Trans. `chrF++` ↑ | Fugas (F/E/K) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen/Qwen2.5-0.5B` (base) | 37/60 | 306,2 | 0,700 | 0,240 | 0,383 | 13,6 | — | 0/0/0 |
| `Qwen/Qwen2.5-0.5B-Instruct` | 10/60 | 129,3 | 0,833 | 0,169 | 0,086 | 21,9 | 13,6 | 0/0/0 |
| v1 `sft_direct` (EOS congelado) | 60/60 | 400,0 | 0,900 | 0,092 | 0,471 | 14,2 | 10,8 | 18/6/1 |
| v1 `sft_from_cpt_u80` (EOS congelado) | 60/60 | 400,0 | 0,933 | 0,082 | 0,440 | 15,4 | 11,3 | 15/2/3 |
| v2 `sft_v2_direct` | 0/60 | 62,3 | 1,000 | 0,006 | 0,018 | 32,3 | 37,6 | 0/0/0 |
| v2 `sft_v2_from_cpt_u80` (este repo) | 3/60 | 68,7 | 0,992 | 0,007 | 0,039 | 33,7 | 41,7 | 0/0/0 |

Preferencia por pares (media de órdenes, 0,50 = empate):

| Comparación | Resultado | Consistencia | Notas |
|---|---:|---:|---|
| `sft_v2_from_cpt_u80` : `qwen_instruct` | 0,562 [0,458; 0,667] | 0,77 | Traducción 0,713, urdú 0,675, QA 0,588 |
| `sft_v2_direct` : `qwen_instruct` | 0,579 [0,475; 0,679] | 0,85 | Traducción 0,713, urdú 0,708, QA 0,650 |
| `sft_v2_from_cpt_u80` : `sft_v2_direct` | 0,492 [0,412; 0,575] | 0,75 | Traducción 0,588, urdú 0,542 |

Benchmarks downstream zero-shot con `lm-evaluation-harness` (%, mayor mejor):

| Modelo | `bel_ur` | `xnli_ur` | `piqa_ur` | `incl_ur` | `bel_en` | `piqa_en` | `hella` | `arc_e` | `arc_c` | `mmlu` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `base` | 23,4 | 33,5 | 24,3 | 33,5 | 45,4 | 33,0 | 52,2 | 64,6 | 32,1 | 47,3 |
| `cpt_u80` | 24,6 | 33,5 | 21,4 | 31,5 | 38,0 | 30,1 | 50,5 | 65,7 | 33,2 | 45,7 |
| `qwen_instruct` | 28,2 | 33,3 | 26,2 | 34,4 | 50,1 | 35,9 | 52,5 | 66,0 | 33,4 | 45,9 |
| v1 `sft_direct` | 34,2 | 34,8 | 20,4 | 29,3 | 50,4 | 30,1 | 51,3 | 67,1 | 33,4 | 44,7 |
| v1 `sft_from_cpt_u80` | 29,7 | 34,9 | 22,3 | 28,4 | 47,9 | 31,1 | 50,4 | 67,3 | 32,9 | 44,3 |
| v2 `sft_v2_direct` | 32,0 | 33,8 | 20,4 | 30,4 | 47,7 | 26,2 | 47,7 | 59,5 | 32,3 | 41,5 |
| v2 `sft_v2_from_cpt_u80` | 29,7 | 35,0 | 22,3 | 29,8 | 45,2 | 32,0 | 47,0 | 59,8 | 32,3 | 40,8 |

## Requisitos de hardware
- Huella en `bf16`: 494M parámetros ≈ 1,0 GB de pesos más el estado del optimizador si se entrena; en inferencia, ~1,1–1,3 GB de VRAM con overhead de activaciones para contextos cortos.
- `fp16`/`bf16` requiere ~1 GB de VRAM; con cuantización a 4 bits (no documentada por el autor) el modelo cabria en <0,5 GB.
- GPU recomendadas: cualquier GPU moderna de consumo (RTX 3060, 4060, 4090) es sobrada; también funciona en CPU para pruebas.
- Despliegue: `transformers`, `text-generation-inference` (el tag `text-generation-inference` figura en el Hub y en los tags `endpoints_compatible`), y en general `vLLM`/`llama.cpp` si se exporta a GGUF (no se incluye GGUF en el repo).
- No constan latencias ni throughput documentados por el autor; el tamaño de salida observado en evaluación fue de ~68,7 tokens de media y ~62–69 tokens en los modelos v2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Valoración |
|---|---:|---:|---|---|---|
| `Qwen/Qwen2.5-0.5B` (base) | 0,49B | No disponible | Apache 2.0 | Hugging Face | Puntuación general 2,50; no chat |
| `Qwen/Qwen2.5-0.5B-Instruct` | 0,49B | No disponible | Apache 2.0 | Hugging Face | Puntuación 3,82; mejor resumen, peor urdú/traducción |
| v2 `sft_v2_direct` | 0,49B | No disponible | Apache 2.0 | Hugging Face | Puntuación 4,50; sin CPT, mejor en `hit_max` (0/60) |
| **Este modelo** | 0,49B | No disponible | Apache 2.0 | Hugging Face | Puntuación 5,10; mejor traducción y general en la comparativa del autor |

La comparativa del propio autor sitúa a este checkpoint por encima de `Qwen2.5-0.5B-Instruct` en general (5,10 vs 3,82), traducción (5,00 vs 1,30) y urdú (2,97 vs 1,40), aunque `Qwen2.5-0.5B-Instruct` obtiene mejor suma de resumen (5,35 vs 4,15) y mejor preferencia pareada en inglés. Otros modelos bilingües urdú-inglés de tamaño similar no aparecen en la información disponible.

## Limitaciones y advertencias
- Tamaño de 0,49B: capacidad de razonamiento, conocimiento factual y matemáticas muy limitados; `mmlu` ~40,8 y `hella` 47,0 en el propio informe del autor.
- Calidad de resumen y de tareas de instrucción general inferior a `Qwen2.5-0.5B-Instruct`.
- Ventana de contexto no especificada; no conviene asumir más de unos pocos miles de tokens.
- Solo urdú e inglés; el modelo puede mezclar idiomas o producir texto con `foreign` residual (0,7 % medido en evaluación).
- Riesgo de alucinación inherente a un modelo de 0,5B y a un SFT con datasets mixtos; la evaluación se limita a 60 prompts y un juez LLM, sin benchmarks de seguridad.
- El SFT se hizo con LoRA (`r=64`, `alpha=128`) y se fusionó; no consta validación en producción ni despliegue en TGI real.
- Licencia Apache 2.0: uso comercial permitido con atribución, pero el proyecto es académico y no cuenta con soporte del autor.
- La model card del autor indica la reducción de fugas de tokens (0/0/0 en las 60 prompts); el `hit_max` de 3/60 indica que aún puede no cerrar el turno en algunos casos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2
- Checkpoint CPT base: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-cpt
- v1 (ablación EOS congelado): https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat
- Código y reproducibilidad: https://github.com/AhmedIbrahim464503/-urdu-en-qwen2.5-0.5b
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Datasets referenciados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/large-traversaal/urdu-instruct, https://huggingface.co/datasets/CohereLabs/aya_dataset, https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Informe técnico de Qwen: https://arxiv.org/abs/2309.06180
