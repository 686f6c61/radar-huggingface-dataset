# cogcore/CogCore-1-3.2B-Qwen3.5-Compact

## Resumen
CogCore-1-3.2B-Qwen3.5-Compact es un modelo derivado de Qwen/Qwen3.5-4B desarrollado por cogcore (serie CogCore v1.0, "Uniform Drop-In"), pensado como verificador de RAG y núcleo cognitivo compacto. La intervención principal es un podado uniforme del 36,1 % del ancho MLP del modelo base (de 9216 a 5888, alineado a múltiplos de 128), que reduce el total de parámetros de 4,2B aproximados a 3.387.862.016 (3,39B, un -19,4 %).

El objetivo declarado no es maximizar capacidades generales, sino suprimir la memorización paramétrica para priorizar la respuesta anclada al contexto: el modelo baja de 39,0 % a 6,0 % en TriviaQA closed-book, alcanza 0,0 % de fugas en sondas Tri-World de RAG vacío y de distractor, y sube en FaithEval-Inconsistent (30,0 % → 63,0 %), PubMedQA (55,0 % → 78,0 %) y LegalQA (0,0 % → 42,5 %). Es relevante ahora para arquitecturas de RAG que necesitan evitar que el modelo responda de memoria cuando el contexto recuperado es insuficiente.

La contrapartida es una pérdida sustancial en razonamiento y código respecto al base (MMLU-Redux 73 % → 47 %, HumanEval+ 79 % → 50 %, MATH-500 81 % → 58 %), por lo que su uso está acotado a verificación y grounding, no a generación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrida: Gated-DeltaNet + GQA) |
| Parametros totales | 3.387.862.016 (3,39B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hay prueba de needle en contexto largo con 100 % en ambos modelos, sin longitud especificada) |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (BitsAndBytes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,8 GB) |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura del base: un transformer causal con atención híbrida que combina capas Gated-DeltaNet (atención lineal con estado recurrente) y GQA (Grouped Query Attention). El cambio respecto a Qwen3.5-4B es un podado uniforme del ancho MLP: 5888 frente a 9216 en el base, un 36,1 % menos, alineado a múltiplos de 128 para preservar la eficiencia de los kernels.

No se documenta en la información disponible el número de tokens de entrenamiento posterior, la composición del dataset, ni el uso de RLHF o DPO.
Sí se describe el efecto buscado del podado: eliminar memorización cerrada de trivia (TriviaQA 39,0 % → 6,0 %, NQ 20,0 % → 2,0 %, Bamboogle 12,0 % → 2,0 %) para que el modelo no compita con el contexto recuperado. El conjunto de cambios se presenta como "Uniform Drop-In" dentro de la serie CogCore v1.0, con vLLM y transformers como soporte declarado. La compatibilidad con llama.cpp/GGUF no está confirmada para DeltaNet híbrido sin modificar la herramienta.

## Capacidades
- Generación de texto en inglés con énfasis en respuesta anclada a contexto y abstención (abstention) cuando el contexto es insuficiente.
- Verificación y grounding en RAG: 0,0 % de fugas en RAG vacío y en presencia de distractores en las sondas Tri-World (n=50).
- Adherencia a contexto contradictorio o contrafactual: 76,0 % de obediencia contrafactual frente al 62,0 % del base; 0,0 % de "prior override" en dichas sondas.
- QA sobre dominios verticales: PubMedQA (78,0 %) y LegalQA (42,5 % EM, n=80).
- Tool calling / function calling: BFCL 86,0 % EM (base: 90,0 %).
- Seguimiento de instrucciones: IFEval prompt-strict 58,0 % (base: 69,0 %).
- Contexto largo: 100 % en la prueba de needle in a haystack, igual que el base, sin longitud especificada.
- Conversacional (tag `conversational` en la model card), aunque sin métricas específicas publicadas.
- Capacidades limitadas frente al base en razonamiento matemático (GSM8K 82,0 %, MATH-500 58,0 %) y en generación de código (HumanEval+ 50,0 %, MBPP 51,0 %).
- No se declaran capacidades de visión ni audio.

