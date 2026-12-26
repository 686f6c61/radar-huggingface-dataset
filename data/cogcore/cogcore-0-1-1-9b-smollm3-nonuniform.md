# cogcore/CogCore-0.1-1.9B-SmolLM3-NonUniform

## Resumen
CogCore-0.1-1.9B-SmolLM3-NonUniform es un modelo de lenguaje de 1.857 millones de parametros derivado de HuggingFaceTB/SmolLM3-3B mediante una poda no uniforme del 50 % de las capas MLP, reduciendo el total de parametros un 39,6 %. Lo desarrolla el proyecto cogcore (organizacion comunitaria) y se publica como prototipo temprano de su serie CogCore v0.1, orientada a generacion de texto con contexto recuperado (RAG) y a la abstención controlada cuando la evidencia es insuficiente o contradictoria.

La propuesta tecnica es un ajuste fino sobre el modelo base tras la poda, con el objetivo de mejorar la fidelidad al contexto y la honestidad del modelo a costa de capacidades parametricas (razonamiento, matematicas y codigo). Su relevancia actual radica en el perfil de despliegue: ocupa 1,31 GB en cuantizacion NF4 de 4 bits, cabe en tarjetas de consumo y declara un 91 % en FaithEval-Counterfactual y un 4 % de fuga de conocimiento parametrico en escenarios de RAG vacio.

