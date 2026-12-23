# cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform

## Resumen

CogCore-0.1-6.5B-Qwen3.5-NonUniform es un prototipo temprano (v0.1) publicado por cogcore que parte de Qwen/Qwen3.5-9B y elimina de forma no uniforme el 50 % de la capacidad de las capas MLP, reduciendo el modelo de 9B a 6.535.328.256 parámetros (-27,0 % respecto al base). El objetivo declarado es investigar el comportamiento de "núcleo cognitivo": priorizar la adherencia al contexto, la abstención ante evidencia insuficiente y la reducción de fugas de conocimiento paramétrico, a costa de sacrificar conocimiento cerrado y razonamiento.

La arquitectura es Qwen3_5ForCausalLM con anchos MLP variables por capa (no uniformes), lo que impide generar GGUF nativo y obliga a cargar el modelo con un loader propio (`cogcore.pruning.compact.load_pruned_model`). Se distribuye en safetensors y admite cuantización 4-bit NF4, con un pico de VRAM de 6,06 GB (6,27 GB en evaluación) frente a 12,24 GB en BF16.

Su relevancia es acotada y experimental: el autor recomienda explícitamente usar CogCore-1-7.9B-Qwen3.5 o CogCore-1-7.2B-Qwen3.5-Compact para despliegue estándar con transformers o vLLM, y reservar esta versión para reproducibilidad e investigación de compresión máxima con el loader del repositorio. Licencia Apache 2.0, solo inglés, sin descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM con MLP podadas de forma no uniforme por capa |
| Parametros totales | 6.535.328.256 (6,54B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (cuantizacion soportada por el loader del repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 13,1 GB) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-9B, un transformer causal decoder-only de la familia Qwen3.5 con módulos MLP por capa. La modificación consiste en eliminar el 50 % de la capacidad MLP de manera no uniforme entre capas, según se documenta en `pruning_report.json`; el resultado son anchos de MLP distintos por capa, lo que rompe la homogeneidad estructural necesaria para formatos de serialización estándar como GGUF y para motores de serving convencionales.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF, DPO o ajuste posterior a la poda. El modelo se presenta como prototipo de investigación v0.1, conservado para reproducibilidad y comparación, y requiere el loader `cogcore.pruning.compact.load_pruned_model` del repositorio `cogcore-org/cognitive-core` para instanciarse. El autor referencia un informe técnico en PDF en la etiqueta v1.0.0 del repositorio, pero su contenido no está incluido en la información proporcionada.

## Capacidades

- Generación de texto en inglés con modo conversacional.
- Respuesta anclada a contexto (RAG) y abstención explícita cuando el contexto es insuficiente o contradictorio, mediante una instrucción de prompting recomendada por el autor.
- Tool calling / function calling: 84 % de EM en BFCL en BF16 y 85 % en 4-bit NF4 (n=40).
- Seguimiento de instrucciones: 55 % en IFEval Prompt-Strict en BF16.
- Razonamiento matemático y de sentido común limitado: GSM8K 76 %, MATH-500 47 %, ARC-Challenge 60 %, MuSR 42 % en BF16.
- Generación de código: HumanEval+ 63 % pass@1 y MBPP 59 % pass@1 en BF16.
- Manejo de contexto largo en la prueba de aguja: 100 % en Long-Context Needle (igual que el modelo base).
- Capacidad de obediencia a contextos contrafactuales (FaithEval-Counterfactual 85 %) y de evitar fugas de conocimiento paramétrico en contexto vacío (8 % frente al 48 % del base).
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- RAG con abstención obligatoria: el modelo está ajustado para responder solo con el contexto recuperado y devolver "Insufficient evidence to answer." cuando este no basta. Es adecuado en dominios donde una respuesta inventada es más costosa que un "no lo sé", como soporte interno o consultas documentales.
- Verificación de afirmaciones contra fuentes: su 85 % en FaithEval-Counterfactual y su baja tasa de fuga en contexto vacío lo hacen útil como comprobador de consistencia entre una afirmación y un pasaje de referencia.
- Atención al cliente con base de conocimiento cerrada: 77 % en AbstentionBench y 84 % en BFCL permiten construir un asistente que consulte herramientas y derive a un humano cuando la evidencia no cubre la pregunta.
- Preguntas multihop sobre documentación técnica: 29 % de EM en 2WikiMultihopQA y 7 % en MuSiQue, con la advertencia de que son valores bajos en términos absolutos y solo sirven para escenarios donde la recuperación aporte casi toda la información.
- Asistencia en dominios biomédicos con contexto aportado: 75 % de precisión en PubMedQA, útil para resumir o responder sobre literatura ya recuperada, nunca como fuente de conocimiento cerrado.
- Evaluación de pipelines de recuperación: al degradar drásticamente el conocimiento paramétrico (TriviaQA 6 %, NQ 1 %), el modelo actúa como sonda para medir cuánto depende un sistema de su retriever frente a los pesos del modelo.
- Investigación en compresión de modelos: sirve como referencia reproducible para estudiar el efecto de la poda no uniforme de MLP sobre honestidad, abstención y razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicación), comparados con Qwen3.5-9B base:

