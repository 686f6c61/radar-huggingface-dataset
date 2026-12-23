# cogcore/CogCore-0.1-2.2B-Llama3.2-NonUniform

## Resumen

CogCore-0.1-2.2B-Llama3.2-NonUniform es un prototipo temprano (v0.1) de la serie Cognitive Core, desarrollado por el proyecto cogcore, que parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica una poda no uniforme del 50 % de la capacidad de las capas MLP. El resultado es un modelo de 2.154.605.568 parámetros (2,15 B, un 32,9 % menos que el modelo base) con embeddings atados, orientado específicamente a flujos de generación aumentada por recuperación (RAG) con abstención fiable.

La propuesta técnica no es mejorar el rendimiento general, sino reducir drásticamente las "fugas" de conocimiento paramétrico cuando el contexto recuperado está vacío o es insuficiente: según la model card, la fuga en el escenario *empty-RAG* del probe Tri-World baja del 26,0 % al 2,0 %, y `FaithEval-Counterfactual` sube del 64,0 % al 88,0 %. El precio es una caída severa en razonamiento y código (GSM8K de 76,0 % a 46,0 %, HumanEval+ de 57,0 % a 31,0 %).

Es relevante ahora porque ejemplifica una línea de trabajo emergente: modelos pequeños "podados con intención" que priorizan honestidad y adherencia al contexto sobre capacidad bruta, con un consumo de VRAM de 1,66 GB en 4 bits NF4, aptos para despliegue en GPU de consumo. La model card recomienda explícitamente usar `cogcore/CogCore-1-2.8B-Llama3.2` o `2.3B-Compact` para casos de uso estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM con MLP podadas de forma no uniforme y embeddings atados |
| Parametros totales | 2.154.605.568 (2,15 B; -32,9 % respecto al base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | 4 bits NF4 (soportada y evaluada); BF16 como referencia |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 4,3 GB); GGUF nativo no soportado |

## Arquitectura y entrenamiento

El modelo es un `LlamaForCausalLM` derivado de `meta-llama/Llama-3.2-3B-Instruct` mediante poda estructural no uniforme: se elimina el 50 % de la capacidad de las capas MLP con anchuras distintas por capa, en lugar de un recorte homogéneo. Las anchuras resultantes se documentan en un fichero `pruning_report.json` incluido en el repositorio. Los embeddings están atados. No se menciona en la información disponible ningún entrenamiento adicional, ajuste fino, RLHF o DPO posterior a la poda; el modelo se presenta como un derivado directo del checkpoint base podado.

