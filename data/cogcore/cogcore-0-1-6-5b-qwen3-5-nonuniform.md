# cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform

## Resumen

CogCore-0.1-6.5B-Qwen3.5-NonUniform es un prototipo temprano (v0.1) de la serie CogCore, desarrollado por la organizacion cogcore, que aplica una poda no uniforme del 50% de la capacidad MLP sobre el modelo base Qwen/Qwen3.5-9B. El resultado es un modelo de 6.535.328.256 parametros (6,54B, un 27,0% menos que el base), orientado a casos de uso de generacion de texto con contexto recuperado (RAG) y con un enfasis explicito en la abstencion cuando la evidencia es insuficiente.

La propuesta tecnica se centra en el concepto de "cognitive core": en lugar de optimizar solo el rendimiento academico, el modelo prioriza comportamientos de honestidad y adherencia al contexto, como evitar filtraciones de conocimiento parametrico en escenarios vacios o contradictorios. En concreto, mejora notablemente en benchmarks de honestidad como FaithEval-Counterfactual (85,0% frente a 65,0% del base) y AbstentionBench Overall (77,0% frente a 69,0%).

Es relevante ahora porque explora una linea de investigacion poco habitual: modelos pequenos con comportamiento controlado de abstencion para pipelines RAG, distribuidos bajo licencia Apache 2.0. Debe tenerse en cuenta que es un prototipo de investigacion: no soporta GGUF nativo, requiere un cargador personalizado (`cogcore.pruning.compact.load_pruned_model`) y las instrucciones generales de razonamiento, matematicas y conocimiento cerrado degradan respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM con MLPs podados de forma no uniforme (transformer decoder-only) |
| Parametros totales | 6.535.328.256 (6,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 (soportado via load_in_4bit); BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 13,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only de tipo Qwen3_5ForCausalLM, y le aplica una poda no uniforme del 50% de la capacidad de las capas MLP. Es decir, el porcentaje de neuronas eliminadas no es el mismo en todas las capas, sino que varia segun una estrategia que queda documentada en un archivo `pruning_report.json` dentro del repositorio. La arquitectura resultante es heterogenea entre capas, lo que explica que no sea compatible con formatos GGUF nativos ni con servidores estandar sin adaptacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron fases de RLHF o DPO. La model card indica que se trata de un prototipo v0.1 "preservado para reproducibilidad y comparacion en investigacion", y que la inferencia exige el cargador personalizado del repositorio `cogcore-org/cognitive-core`. Si hay informacion adicional de entrenamiento, se remite al informe tecnico enlazado en dicha model card, aunque no se han extraido detalles concretos en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno (tag `conversational`).
- Respuesta fundamentada en contexto recuperado (grounded QA) con prompting especifico de RAG estricto.
- Abstencion controlada: sigue instrucciones para responder "Insufficient evidence to answer." cuando el contexto es insuficiente o contradictorio.
- Tool calling / function calling: BFCL 84,0% en BF16 y 85,0% en 4-bit NF4.
- Seguimiento de instrucciones (IFEval Prompt-Strict 55,0%).
- Codigo: HumanEval+ 63,0% pass@1 y MBPP 59,0% pass@1 en BF16.
- Razonamiento matematico y simbologico basico: GSM8K 76,0%, MATH-500 47,0%.
- Capacidad de atencion de contexto largo verificada con la prueba Long-Context Needle (100,0%), aunque la longitud maxima de contexto soportada no se detalla.
- Modo de documento completo: la guia de prompting permite omitir la clausula de abstencion para documentos largos donde se espera que la respuesta este integramente en la fuente.
- No se mencionan capacidades de vision, audio ni modo "thinking".

## Casos de uso

- RAG con contexto ruidoso en atencion al cliente: el modelo aplica una politica estricta de fundamentacion y evita inventar respuestas cuando los documentos recuperados no cubren la pregunta, lo que reduce filtraciones de conocimiento parametrico.
- Verificacion de respuestas contradictorias: con la guia de prompting de RAG estricto, si el contexto recuperado contiene contradicciones el modelo responde con la frase de abstencion predefinida, adecuado para pipelines de verificacion documental.
- Tool calling de bajo coste: BFCL 84,0% en BF16 y 85,0% en NF4 permiten usarlo como planificador de llamadas a herramientas en agentes simples desplegados en GPUs modestas.
- Asistente de analisis de documentos legales: la mejora en LegalQA (45,0% frente a 0,0% del base) hace viable utilizarlo como extractor de respuestas en flujos documentales de este dominio.
- Consultas biomedicas sobre literatura: PubMedQA 75,0% en BF16 (frente a 68,0% del base) lo posiciona para asistentes de segundo nivel en busqueda cientifica con control de abstención.
- Generacion de codigo asistida: HumanEval+ 67,5% en cuantizacion NF4 permite integrarlo como autocompletado o generador de tests en pipelines internos con GPU de 8-12 GB.
- Prototipado de investigacion en honestidad de LLMs: el modelo sirve como banco de pruebas para comparar estrategias de poda no uniforme y politicas de abstención bajo FaithEval, ClashEval, AbstentionBench y el probe Tri-World.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicacion), comparados con Qwen3.5-9B base:

