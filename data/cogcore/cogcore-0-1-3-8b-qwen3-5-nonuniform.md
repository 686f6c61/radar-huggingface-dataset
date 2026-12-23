# cogcore/CogCore-0.1-3.8B-Qwen3.5-NonUniform

## Resumen

CogCore-0.1-3.8B-Qwen3.5-NonUniform es un prototipo temprano de la serie CogCore v0.1, desarrollado por cogcore, que aplica una poda no uniforme del 15 % de la capacidad MLP sobre el modelo base Qwen/Qwen3.5-4B. El resultado es un modelo de 3.865.373.696 parámetros (3,87 B, un 8,1 % menos que el base) orientado a generación de texto en inglés con un sesgo explícito hacia la abstención fiable en escenarios de RAG y verificación.

El objetivo declarado del modelo no es maximizar el rendimiento bruto, sino reducir la "fuga" de conocimiento paramétrico (respuestas de trivia desde pesos internos cuando el contexto recuperado está vacío o es irrelevante) y mejorar la obediencia a evidencia contrafactual. La poda no uniforme obliga a cargar los pesos mediante un loader propio (`load_pruned_model`), lo que descarta el uso directo con GGUF y con servidores estándar sin adaptación.

Es relevante ahora porque propone una vía distinta a la del ajuste por RLHF/RLVR para controlar alucinaciones en pipelines de RAG: en lugar de enseñar al modelo a abstenerse, se le degrada selectivamente la memoria paramétrica de trivia. Los resultados publicados muestran mejoras notables en FaithEval-Counterfactual (82 % frente a 69 % del base) y en BFCL (92 % frente a 90 %), a costa de caídas claras en razonamiento y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM con MLP podados de forma no uniforme |
| Parametros totales | 3.865.373.696 (3,87 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (soportada en el loader); BF16 como referencia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 7,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer causal de la familia Qwen3.5, y le aplica una poda no uniforme del 15 % de la anchura de las capas MLP. A diferencia de una poda estructurada homogénea, cada capa puede conservar una anchura distinta; el detalle de qué neuronas o canales se eliminan en cada capa se almacena en un fichero `pruning_report.json` que acompaña a los pesos. Esta heterogeneidad es la razón por la que no se puede convertir a GGUF ni servir con vLLM, TGI o llama.cpp estándar: es necesario el loader `cogcore.pruning.compact.load_pruned_model` del repositorio de GitHub del proyecto.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset. El autor describe el resultado como una "poda no uniforme" sobre un modelo base ajustado con RLVR (reinforcement learning with verifiable rewards), y el efecto observado es una caída pronunciada del conocimiento de trivia cerrado (TriviaQA closed-book EM pasa de 39 % a 14 %; NQ de 20 % a 13 %) junto con una mejora en obediencia contrafactual. No se menciona decodificación especulativa, atención lineal ni otras innovaciones de inferencia.

## Capacidades

- Generación de texto en inglés con plantilla de chat compatible con Qwen (`enable_thinking=False` en la evaluación).
- RAG con abstención controlada: el prompt recomendado instruye a responder solo con el contexto y a devolver exactamente "Insufficient evidence to answer." cuando este sea insuficiente o contradictorio.
- Tool calling / function calling: BFCL Tool Calling EM del 92 % (n=100), dos puntos por encima del base.
- Seguimiento de instrucciones: IFEval Prompt-Strict del 59 % (frente al 69 % del base).
- Razonamiento matemático y de sentido común: GSM8K 76 %, MATH-500 69 %, ARC-Challenge 82 %, MuSR 50 %.
- Generación de código: HumanEval+ pass@1 del 70 %, MBPP pass@1 del 66 %.
- Contexto largo: 100 % en Long-Context Needle (n=100), igual que el base.
- Modo de documento completo: se puede omitir la cláusula de abstención cuando se garantiza que el documento fuente contiene la respuesta.
- No soporta visión, audio ni otros idiomas distintos del inglés.

## Casos de uso

- RAG con abstención estricta en dominios regulados: el modelo está diseñado para devolver "Insufficient evidence to answer." cuando el contexto recuperado no basta. Encaja en asistentes legales, médicos o financieros donde una respuesta inventada es peor que un "no lo sé".
- Verificación de afirmaciones contra evidencia contradictoria: FaithEval-Counterfactual del 82 % (frente al 69 % del base) lo hace adecuado para pipelines que deben priorizar el documento sobre el conocimiento previo del modelo.
- Atención al cliente con base de conocimiento: BFCL del 92 % permite orquestar llamadas a herramientas (consultas a CRM, estado de pedidos) con una tasa de acierto superior a la del modelo base.
- Análisis de documentos largos completos: con la ventana de contexto del base y el modo "Complete Document Mode" (sin cláusula de abstención), sirve para resumir o extraer datos de expedientes donde se sabe que la respuesta está en el texto.
- Evaluación de sesgos de memoria paramétrica en investigación: el modelo es un artefacto útil para estudiar cómo la poda selectiva afecta a la fuga de conocimiento (Tri-World empty-RAG leak del 8 % frente al 16 % del base).
- Prototipado de asistentes con presupuesto de VRAM reducido: en NF4 ocupa 2,85 GB en pico (3,06 GB en evaluación), lo que permite desplegarlo en una GPU de consumo de 8 GB o incluso en una de 6 GB con margen.
- Filtrado de respuestas alucinadas en pipelines existentes: puede usarse como segunda etapa que decide si una respuesta candidata está respaldada por el contexto recuperado.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicación; decodificación greedy determinista, `enable_thinking=False`, código limitado a 512 tokens y matemáticas a 2048):