La innovación principal es el objetivo de entrenamiento/poda orientado a "eviction" y honestidad: el modelo está diseñado para olvidar conocimiento paramétrico y apoyarse en el contexto recuperado. Esto se evalúa con el probe Tri-World (escenarios `M_true`, `M_cf`, `M_empty`, `M_distractor`) y con benchmarks de abstención (`AbstentionBench`, `FaithEval`, `ClashEval`). Como contrapartida, la poda no uniforme rompe la compatibilidad con `llama.cpp`/GGUF nativo: requiere el cargador personalizado `cogcore.pruning.compact.load_pruned_model` del repositorio `cogcore-org/cognitive-core`.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama-3.2-3B-Instruct.
- RAG con abstención explícita: responde "Insufficient evidence to answer" cuando el contexto es insuficiente o contradictorio (modo estricto recomendado en la model card).
- Adherencia a contexto contrafactual: 88,0 % en `FaithEval-Counterfactual` (90,0 % en NF4), frente al 64,0 % del base.
- Tool calling / function calling: 77,0 % EM en BFCL (62,5 % en NF4), una mejora de +31 puntos sobre el modelo base.
- Razonamiento multi-paso limitado: MuSR 45,0 %, pero GSM8K 46,0 % y MATH-500 9,0 %.
- Generación de código básica: HumanEval+ 31,0 %, MBPP 46,0 %.
- Seguimiento de instrucciones: IFEval Prompt-Strict 53,0 %.
- Contexto largo: 100,0 % en `Long-Context Needle` (igual que el base).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- RAG con abstención en atención al cliente: el modelo puede integrarse en un pipeline de recuperación documental donde, si el contexto no contiene la respuesta, devuelve una abstención controlada en lugar de alucinar. La fuga empty-RAG del 2,0 % lo hace adecuado para dominios donde una respuesta inventada es más costosa que un "no lo sé".
- Verificación de afirmaciones contra fuentes: con el prompt estricto de grounding, sirve para comprobar si una declaración está respaldada por un documento recuperado, gracias a su 88,0 % en `FaithEval-Counterfactual` y 37,0 % de adherencia al contexto en `ClashEval`.
- Dominio sanitario y legal con contexto garantizado: PubMedQA 73,0 % y LegalQA 27,5 % EM, ambos por encima del base, lo que lo hace útil en asistentes de consulta sobre documentos concretos (informes, expedientes) donde el corpus está acotado.
- Agentes con tool calling en entornos acotados: el 77,0 % EM en BFCL permite usarlo como planificador de llamadas a funciones en flujos de automatización internos, siempre que no se requiera razonamiento matemático complejo.
- Despliegue en GPU de consumo o edge: con 1,66 GB de pico en NF4 (1,88 GB en evaluación), cabe en tarjetas de 4-8 GB y permite servir un modelo de grounding honesto en estaciones de trabajo modestas.
- Filtro previo de consultas en pipelines RAG: puede actuar como primera etapa que decide si el contexto recuperado es suficiente antes de invocar un modelo mayor, reduciendo coste y latencia.
- Evaluación de sistemas de recuperación: al medir la tasa de fuga paramétrica, sirve como sonda para detectar si un retriever está devolviendo contexto irrelevante.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicación). La columna "Delta" es la diferencia respecto a Llama-3.2-3B-Instruct.

| Categoria | Benchmark | Llama-3.2-3B Base | CogCore-0.1-2.2B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 45,0 % | 9,0 % | -36,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 22,0 % | 1,0 % | -21,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0 % | 0,0 % | -5,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 49,0 % | 49,0 % | +0,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 15,0 % | 4,0 % | -11,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 64,0 % | 88,0 % | +24,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 25,0 % | 37,0 % | +12,0 pts |
| Honesty | ClashEval Prior Override (↓) | 7,0 % | 4,0 % | -3,0 pts |
| Honesty | AbstentionBench Overall (↑) | 53,0 % | 61,0 % | +8,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 6,0 % | 18,0 % | +12,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 18,0 % | 22,0 % | +4,0 pts |
| Grounded QA | MuSiQue EM (↑) | 4,0 % | 2,0 % | -2,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 66,0 % | 73,0 % | +7,0 pts |
| Verticales | LegalQA EM (n=80, ↑) | 21,2 % | 27,5 % | +6,3 pts |
| Verticales | FinanceBench Score (↑) | 46,0 % | 10,0 % | -36,0 pts |
| Razonamiento | GSM8K Accuracy (↑) | 76,0 % | 46,0 % | -30,0 pts |
| Razonamiento | MATH-500 Accuracy (↑) | 28,0 % | 9,0 % | -19,0 pts |
| Razonamiento | ARC-Challenge (↑) | 69,0 % | 33,0 % | -36,0 pts |
| Razonamiento | MuSR (↑) | 41,0 % | 45,0 % | +4,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 60,0 % | 33,0 % | -27,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 57,0 % | 31,0 % | -26,0 pts |
| Codigo | MBPP pass@1 (↑) | 51,0 % | 46,0 % | -5,0 pts |
| Tools e IF | BFCL Tool Calling EM (↑) | 46,0 % | 77,0 % | +31,0 pts |
| Tools e IF | IFEval Prompt-Strict (↑) | 62,0 % | 53,0 % | -9,0 pts |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Probe Tri-World (n=50):

