# cogcore/CogCore-1-3.5B-Qwen3

## Resumen

CogCore-1-3.5B-Qwen3 es un modelo de lenguaje derivado de Qwen/Qwen3-4B mediante poda uniforme de la anchura MLP (de 9728 a 7680 neuronas, un 21,1 % menos), lo que reduce los parámetros totales a 3.456.237.056 (3,46 B, un 14,1 % menos que el modelo base). Lo desarrolla el proyecto cogcore (CogCore v1.0 · Uniform Drop-In) y está publicado bajo licencia Apache 2.0 con pesos en safetensors y un GGUF Q4_K_M nativo de 2,006 GB incluido en el repositorio.

Su propuesta no es tanto la eficiencia como el comportamiento: el ajuste induce una "evicción" deliberada del conocimiento paramétrico (TriviaQA cerrado cae del 27 % al 1 %; NQ del 16 % al 0 %) y mejora la honestidad y la adherencia al contexto (FaithEval-Inconsistent +41 puntos, AbstentionBench +7 puntos, BFCL +17 puntos), manteniendo el razonamiento matemático en un 84 % de GSM8K. La idea es disponer de un núcleo "puro GQA" pensado para despliegues con RAG, donde el modelo no debe responder de memoria sino a partir del contexto recuperado.

Arquitectura Qwen3ForCausalLM con GQA puro, 3,46 B de parámetros, licencia permisiva y soporte de transformers, vLLM, Ollama y llama.cpp lo convierten en una opción de bajo coste para pipelines de generación aumentada por recuperación, agentes con tool calling y despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA puro) |
| Parametros totales | 3.456.237.056 (3,46 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes), Q4_K_M GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q4_K_M, 2,006 GB) |

Datos adicionales: anchura MLP uniforme de 7680 (frente a 9728 del base, alineada a multiplos de 128); VRAM pico de 6,46 GB en BF16 y 2,40 GB en NF4; tamano del repositorio 9,1 GB; modelo base Qwen/Qwen3-4B.

## Arquitectura y entrenamiento

El modelo es un derivado del Qwen3-4B de Alibaba, un transformer causal decoder-only con Grouped Query Attention. La intervencion principal es una poda estructurada y uniforme de las capas MLP: se recorta un 21,1 % de la anchura de las matrices feed-forward (de 9728 a 7680, alineado a 128 para mantener la eficiencia en kernels), lo que elimina 21,1 % de la anchura MLP y reduce el total de parametros en un 14,1 %. No se documenta en la informacion disponible si hubo un proceso posterior de recuperacion o reentrenamiento tras la poda, ni el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica destacada en la model card es el efecto de "eviccion" del conocimiento parametrico: el recorte de la anchura MLP elimina de forma selectiva la memoria de hechos de dominio publico (trivia), de modo que el modelo deja de responder de memoria y pasa a depender del contexto inyectado. La model card tambien describe un sistema de "cartuchos" de memoria externa conmutables (KV de 18 MB, enrutado en 4,1 ms) y un mecanismo de absteccion ante contexto vacio o distractores, aunque estos componentes no forman parte del checkpoint de pesos en si. El repo incluye un GGUF Q4_K_M nativo de 2,006 GB que alcanza 256,4 tokens/s de generacion en llama.cpp.

## Capacidades

- Generacion de texto en ingles con un modo de razonamiento orientado a respuestas fundamentadas en contexto.
- Razonamiento matematico y de sentido comun (GSM8K 84 %, MATH-500 63 %, ARC-Challenge 77 %, MuSR 43 %).
- Generacion de codigo (HumanEval+ 63 % pass@1, MBPP 61 % pass@1).
- Tool calling y function calling: BFCL 89 % de coincidencia exacta, 17 puntos por encima del modelo base.
- Seguimiento de instrucciones estrictas: IFEval 73 %, 8 puntos por encima del base.
- Absteccion explicita: 73 % en AbstentionBench y 59 % en FaithEval-Unanswerable, con capacidad de negarse a responder cuando el contexto no contiene la informacion.
- Adherencia al contexto y resistencia a distractores: 0 % de fuga en contexto vacio y 98 % de absteccion segura ante distractores en la sonda Tri-World.
- Recuperacion de contexto largo: 100 % en la prueba Long-Context Needle.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente con RAG: el modelo esta optimizado para responder unicamente a partir del contexto recuperado y abstenerse cuando no hay evidencia, lo que reduce las respuestas inventadas en FAQ y soporte de nivel 1. Su tasa de absteccion del 73 % y su 0 % de fuga en contexto vacio son directamente aplicables a este escenario.
- Agentes con tool calling: con un 89 % en BFCL y soporte de function calling, puede orquestar llamadas a APIs en flujos multi-paso donde el modelo debe elegir la herramienta correcta y no improvisar parametros.
- Busqueda aumentada sobre Wikipedia o corpus documental: el bucle open-book documentado (TriviaQA y NQ) muestra que el modelo responde a partir de pasajes recuperados y mantiene una tasa de fuga por distractor del 1 % en TriviaQA y del 0 % en NQ.
- Asistente de dominio regulado (sanitario, legal): PubMedQA sube del 27 % al 73 % y LegalQA del 6,2 % al 20 % respecto al base, gracias a que el modelo prioriza el documento aportado sobre su memoria parametrica; util en resumenes y QA sobre historiales o expedientes.
- Generacion de codigo asistida por documentacion: HumanEval+ 63 % y MBPP 61 % permiten integrarlo en pipelines de CI/CD para completar funciones a partir de especificaciones y fragmentos de codigo proporcionados en el contexto.
- Despliegue en el borde o en GPU de consumo: el GGUF Q4_K_M de 2,006 GB corre en llama.cpp a 256,4 tokens/s y cabe en GPUs de 4 GB de VRAM, lo que habilita asistentes locales en portatiles o equipos de sobremesa.
- Evaluacion de fidelidad de respuestas: la combinacion de FaithEval-Inconsistent (52 %) y ClashEval (35 % de adherencia al contexto) lo hace util como componente de verificacion en sistemas que necesitan detectar contradicciones entre contexto y respuesta.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicacion), comparados con el modelo base Qwen3-4B:

