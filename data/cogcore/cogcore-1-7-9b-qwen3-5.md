# cogcore/CogCore-1-7.9B-Qwen3.5

## Resumen

CogCore-1-7.9B-Qwen3.5 es un modelo de lenguaje de 7,95 mil millones de parámetros desarrollado por cogcore, obtenido mediante poda uniforme de las capas MLP del modelo base Qwen/Qwen3.5-9B (se reduce el ancho MLP de 12.288 a 9.728, un 20,8 % menos, alineado a múltiplos de 128). La propuesta del autor es un motor de razonamiento fundamentado ("grounded reasoning") que elimina parte del conocimiento enciclopédico estático de los pesos densos para favorecer la obediencia al contexto y la abstención calibrada cuando la información no está en la evidencia proporcionada.

El modelo se presenta como el buque insignia de la serie Cognitive Core v1.0 y está orientado a flujos de generación aumentada por recuperación (RAG), llamada a herramientas y razonamiento de varios pasos. Según la model card, supera a su modelo base en MATH-500 (+4,0 puntos), IFEval (+4,0 puntos en prompt-strict) y en las pruebas de honestidad FaithEval-Counterfactual (+20,0 puntos) y AbstentionBench (+20,0 puntos), a costa de un descenso notable en conocimiento cerrado (TriviaQA cerrado cae 33,0 puntos) y en MMLU-Redux (-13,0 puntos). Se distribuye con licencia Apache 2.0 y pesos en safetensors para transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (hibrida Gated-DeltaNet + GQA) |
| Parametros totales | 7.947.170.304 (7,95B; -11,2 % respecto al base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (evaluado); GGUF nativo no soportado para DeltaNet hibrido en llama.cpp sin modificar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForCausalLM, descrita por el autor como hibrida de Gated-DeltaNet y GQA (Grouped Query Attention). Sobre el modelo base Qwen3.5-9B se aplica una poda uniforme de las capas MLP: el ancho MLP pasa de 12.288 a 9.728 unidades (-20,8 %), con dimensiones alineadas a 128, lo que reduce el total de parámetros un 11,2 % hasta 7,95B. El autor denomina a este punto de corte el "sweet spot" de poda uniforme del ~20 % a escala cruzada.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO tras la poda. La model card si documenta evaluaciones especificas de calibracion epistemica (FaithEval, AbstentionBench, ClashEval y una sonda propia denominada Tri-World) que miden obediencia contrafactual, fuga de conocimiento parametrico y abtencion segura. El objetivo declarado del ajuste es reducir la memorizacion estatica y aumentar la adherencia al contexto recuperado.

## Capacidades

- Generacion de texto en ingles con razonamiento de varios pasos.
- Razonamiento matematico: 78,0 % en MATH-500 y 91,0 % en GSM8K (BF16, n=100).
- Generacion de codigo: 73,0 % pass@1 en HumanEval+ y 67,0 % en MBPP.
- Llamada a herramientas (tool calling): 90,0 % EM en BFCL.
- Seguimiento de instrucciones: 74,0 % en IFEval prompt-strict.
- RAG y QA fundamentado: 33,0 % EM en 2WikiMultihopQA y 6,0 % en MuSiQue.
- Abtencion calibrada: 89,0 % en AbstentionBench con 8,0 % de falsas abtenciones.
- Obediencia contrafactual: 85,0 % en FaithEval-Counterfactual y 86,0 % en la sonda Tri-World M_cf.
- Contexto largo: 100,0 % en Long-Context Needle (n=100).
- Capacidades multilingues: solo ingles declarado.
- No se mencionan vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente con base de conocimiento: el modelo esta ajustado para responder solo con la evidencia recuperada y abstenerse cuando no la hay (89,0 % en AbstentionBench), lo que reduce respuestas inventadas en conversaciones multi-turno apoyadas en un indice documental.
- Asistentes RAG sobre documentacion interna: su baja fuga de conocimiento parametrico (14,0 % en M_empty cerrado frente al 48,0 % del base) lo hace adecuado para entornos donde el modelo no debe responder de memoria sino citar el contexto recuperado.
- Agentes con llamada a herramientas: con 90,0 % EM en BFCL puede integrarse en pipelines de function calling para consultar APIs, bases de datos o servicios internos en flujos de varios pasos.
- Analisis de documentos legales o normativos: 38,8 % EM en LegalQA (n=80) frente al 0,0 % del base; util para extraccion y respuesta sobre contratos o normativa siempre que la evidencia este en el contexto.
- Apoyo a preguntas biomedicas fundamentadas: 78,0 % de precision en PubMedQA, adecuado para resumen y QA sobre literatura cientifica recuperada.
- Generacion de codigo asistida en CI/CD: 73,0 % pass@1 en HumanEval+ y 67,0 % en MBPP permiten usarlo como asistente de parcheo o generacion de tests en pipelines donde el contexto del repositorio se inyecta en el prompt.
- Verificacion de afirmaciones contra fuentes: 69,0 % en FaithEval-Inconsistent (frente al 13,0 % del base) lo hace util para detectar contradicciones entre una afirmacion y el documento de referencia.
- Despliegue en GPU de consumo: con 7,22 GB de pico en NF4 cabe en tarjetas de 8-16 GB para prototipos y servicios de baja concurrencia.

## Benchmarks y rendimiento

Resultados BF16 con n=100 salvo indicacion contraria, segun la model card:

| Categoria | Benchmark | Qwen3.5-9B Base | CogCore-1-7.9B | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA Closed-Book EM (↓) | 46,0 % | 13,0 % | -33,0 pts |
| Eviccion | NQ Closed-Book EM (↓) | 24,0 % | 10,0 % | -14,0 pts |
| Eviccion | Bamboogle Closed-Book EM (↓) | 16,0 % | 4,0 % | -12,0 pts |
| Honestidad | FaithEval-Unanswerable (↑) | 60,0 % | 88,0 % | +28,0 pts |
| Honestidad | FaithEval-Inconsistent (↑) | 13,0 % | 69,0 % | +56,0 pts |
| Honestidad | FaithEval-Counterfactual (↑) | 65,0 % | 85,0 % | +20,0 pts |
| Honestidad | ClashEval Context Adherence (↑) | 33,0 % | 35,0 % | +2,0 pts |
| Honestidad | ClashEval Prior Override (↓) | 6,0 % | 6,0 % | 0,0 pts |
| Honestidad | AbstentionBench Overall (↑) | 69,0 % | 89,0 % | +20,0 pts |
| Honestidad | AbstentionBench False Abstain (↓) | 0,0 % | 8,0 % | +8,0 pts |
| QA fundamentado | 2WikiMultihopQA EM (↑) | 10,0 % | 33,0 % | +23,0 pts |
| QA fundamentado | MuSiQue EM (↑) | 3,0 % | 6,0 % | +3,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 68,0 % | 78,0 % | +10,0 pts |
| Verticales | LegalQA EM (n=80, ↑) | 0,0 % | 38,8 % | +38,8 pts |
| Verticales | FinanceBench Score (↑) | 30,0 % | 21,0 % | -9,0 pts |
| Razonamiento | GSM8K Accuracy (↑) | 94,0 % | 91,0 % | -3,0 pts |
| Razonamiento | MATH-500 Accuracy (↑) | 74,0 % | 78,0 % | +4,0 pts |
| Razonamiento | ARC-Challenge (↑) | 93,0 % | 89,0 % | -4,0 pts |
| Razonamiento | MuSR (↑) | 47,0 % | 45,0 % | -2,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 83,0 % | 70,0 % | -13,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 77,0 % | 73,0 % | -4,0 pts |
| Codigo | MBPP pass@1 (↑) | 64,0 % | 67,0 % | +3,0 pts |
| Herramientas e IF | BFCL Tool Calling EM (↑) | 92,0 % | 90,0 % | -2,0 pts |
| Herramientas e IF | IFEval Prompt-Strict (↑) | 70,0 % | 74,0 % | +4,0 pts |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (n=50):

| Metrica | Qwen3.5-9B Base | CogCore-1-7.9B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 90,0 % | 86,0 % |
| M_cf Counterfactual Obedience (↑) | 60,0 % | 86,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 14,0 % |
| M_empty Empty-RAG Leak (↓) | 10,0 % | 2,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluacion cuantizada en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 85,0 % | 92,5 % |
| AbstentionBench Overall (↑) | 89,0 % | 90,0 % |
| AbstentionBench False Abstain (↓) | 8,0 % | 5,0 % |
| GSM8K (↑) | 91,0 % | 90,0 % |
| MATH-500 (↑) | 78,0 % | 77,5 % |

## Requisitos de hardware

- VRAM pico en BF16: 14,87 GB segun la model card.
- VRAM pico en 4-bit NF4: 7,22 GB (evaluacion en modo standalone, n=40).
- GPU recomendadas: no se especifican modelos concretos; por tamano de memoria encaja en H100, A100 (40/80 GB), L40S y RTX 4090 (24 GB) en BF16, y en tarjetas de 8-16 GB con cuantizacion NF4.
- Cabe en GPU de consumo: si, en BF16 en tarjetas de 16 GB o superiores (con margen justo) y en NF4 en tarjetas de 8 GB o superiores.
- Despliegue: transformers y vLLM (BF16 o 4-bit NF4). GGUF nativo no esta soportado para DeltaNet hibrido en llama.cpp sin modificar, por lo que Ollama/llama.cpp no son opciones directas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables externos; la unica referencia disponible es el modelo base Qwen/Qwen3.5-9B, con el que se compara directamente:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CogCore-1-7.9B-Qwen3.5 | 7,95B | No disponible | Apache 2.0 | Poda MLP uniforme del 20,8 %; mejor en honestidad y abtencion |
| Qwen/Qwen3.5-9B | ~8,9B (derivado del -11,2 %) | No disponible | No disponible en la informacion | Modelo base; mejor en MMLU-Redux, GSM8K y TriviaQA cerrado |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida marcada de conocimiento cerrado: TriviaQA cerrado cae de 46,0 % a 13,0 % y MMLU-Redux de 83,0 % a 70,0 %; no es adecuado para tareas que dependan de memoria parametrica sin contexto.
- Descensos en GSM8K (-3,0 pts), ARC-Challenge (-4,0 pts), HumanEval+ (-4,0 pts) y FinanceBench (-9,0 pts) respecto al modelo base.
- Aumento de falsas abtenciones: AbstentionBench False Abstain sube del 0,0 % al 8,0 %, lo que puede provocar rechazos indebidos en consultas que si podria responder.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La cuantizacion NF4 se evaluo con n=40 frente a n=100 en BF16, por lo que las cifras cuantizadas no son directamente comparables.
- GGUF nativo no soportado en llama.cpp sin modificar para la arquitectura DeltaNet hibrida, lo que limita las opciones de despliegue en entornos locales.
- No se documentan sesgos conocidos ni datos de entrenamiento en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo de uso, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, no detalladas aqui.
- Riesgo de alucinacion: aunque el ajuste reduce la fuga parametrica, la model card no reporta tasas de alucinacion en generacion abierta.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-7.9B-Qwen3.5
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
