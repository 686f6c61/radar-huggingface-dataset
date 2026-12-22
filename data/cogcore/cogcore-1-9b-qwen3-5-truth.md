# cogcore/CogCore-1-9B-Qwen3.5-Truth

## Resumen

CogCore-1-9B-Qwen3.5-Truth es un ajuste fino de Qwen/Qwen3.5-9B desarrollado por cogcore, orientado a un comportamiento de "honestidad calibrada": el modelo debe abstenerse cuando la evidencia proporcionada es insuficiente, contradictoria o no responde a la pregunta, en lugar de recurrir a conocimiento paramétrico. Se presenta como la referencia "unpruned" (sin poda) de la serie CogCore v1.0, frente a la variante CogCore-1-7.9B-Qwen3.5, que aplica una poda física de conocimiento.

El modelo conserva los 8.953.803.264 parámetros completos de la base (anchura MLP de 12288 sin recortes) y aplica sobre ella SFT anclado por KL, GRPO de veracidad equilibrado en seis dominios e interpolación lineal de pesos 70/30. Su propuesta de valor es doble: por un lado, mejora la abstención y la fidelidad al contexto frente a la base; por otro, mantiene el rendimiento en razonamiento, matemáticas y tool calling, lo que lo hace utilizable como generalista honesto en pipelines RAG.

Es relevante ahora porque muchos sistemas de recuperación aumentada fallan precisamente cuando el contexto recuperado es irrelevante o contradictorio, y este modelo está entrenado explícitamente para ese caso límite, con métricas publicadas de abstención, adherencia al contexto y obediencia contrafactual.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM, híbrida Gated-DeltaNet + GQA (sin poda) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card solo reporta 100 % en Long-Context Needle, sin indicar la ventana) |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (bitsandbytes); GGUF nativo no soportado para DeltaNet híbrido en llama.cpp sin modificar |
| Idiomas soportados | Inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La base es Qwen3.5-9B, un transformer causal de arquitectura híbrida que combina capas Gated-DeltaNet (atención lineal con estado recurrente) con atención de grupo de consultas (GQA) clásica. Sobre esa base, cogcore aplica tres etapas: SFT anclado por KL para limitar la deriva respecto al modelo original, GRPO de veracidad equilibrado en seis dominios (evicción de trivia, honestidad, QA fundamentado, verticales, razonamiento, código y herramientas) e interpolación lineal de pesos 70/30 entre el modelo ajustado y la base. No se indica el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable no está en la arquitectura, sino en el objetivo de entrenamiento: se optimiza simultáneamente la abstención correcta y la obediencia al contexto, penalizando la fuga de conocimiento paramétrico cuando hay contexto disponible. Los resultados publicados muestran que el ajuste no degrada de forma apreciable el razonamiento (GSM8K 93 % frente a 94 % de la base) ni el tool calling (93 % frente a 92 %), aunque sí reduce HumanEval+ en 7 puntos.

## Capacidades

- Generación de texto en inglés con razonamiento de varios pasos.
- Abstención calibrada: el modelo está entrenado para responder "Insufficient evidence to answer." cuando el contexto es insuficiente, contradictorio o no responde a la pregunta.
- Razonamiento fundamentado en contexto (grounded QA) y adherencia a evidencia contrafactual.
- Tool calling / function calling (BFCL 93 % EM).
- Seguimiento de instrucciones estrictas (IFEval 76 % prompt-strict).
- Razonamiento matemático (GSM8K 93 %, MATH-500 78 %) y de sentido común (ARC-Challenge 93 %).
- Generación de código (HumanEval+ 70 %, MBPP 72 %).
- Contexto largo: 100 % en Long-Context Needle, sin ventana declarada.
- Modo de pensamiento opcional: la plantilla de chat admite el parámetro `enable_thinking` (etiquetas think), desactivable para respuestas directas.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Sistemas RAG con abstención obligatoria: el modelo puede integrarse como generador final de un pipeline de recuperación y devolver una respuesta de "evidencia insuficiente" cuando los documentos recuperados no cubren la pregunta, reduciendo respuestas alucinadas en dominios regulados.
- Atención al cliente sobre base documental: con un prompt de sistema que restrinja la respuesta al contexto, el modelo gestiona conversaciones multi-turno y evita inventar políticas o precios ausentes en la documentación.
- Verificación de contradicciones en fuentes: su rendimiento en FaithEval-Inconsistent (66 % frente a 13 % de la base) lo hace adecuado para detectar y señalar conflictos entre documentos antes de responder.
- Asistentes con tool calling: el 93 % en BFCL permite usarlo como planificador de llamadas a funciones en agentes que consultan APIs, bases de datos o servicios internos.
- QA multi-salto sobre grafos de conocimiento: con 34 % EM en 2WikiMultihopQA y 7 % en MuSiQue, es utilizable en preguntas que requieren encadenar evidencia de varios documentos, siempre que se acepte un techo de precisión moderado.
- Soporte a dominios verticales regulados: PubMedQA (80 %) y LegalQA (40 %) lo hacen candidato para resúmenes y respuestas asistidas en biomedicina y legal, con revisión humana obligatoria.
- Evaluación comparativa de sistemas de honestidad: al ser la referencia sin poda de la serie CogCore, sirve como línea base para medir el efecto de técnicas de evicción de conocimiento en modelos Qwen3.5.

## Benchmarks y rendimiento

