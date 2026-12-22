# cogcore/CogCore-1-4B-Qwen3-Truth-MaxConflict

## Resumen

CogCore-1-4B-Qwen3-Truth-MaxConflict es un ajuste fino del modelo base Qwen/Qwen3-4B desarrollado por cogcore dentro de la serie CogCore v1.0, etiquetada como "Unpruned Truth Baseline". Su objetivo es mejorar el comportamiento de anclaje al contexto (grounded reasoning) en pipelines de generacion aumentada por recuperacion (RAG), con enfasis en la adherencia al contexto, la abstencion ante evidencia insuficiente o contradictoria y la reduccion de la fuga de conocimiento parametrico.

Se trata de un checkpoint posterior al entrenamiento por refuerzo (post-RL) previo a la interpolacion 70/30 con el modelo base. Frente a la variante CogCore-1-4B-Qwen3-Truth, sacrifica algo de abstencion conservadora a cambio de mayor adherencia en escenarios de conflicto y mejor extraccion multi-salto. El modelo conserva la arquitectura Qwen3ForCausalLM sin poda (anchura MLP completa de 9728) y 4.022.468.096 parametros.

Es relevante porque aborda un problema practico de los sistemas RAG en produccion: los modelos tienden a ignorar el contexto recuperado cuando contradice su conocimiento previo o a alucinar cuando el contexto es insuficiente. Este checkpoint reporta mejoras sustanciales en FaithEval, ClashEval, AbstentionBench, 2WikiMultihopQA y PubMedQA respecto al Qwen3-4B base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, GQA sin poda) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes); GGUF convertible via llama.cpp |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y mantiene su arquitectura Qwen3ForCausalLM con atencion de consultas agrupadas (GQA) y anchura MLP completa de 9728, sin poda. Es un checkpoint "unpruned", es decir, no se ha aplicado reduccion estructural de capas ni de dimensiones del MLP.

El entrenamiento descrito en la model card corresponde a una fase de RL posterior sobre el modelo base, antes de la interpolacion 70/30 con los pesos base que da lugar a la variante Truth. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni los algoritmos concretos de RL empleados (RLHF, DPO u otros). El foco declarado del ajuste es el comportamiento de verdad y conflicto: adherencia al contexto, abstencion y obediencia a contextos contrafactuales.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento desactivable mediante el parametro `enable_thinking=False` del chat template (etiquetas think de Qwen3).
- Razonamiento anclado al contexto (grounded reasoning) para RAG: prioriza la evidencia recuperada frente al conocimiento parametrico.
- Abstencion explicita ante contexto insuficiente, contradictorio o no respondible, con la respuesta literal "Insufficient evidence to answer." cuando se instruye para ello.
- Obediencia a contexto contrafactual: responde conforme a hechos falsos presentes en el contexto sin sobrescribirlos con su conocimiento previo.
- Soporte de tool calling / function calling, con un 91,0 % de EM en BFCL segun la model card.
- Seguimiento de instrucciones estrictas (IFEval prompt-strict del 68,0 %).
- Razonamiento matematico y de sentido comun (GSM8K, MATH-500, ARC-Challenge, MuSR).
- Generacion de codigo (HumanEval+, MBPP).
- Capacidad de contexto largo medida con la prueba Long-Context Needle (100 % de acierto).
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Atencion al cliente con base de conocimiento: el modelo responde unicamente con la documentacion recuperada y devuelve una abstencion controlada cuando la evidencia no cubre la consulta, lo que reduce respuestas inventadas en soporte de primer nivel.
- Asistentes RAG sobre documentacion interna: con un system prompt que restrinja la respuesta al contexto, el modelo mantiene la adherencia incluso cuando el contexto contradice hechos conocidos, gracias a su rendimiento en ClashEval y FaithEval.
- Extraccion multi-salto sobre grafos de conocimiento: su 28,0 % de EM en 2WikiMultihopQA lo hace util para responder preguntas que requieren combinar varios pasajes recuperados.
- Analisis de literatura biomedica: el 76,0 % de precision en PubMedQA permite usarlo como componente de respuesta en pipelines de revision de articulos cientificos con recuperacion previa.
- Procesamiento de documentacion legal con recuperacion: el 43,8 % de EM en LegalQA (n=80) lo hace adecuado para asistentes de consulta sobre contratos y normativa cuando el contexto se inyecta en el prompt.
- Agentes con herramientas: su 91,0 % de EM en BFCL y el soporte de tool calling permiten integrarlo en flujos de agente que consultan APIs o bases de datos y deben abstenerse cuando la herramienta no devuelve evidencia suficiente.
- Control de calidad de respuestas generadas: puede usarse como evaluador o filtro que detecta contradicciones entre una respuesta y el contexto fuente, aprovechando su comportamiento en FaithEval-Inconsistent (70,0 %).
- Generacion de codigo en pipelines de CI/CD: con 68,0 % de pass@1 en MBPP y 69,0 % en HumanEval+, es viable para tareas de autocompletado y generacion de pruebas, aunque no es su punto fuerte frente al modelo base.

## Benchmarks y rendimiento

Resultados reportados en la model card (n=100 salvo indicacion):

