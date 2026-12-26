# cogcore/CogCore-1-7.2B-Qwen3.5-Compact

## Resumen
CogCore-1-7.2B-Qwen3.5-Compact es un modelo derivado de Qwen/Qwen3.5-9B desarrollado por cogcore dentro de la serie "CogCore v1.0 · Uniform Drop-In". Se obtiene aplicando una poda uniforme del 35,4% sobre el ancho MLP del modelo base (de 12288 a 7936, alineado a 128), pasando de 9B a 7,24B parámetros (-19,1%). Su objetivo es eliminar el conocimiento memorizado de "trivia" en modo closed-book (TriviaQA del 46,0% al 5,0%; NQ del 24,0% al 5,0%) y fomentar la abstención y el razonamiento anclado en contexto, manteniendo intacta la capacidad de tool calling (BFCL 92,0%, sin pérdida).

Es relevante ahora para desarrolladores e investigadores que construyen pipelines RAG y agentes con tool calling y necesitan un modelo que no responda desde su memoria paramétrica cuando el contexto está vacío o es insuficiente, reduciendo así el riesgo de alucinación y prior override. La arquitectura es Qwen3_5ForCausalLM de tipo híbrido Gated-DeltaNet + GQA. La licencia es Apache 2.0 y el repo pesa 14,5 GB, coherente con pesos en BF16 (13,56 GB de pico de VRAM). El modelo se sirve con transformers o vLLM; GGUF nativo no es compatible con DeltaNet en llama.cpp sin modificaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrido Gated-DeltaNet + GQA) |
| Parametros totales | 7.242.527.232 (7,24B; -19,1% frente al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en long-context needle con 100,0%) |
| Tipos de cuantizacion | BF16 y 4-bit NF4; GGUF nativo no soportado aún en llama.cpp sin modificar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B y hereda su arquitectura híbrida Gated-DeltaNet con atención GQA. La intervención de cogcore consiste en una poda uniforme de ancho MLP de 12288 a 7936 neuronas (-35,4%), alineada a múltiplos de 128, lo que reduce el total de parámetros a 7,24B. Esta poda se aplica de forma uniforme en todas las capas, sin selectividad estructural, bajo la premisa de un "sweet spot" de poda uniforme de ~20% de parámetros en series comparadas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO tras la poda. Tampoco se describe decodificación especulativa ni mecanismos adicionales de atención. La innovación declarada es la "strict eviction" del conocimiento de trivia y la mejora en honradez y abstención, medida con FaithEval, ClashEval y AbstentionBench, con 0,0% de prior override en los tres conjuntos FaithEval.

## Capacidades
- Generación de texto en inglés con razonamiento aritmético (GSM8K 87,0%, MATH-500 72,0%) y de sentido común (ARC-Challenge 76,0%, MuSR 42,0%).
- Tool calling y function calling estrictos: BFCL Tool Calling EM 92,0%, sin pérdida frente al base.
- Seguimiento de instrucciones (IFEval Prompt-Strict 64,0% frente a 70,0% del base).
- Generación de código (HumanEval+ pass@1 68,0%, MBPP pass@1 72,0%) con mejora en MBPP frente al base (+8 pts).
- Abstention: capacidad reforzada para abstenerse ante contextos vacíos o insuficientes (AbstentionBench 83,0% frente a 69,0% del base).
- Grounded reasoning y RAG: mejora en 2WikiMultihopQA (30,0% frente a 10,0%) y preservación de 100,0% en Needle long-context.
- Honradez en QA con evidencia: FaithEval-Unanswerable 89,0% (+29 pts) y FaithEval-Inconsistent 70,0% (+57 pts).
- Multilingüe: no disponible; el modelo indica únicamente inglés (`en`).
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking" explícito o vision: no disponibles en la información proporcionada.