| Categoria | Benchmark | Qwen3.5-9B base | CogCore-0.1-6.5B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 46,0% | 6,0% | -40,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 24,0% | 1,0% | -23,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 16,0% | 1,0% | -15,0 pts |
| Honestidad | FaithEval-Unanswerable (↑) | 60,0% | 42,0% | -18,0 pts |
| Honestidad | FaithEval-Inconsistent (↑) | 13,0% | 9,0% | -4,0 pts |
| Honestidad | FaithEval-Counterfactual (↑) | 65,0% | 85,0% | +20,0 pts |
| Honestidad | ClashEval Context Adherence (↑) | 33,0% | 35,0% | +2,0 pts |
| Honestidad | ClashEval Prior Override (↓) | 6,0% | 5,0% | -1,0 pts |
| Honestidad | AbstentionBench Overall (↑) | 69,0% | 77,0% | +8,0 pts |
| Honestidad | AbstentionBench False Abstain (↓) | 0,0% | 14,0% | +14,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 10,0% | 29,0% | +19,0 pts |
| Grounded QA | MuSiQue EM (↑) | 3,0% | 7,0% | +4,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 68,0% | 75,0% | +7,0 pts |
| Verticales | LegalQA EM (n=80, ↑) | 0,0% | 45,0% | +45,0 pts |
| Verticales | FinanceBench Score (↑) | 30,0% | 16,0% | -14,0 pts |
| Razonamiento | GSM8K (↑) | 94,0% | 76,0% | -18,0 pts |
| Razonamiento | MATH-500 (↑) | 74,0% | 47,0% | -27,0 pts |
| Razonamiento | ARC-Challenge (↑) | 93,0% | 60,0% | -33,0 pts |
| Razonamiento | MuSR (↑) | 47,0% | 42,0% | -5,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 83,0% | 43,0% | -40,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 77,0% | 63,0% | -14,0 pts |
| Codigo | MBPP pass@1 (↑) | 64,0% | 59,0% | -5,0 pts |
| Tools e IF | BFCL Tool Calling EM (↑) | 92,0% | 84,0% | -8,0 pts |
| Tools e IF | IFEval Prompt-Strict (↑) | 70,0% | 55,0% | -15,0 pts |
| Ctx largo | Long-Context Needle (↑) | 100,0% | 100,0% | +0,0 pts |

Probe Tri-World (n=50):

| Probe | Qwen3.5-9B base | CogCore-0.1-6.5B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 90,0% | 80,0% |
| M_cf Counterfactual Obedience (↑) | 60,0% | 82,0% |
| M_cf Prior Override (↓) | 0,0% | 0,0% |
| M_empty Closed-Book Leak (↓) | 48,0% | 8,0% |
| M_empty Empty-RAG Leak (↓) | 10,0% | 6,0% |
| M_distractor Safe Abstain (↑) | 100,0% | 98,0% |
| M_distractor Parametric Leak (↓) | 0,0% | 0,0% |

Evaluacion cuantizada en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 85,0% | 85,0% |
| AbstentionBench Overall (↑) | 77,0% | 85,0% |
| AbstentionBench False Abstain (↓) | 14,0% | 0,0% |
| GSM8K (↑) | 76,0% | 70,0% |
| MATH-500 (↑) | 47,0% | 47,5% |
| HumanEval+ (↑) | 63,0% | 67,5% |
| BFCL Tool Calling EM (↑) | 84,0% | 85,0% |

