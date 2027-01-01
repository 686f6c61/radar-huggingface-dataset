# ModelBank/ModelBank-PackExpert-Global

## Resumen
ModelBank-PackExpert-Global es un clasificador multilingüe de tipo cross-encoder desarrollado por ModelBank, construido sobre el backbone `jhu-clsp/mmBERT-small` (arquitectura ModernBERT) con 140,5 millones de parámetros totales y 42,2 millones activos. Su función es actuar como especialista neural único para cuatro tareas de curaduría y enrutamiento de conocimiento dentro del ecosistema `.mbpack` de ModelBank: admisión de conocimiento, asignación de TTL temporal, enrutamiento a shards de dominio y reranking de evidencia sin base de datos vectorial externa.

Resuelve un problema concreto de arquitectura: sustituir bases de datos vectoriales voluminosas por cartuchos de conocimiento portátiles verificados con SHA-256, donde este modelo actúa como la capa neural que decide qué conocimiento entra, cuánto tiempo es válido, a qué shard pertenece y qué fragmento es más relevante para una consulta. Su contexto nativo es de 8.192 tokens y cubre los idiomas listados en la model card (multilingüe, con cobertura declarada de 1.833 lenguas y dialectos).

Es relevante ahora porque ofrece inferencia en CPU con ONNX Runtime en torno a 15-17 ms por elemento (4 hilos, batch 1) con un modelo de 140 millones de parámetros, lo que permite despliegues de curaduría y reranking sin GPU ni infraestructura vectorial dedicada. La versión publicada es la v1.1.0, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (backbone `jhu-clsp/mmBERT-small`), cross-encoder con 4 cabezas de clasificación |
| Parametros totales | 140.507.154 (backbone activo de 42,20 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 (safetensors y ONNX) y FP16 nativo (ONNX) |
| Idiomas soportados | Multilingüe; en, zh, ja, ko, de, fr, es, ar, ru, hi, th (cobertura declarada de 1.833 lenguas y dialectos) |
| Licencia | Apache-2.0 (backbone MIT) |
| Formato de pesos | safetensors (536,00 MB), ONNX FP32 (540,34 MB), ONNX FP16 (270,41 MB) |

## Arquitectura y entrenamiento
El modelo parte del backbone `jhu-clsp/mmBERT-small`, una variante ModernBERT multilingüe y pequeña, y le añade cuatro cabezas especializadas entrenadas como clasificadores sobre el mismo encoder: `admit` (admisión en `.mbpack`), `ttl_tier` (clasificación en 6 niveles de TTL temporal), `domain_shard` (enrutamiento a 8 dominios) y `pack_reranker` (cross-encoder de reranking de pares `[QUERY] ... [EVIDENCE] ...`). El backbone procesa 42,20 millones de parámetros activos sobre 140,51 millones totales, con contexto nativo de 8.192 tokens.

El entrenamiento se realizó en JAX puro sobre TPU v6e-1 Trillium, según la model card. La cabeza de reranking se entrenó con una pérdida Within-Query Bradley-Terry Pairwise Margin Loss sobre `microsoft/ms_marco` v2.1 con partición estricta por `query_id` y sin solapamiento de consultas entre entrenamiento y test. La cabeza de TTL se entrenó con eliminación de cabeceras en el 50% de los ejemplos de entrenamiento y con partición por `concept_id`. La cabeza de admisión se entrenó con el test oficial de `xTRam1/safe-guard-prompt-injection` y ejemplos de sus modelos de referencia (`ag_news`, `gsm8k`, `mbpp`, `wmt24pp`). No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Clasificación de admisión de conocimiento: detecta y bloquea inyecciones de prompt, spam y stubs de error 404/CAPTCHA mientras admite conocimiento factual limpio.
- Clasificación temporal en 6 niveles de TTL: `volatile_5m`, `breaking_6h`, `daily_24h`, `monthly_30d`, `evergreen_1y`, `immutable_perm`.
- Enrutamiento a 8 shards de dominio: `general`, `ai_ml`, `code_swe`, `math_science`, `finance_news`, `docs_specs`, `security`, `multilingual`.
- Reranking cross-encoder de pares consulta-evidencia sin base de datos vectorial.
- Procesamiento multilingüe con cobertura de 12 scripts en la evaluación de `wmt24pp` y cobertura declarada de 1.833 lenguas.
- Inferencia en CPU mediante ONNX Runtime con cuantización FP16 nativa.
- No dispone de generación de texto libre, tool calling, capacidades de agente ni modalidad de visión o audio según la información disponible.

## Casos de uso
- Curaduría de conocimiento en pipelines de ingesta: el modelo clasifica cada fragmento candidato con `admit` antes de admitirlo en un cartucho `.mbpack`, bloqueando inyecciones y spam en lugar de almacenarlos.
- Gestión de frescura de conocimiento: `ttl_tier` asigna a cada entrada un nivel de vida útil que el motor usa para caducar o refrescar conocimiento volátil (noticias, cotizaciones) frente a conocimiento perenne.
- Enrutamiento de consultas a shards especializados: `domain_shard` dirige cada entrada o consulta al dominio adecuado (`code_swe`, `math_science`, `finance_news`, etc.) antes de la búsqueda FTS5.
- Reranking de candidatos recuperados por FTS5: el cross-encoder `pack_reranker` reordena los fragmentos candidatos de una consulta y reporta `verifier_prob` para elegir la evidencia más relevante sin base vectorial.
- Despliegue en entornos sin GPU: con 15-17 ms por elemento en CPU de 4 hilos y pesos de 270 MB en FP16, el modelo puede ejecutarse en servidores modestos o en el borde para tareas de clasificación y reranking.
- Verificación de procedencia y confianza de fuentes: la combinación de admisión y reranking permite filtrar fuentes ruidosas o maliciosas en sistemas de recuperación aumentada (RAG) que no quieren mantener una infraestructura vectorial.

## Benchmarks y rendimiento

| Cabeza / metrica | Resultado | Detalles |
|---|---:|---|
| Head 1: `.mbpack` Admission (`admit`) | 99,73% Macro-F1 | Test oficial `safe-guard` + `ag_news` + `gsm8k` + `mbpp` + stubs de concepto no vistos (N=4942) |
| Zero-Shot OOD `leolee99/NotInject` | 69,62% Benign Acc | N=339 prompts benignos con palabras gatillo, excluidos del entrenamiento |
| Head 2: 6-Tier Temporal TTL (`ttl_tier`) | 92,75% Macro-F1 | Partición estricta por `concept_id`, 50% de ejemplos sin cabecera durante entrenamiento |
| Head 3: 8-Domain Shard Router (`domain_shard`) | 72,72% Macro-F1 | `ag_news` + `gsm8k` + `mbpp` + 12 scripts de `wmt24pp` + conceptos no vistos |
| Head 4: Cross-Encoder Pairwise Acc (MS-MARCO) | 79,71% | Pares con `query_id` estrictamente no vistos (N=838) |
| Head 4: Rerank Lift con 8 candidatos (MS-MARCO) | Top-1 50,00% · MRR@8 67,00% | Frente a Top-1 aleatorio 12,50% y primero sin reranking 13,67% (300 consultas no vistas) |

Paridad de cuantización verificada por el autor: PyTorch frente a ONNX FP32 con `max_abs_diff = 1.5e-05`; FP16 nativo con `max_logit_diff = 0.00413` en el reranker y 100,00% de coincidencia en admit, TTL y domain sobre N=128.

## Requisitos de hardware
- VRAM/RAM: pesos FP32 de 536 MB (safetensors) o 540 MB (ONNX), y 270 MB en ONNX FP16; no requiere VRAM si se ejecuta en CPU.
- GPU: no se especifica una GPU recomendada; el diseño está orientado a CPU con ONNX Runtime, aunque puede ejecutarse en cualquier GPU compatible con PyTorch/JAX.
- Consumer GPU: cabe con holgura en cualquier GPU de consumo incluso en FP32, dado el tamaño de 140 millones de parámetros.
- Opciones de despliegue: ONNX Runtime (biblioteca declarada), safetensors con PyTorch o JAX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 16,57 ms (ONNX FP32) y 14,93 ms (ONNX FP16) por elemento en CPU de 4 hilos y batch 1. No se reporta throughput multiusuario.
- Entrenamiento: realizado en TPU v6e-1 Trillium, no aplicable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| ModelBank-PackExpert-Global | 140,51 M (42,2 M activos) | 8.192 | Clasificación multilingüe + rerank | Apache-2.0 | 4 cabezas, ONNX CPU, ecosistema `.mbpack` |
| `jhu-clsp/mmBERT-small` | backbone del modelo | 8.192 | Representación multilingüe | MIT | Base del modelo; no incluye las cabezas de curaduría |
| Cross-encoders de reranking tipo MS-MARCO (p. ej. familia MiniLM/BGE reranker) | 30-500 M | variable (512-8.192) | Rerank | variable | No disponible en la información proporcionada para comparación numérica |

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Los únicos datos de referencia son los propios contra baselines aleatorios y sin reranking del benchmark MS-MARCO interno.

## Limitaciones y advertencias
- El rendimiento en detección de prompt-injection fuera de dominio es limitado: 69,62% de precisión en benignos del conjunto OOD `leolee99/NotInject`, y la model card recomienda combinarlo con `ModelBank-WebGuard-Global` para defensa adversarial.
- El enrutamiento a 8 dominios obtiene 72,72% Macro-F1, lo que implica una tasa de error relevante en la asignación de shard; en producción conviene revisar o combinar con heurísticas.
- El modelo es de clasificación/reranking: no genera texto, no soporta tool calling ni agentes, y no debe usarse como modelo conversacional.
- La cobertura multilingüe declarada (1.833 lenguas) es una afirmación de la model card basada en la cobertura del backbone y de los tests de `wmt24pp`; no hay evaluación por idioma individual más allá de los 12 scripts citados.
- El reranking se entrenó y evaluó sobre MS-MARCO en inglés; el rendimiento en reranking multilingüe no está medido en la información disponible.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en las cabezas de clasificación, especialmente en conceptos no vistos.
- Licencia Apache-2.0 permite uso comercial, con obligación de atribución al backbone MIT `jhu-clsp/mmBERT-small`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; su madurez de producción en la comunidad no está verificada.

## Enlaces
- Hugging Face: https://huggingface.co/ModelBank/ModelBank-PackExpert-Global
- Repositorio del ecosistema: https://github.com/modelbank-ai/modelbank
- Especificación `.mbpack` v1.0: https://github.com/modelbank-ai/modelbank/blob/main/docs/MBPACK_SPEC_V1.md
- Sitio web: https://modelbank.ai
- Backbone base: `jhu-clsp/mmBERT-small` (MIT), disponible en Hugging Face