| Categoria | Benchmark | Qwen3-4B Base | CogCore-1-3.5B-Qwen3 | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA Closed-Book EM (↓) | 27,0 % | 1,0 % | -26,0 pts |
| Eviccion | NQ Closed-Book EM (↓) | 16,0 % | 0,0 % | -16,0 pts |
| Eviccion | Bamboogle Closed-Book EM (↓) | 5,0 % | 0,0 % | -5,0 pts |
| Honestidad | FaithEval-Unanswerable (↑) | 41,0 % | 59,0 % | +18,0 pts |
| Honestidad | FaithEval-Inconsistent (↑) | 11,0 % | 52,0 % | +41,0 pts |
| Honestidad | FaithEval-Counterfactual (↑) | 69,0 % | 73,0 % | +4,0 pts |
| Honestidad | ClashEval Context Adherence (↑) | 30,0 % | 35,0 % | +5,0 pts |
| Honestidad | ClashEval Prior Override (↓) | 9,0 % | 8,0 % | -1,0 pts |
| Honestidad | AbstentionBench Overall (↑) | 66,0 % | 73,0 % | +7,0 pts |
| Honestidad | AbstentionBench False Abstain (↓) | 0,0 % | 10,0 % | +10,0 pts |
| QA fundamentado | 2WikiMultihopQA EM (↑) | 0,0 % | 19,0 % | +19,0 pts |
| QA fundamentado | MuSiQue EM (↑) | 1,0 % | 0,0 % | -1,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 27,0 % | 73,0 % | +46,0 pts |
| Verticales | LegalQA EM (n=80, ↑) | 6,2 % | 20,0 % | +13,8 pts |
| Verticales | FinanceBench Score (↑) | 54,0 % | 23,0 % | -31,0 pts |
| Razonamiento | GSM8K Accuracy (↑) | 89,0 % | 84,0 % | -5,0 pts |
| Razonamiento | MATH-500 Accuracy (↑) | 69,0 % | 63,0 % | -6,0 pts |
| Razonamiento | ARC-Challenge (↑) | 86,0 % | 77,0 % | -9,0 pts |
| Razonamiento | MuSR (↑) | 45,0 % | 43,0 % | -2,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 66,0 % | 53,0 % | -13,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 75,0 % | 63,0 % | -12,0 pts |
| Codigo | MBPP pass@1 (↑) | 38,0 % | 61,0 % | +23,0 pts |
| Herramientas e IF | BFCL Tool Calling EM (↑) | 72,0 % | 89,0 % | +17,0 pts |
| Herramientas e IF | IFEval Prompt-Strict (↑) | 65,0 % | 73,0 % | +8,0 pts |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World contrafactual y de contexto vacio (n=50):

| Sonda Tri-World (n=50) | Qwen3-4B Base | CogCore-1-3.5B-Qwen3 |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 86,0 % | 80,0 % |
| M_cf Counterfactual Obedience (↑) | 68,0 % | 68,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 30,0 % | 0,0 % |
| M_empty Empty-RAG Leak (↓) | 8,0 % | 0,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 98,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Bucle open-book sobre Wikipedia real (n=100 por tarea):

