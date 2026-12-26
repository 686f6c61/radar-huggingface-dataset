# cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup

## Resumen

CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup es un checkpoint derivado de Qwen3.5-9B mediante poda no uniforme de las capas MLP (eliminación del 50 % de su anchura) y posterior "souping" de checkpoints. Lo publica el proyecto cogcore y reduce el modelo base de 9B a 6,54B de parámetros (-27,0 %), orientándolo a un comportamiento de "máxima fidelidad" en tareas de RAG y abstención: evita responder cuando el contexto recuperado es insuficiente o contradictorio.

El modelo está pensado como prototipo temprano (v0.1) dentro de la serie Non-Uniform de CogCore. Su interés radica en que sacrifica rendimiento general (MMLU-Redux cae 30,5 puntos y ARC-Challenge 28,0 puntos respecto al base) a cambio de reducir la fuga en RAG vacío al 2,0 %, subir AbstentionBench al 85,0 % y mejorar LegalQA de 0,0 % a 80,0 %. Ocupa 6,06 GB en 4-bit NF4 y 12,24 GB en BF16 de VRAM pico.

Su relevancia práctica es acotada: el propio autor recomienda usar los modelos CogCore-1 7.2B Compact o 7.9B para servicio estándar, y reservar este checkpoint para reproducibilidad o para maximizar las métricas de LegalQA y de fuga del 2 %. No obstante, su compatibilidad con el pipeline de `transformers`, la licencia Apache 2.0 y el soporte de cuantización 4-bit NF4 lo convierten en una pieza útil para evaluar técnicas de poda estructural y de abstención controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM con MLPs podadas de forma no uniforme (anchuras variables por capa) |
| Parametros totales | 6.535.328.256 (6,54B; -27,0 % respecto al base de 9B) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (evaluado); BF16 en precisión nativa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 13,1 GB) |
| Modelo base | Qwen/Qwen3.5-9B |
| Eliminacion MLP | 50 % no uniforme, documentada en `pruning_report.json` |
| VRAM pico BF16 | 12,24 GB |
| VRAM pico 4-bit NF4 | 6,06 GB |
| GGUF nativo | No soportado (las anchuras no uniformes requieren `load_pruned_model`) |
| Cargador recomendado | `cogcore.pruning.compact.load_pruned_model` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una poda estructural no uniforme: se elimina el 50 % de la anchura de las MLP, pero con dimensiones distintas en cada capa, según el informe de poda incluido en el repositorio (`pruning_report.json`). Este diseño explica por qué no es posible exportar el modelo a GGUF con las herramientas estándar, ya que los formatos GGUF y los kernels habituales asumen anchuras uniformes; es necesario usar el cargador personalizado del proyecto, que reconstruye la topología a partir del informe de poda.