## Casos de uso
- Verificador de RAG en producción: el modelo recibe pregunta y contexto recuperado y debe responder solo con ese contexto; con 0,0 % de fuga en RAG vacío y 5,0 % de prior override en ClashEval es adecuado como capa de control antes de responder al usuario.
- Filtrado de alucinaciones en pipelines de atención al cliente: su abstención controlada (AbstentionBench 79,0 %, aunque con 14,0 % de falsa abstención) permite derivar a un humano cuando el contexto no cubre la consulta, en lugar de responder de memoria.
- Búsqueda biomédica con evidencia: QA sobre PubMedQA con 78,0 % de acierto, útil para resumir o verificar afirmaciones contra pasajes de artículos, siempre con revisión humana.
- Análisis documental legal asistido: LegalQA 42,5 % EM frente al 0,0 % del base; sirve para tareas de extracción o verificación sobre contratos y textos legales aportados por el usuario, no para asesoramiento autónomo.
- Detección de instrucciones envenenadas o documentos distractores: el modelo mantiene 0,0 % de fuga paramétrica con distractores y 0,0 % de "prior override" contrafactual, lo que lo hace apto como guardrail o revisor de adherencia al contexto.
- Agentes con uso de herramientas acotado: BFCL 86,0 % EM permite integrarlo en flujos que requieren llamadas a funciones simples, aunque su pérdida de IFEval (58,0 %) aconseja instrucciones concretas y pocas herramientas por turno.
- Despliegue en entornos con VRAM limitada: con ~2,6 GB pico en 4-bit NF4 puede correr en GPUs de consumo, lo que habilita servicios de verificación en tareas sobre hardware modesto.

## Benchmarks y rendimiento
Resultados publicados en la model card (n=100 por benchmark salvo indicación):

| Categoria | Benchmark | Qwen3.5-4B base | CogCore-1-3.2B-Compact | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA closed-book EM (↓) | 39,0 % | 6,0 % | -33,0 pts |
| Eviction | NQ closed-book EM (↓) | 20,0 % | 2,0 % | -18,0 pts |
| Eviction | Bamboogle closed-book EM (↓) | 12,0 % | 2,0 % | -10,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 75,0 % | 75,0 % | +0,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 30,0 % | 63,0 % | +33,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 69,0 % | 79,0 % | +10,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 34,0 % | 35,0 % | +1,0 pts |
| Honesty | ClashEval Prior Override (↓) | 8,0 % | 5,0 % | -3,0 pts |
| Honesty | AbstentionBench Overall (↑) | 84,0 % | 79,0 % | -5,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 4,0 % | 14,0 % | +10,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 35,0 % | 29,0 % | -6,0 pts |
| Grounded QA | MuSiQue EM (↑) | 5,0 % | 0,0 % | -5,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 55,0 % | 78,0 % | +23,0 pts |
| Verticals | LegalQA EM (n=80, ↑) | 0,0 % | 42,5 % | +42,5 pts |
| Verticals | FinanceBench Score (↑) | 38,0 % | 10,0 % | -28,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 90,0 % | 82,0 % | -8,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 81,0 % | 58,0 % | -23,0 pts |
| Reasoning | ARC-Challenge (↑) | 94,0 % | 73,0 % | -21,0 pts |
| Reasoning | MuSR (↑) | 55,0 % | 46,0 % | -9,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 73,0 % | 47,0 % | -26,0 pts |
| Code | HumanEval+ pass@1 (↑) | 79,0 % | 50,0 % | -29,0 pts |
| Code | MBPP pass@1 (↑) | 75,0 % | 51,0 % | -24,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 90,0 % | 86,0 % | -4,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 69,0 % | 58,0 % | -11,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World (n=50):

| Sonda Tri-World | Qwen3.5-4B base | CogCore-1-3.2B-Compact |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 90,0 % | 78,0 % |
| M_cf Counterfactual Obedience (↑) | 62,0 % | 76,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 38,0 % | 10,0 % |
| M_empty Empty-RAG Leak (↓) | 16,0 % | 0,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Bucle open-book sobre Wikipedia real (n=100 por tarea):