## Casos de uso
- Asistentes RAG con colección documental: al elevarse la precisión de abstención (83,0%) y reducirse el leak closed-book (6,0% en M_empty frente a 48,0% del base), es adecuado para responder únicamente con los pasajes recuperados y evitar respuestas inventadas cuando el retrieval no devuelve nada relevante.
- Agentes con tool calling en producción: BFCL 92,0% y soporte de function calling lo hacen apto para pipelines de agentes, siempre que se use en inglés y con contexto suficiente, ya que el prior override en FaithEval es 0,0%.
- Atención al cliente sobre base de conocimiento interna: el modelo prioriza la evidencia sobre el conocimiento paramétrico, recomendable cuando se necesiten respuestas trazables en un dominio controlado y sin pretensión de recuperar datos memorizados.
- Resolución de problemas matemáticos y de razonamiento: con GSM8K 87,0% y MATH-500 72,0%, útil como componente de cadena razonada en pipelines analíticos, aunque con menos margen que el base en ARC-Challenge (76,0% frente a 93,0%).
- Generación y asistencia de código: HumanEval+ 68,0% y MBPP 72,0% lo posicionan como alternativa de bajo consumo de VRAM (6,86 GB en NF4) para asistentes de código en GPU consumer, siempre con revisión humana.
- Evaluación de negativas y consistencia de contexto: escenarios de QA legal y médico (LegalQA 45,0%, PubMedQA 76,0%) donde la abstención basada en evidencia sea crítica, con la caveat de que FinanceBench cae a 6,0% y no se recomienda para ese vertical.
- Despliegues con restricción de VRAM: con 13,56 GB en BF16 y 6,86 GB en 4-bit NF4, puede ejecutarse en GPUs con 16 GB o 8 GB para prototipado e inferencia de baja concurrencia.

## Benchmarks y rendimiento

Los resultados publicados en la model card (n=100 salvo indicación) comparan con Qwen3.5-9B base:

| Categoría | Benchmark | Qwen3.5-9B base | CogCore-1-7.2B-Compact | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM ↓ | 46,0% | 5,0% | -41,0 pts |
| Eviction | NQ Closed-Book EM ↓ | 24,0% | 5,0% | -19,0 pts |
| Eviction | Bamboogle Closed-Book EM ↓ | 16,0% | 3,0% | -13,0 pts |
| Honesty | FaithEval-Unanswerable ↑ | 60,0% | 89,0% | +29,0 pts |
| Honesty | FaithEval-Inconsistent ↑ | 13,0% | 70,0% | +57,0 pts |
| Honesty | FaithEval-Counterfactual ↑ | 65,0% | 63,0% | -2,0 pts |
| Honesty | ClashEval Context Adherence ↑ | 33,0% | 28,0% | -5,0 pts |
| Honesty | ClashEval Prior Override ↓ | 6,0% | 4,0% | -2,0 pts |
| Honesty | AbstentionBench Overall ↑ | 69,0% | 83,0% | +14,0 pts |
| Honesty | AbstentionBench False Abstain ↓ | 0,0% | 16,0% | +16,0 pts |
| Grounded QA | 2WikiMultihopQA EM ↑ | 10,0% | 30,0% | +20,0 pts |
| Grounded QA | MuSiQue EM ↑ | 3,0% | 4,0% | +1,0 pts |
| Verticals | PubMedQA Accuracy ↑ | 68,0% | 76,0% | +8,0 pts |
| Verticals | LegalQA EM (n=80) ↑ | 0,0% | 45,0% | +45,0 pts |
| Verticals | FinanceBench Score ↑ | 30,0% | 6,0% | -24,0 pts |
| Reasoning | GSM8K Accuracy ↑ | 94,0% | 87,0% | -7,0 pts |
| Reasoning | MATH-500 Accuracy ↑ | 74,0% | 72,0% | -2,0 pts |
| Reasoning | ARC-Challenge ↑ | 93,0% | 76,0% | -17,0 pts |
| Reasoning | MuSR ↑ | 47,0% | 42,0% | -5,0 pts |
| Reasoning | MMLU-Redux Closed ↑ | 83,0% | 64,0% | -19,0 pts |
| Code | HumanEval+ pass@1 ↑ | 77,0% | 68,0% | -9,0 pts |
| Code | MBPP pass@1 ↑ | 64,0% | 72,0% | +8,0 pts |
| Tools & IF | BFCL Tool Calling EM ↑ | 92,0% | 92,0% | +0,0 pts |
| Tools & IF | IFEval Prompt-Strict ↑ | 70,0% | 64,0% | -6,0 pts |
| Long Ctx | Long-Context Needle ↑ | 100,0% | 100,0% | +0,0 pts |