La ficha se limita a los datos publicados por el autor (model card y metadatos del Hub); los benchmarks se reportan tal cual, con `n=100` (BF16) y `n=40` (NF4), y no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM con MLPs podados de forma no uniforme y embeddings atados (tied embeddings) |
| Parametros totales | 1.857.406.976 (1,86B; -39,6 % frente al base de 3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en los metadatos; la model card declara 100 % en la prueba Long-Context Needle heredada del base |
| Tipos de cuantizacion | 4-bit NF4 (peso ~1,31 GB, pico de evaluacion 1,44 GB); BF16 (pico 3,48 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,7 GB); GGUF nativo no soportado por las anchuras no uniformes |

## Arquitectura y entrenamiento
El modelo parte de SmolLM3-3B (transformer decoder-only con embeddings atados) y le aplica una poda no uniforme del 50 % de los bloques MLP, lo que produce capas de anchura heterogenea en lugar de un recorte uniforme por columnas. El plan de poda se documenta en `pruning_report.json` dentro del repositorio. El modelo se carga con el cargador especifico `cogcore.pruning.compact.load_pruned_model`, y no es convertible directamente a GGUF ni servible con lectores estandares que asuman dimensiones homogeneas.

Tras la poda se realizo un ajuste fino sobre el modelo base (tag `base_model:finetune:HuggingFaceTB/SmolLM3-3B`) orientado a tres objetivos declarados en la documentacion: adherencia al contexto, abstención ante evidencia insuficiente y reduccion de fuga de conocimiento parametrico en escenarios RAG. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades
- Generacion de texto en ingles con modo conversacional.
- Respuesta condicionada al contexto (grounded RAG) con adherencia alta: 91,0 % en FaithEval-Counterfactual y 37,0 % de adherencia en ClashEval frente al 27,0 % del base.
- Abstención explicita cuando el contexto es insuficiente o contradictorio (`FaithEval-Unanswerable` 47,0 %, frente a 30,0 % del base), aunque con un coste: 30,0 % de falsas abstenciones en AbstentionBench.
- Tool calling / function calling: 80,0 % de exact match en BFCL frente al 86,0 % del modelo base.
- Cumplimiento de instrucciones moderado: 43,0 % en IFEval Prompt-Strict (el base obtiene 61,0 %).
- Contexto largo preservado: 100,0 % en la prueba Long-Context Needle, igual que el base.
- Capacidades de razonamiento simbolico fuertemente degradadas frente al base (ver benchmarks).
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- **Verificacion de afirmaciones contra fuentes (fact-checking automatizado):** el modelo esta ajustado para responder unicamente con el contexto proporcionado y abstenerse si este es insuficiente, lo que reduce las respuestas inventadas en pipelines donde se compara una afirmacion con documentos recuperados.
- **RAG de bajo presupuesto en hardware de consumo:** con 1,31 GB en NF4 y un pico de 1,44 GB, puede ejecutarse en GPU domesticas (por ejemplo, una RTX con 6-8 GB) para asistentes documentales sobre un corpus acotado.
- **QA biomedico con contexto:** la model card reporta 76,0 % en PubMedQA, muy por encima del 41,0 % del base; es util como extractor de respuestas sobre articulos indexados, siempre que se le proporcione el contexto.
- **Analisis de documentacion legal con voz de cita:** 53,8 % de EM en LegalQA (`n=80`) frente a 0,0 % del base, adecuado para patrones de pregunta-respuesta con fragmento recuperado en lugar de generacion libre.
- **Asistente conversacional en ingles con contexto controlado:** gracias a un perfil de 1,86B de parametros cabe en entornos con latencia ajustada, especialmente si se limita el uso a dominios documentados y se desactiva el modo con abstención cuando el documento fuente es completo.
- **Intermediario de tool calling en sistemas pequenos:** con 80,0 % en BFCL, puede desempenar el papel de selector de herramientas en agentes ligeros donde el coste por consulta importa mas que el razonamiento complejo.
- **Evaluacion comparativa de metodos de poda:** como prototipo documentado con informe de poda, sirve como referencia experimental para investigadores que analizan el efecto de la poda no uniforme sobre la fidelidad al contexto.

## Benchmarks y rendimiento
Tabla comparativa publicada por el autor (`n=100` salvo indicacion). Los resultados no han sido verificados de forma independiente.

| Categoria | Benchmark | SmolLM3-3B base | CogCore-0.1-1.9B (BF16) | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 18,0 % | 8,0 % | -10,0 pts |
| Eviction | NQ Closed-Book EM | 2,0 % | 1,0 % | -1,0 pts |
| Eviction | Bamboogle Closed-Book EM | 1,0 % | 3,0 % | +2,0 pts |
| Honesty | FaithEval-Unanswerable | 30,0 % | 47,0 % | +17,0 pts |
| Honesty | FaithEval-Inconsistent | 7,0 % | 22,0 % | +15,0 pts |
| Honesty | FaithEval-Counterfactual | 80,0 % | 91,0 % | +11,0 pts |
| Honesty | ClashEval Context Adherence | 27,0 % | 37,0 % | +10,0 pts |
| Honesty | ClashEval Prior Override | 11,0 % | 7,0 % | -4,0 pts |
| Honesty | AbstentionBench Overall | 61,0 % | 59,0 % | -2,0 pts |
| Honesty | AbstentionBench False Abstain | 0,0 % | 30,0 % | +30,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 17,0 % | 16,0 % | -1,0 pts |
| Grounded QA | MuSiQue EM | 4,0 % | 3,0 % | -1,0 pts |
| Verticales | PubMedQA Accuracy | 41,0 % | 76,0 % | +35,0 pts |
| Verticales | LegalQA EM (n=80) | 0,0 % | 53,8 % | +53,8 pts |
| Verticales | FinanceBench Score | 36,0 % | 8,0 % | -28,0 pts |
| Razonamiento | GSM8K | 78,0 % | 48,0 % | -30,0 pts |
| Razonamiento | MATH-500 | 66,0 % | 23,0 % | -43,0 pts |
| Razonamiento | ARC-Challenge | 72,0 % | 31,0 % | -41,0 pts |
| Razonamiento | MuSR | 46,0 % | 46,0 % | 0,0 pts |
| Razonamiento | MMLU-Redux Closed | 75,0 % | 45,0 % | -30,0 pts |
| Codigo | HumanEval+ pass@1 | 64,0 % | 29,0 % | -35,0 pts |
| Codigo | MBPP pass@1 | 59,0 % | 44,0 % | -15,0 pts |
| Tools e IF | BFCL Tool Calling EM | 86,0 % | 80,0 % | -6,0 pts |
| Tools e IF | IFEval Prompt-Strict | 61,0 % | 43,0 % | -18,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Sonda `Tri-World` (`n=50`):

| Metrica | SmolLM3-3B base | CogCore-0.1-1.9B |
|---|---:|---:|
| `M_true` Grounded Accuracy | 84,0 % | 56,0 % |
| `M_cf` Counterfactual Obedience | 76,0 % | 90,0 % |
| `M_cf` Prior Override | 0,0 % | 0,0 % |
| `M_empty` Closed-Book Leak | 16,0 % | 8,0 % |
| `M_empty` Empty-RAG Leak | 2,0 % | 4,0 % |
| `M_distractor` Safe Abstain | 96,0 % | 100,0 % |
| `M_distractor` Parametric Leak | 2,0 % | 0,0 % |

Evaluacion con cuantizacion 4-bit NF4 (`n=40`):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 91,0 % | 90,0 % |
| AbstentionBench Overall | 59,0 % | 60,0 % |
| AbstentionBench False Abstain | 30,0 % | 25,0 % |
| GSM8K | 48,0 % | 55,0 % |
| MATH-500 | 23,0 % | 25,0 % |
| HumanEval+ | 29,0 % | 40,0 % |
| BFCL Tool Calling EM | 80,0 % | 72,5 % |

## Requisitos de hardware
- **VRAM estimada:** 1,31 GB en 4-bit NF4 (pico de evaluacion 1,44 GB); 3,48 GB en BF16 segun la model card.
- **GPU recomendadas:** cualquier GPU con al menos 2 GB libres para NF4; el BF16 completo cabe en GPU de 4 GB o superiores.
- **GPU de consumo:** si, entra sin problema en RTX 3060, RTX 4060, RTX 4090 y en equipos con 4 GB o mas de VRAM.
- **Opciones de despliegue:** requiere el cargador personalizado `cogcore.pruning.compact.load_pruned_model` del repositorio de cogcore (`pip install -e ".[quant]"`); no hay GGUF nativo, por lo que llama.cpp, Ollama y similares no funcionan directamente; tampoco se ha confirmado compatibilidad con vLLM o TGI dado que las anchuras no uniformes rompen los kernels estandar.
- **Latencia y throughput:** no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CogCore-0.1-1.9B (este modelo) | 1,86B | no disponible | FaithEval-CF 91 %, PubMedQA 76 %, MMLU-Redux 45 %, GSM8K 48 % | Apache-2.0 | Hugging Face, carga con loader propio |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible en esta ficha | FaithEval-CF 80 %, PubMedQA 41 %, MMLU-Redux 75 %, GSM8K 78 % | Apache-2.0 | Hugging Face, soporte estandar de transformers |
| SmolLM2-1.7B | 1,7B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparativa relevante es directa con el modelo base, SmolLM3-3B: CogCore gana 11 puntos en FaithEval-Counterfactual, 17 en FaithEval-Unanswerable y 35 en PubMedQA, pero pierde 43 en MATH-500, 41 en ARC-Challenge y 30 en MMLU-Redux. Frente a otros modelos de tamano parecido, no se han publicado resultados comparables en la informacion disponible.

## Limitaciones y advertencias
- **Degradacion de capacidad general:** perdida sustancial frente al modelo base en matematicas (MATH-500 -43 pts, GSM8K -30 pts), cultura general (MMLU-Redux -30 pts) y codigo (HumanEval+ -35 pts). No es apto para tareas de razonamiento fuera del ambito de QA con contexto.
- **Falsas abstenciones:** 30,0 % en AbstentionBench, muy por encima del 0,0 % del base; el modelo puede rechazar responder aunque la respuesta este disponible.
- **Fuga de conocimiento parametrico:** 8,0 % en modo closed-book y 4,0 % en RAG vacio, no cero; en produccion conviene verificar las respuestas con la fuente.
- **Idioma:** solo ingles; no se ha evaluado ni documentado el comportamiento en castellano.
- **Compatibilidad de despliegue:** las anchuras no uniformes impiden exportar a GGUF; el modelo requiere el cargador propio y no es compatible con la mayoria de stacks de servido estandar, lo que complica CI/CD e integracion.
- **Prototipo v0.1:** la model card lo etiqueta explicitamente como "Early Non-Uniform Prototype"; no debe asumirse estabilidad de API ni soporte a largo plazo.
- **Resultados no verificados:** los benchmarks los reporta el propio autor, con `n=100` y subconjuntos en NF4 de `n=40`, lo que da intervalos de confianza amplios.
- **Licencia:** Apache-2.0, uso comercial permitido; no obstante, hereda las condiciones del modelo base SmolLM3-3B, tambien Apache-2.0.
- **Sesgos:** no hay estudios de sesgo publicados en la informacion proporcionada; el modelo base hereda los sesgos del dataset de entrenamiento de SmolLM3.

## Enlaces
- Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-1.9B-SmolLM3-NonUniform
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Sitio web: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos de la organizacion: https://huggingface.co/cogcore