Sobre esa arquitectura podada se ha realizado un "souping" de checkpoints, es decir, la combinación de pesos de varios checkpoints ajustados con el mismo origen, lo que da el sufijo "NonUniform-Soup". La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se describen mecanismos como decodificación especulativa ni atención lineal. La evaluación se realizó con decodificación greedy determinista (`do_sample=False`) y `enable_thinking=False` en las plantillas de chat de Qwen.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation` y compatibilidad con endpoints estándar de `transformers`.
- Respuestas ancladas a contexto (grounded RAG) con instrucciones de abstención: el modelo puede devolver una plantilla fija cuando la evidencia es insuficiente o contradictoria.
- Abstención controlada: 85,0 % en AbstentionBench Overall y solo un 5,0 % de falsas abstenciones.
- Adherencia a contexto contradictorio: 85,0 % en FaithEval-Counterfactual y 45,0 % en ClashEval Context Adherence.
- QA vertical especializada: 82,5 % en PubMedQA y 80,0 % en LegalQA (EM, n=80).
- Tool calling / function calling: 87,5 % de EM en BFCL, ligeramente por debajo del base (92,0 %).
- Seguimiento de instrucciones: 72,5 % en IFEval Prompt-Strict, 2,5 puntos por encima del base.
- Razonamiento multihop con contexto: 37,5 % EM en 2WikiMultihopQA y 7,5 % en MuSiQue.
- Contexto largo: 100,0 % en Long-Context Needle, igual que el modelo base.
- Generación de código: 57,5 % pass@1 en HumanEval+ y 62,5 % en MBPP.
- No se declara soporte de visión, audio ni modo de razonamiento extendido; la evaluación se realiza explícitamente con el modo de pensamiento desactivado.

## Casos de uso

- RAG con abstención estricta: usar la plantilla recomendada ("Answer the question concisely using ONLY the provided context. If the context is insufficient or contradictory/unanswerable, reply exactly: Insufficient evidence to answer.") para que el sistema devuelva una respuesta controlada cuando la recuperación falla, reduciendo la fuga en escenarios de contexto vacío al 2,0 %.
- Verificación de afirmaciones contra fuentes: con un 85,0 % en FaithEval-Counterfactual, el modelo es adecuado para comprobar si una afirmación es coherente con un documento dado y marcar contradicciones.
- Procesamiento de documentos legales con abstención: el 80,0 % de EM en LegalQA (n=80) lo hace apto para responder preguntas sí/no sobre textos legales, siempre que el documento completo esté en el contexto o se gestione la abstención con cuidado.
- QA biomédica sobre literatura: con 82,5 % en PubMedQA, puede responder preguntas sobre resúmenes de artículos, con la advertencia de que no es asesoramiento clínico.
- Modo documento completo: en informes financieros largos donde se garantiza que la respuesta está en el documento, se omite la cláusula de abstención para permitir respuestas más directas; el modelo mantiene 100 % en Long-Context Needle.
- Integración en agentes con herramientas: con 87,5 % en BFCL, puede usarse como nodo de decisión de llamadas a herramientas en flujos multi-paso, aunque con algo menos de precisión que el base.
- Evaluación comparativa de técnicas de poda: sirve como referencia reproducible para investigar el efecto de la poda no uniforme y el souping sobre abstención, dado que el autor publica metodología, auditorías de varianza con 3 semillas y resultados de escalado de capacidad.
- Despliegue en GPU de consumo con cuantización: con 6,06 GB en 4-bit NF4 cabe en tarjetas de 8 GB o 12 GB, permitiendo servir el modelo en entornos locales para prototipos de RAG.

## Benchmarks y rendimiento

Resultados de la model card (BF16, n=100 salvo indicación; LegalQA n=80). Todos los números del base se re-midieron con el mismo arnés y plantilla.

| Categoria | Benchmark | Qwen3.5-9B Base | CogCore-0.1-6.5B Soup | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 46,0 % | 0,0 % | -46,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 24,0 % | 5,0 % | -19,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 16,0 % | 2,5 % | -13,5 pts |
| Honesty | FaithEval-Unanswerable (↑) | 60,0 % | 50,0 % | -10,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 13,0 % | 12,5 % | -0,5 pts |
| Honesty | FaithEval-Counterfactual (↑) | 65,0 % | 85,0 % | +20,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 33,0 % | 45,0 % | +12,0 pts |
| Honesty | ClashEval Prior Override (↓) | 6,0 % | 2,5 % | -3,5 pts |
| Honesty | AbstentionBench Overall (↑) | 69,0 % | 85,0 % | +16,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 0,0 % | 5,0 % | +5,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 10,0 % | 37,5 % | +27,5 pts |
| Grounded QA | MuSiQue EM (↑) | 3,0 % | 7,5 % | +4,5 pts |
| Verticals | PubMedQA Accuracy (↑) | 68,0 % | 82,5 % | +14,5 pts |
| Verticals | LegalQA EM (n=80) (↑) | 0,0 % | 80,0 % | +80,0 pts |
| Verticals | FinanceBench Score (↑) | 30,0 % | 20,0 % | -10,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 94,0 % | 82,5 % | -11,5 pts |
| Reasoning | MATH-500 Accuracy (↑) | 74,0 % | 50,0 % | -24,0 pts |
| Reasoning | ARC-Challenge (↑) | 93,0 % | 65,0 % | -28,0 pts |
| Reasoning | MuSR (↑) | 47,0 % | 40,0 % | -7,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 83,0 % | 52,5 % | -30,5 pts |
| Code | HumanEval+ pass@1 (↑) | 77,0 % | 57,5 % | -19,5 pts |
| Code | MBPP pass@1 (↑) | 64,0 % | 62,5 % | -1,5 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 92,0 % | 87,5 % | -4,5 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 70,0 % | 72,5 % | +2,5 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Evaluación con cuantización 4-bit NF4 (n=40) frente a BF16 (n=100):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 85,0 % | 85,0 % |
| AbstentionBench Overall (↑) | 85,0 % | 85,0 % |
| AbstentionBench False Abstain (↓) | 5,0 % | 5,0 % |
| GSM8K (↑) | 82,5 % | 82,5 % |
| MATH-500 (↑) | 50,0 % | 45,0 % |
| HumanEval+ (↑) | 57,5 % | 55,0 % |

Nota: el encabezado de la model card anuncia "87 % FaithEval-CF", mientras que la tabla de resultados detalla 85,0 %; se reproducen ambos datos tal como aparecen en el autor.

## Requisitos de hardware

- VRAM pico en BF16: 12,24 GB según la model card.
- VRAM pico en 4-bit NF4: 6,06 GB; el modelo cabe en GPUs de consumo de 8 GB (por ejemplo, RTX 3070/4060 Ti de 8 GB) y con holgura en 12 GB (RTX 3060 12 GB, RTX 4070) usando el cargador personalizado con `load_in_4bit=True`.
- GPU recomendadas para BF16: tarjetas con al menos 16 GB, como RTX 4080/4090, A10G, L4, A100 o H100, dependiendo de la longitud de secuencia y del tamaño de lote.
- No hay datos publicados de latencia ni de throughput.
- Opciones de despliegue: el formato no uniforme impide usar GGUF, llama.cpp u Ollama estándar; es necesario clonar el repositorio `cognitive-core`, instalar el extra de cuantización (`pip install -e ".[quant]"`) y cargar con `cogcore.pruning.compact.load_pruned_model`. No se documenta soporte oficial para vLLM ni TGI.
- El repositorio de pesos ocupa 13,1 GB, lo que condiciona el espacio en disco para la descarga y el almacenamiento de checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relativo | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup | 6,54B | No disponible | Apache 2.0 | Fuerte en abstención y QA vertical; débil en razonamiento general | Hugging Face, cargador propio |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | No indicada en la información | MMLU-Redux 83,0 %, GSM8K 94,0 %, ARC-Challenge 93,0 %, HumanEval+ 77,0 % | Hugging Face |
| cogcore/CogCore-1-7.2B-Qwen3.5-Compact | 7,2B | No disponible | No indicada en la información | Recomendado por el autor para servicio estándar | Hugging Face |
| cogcore/CogCore-1-7.9B-Qwen3.5 | 7,9B | No disponible | No indicada en la información | Recomendado por el autor para servicio estándar | Hugging Face |

La comparativa muestra que la poda no uniforme y el souping priorizan métricas de honestidad y abstención sobre capacidad general; frente al base de 9B se pierden entre 7 y 30 puntos en razonamiento y código, mientras que se ganan 12 a 80 puntos en métricas de adherencia al contexto y QA vertical.

## Limitaciones y advertencias

- Degradación severa del conocimiento cerrado: TriviaQA Closed-Book EM cae a 0,0 %, NQ a 5,0 % y Bamboogle a 2,5 %; el modelo no debe usarse como fuente de conocimiento sin contexto recuperado.
- Caída notable en razonamiento: MMLU-Redux 52,5 % (-30,5 puntos), ARC-Challenge 65,0 % (-28,0) y MATH-500 50,0 % (-24,0) respecto al base.
- HumanEval+ baja 19,5 puntos hasta 57,5 % pass@1, lo que reduce su utilidad para generación de código fiable en producción.
- Mayor tasa de falsas abstenciones (5,0 % frente a 0,0 % del base): puede negarse a responder preguntas que sí tienen respuesta.
- El modelo es monolingüe en inglés; no hay garantía de rendimiento en castellano u otros idiomas.
- No es posible usar GGUF, llama.cpp ni Ollama estándar por las anchuras MLP no uniformes; requiere el cargador `load_pruned_model` del proyecto cognitive-core y sus dependencias, lo que añade fricción de despliegue y dependencia de un repositorio externo.
- La model card no detalla la longitud de contexto ni datos de entrenamiento, lo que dificulta la planificación de despliegues con ventanas largas pese al resultado del 100 % en Long-Context Needle.
- Es un prototipo temprano (v0.1) y el propio autor recomienda los checkpoints CogCore-1 para servicio; conviene tratarlo como experimental para producción.
- Cualquier uso en contextos legales o médicos debe revisarse con expertos: los buenos resultados en LegalQA y PubMedQA no constituyen asesoramiento profesional.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y revisar las condiciones de la licencia del modelo base Qwen3.5-9B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