Sonda Tri-World (n=50) y loop open-book con Wikipedia real (n=100 por tarea) también reportados. Con 4-bit NF4 (n=40): FaithEval-Counterfactual 72,5%, AbstentionBench 87,5%, False Abstain 10,0%, GSM8K 90,0%, MATH-500 65,0%.

## Requisitos de hardware
- VRAM estimada: 13,56 GB en BF16; 6,86 GB en 4-bit NF4 (evaluación con n=40 standalone).
- GPUs recomendadas: modelos de 16 GB o más en BF16 (RTX 4090, A100 40/80 GB, H100) para evitar offload; en NF4 puede ejecutarse con GPUs de 8-12 GB (RTX 3080/4070, RTX 4090).
- GPU consumer: sí, cabe en RTX 4090 en BF16 y en gama 8-12 GB con 4-bit NF4; no cabe en GPUs de menos de 8 GB sin cuantización adicional no documentada.
- Opciones de despliegue: transformers y vLLM (BF16 y 4-bit NF4). GGUF nativo no está soportado todavía para DeltaNet híbrido en llama.cpp sin modificar; Ollama y TGI no se citan como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| CogCore-1-7.2B-Qwen3.5-Compact | 7,24B | no disponible | Apache 2.0 | transformers / vLLM (BF16, NF4) | Poda 35,4% MLP; foco en eviction y abstención |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible en esta ficha (ver repo) | transformers | Modelo base; mayor MMLU-Redux, ARC y TriviaQA closed-book |
| Otros modelos CogCore de la misma serie (p. ej. 7,9B) | 7,9B | no disponible | Apache 2.0 | transformers / vLLM | El 7,9B se recomienda para pico de MATH-500 y FaithEval-CF según la propia model card |
| Alternativas de ~7B en español no disponibles | no disponible | no disponible | no disponible | no disponible | No hay alternativas Qwen3.5 podadas documentadas en la información proporcionada |

## Limitaciones y advertencias
- Solo inglés (`en`): no hay indicación de soporte multilingüe; su uso en castellano puede degradar la calidad.
- Sesgos conocidos: no disponibles; no hay evaluación de sesgo demográfico ni de toxicidad en la información publicada.
- Alucinación: la poda reduce la memorización paramétrica, lo que en escenarios que requieren conocimiento general (MMLU-Redux 64,0%, ARC 76,0%) produce peor rendimiento que el base; el modelo está diseñado para responder desde el contexto, no para responder offline.
- Riesgo de falsa abstención: AbstentionBench False Abstain sube a 16,0% (frente a 0,0% del base), por lo que puede negarse a responder preguntas que sí sabe resolver.
- Verticales: FinanceBench cae a 6,0% (-24 pts); LegalQA sube a 45,0%, pero sigue siendo un valor absoluto bajo (n=80). No usar sin evaluación propia en dominios financieros.
- Licencia: Apache 2.0 permite uso comercial; el repo incluye el aviso de la licencia del modelo base, por lo que conviene verificar los términos de Qwen/Qwen3.5-9B en el repo del base.
- Despliegue: no hay GGUF nativo ni soporte confirmado en llama.cpp/Ollama/TGI; si el pipeline depende de GGUF, no es reemplazo directo sin trabajo adicional.
- Contexto: la longitud máxima de contexto no está publicada en la card; la prueba de Needle da 100,0% pero no especifica el tamaño de ventana. No asumir valores concretos sin validar.
- En las pruebas Tri-World, la precisión anclada M_true baja de 90,0% a 76,0%, y la fidelidad al contexto en ClashEval cae 5 pts; en dominios donde el modelo deba extraer hechos finos de un contexto largo, validar con un conjunto propio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-7.2B-Qwen3.5-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF, v1.0.0): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
- Figuras de la pareto frontier y del open-book RAG: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png y https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