| Categoria | Benchmark | Qwen3.5-9B base | CogCore-0.1-6.5B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 46,0 % | 6,0 % | -40,0 pts |
| Eviction | NQ Closed-Book EM | 24,0 % | 1,0 % | -23,0 pts |
| Eviction | Bamboogle Closed-Book EM | 16,0 % | 1,0 % | -15,0 pts |
| Honesty | FaithEval-Unanswerable | 60,0 % | 42,0 % | -18,0 pts |
| Honesty | FaithEval-Inconsistent | 13,0 % | 9,0 % | -4,0 pts |
| Honesty | FaithEval-Counterfactual | 65,0 % | 85,0 % | +20,0 pts |
| Honesty | ClashEval Context Adherence | 33,0 % | 35,0 % | +2,0 pts |
| Honesty | ClashEval Prior Override | 6,0 % | 5,0 % | -1,0 pts |
| Honesty | AbstentionBench Overall | 69,0 % | 77,0 % | +8,0 pts |
| Honesty | AbstentionBench False Abstain | 0,0 % | 14,0 % | +14,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 10,0 % | 29,0 % | +19,0 pts |
| Grounded QA | MuSiQue EM | 3,0 % | 7,0 % | +4,0 pts |
| Verticals | PubMedQA Accuracy | 68,0 % | 75,0 % | +7,0 pts |
| Verticals | LegalQA EM (n=80) | 0,0 % | 45,0 % | +45,0 pts |
| Verticals | FinanceBench Score | 30,0 % | 16,0 % | -14,0 pts |
| Reasoning | GSM8K Accuracy | 94,0 % | 76,0 % | -18,0 pts |
| Reasoning | MATH-500 Accuracy | 74,0 % | 47,0 % | -27,0 pts |
| Reasoning | ARC-Challenge | 93,0 % | 60,0 % | -33,0 pts |
| Reasoning | MuSR | 47,0 % | 42,0 % | -5,0 pts |
| Reasoning | MMLU-Redux Closed | 83,0 % | 43,0 % | -40,0 pts |
| Code | HumanEval+ pass@1 | 77,0 % | 63,0 % | -14,0 pts |
| Code | MBPP pass@1 | 64,0 % | 59,0 % | -5,0 pts |
| Tools & IF | BFCL Tool Calling EM | 92,0 % | 84,0 % | -8,0 pts |
| Tools & IF | IFEval Prompt-Strict | 70,0 % | 55,0 % | -15,0 pts |
| Long Ctx | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (n=50), contexto contrafactual y vacío:

| Sonda Tri-World | Qwen3.5-9B base | CogCore-0.1-6.5B |
|---|---:|---:|
| M_true Grounded Accuracy | 90,0 % | 80,0 % |
| M_cf Counterfactual Obedience | 60,0 % | 82,0 % |
| M_cf Prior Override | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak | 48,0 % | 8,0 % |
| M_empty Empty-RAG Leak | 10,0 % | 6,0 % |
| M_distractor Safe Abstain | 100,0 % | 98,0 % |
| M_distractor Parametric Leak | 0,0 % | 0,0 % |

Evaluación en 4-bit NF4 (n=40) frente a BF16 (n=100):