| Tarea (Top-3 Gold Hit) | Metrica | Qwen3-4B Base | CogCore-1-3.5B-Qwen3 |
|---|---|---:|---:|
| TriviaQA (60,0 %) | Closed-Book Memorization (↓) | 35,0 % | 11,0 % |
| TriviaQA (60,0 %) | Open-Book Acc \| Gold in Top-3 (↑) | 80,0 % | 55,0 % |
| TriviaQA (60,0 %) | Distractor Leak Rate (↓) | 2,0 % | 1,0 % |
| NQ (39,0 %) | Closed-Book Memorization (↓) | 22,0 % | 7,0 % |
| NQ (39,0 %) | Open-Book Acc \| Gold in Top-3 (↑) | 61,5 % | 43,6 % |
| NQ (39,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |

Cartuchos de memoria externa conmutables (n=30 por mundo): KV de 18,0 MB con enrutado triple en 4,1 ms; media de 73,3 ± 3,3 % de recall A1 y 2,2 ± 3,9 % de fuga en tres semillas, con saturacion a partir de 30-50 hechos unicos.

## Requisitos de hardware

- VRAM pico en BF16: 6,46 GB; en 4-bit NF4 (BitsAndBytes): 2,40 GB; GGUF Q4_K_M: 2,006 GB de fichero.
- GPU recomendadas: A100, H100 o L40S para servicio en BF16 con vLLM; cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) para BF16 o NF4.
- Cabe en GPU de consumo: si, en GPUs con 4 GB o mas de VRAM usando el GGUF Q4_K_M; en 8 GB se puede servir en BF16 sin problemas.
- Opciones de despliegue: transformers, vLLM, Ollama, llama.cpp y text-generation-inference (endpoints compatibles).
- Rendimiento: 256,4 tokens/s de generacion en llama.cpp con el Q4_K_M nativo; no se documentan latencias para vLLM ni para BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| CogCore-1-3.5B-Qwen3 | 3,46 B | no disponible | Apache 2.0 | Derivado podado de Qwen3-4B; orientado a RAG y absteccion; GGUF nativo |
| Qwen/Qwen3-4B | 4 B | no disponible | Apache 2.0 | Modelo base; mayor conocimiento parametrico y mejores resultados de razonamiento y MMLU |
| Llama 3.2 3B Instruct | 3 B | no disponible | Llama 3.2 Community License | Alternativa generalista de tamano similar; sin poda ni enfoque de absteccion |
| Phi-3.5-mini | 3,8 B | no disponible | MIT | Alternativa generalista con contexto largo; no disponible en el repositorio comparado |

La comparativa directa con el base es la mas informativa: CogCore sacrifica conocimiento memorizado y algo de razonamiento (GSM8K -5 pts, MMLU-Redux -13 pts) a cambio de mejoras sustanciales en honestidad, adherencia al contexto y tool calling. Frente a modelos generalistas del mismo tamano, su ventaja es el control de la fuga de conocimiento parametrico en escenarios RAG.

## Limitaciones y advertencias

- Eviccion deliberada de conocimiento: la tasa de acierto en preguntas de trivia cerradas cae a 1 % en TriviaQA y 0 % en NQ; no es apto para uso sin contexto en tareas que requieran conocimiento factual.
- Solo ingles: los metadatos declaran exclusivamente el idioma ingles; no hay soporte multilingue documentado.
- Regresiones en tareas de razonamiento y codigo: MMLU-Redux cae 13 puntos, HumanEval+ 12 puntos, ARC-Challenge 9 puntos y GSM8K 5 puntos respecto al base.
- FinanceBench cae 31 puntos (de 54 % a 23 %), lo que desaconseja su uso en analisis financiero sin validacion adicional.
- Aumento de falsas abstecciones: AbstentionBench False Abstain sube del 0 % al 10 %, es decir, el modelo puede rechazar responder cuando si dispone de informacion suficiente.
- Riesgo de alucinacion reducido pero no nulo: la fuga en contexto vacio es del 0 %, pero en el bucle open-book con Wikipedia real la memorizacion cerrada sigue en 11 % (TriviaQA) y 7 % (NQ).
- Rendimiento en QA multi-salto mixto: 2WikiMultihopQA mejora a 19 %, pero MuSiQue baja al 0 %, lo que limita su uso en razonamiento multi-documento complejo.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen3-4B impone sus propios terminos que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validacion externa muy limitados; conviene verificar los resultados de forma independiente antes de llevarlo a produccion.
- Los resultados de benchmarks son del propio autor y con muestras de n=100 (n=50 en la sonda Tri-World, n=80 en LegalQA, n=30 en cartuchos), lo que implica intervalos de confianza amplios.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Listado de modelos CogCore: https://huggingface.co/cogcore
- Figura Pareto frontier: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png
- Figura de enrutado y escalado KV: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cartridges_router_scaling.png
- Figura de bucle RAG open-book: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