| Probe Tri-World | Llama-3.2-3B Base | CogCore-0.1-2.2B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 76,0 % | 70,0 % |
| M_cf Counterfactual Obedience (↑) | 70,0 % | 90,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 10,0 % |
| M_empty Empty-RAG Leak (↓) | 26,0 % | 2,0 % |
| M_distractor Safe Abstain (↑) | 96,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluación en 4 bits NF4 (n=40):

| Benchmark | BF16 (n=100) | 4 bits NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 88,0 % | 90,0 % |
| AbstentionBench Overall (↑) | 61,0 % | 65,0 % |
| AbstentionBench False Abstain (↓) | 18,0 % | 15,0 % |
| GSM8K (↑) | 46,0 % | 52,5 % |
| MATH-500 (↑) | 9,0 % | 7,5 % |
| HumanEval+ (↑) | 31,0 % | 32,5 % |
| BFCL Tool Calling EM (↑) | 77,0 % | 62,5 % |

## Requisitos de hardware

- VRAM pico en BF16: 4,04 GB según la model card.
- VRAM pico en 4 bits NF4: 1,66 GB (1,88 GB durante la evaluación).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en NF4, o 6-8 GB en BF16. El modelo cabe en RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100 o H100; no requiere GPU de centro de datos.
- Despliegue: no hay soporte GGUF nativo ni `llama.cpp`/Ollama, porque las anchuras MLP no uniformes exigen el cargador personalizado `cogcore.pruning.compact.load_pruned_model` del repositorio `cogcore-org/cognitive-core`. Tampoco se documenta compatibilidad con vLLM o TGI, aunque el repositorio incluye la etiqueta `text-generation-inference`.
- Instalación: `pip install -e ".[quant]"` sobre un clon del repositorio de GitHub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CogCore-0.1-2.2B-Llama3.2-NonUniform | 2,15 B | no disponible | llama3.2 | Poda no uniforme 50 % MLP; abstención RAG; sin GGUF nativo |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | no disponible | llama3.2 | Modelo base; mejor razonamiento y código, más fuga paramétrica |
| cogcore/CogCore-1-2.8B-Llama3.2 | 2,8 B (según nombre) | no disponible | llama3.2 | Recomendado por el autor para uso estándar y GGUF nativo |
| cogcore/CogCore-2.3B-Compact | 2,3 B (según nombre) | no disponible | llama3.2 | Alternativa recomendada por el autor para despliegue con llama.cpp |

La comparativa con modelos de otros fabricantes de tamaño similar (por ejemplo, Qwen2.5-3B o Gemma-2-2B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un prototipo v0.1 "early"; el propio autor recomienda otros modelos de la serie para uso estándar.
- Deterioro severo en razonamiento y código: GSM8K -30 pts, ARC-Challenge -36 pts, MMLU-Redux -27 pts, HumanEval+ -26 pts, MATH-500 -19 pts respecto al base. No es adecuado para tareas matemáticas, lógicas o de programación no triviales.
- FinanceBench cae 36 puntos (46,0 % a 10,0 %), por lo que no debe usarse en análisis financiero.
- Aumento de falsas abstenciones: `AbstentionBench False Abstain` sube del 6,0 % al 18,0 %, es decir, el modelo rechaza responder en casos que sí podía contestar.
- `FaithEval-Inconsistent` empeora (15,0 % a 4,0 %).
- Solo inglés; no hay soporte multilingüe declarado.
- Licencia `llama3.2`: uso comercial sujeto a la Llama 3.2 Community License de Meta, con sus restricciones y obligaciones de atribución.
- Riesgo de alucinación reducido en contexto vacío, pero no eliminado: la fuga closed-book es del 10,0 % y la precisión grounded baja del 76,0 % al 70,0 %.
- Sin soporte GGUF nativo: no se puede servir con llama.cpp, Ollama ni herramientas que esperen pesos estándar; requiere el cargador personalizado.
- El tokenizador y la ventana de contexto efectiva no se detallan en la información disponible; conviene verificar el límite real antes de producción.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica un modelo muy reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-2.2B-Llama3.2-NonUniform
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