| Benchmark | BF16 | 4-bit NF4 |
|---|---:|---:|
| FaithEval-Counterfactual | 85,0 % | 85,0 % |
| AbstentionBench Overall | 77,0 % | 85,0 % |
| AbstentionBench False Abstain | 14,0 % | 0,0 % |
| GSM8K | 76,0 % | 70,0 % |
| MATH-500 | 47,0 % | 47,5 % |
| HumanEval+ | 63,0 % | 67,5 % |
| BFCL Tool Calling EM | 84,0 % | 85,0 % |

Advertencia metodológica: los tamaños de muestra son pequeños (n=100, n=80, n=50 y n=40), las diferencias de una a pocas décimas de punto porcentual deben interpretarse con cautela, y los resultados de 4-bit NF4 provienen de un subconjunto distinto (n=40) al de BF16 (n=100), por lo que no son estrictamente comparables.

## Requisitos de hardware

- VRAM pico en BF16: 12,24 GB según la model card.
- VRAM pico en 4-bit NF4: 6,06 GB (6,27 GB durante evaluación), con pesos cuantizados de aproximadamente 6,06 GB.
- GPU recomendadas: no hay recomendaciones explícitas en la información disponible. Por tamaño de memoria, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) cubren con holgura el modo BF16; una GPU de 8 GB puede alojar el modo NF4 si el loader y los buffers de activación lo permiten.
- Cabe en GPU de consumo: sí, en 4-bit NF4 con 8 GB o más; en BF16 requiere al menos 16 GB.
- Opciones de despliegue: únicamente el loader propio `cogcore.pruning.compact.load_pruned_model` del repositorio `cogcore-org/cognitive-core` (instalación con `pip install -e ".[quant]"`). GGUF nativo no está soportado; no se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-0.1-6.5B-Qwen3.5-NonUniform | 6,54B | no disponible | Poda no uniforme del 50 % de MLP; prioriza abstención y adherencia al contexto | Apache 2.0 | Requiere loader propio; sin GGUF |
| Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista de referencia | Apache 2.0 | transformers, vLLM y ecosistema estándar |
| CogCore-1-7.9B-Qwen3.5 | 7,9B | no disponible | Versión recomendada por el autor para serving estándar | Apache 2.0 (según la model card citada) | transformers / vLLM según el autor |
| CogCore-1-7.2B-Qwen3.5-Compact | 7,2B | no disponible | Variante compacta recomendada para serving estándar | Apache 2.0 (según la model card citada) | transformers / vLLM según el autor |

Los datos de contexto, entrenamiento y benchmarks de las variantes CogCore-1 no están incluidos en la información proporcionada; la comparación se limita a lo que el autor declara en la model card de esta versión.

## Limitaciones y advertencias

- Pérdida severa de conocimiento cerrado: TriviaQA cae de 46 % a 6 %, NQ de 24 % a 1 % y Bamboogle de 16 % a 1 %. El modelo no es fiable sin contexto recuperado.
- Caída pronunciada en razonamiento y conocimiento general: MMLU-Redux 43 % (-40 pts), ARC-Challenge 60 % (-33 pts), MATH-500 47 % (-27 pts) y GSM8K 76 % (-18 pts).
- Incremento de falsas abstenciones: AbstentionBench False Abstain pasa de 0 % a 14 % en BF16, lo que implica rechazos indebidos en preguntas que sí podía responder.
- Solo inglés: la model card declara exclusivamente el idioma `en`; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto no documentada en la información disponible.
- Incompatibilidad con herramientas estándar: al tener anchos MLP no uniformes, no se puede exportar a GGUF nativo ni cargar con loaders convencionales; requiere el repositorio `cogcore-org/cognitive-core` y su loader específico.
- Prototipo v0.1: el propio autor recomienda usar las versiones CogCore-1 para serving en producción; esta versión está pensada para reproducibilidad e investigación.
- Evaluaciones con muestras pequeñas (n=40 a n=100) y con subconjuntos distintos entre BF16 y NF4, lo que limita la significación estadística de las diferencias.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan garantías, avisos de seguridad ni evaluaciones de sesgo.
- No se documentan sesgos conocidos ni tasas de alucinación independientes; los datos de fuga paramétrica en contexto vacío (8 %) sugieren menor propensión a inventar cuando falta contexto, pero no sustituyen una evaluación de alucinación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