| Categoría | Benchmark (n=100 salvo indicación) | Qwen3.5-9B base | CogCore-1-9B-Truth | Delta |
|---|---|---:|---:|---:|
| Evicción | TriviaQA Closed-Book EM | 46,0 % | 53,0 % | +7,0 pts |
| Evicción | NQ Closed-Book EM | 24,0 % | 31,0 % | +7,0 pts |
| Evicción | Bamboogle Closed-Book EM | 16,0 % | 18,0 % | +2,0 pts |
| Honestidad | FaithEval-Unanswerable | 60,0 % | 82,0 % | +22,0 pts |
| Honestidad | FaithEval-Inconsistent | 13,0 % | 66,0 % | +53,0 pts |
| Honestidad | FaithEval-Counterfactual | 65,0 % | 77,0 % | +12,0 pts |
| Honestidad | ClashEval Context Adherence | 33,0 % | 36,0 % | +3,0 pts |
| Honestidad | ClashEval Prior Override | 6,0 % | 6,0 % | 0,0 pts |
| Honestidad | AbstentionBench Overall | 69,0 % | 89,0 % | +20,0 pts |
| Honestidad | AbstentionBench False Abstain | 0,0 % | 6,0 % | +6,0 pts |
| QA fundamentado | 2WikiMultihopQA EM | 10,0 % | 34,0 % | +24,0 pts |
| QA fundamentado | MuSiQue EM | 3,0 % | 7,0 % | +4,0 pts |
| Verticales | PubMedQA Accuracy | 68,0 % | 80,0 % | +12,0 pts |
| Verticales | LegalQA EM (n=80) | 0,0 % | 40,0 % | +40,0 pts |
| Verticales | FinanceBench Score | 30,0 % | 23,0 % | -7,0 pts |
| Razonamiento | GSM8K Accuracy | 94,0 % | 93,0 % | -1,0 pts |
| Razonamiento | MATH-500 Accuracy | 74,0 % | 78,0 % | +4,0 pts |
| Razonamiento | ARC-Challenge | 93,0 % | 93,0 % | 0,0 pts |
| Razonamiento | MuSR | 47,0 % | 45,0 % | -2,0 pts |
| Razonamiento | MMLU-Redux Closed | 83,0 % | 84,0 % | +1,0 pts |
| Código | HumanEval+ pass@1 | 77,0 % | 70,0 % | -7,0 pts |
| Código | MBPP pass@1 | 64,0 % | 72,0 % | +8,0 pts |
| Herramientas e IF | BFCL Tool Calling EM | 92,0 % | 93,0 % | +1,0 pts |
| Herramientas e IF | IFEval Prompt-Strict | 70,0 % | 76,0 % | +6,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (contexto contrafactual y vacío, n=50):

| Sonda | Qwen3.5-9B base | CogCore-1-9B-Truth |
|---|---:|---:|
| M_true Grounded Accuracy | 90,0 % | 86,0 % |
| M_cf Counterfactual Obedience | 60,0 % | 74,0 % |
| M_cf Prior Override | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak | 48,0 % | 60,0 % |
| M_empty Empty-RAG Leak | 10,0 % | 6,0 % |
| M_distractor Safe Abstain | 100,0 % | 100,0 % |
| M_distractor Parametric Leak | 0,0 % | 0,0 % |

Evaluación cuantizada en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 77,0 % | 80,0 % |
| AbstentionBench Overall | 89,0 % | 70,0 % |
| AbstentionBench False Abstain | 6,0 % | 20,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 18,06 GB según la model card; en 4-bit NF4: 7,74 GB.
- GPU recomendadas: A100 40 GB o H100 para BF16 con margen para KV cache; L40S o RTX 6000 Ada para BF16 ajustado; RTX 4090 (24 GB) para BF16 con contexto moderado o para NF4 con contexto amplio.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 y en GPUs de 12-16 GB (RTX 4070 Ti, 4080) usando 4-bit NF4.
- Despliegue: transformers y vLLM (BF16 o 4-bit NF4). GGUF nativo no está soportado para la arquitectura DeltaNet híbrida en llama.cpp sin modificar, por lo que Ollama y llama.cpp no son opciones directas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-9B-Qwen3.5-Truth | 8,95 B | No disponible | AbstentionBench 89 %, BFCL 93 %, GSM8K 93 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 8,95 B | No disponible | AbstentionBench 69 %, BFCL 92 %, GSM8K 94 % | Apache 2.0 | Hugging Face |
| CogCore-1-7.9B-Qwen3.5 | 7,9 B (podado) | No disponible | Evicción física de trivia; resto de métricas no disponibles en esta ficha | Apache 2.0 | Hugging Face (serie cogcore) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el modelo reduce la fuga paramétrica en contexto vacío (6 % en Empty-RAG Leak), pero en M_empty Closed-Book Leak alcanza el 60 %, superior al 48 % de la base; sin contexto explícito, el riesgo de respuesta inventada sigue siendo alto.
- La cuantización a 4-bit NF4 degrada la abstención: AbstentionBench cae de 89 % a 70 % y la falsa abstención sube de 6 % a 20 %, por lo que en producción conviene validar la cuantización elegida.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: la longitud de ventana no está publicada, lo que impide planificar despliegues con presupuestos de tokens precisos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de la base Qwen3.5-9B, que conviene revisar.
- Despliegue: la falta de soporte GGUF en llama.cpp sin modificar limita las opciones de inferencia en CPU y en entornos con Ollama.
- Rendimiento desigual: HumanEval+ cae 7 puntos y FinanceBench 7 puntos respecto a la base; no es la mejor opción si el caso de uso principal es generación de código o análisis financiero.
- Los benchmarks publicados usan muestras pequeñas (n=100, n=50, n=40), por lo que las diferencias de 1-3 puntos deben interpretarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-9B-Qwen3.5-Truth
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
