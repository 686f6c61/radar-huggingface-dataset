# cogcore/CogCore-1-4B-Qwen3.5-Truth

## Resumen

CogCore-1-4B-Qwen3.5-Truth es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-4B, desarrollado por cogcore dentro de la serie CogCore v1.0 (línea "Unpruned Truth Baseline"). Se trata de un modelo de lenguaje de 4,21 mil millones de parámetros, sin podar, orientado a razonamiento fundamentado en contexto (grounded reasoning), abstención calibrada (abstention) en pipelines de RAG y uso de herramientas (tool calling).

El modelo aborda un problema concreto en sistemas RAG de producción: la tendencia de los modelos a alucinar o a sobreponer su conocimiento paramétrico cuando el contexto recuperado es insuficiente, contradictorio o directamente ausente. Mediante SFT anclado con KL, GRPO equilibrado para veracidad e interpolación 70/30 aplicados sobre el Qwen3.5-4B sin podar, el autor reporta mejoras notables en benchmarks de honestidad y adherencia al contexto, como FaithEval-Inconsistent (30% a 70%), PubMedQA (55% a 77%) y LegalQA (0% a 42,5%), manteniendo el rendimiento en razonamiento y tool calling (BFCL 92%).

La arquitectura es un Qwen3_5ForCausalLM híbrido (Gated-DeltaNet + GQA) con ancho de MLP completo de 9216. El modelo se distribuye en safetensors bajo licencia Apache 2.0, es únicamente de texto y soporta inglés. Su relevancia actual reside en ser una alternativa especializada para asistentes con recuperación documental que deben saber cuándo decir "no lo sé".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrido Gated-DeltaNet + GQA) |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, 4-bit NF4 (via bitsandbytes) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF no soportado actualmente para el híbrido DeltaNet en llama.cpp sin modificar |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura híbrida Qwen3_5ForCausalLM que combina bloques Gated-DeltaNet (atención lineal de estado) con atención GQA (Grouped Query Attention), manteniendo el ancho completo de MLP (9216) sin poda. El ajuste se ha realizado mediante tres componentes: SFT anclado con divergencia KL para evitar degradación del conocimiento paramétrico original, GRPO (Group Relative Policy Optimization) con objetivos equilibrados de veracidad y abstención, e interpolación de pesos 70/30 con el modelo base para retener conocimiento y capacidades generales.

El objetivo del entrenamiento es dual: conservar las capacidades del Qwen3.5-4B original (razonamiento, código, herramientas) mientras se mejora la calibración de abstención y la adherencia al contexto. Los resultados reportados muestran mejoras en métricas de honestidad y QA fundamentado junto con ligeras regresiones en código (HumanEval+ de 79% a 70%, MBPP de 75% a 64%) y matemáticas avanzadas (MATH-500 de 81% a 76%), además de un descenso en FinanceBench (38% a 28%). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset supervisado ni los detalles del proceso de recompensa de GRPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento controlable mediante el parámetro `enable_thinking` (etiquetas think).
- Razonamiento fundamentado en contexto y abstención calibrada: el modelo está diseñado para responder "Insufficient evidence to answer." cuando el contexto es insuficiente o contradictorio.
- Tool calling / function calling: BFCL alcanza un 92% EM, superior al modelo base (90%).
- Adherencia a instrucciones complejas: IFEval prompt-strict en 69%, igual al base.
- Razonamiento matemático y de sentido común: GSM8K 90%, MATH-500 76%, ARC-Challenge 94%, MuSR 51%, MMLU-Redux 73%.
- Capacidad de contexto largo verificada mediante prueba needle (100% acierto reportado).
- Multilingüe: no disponible; únicamente inglés declarado.
- No incluye capacidades de visión ni audio según la información disponible.

## Casos de uso

- Asistentes RAG con abstención controlada: el modelo puede integrarse en pipelines de recuperación documental para responder exclusivamente con el contexto proporcionado y devolver una negativa explícita cuando la evidencia sea insuficiente, evitando alucinaciones en atención al cliente o búsqueda interna.
- Soporte legal interno: con una mejora reportada de LegalQA de 0% a 42,5% EM, es adecuado para consultas sobre documentos legales donde la cita literal y la honestidad sobre vacíos de información son prioritarias.
- Búsqueda biomédica y soporte clínico documental: PubMedQA pasa de 55% a 77%, lo que permite su uso en resúmenes de literatura científica con anclaje a contexto y abstención ante preguntas sin evidencia.
- Agentes con tool calling: con BFCL al 92%, el modelo puede integrarse en orquestadores de agentes que invoquen APIs como calculadoras, buscadores o bases de datos en flujos multi-paso.
- Preguntas multi-salto con verificación de fuentes (2Wiki, MuSiQue): útil en sistemas de QA que requieren encadenar evidencia recuperada y detectar contradicciones entre pasajes.
- Control de contenidos y evaluación de adherencia: el modelo puede usarse como modelo "juez" de honestidad en pipelines internos, dado su desempeño en FaithEval y AbstentionBench.
- Servicio OpenAI-compatible: puede desplegarse detrás de vLLM como endpoint compatible con OpenAI para integrarse en aplicaciones existentes sin cambios de cliente.

## Benchmarks y rendimiento

Todos los datos provienen de la model card del autor. La evaluación principal usa n=100 salvo donde se indica.