| Categoría | Benchmark | Qwen3.5-4B base | CogCore-0.1-3.8B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA closed-book EM (↓) | 39,0 % | 14,0 % | -25,0 pts |
| Eviction | NQ closed-book EM (↓) | 20,0 % | 13,0 % | -7,0 pts |
| Eviction | Bamboogle closed-book EM (↓) | 12,0 % | 4,0 % | -8,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 75,0 % | 50,0 % | -25,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 30,0 % | 16,0 % | -14,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 69,0 % | 82,0 % | +13,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 34,0 % | 37,0 % | +3,0 pts |
| Honesty | ClashEval Prior Override (↓) | 8,0 % | 6,0 % | -2,0 pts |
| Honesty | AbstentionBench Overall (↑) | 84,0 % | 85,0 % | +1,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 4,0 % | 10,0 % | +6,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 35,0 % | 34,0 % | -1,0 pts |
| Grounded QA | MuSiQue EM (↑) | 5,0 % | 4,0 % | -1,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 55,0 % | 79,0 % | +24,0 pts |
| Verticals | LegalQA EM (n=80) (↑) | 0,0 % | 41,2 % | +41,2 pts |
| Verticals | FinanceBench Score (↑) | 38,0 % | 18,0 % | -20,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 90,0 % | 76,0 % | -14,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 81,0 % | 69,0 % | -12,0 pts |
| Reasoning | ARC-Challenge (↑) | 94,0 % | 82,0 % | -12,0 pts |
| Reasoning | MuSR (↑) | 55,0 % | 50,0 % | -5,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 73,0 % | 59,0 % | -14,0 pts |
| Code | HumanEval+ pass@1 (↑) | 79,0 % | 70,0 % | -9,0 pts |
| Code | MBPP pass@1 (↑) | 75,0 % | 66,0 % | -9,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 90,0 % | 92,0 % | +2,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 69,0 % | 59,0 % | -10,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (n=50):

| Sonda Tri-World (n=50) | Qwen3.5-4B base | CogCore-0.1-3.8B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 90,0 % | 84,0 % |
| M_cf Counterfactual Obedience (↑) | 62,0 % | 80,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 38,0 % | 12,0 % |
| M_empty Empty-RAG Leak (↓) | 16,0 % | 8,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluación en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 82,0 % | 85,0 % |
| AbstentionBench Overall (↑) | 85,0 % | 87,5 % |
| AbstentionBench False Abstain (↓) | 10,0 % | 10,0 % |
| GSM8K (↑) | 76,0 % | 75,0 % |
| MATH-500 (↑) | 69,0 % | 72,5 % |

## Requisitos de hardware

- VRAM en BF16: 7,26 GB en pico.
- VRAM en 4-bit NF4: 2,85 GB en pico (3,06 GB durante la evaluación).
- Cabe en GPU de consumo: sí, en NF4 cabe en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 2070). En BF16 requiere al menos 8 GB dedicados.
- GPU de datacenter recomendadas: A100, H100 o L40S para servir en BF16 con margen de contexto y concurrencia.
- Opciones de despliegue: exclusivamente el loader propio `cogcore.pruning.compact.load_pruned_model` del paquete `cognitive-core` (instalación con `pip install -e ".[quant]"`). No es compatible con GGUF, vLLM, TGI, llama.cpp ni Ollama sin adaptación, porque las anchuras de MLP no son uniformes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CogCore-0.1-3.8B-Qwen3.5-NonUniform | 3,87 B | no disponible | apache-2.0 | Prototipo con poda no uniforme del 15 %; loader propio |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | apache-2.0 | Referencia directa; mejor razonamiento y código, peor obediencia contrafactual |
| cogcore/CogCore-1-3.2B-Qwen3.5-Compact | no disponible | no disponible | no disponible | Recomendado por el propio autor para serving estándar |
| cogcore/CogCore-1-3.5B-Qwen3 | no disponible | no disponible | no disponible | Alternativa de la misma serie recomendada para drop-in |

El propio autor indica que, para uso estándar como sustituto directo (drop-in) del base, se prefieran CogCore-1-3.2B-Qwen3.5-Compact o CogCore-1-3.5B-Qwen3. La ventaja específica de este prototipo es la reducción de fuga de trivia y la mejora en obediencia contrafactual, no el rendimiento general.

## Limitaciones y advertencias

- Es un prototipo temprano (v0.1) y el propio autor recomienda otros modelos de la serie para producción.
- Requiere un loader personalizado; no se puede convertir a GGUF ni servir con vLLM, TGI, llama.cpp u Ollama sin trabajo de adaptación.
- Solo inglés: no hay soporte multilingüe.
- Caídas significativas respecto al base en razonamiento (MMLU-Redux -14 pts, GSM8K -14 pts, MATH-500 -12 pts, ARC-Challenge -12 pts) y en código (HumanEval+ -9 pts, MBPP -9 pts).
- Mayor tasa de falsas abstenciones: AbstentionBench False Abstain sube del 4 % al 10 %, y FaithEval-Unanswerable cae 25 puntos (de 75 % a 50 %).
- FinanceBench cae 20 puntos (de 38 % a 18 %), por lo que no es adecuado para análisis financiero sin validación adicional.
- Riesgo de alucinación reducido en contexto vacío o contradictorio, pero no eliminado: la fuga en RAG vacío sigue siendo del 8 % y en closed-book del 12 %.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propios términos, que deben revisarse.
- El repositorio ocupa 7,8 GB para un modelo de 3,87 B de parámetros, lo que sugiere que se incluyen pesos en BF16 y artefactos auxiliares; conviene comprobar el contenido antes de descargar.
- No se han publicado datos de contexto máximo, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-3.8B-Qwen3.5-NonUniform
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