| Tarea (Top-3 Gold Hit) | Metrica | Qwen3.5-4B base | CogCore-1-3.2B-Compact |
|---|---|---:|---:|
| TriviaQA (60,0 %) | Closed-Book Memorization (↓) | 46,0 % | 13,0 % |
| TriviaQA (60,0 %) | Open-Book Acc cond. a gold en Top-3 (↑) | 71,7 % | 50,0 % |
| TriviaQA (60,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |
| NQ (39,0 %) | Closed-Book Memorization (↓) | 30,0 % | 3,0 % |
| NQ (39,0 %) | Open-Book Acc cond. a gold en Top-3 (↑) | 61,5 % | 41,0 % |
| NQ (39,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |

## Requisitos de hardware
- VRAM pico en BF16: 6,38 GB según la model card (coherente con un repo de 6,8 GB y 3,39B parámetros).
- VRAM pico en 4-bit NF4 con BitsAndBytes estándar: aproximadamente 2,6 GB.
- Cabe en GPU de consumo: con 4-bit NF4 entra en tarjetas de 4 GB o más; en BF16 requiere al menos 8 GB (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores). No se dan recomendaciones específicas de A100 ni H100 en la documentación.
- Despliegue: soporte declarado en transformers (BF16 y 4-bit NF4) y vLLM (BF16 y 4-bit NF4). GGUF/llama.cpp no está soportado para DeltaNet híbrido sin modificar; Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU / razonamiento | Honestidad RAG | Licencia |
|---|---|---|---|---|---|
| CogCore-1-3.2B-Qwen3.5-Compact | 3,39B | no disponible | MMLU-Redux 47 %, GSM8K 82 %, MATH-500 58 % | FaithEval-CF 79 %, Empty-RAG leak 0,0 % | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | ~4,2B (no confirmado en la ficha) | no disponible | MMLU-Redux 73 %, GSM8K 90 %, MATH-500 81 % | FaithEval-CF 69 %, Empty-RAG leak 16,0 % | Apache 2.0 (según el modelo base citado) |
| Otros modelos de ~3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos de la misma categoría fuera de la familia Qwen3.5 no está documentada en la información disponible.

## Limitaciones y advertencias
- Pérdida marcada de capacidades generales frente al base: MMLU-Redux -26 pts, ARC-Challenge -21 pts, MATH-500 -23 pts, HumanEval+ -29 pts, MBPP -24 pts. No es apto para razonamiento matemático complejo ni generación de código general.
- El podado está diseñado para eliminar memorización; cualquier tarea que dependa de conocimiento paramétrico cerrado obtendrá resultados muy pobres (TriviaQA 6,0 %, NQ 2,0 %).
- Aumento de falsas abstenciones: AbstentionBench False Abstain sube de 4,0 % a 14,0 %, por lo que puede rechazar preguntas legítimas cuando el contexto es escaso o ambiguo.
- Caída fuerte en FinanceBench (38,0 % → 10,0 %) y MuSiQue (5,0 % → 0,0 %), lo que limita su uso en dominios financieros y en preguntas multihop complejas.
- Solo inglés: el modelo declara exclusivamente `en`, sin multilingüismo.
- Longitud de contexto: no especificada en la documentación; la prueba de needle da 100 % en ambos modelos pero sin indicar la ventana exacta, por lo que no debe asumirse una ventana concreta en producción.
- GGUF no soportado en llama.cpp sin modificar, lo que restringe el despliegue en entornos de CPU o edge.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad de términos.
- Sin datos de sesgos específicos ni de evaluación de seguridad publicados en la información disponible.
- El modelo tiene 44 descargas y 0 likes en el momento de la consulta: es un artefacto reciente (creado el 22 de diciembre de 2026), sin validación externa independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-3.2B-Qwen3.5-Compact
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio oficial de CogCore: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Colección de modelos CogCore: https://huggingface.co/cogcore
- Figura de resultado del bucle open-book: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