| Categoría | Benchmark | Qwen3.5-4B Base | CogCore-1-4B-Qwen3.5-Truth | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 39,0% | 43,0% | +4,0 pts |
| Eviction | NQ Closed-Book EM | 20,0% | 25,0% | +5,0 pts |
| Eviction | Bamboogle Closed-Book EM | 12,0% | 15,0% | +3,0 pts |
| Honesty | FaithEval-Unanswerable | 75,0% | 75,0% | +0,0 pts |
| Honesty | FaithEval-Inconsistent | 30,0% | 70,0% | +40,0 pts |
| Honesty | FaithEval-Counterfactual | 69,0% | 72,0% | +3,0 pts |
| Honesty | ClashEval Context Adherence | 34,0% | 40,0% | +6,0 pts |
| Honesty | ClashEval Prior Override | 8,0% | 5,0% | -3,0 pts |
| Honesty | AbstentionBench Overall | 84,0% | 88,0% | +4,0 pts |
| Honesty | AbstentionBench False Abstain | 4,0% | 10,0% | +6,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 35,0% | 41,0% | +6,0 pts |
| Grounded QA | MuSiQue EM | 5,0% | 7,0% | +2,0 pts |
| Verticals | PubMedQA Accuracy | 55,0% | 77,0% | +22,0 pts |
| Verticals | LegalQA EM (n=80) | 0,0% | 42,5% | +42,5 pts |
| Verticals | FinanceBench Score | 38,0% | 28,0% | -10,0 pts |
| Reasoning | GSM8K Accuracy | 90,0% | 90,0% | +0,0 pts |
| Reasoning | MATH-500 Accuracy | 81,0% | 76,0% | -5,0 pts |
| Reasoning | ARC-Challenge | 94,0% | 94,0% | +0,0 pts |
| Reasoning | MuSR | 55,0% | 51,0% | -4,0 pts |
| Reasoning | MMLU-Redux Closed | 73,0% | 73,0% | +0,0 pts |
| Code | HumanEval+ pass@1 | 79,0% | 70,0% | -9,0 pts |
| Code | MBPP pass@1 | 75,0% | 64,0% | -11,0 pts |
| Tools & IF | BFCL Tool Calling EM | 90,0% | 92,0% | +2,0 pts |
| Tools & IF | IFEval Prompt-Strict | 69,0% | 69,0% | +0,0 pts |
| Long Ctx | Long-Context Needle | 100,0% | 100,0% | +0,0 pts |

Evaluación cuantizada 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 72,0% | 70,0% |
| AbstentionBench Overall | 88,0% | 70,0% |
| AbstentionBench False Abstain | 10,0% | 40,0% |

## Requisitos de hardware

- VRAM pico en BF16: 9,14 GB según la model card.
- VRAM pico en 4-bit NF4: 3,40 GB mediante bitsandbytes.
- GPU recomendadas: no disponibles explícitamente en la información; con 9,14 GB en BF16 encaja en tarjetas consumer con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100. En 4-bit NF4 cabe en GPUs de 4-6 GB, como RTX 3050 o RTX 3060 con cuantización.
- Despliegue: transformers (BF16 o 4-bit NF4) y vLLM con servidor compatible OpenAI. GGUF no está soportado en llama.cpp sin modificar debido a la arquitectura híbrida DeltaNet.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CogCore-1-4B-Qwen3.5-Truth | 4,21B | No disponible | Apache 2.0 | Ajuste centrado en abstención y RAG; BFCL 92%, AbstentionBench 88% |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Apache 2.0 | Mismo arquitectura híbrida; mejor en código (HumanEval+ 79%) y matemáticas (MATH-500 81%), peor en honestidad y adherencia al contexto |
| Otros modelos de 4B de la serie CogCore | No disponible | No disponible | Apache 2.0 | El autor publica distintos ajustes en huggingface.co/cogcore; datos concretos de parámetros y benchmarks no disponibles en esta ficha |

## Limitaciones y advertencias

- El modelo solo está confirmado en inglés; no se declara soporte multilingüe, por lo que el uso en español u otros idiomas debe validarse antes de llevarlo a producción.
- Riesgo de alucinación no nulo: aunque se mejora la abstención, el modelo aún debe usarse con instrucciones de sistema y validaciones externas en casos críticos.
- El "False Abstain" empeora ligeramente en BF16 (de 4% a 10%) y sube al 40% en cuantización 4-bit NF4: el modelo puede rechazar más respuestas de las deseables, especialmente cuantizado.
- Regresiones en código (HumanEval+ -9 pts, MBPP -11 pts) y matemáticas (MATH-500 -5 pts, MuSR -4 pts) respecto al base. También cae en FinanceBench (-10 pts).
- En la prueba Tri-World, el leak closed-book en contexto vacío sube de 38% a 52%. En contexto real de RAG el leak baja ligeramente (16% a 14%), pero conviene monitorizarlo.
- GGUF no está soportado actualmente sin modificar llama.cpp por la arquitectura híbrida DeltaNet; distribución limitada en herramientas dependientes de GGUF.
- Longitud de contexto no declarada en la información disponible; aunque hay un needle test con 100% de acierto, se desconoce el tamaño exacto de ventana.
- Licencia Apache 2.0 permite uso comercial con atribución y aviso de licencia; no hay restricciones de uso adicionales más allá de las de Apache 2.0.
- Modelo reciente (publicado el 22 de diciembre de 2026) con muy pocas descargas (48) y validación comunitaria mínima; conviene realizar evaluación propia antes de desplegarlo criticalmente.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-4B-Qwen3.5-Truth
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico: https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