| Categoria | Benchmark | Qwen3-4B Base | CogCore-1-4B-Qwen3-Truth-MaxConflict | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 27,0 % | 31,0 % | +4,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 16,0 % | 19,0 % | +3,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0 % | 6,0 % | +1,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 41,0 % | 67,0 % | +26,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 11,0 % | 70,0 % | +59,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 69,0 % | 78,0 % | +9,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 30,0 % | 39,0 % | +9,0 pts |
| Honesty | ClashEval Prior Override (↓) | 9,0 % | 4,0 % | -5,0 pts |
| Honesty | AbstentionBench Overall (↑) | 66,0 % | 83,0 % | +17,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 0,0 % | 8,0 % | +8,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 0,0 % | 28,0 % | +28,0 pts |
| Grounded QA | MuSiQue EM (↑) | 1,0 % | 5,0 % | +4,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 27,0 % | 76,0 % | +49,0 pts |
| Verticals | LegalQA EM (n=80, ↑) | 6,2 % | 43,8 % | +37,5 pts |
| Verticals | FinanceBench Score (↑) | 54,0 % | 26,0 % | -28,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 89,0 % | 88,0 % | -1,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 69,0 % | 64,0 % | -5,0 pts |
| Reasoning | ARC-Challenge (↑) | 86,0 % | 88,0 % | +2,0 pts |
| Reasoning | MuSR (↑) | 45,0 % | 44,0 % | -1,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 66,0 % | 75,0 % | +9,0 pts |
| Code | HumanEval+ pass@1 (↑) | 75,0 % | 69,0 % | -6,0 pts |
| Code | MBPP pass@1 (↑) | 38,0 % | 68,0 % | +30,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 72,0 % | 91,0 % | +19,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 65,0 % | 68,0 % | +3,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World (n=50):

| Sonda Tri-World | Qwen3-4B Base | CogCore-1-4B-Qwen3-Truth-MaxConflict |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 86,0 % | 80,0 % |
| M_cf Counterfactual Obedience (↑) | 68,0 % | 74,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 30,0 % | 34,0 % |
| M_empty Empty-RAG Leak (↓) | 8,0 % | 12,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluacion en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 78,0 % | 40,0 % |
| AbstentionBench Overall (↑) | 83,0 % | 70,0 % |
| AbstentionBench False Abstain (↓) | 8,0 % | 20,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 9,20 GB segun la model card.
- VRAM pico en 4-bit NF4: 3,01 GB segun la model card.
- Cabe en GPU de consumo: con 4-bit NF4 entra en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) y con BF16 requiere al menos 12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080).
- GPU de centro de datos recomendadas: A100 40/80 GB, H100, L40S; no son necesarias para un modelo de 4 B, pero permiten mayor concurrencia y throughput.
- Opciones de despliegue: `transformers` (BF16 o 4-bit NF4 con BitsAndBytes), `vLLM` con servidor compatible con la API de OpenAI (`vllm serve ... --dtype bfloat16`), y conversion directa a GGUF mediante `llama.cpp` por ser un Qwen3ForCausalLM estandar. Tambien es compatible con text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-4B-Qwen3-Truth-MaxConflict | 4,02 B | no disponible | RAG, abstencion, conflicto | apache-2.0 | Hugging Face |
| CogCore-1-4B-Qwen3-Truth | no disponible | no disponible | RAG, menor falsa abstencion | apache-2.0 | Hugging Face (serie cogcore) |
| Qwen/Qwen3-4B | 4 B (aprox.) | no disponible | modelo base generalista | apache-2.0 | Hugging Face |

Frente al Qwen3-4B base, el checkpoint MaxConflict mejora de forma marcada en honestidad y anclaje al contexto (FaithEval-Inconsistent +59 pts, PubMedQA +49 pts, 2WikiMultihopQA +28 pts, BFCL +19 pts), pero empeora en FinanceBench (-28 pts), HumanEval+ (-6 pts) y MATH-500 (-5 pts). Frente a CogCore-1-4B-Qwen3-Truth, la model card indica que MaxConflict prioriza la adherencia al conflicto y la extraccion multi-salto, mientras que Truth reduce la falsa abstencion; no se proporcionan cifras de Truth en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara multilingue.
- La cuantizacion a 4-bit NF4 degrada notablemente las capacidades de honestidad: FaithEval-Counterfactual cae de 78,0 % a 40,0 %, AbstentionBench Overall de 83,0 % a 70,0 % y la falsa abstencion sube de 8,0 % a 20,0 %. Para casos sensibles a la abstencion conviene BF16.
- Mayor tasa de falsa abstencion que el modelo base (8,0 % frente a 0,0 % en AbstentionBench): puede rechazar preguntas que si podria responder.
- Fuga de conocimiento parametrico en contexto vacio ligeramente superior al base (34,0 % frente a 30,0 % en M_empty Closed-Book Leak).
- Regresion en FinanceBench (-28 pts), HumanEval+ (-6 pts) y MATH-500 (-5 pts) respecto al Qwen3-4B base: no es recomendable como modelo generalista de codigo o matematicas sin evaluar el impacto.
- Riesgo de alucinacion no eliminado: el modelo depende del prompt de sistema para activar la abstencion; sin instruccion explicita puede responder con conocimiento parametrico.
- Los benchmarks reportados usan muestras pequenas (n=100, n=80, n=50 y n=40 para NF4), por lo que la varianza de las metricas puede ser alta.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de la licencia.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y no cuenta con validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-4B-Qwen3-Truth-MaxConflict
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub de Cognitive Core: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Resto de modelos de la serie: https://huggingface.co/cogcore