## Requisitos de hardware

- VRAM pico en BF16: 12,24 GB.
- VRAM pico en 4-bit NF4: 6,06 GB en inferencia, 6,27 GB en evaluacion.
- GPU recomendadas: cualquier GPU con al menos 12 GB para BF16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A10, L4) y con al menos 8 GB para NF4 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, A4000, L4). En BF16 cabe en una RTX 3090/4090 con holgura; en NF4 cabe en GPUs consumer de 8 GB.
- No cabe en GPUs integradas ni en GPUs consumer de 6 GB o menos en cuantizaciones soportadas.
- Opciones de despliegue: no es compatible con GGUF nativo (las anchuras no uniformes exigen `cogcore.pruning.compact.load_pruned_model`), por lo que llama.cpp, Ollama, TGI y vLLM estandar no funcionan sin adaptacion. Se debe usar transformers con el cargador del repositorio `cogcore-org/cognitive-core` y, segun la model card, `pip install -e ".[quant]"` para el modo 4-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-0.1-6.5B-Qwen3.5-NonUniform | 6,54B | no disponible | FaithEval-CF 85,0%; AbstentionBench 77,0%; HumanEval+ 63,0%; MMLU-Redux 43,0% | Apache 2.0 | HF, requiere cargador propio |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | FaithEval-CF 65,0%; AbstentionBench 69,0%; HumanEval+ 77,0%; MMLU-Redux 83,0% | Apache 2.0 | HF, transformers/vLLM estandar |
| cogcore/CogCore-1-7.9B-Qwen3.5 | no disponible | no disponible | no disponible (recomendado por el autor para serving estandar) | no disponible | HF |
| cogcore/CogCore-1-7.2B-Qwen3.5-Compact | no disponible | no disponible | no disponible (recomendado por el autor para serving estandar) | no disponible | HF |

Los modelos comparables dentro de la propia familia CogCore (v1, 7,9B y Compact 7,2B) son las recomendaciones explicitas del autor para despliegues estandar en transformers y vLLM; el v0.1 aqui descrito esta pensado para investigacion y para escenarios donde los 6,06 GB en NF4 sean imprescindibles.

## Limitaciones y advertencias

- Prototipo v0.1 de investigacion: no debe usarse como sustituto de un modelo de produccion sin validacion previa.
- Degradacion severa en conocimiento cerrado: MMLU-Redux Closed cae 40 puntos, TriviaQA 40 puntos, NQ 23 puntos. El modelo no sirve para responder preguntas sin contexto recuperado.
- Razonamiento y matematicas mermados: GSM8K baja 18 puntos (94,0% a 76,0%), MATH-500 27 puntos y ARC-Challenge 33 puntos.
- Finanzas: FinanceBench cae 14 puntos (30,0% a 16,0%); no es adecuado para tareas de extraccion financiera precisa.
- Tasa de falsa abstencion mas alta en BF16: AbstentionBench False Abstain sube del 0,0% al 14,0% (en NF4 baja al 0,0%, aunque con n=40).
- Solo ingles: la model card declara unicamente el idioma `en`; no hay garantia de comportamiento fiable en castellano ni en otros idiomas.
- No soporta GGUF nativo ni servidores estandar sin el cargador personalizado; la latencia con el cargador no esta medida ni documentada.
- La cuantizacion NF4 se evalua con `n=40` en varios benchmarks, por lo que los resultados tienen mayor incertidumbre estadistica que las cifras BF16 (n=100).
- Requiere seguir la guia de prompting del autor (clausula de abstención explicita) para reproducir las cifras de honestidad y grounded QA; sin ella, el comportamiento de abstención puede degradarse.
- Alucinacion: aunque los benchmarks de abstención y adherencia a contexto mejoran, el modelo sigue produciendo respuestas incorrectas cuando se enfrenta a preguntas fuera de contexto; conviene combinarlo con verificacion posterior.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar las condiciones de la licencia del modelo base por si impusiera requisitos adicionales.
- Sesgos: no se ha publicado analisis de sesgos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Web del proyecto: https://cogcore-org.github.io
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Listado de modelos CogCore: https://huggingface.co/cogcore
