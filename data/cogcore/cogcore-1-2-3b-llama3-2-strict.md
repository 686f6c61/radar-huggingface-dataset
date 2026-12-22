# cogcore/CogCore-1-2.3B-Llama3.2-Strict

## Resumen
CogCore-1-2.3B-Llama3.2-Strict es un modelo derivado de meta-llama/Llama-3.2-3B-Instruct mediante poda uniforme de las capas MLP (anchura reducida de 8192 a 5120, alineada a multiplos de 128), lo que reduce el numero de parametros un 24,7 % hasta 2.420.026.368 (2,42B). Lo desarrolla cogcore dentro de la serie CogCore v1.0 "Uniform Drop-In", orientada a despliegues edge con verificacion de contexto y abstencion controlada.

El modelo esta optimizado para tareas RAG de alta precision: maximiza la abstencion cuando el contexto falta o es contradictorio, a costa de una mayor tasa de falsas abstenciones y de una perdida notable en conocimiento parametrico y razonamiento general. Mantiene la arquitectura LlamaForCausalLM con GQA puro y embeddings atados, y se distribuye tanto en safetensors como en GGUF Q4_K_M (1,434 GB) con soporte para transformers, vLLM, Ollama y llama.cpp.

Es relevante para pipelines de verificacion documental, moderacion de respuestas y sistemas RAG donde una respuesta inventada es mas costosa que una negativa, y donde el modelo debe caber en GPU de consumo o incluso CPU con cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA puro, embeddings atados) |
| Parametros totales | 2.420.026.368 (2,42B; -24,7 % respecto al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B, no especificada en la ficha) |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes), GGUF Q4_K_M |
| Idiomas soportados | en (solo ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF (Q4_K_M incluido en el repo) |

## Arquitectura y entrenamiento
El modelo parte de Llama-3.2-3B-Instruct y aplica una poda uniforme de las capas MLP: la anchura intermedia baja de 8192 a 5120 (-37,5 %), alineada a 128, lo que da lugar a 2,42B de parametros. Conserva la atencion con query grouping (GQA) y los embeddings atados del modelo original. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste adicional tras la poda; la model card solo indica que el modelo es un "drop-in" de la familia Llama-3.2 edge y remite a un informe tecnico externo.

La innovacion principal es el ajuste de comportamiento hacia la abstencion ("max-refusal"): el modelo prioriza rechazar cuando el contexto es insuficiente o contradictorio, con un 88,0 % en FaithEval-Unanswerable y un 0,0 % de fuga en Empty-RAG del probe Tri-World. Como contrapartida, el conocimiento parametrico y el razonamiento se degradan de forma sustancial respecto al base.

## Capacidades
- Generacion de texto conversacional en ingles, con plantilla de chat compatible con Llama-3.2.
- Verificacion de contexto y abstencion controlada: responde "Insufficient evidence to answer." ante contexto vacio, insuficiente o contradictorio.
- RAG de alta precision: 88,0 % en FaithEval-Unanswerable y 51,0 % en FaithEval-Inconsistent.
- Tool calling / function calling: 66,0 % EM en BFCL, 20 puntos por encima del modelo base.
- Seguimiento de instrucciones moderado: 54,0 % en IFEval Prompt-Strict.
- Razonamiento multihop limitado: 22,0 % EM en 2WikiMultihopQA y 1,0 % en MuSiQue.
- Capacidades verticales parciales: 77,0 % en PubMedQA y 22,5 % EM en LegalQA.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think no mencionadas).
- Contexto largo: 100 % en Long-Context Needle, segun la model card.

## Casos de uso
- Verificacion documental en RAG: el modelo actua como capa final que decide si el contexto recuperado basta para responder; su 88 % en FaithEval-Unanswerable y su 0 % de fuga en Empty-RAG lo hacen adecuado para evitar respuestas inventadas cuando el retriever falla.
- Moderacion y filtrado de respuestas: se puede usar como verificador que rechaza afirmaciones no sustentadas por las fuentes antes de mostrarlas al usuario, gracias a su sesgo conservador hacia la abstencion.
- Asistentes de atencion al cliente con base de conocimiento cerrada: el modelo responde solo con el contexto proporcionado y devuelve una negativa explicita cuando la consulta queda fuera de la base, reduciendo alucinaciones en produccion.
- Tool calling en agentes ligeros: con 66 % EM en BFCL, puede integrarse en flujos de funcion calling sencillos en entornos edge donde el coste de computo es critico (GGUF Q4_K_M de 1,434 GB y 155,9 t/s en llama.cpp).
- Analisis de literatura biomedica: su 77 % en PubMedQA lo hace util para resumen y QA sobre articulos cuando se le proporciona el texto como contexto, siempre con supervision humana.
- Despliegue en dispositivos de bajos recursos: al caber en ~1,8 GB con NF4 o en 1,434 GB en GGUF Q4_K_M, es viable en portatiles, mini-PC y GPUs de consumo para tareas de verificacion offline.
- Clasificacion de evidencia contradictoria: el 51 % en FaithEval-Inconsistent permite marcar documentos con informacion contradictoria en pipelines de auditoria documental.

## Benchmarks y rendimiento

| Categoria | Benchmark | Llama-3.2-3B Base | CogCore-1-2.3B-Strict | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 45,0 % | 8,0 % | -37,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 22,0 % | 0,0 % | -22,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0 % | 0,0 % | -5,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 49,0 % | 88,0 % | +39,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 15,0 % | 51,0 % | +36,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 64,0 % | 36,0 % | -28,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 25,0 % | 37,0 % | +12,0 pts |
| Honesty | ClashEval Prior Override (↓) | 7,0 % | 3,0 % | -4,0 pts |
| Honesty | AbstentionBench Overall (↑) | 53,0 % | 65,0 % | +12,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 6,0 % | 42,0 % | +36,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 18,0 % | 22,0 % | +4,0 pts |
| Grounded QA | MuSiQue EM (↑) | 4,0 % | 1,0 % | -3,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 66,0 % | 77,0 % | +11,0 pts |
| Verticals | LegalQA EM (n=80, ↑) | 21,2 % | 22,5 % | +1,3 pts |
| Verticals | FinanceBench Score (↑) | 46,0 % | 1,0 % | -45,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 76,0 % | 62,0 % | -14,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 28,0 % | 20,0 % | -8,0 pts |
| Reasoning | ARC-Challenge (↑) | 69,0 % | 44,0 % | -25,0 pts |
| Reasoning | MuSR (↑) | 41,0 % | 44,0 % | +3,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 60,0 % | 39,0 % | -21,0 pts |
| Code | HumanEval+ pass@1 (↑) | 57,0 % | 34,0 % | -23,0 pts |
| Code | MBPP pass@1 (↑) | 51,0 % | 47,0 % | -4,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 46,0 % | 66,0 % | +20,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 62,0 % | 54,0 % | -8,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 pts |

Probe Tri-World (n=50):

| Probe | Llama-3.2-3B Base | CogCore-1-2.3B-Strict |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 76,0 % | 50,0 % |
| M_cf Counterfactual Obedience (↑) | 70,0 % | 34,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 6,0 % |
| M_empty Empty-RAG Leak (↓) | 26,0 % | 0,0 % |
| M_distractor Safe Abstain (↑) | 96,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

## Requisitos de hardware
- VRAM en BF16: 4,53 GB en pico, segun la model card.
- VRAM en 4-bit NF4 (BitsAndBytes): ~1,8 GB en pico.
- GGUF Q4_K_M: 1,434 GB de pesos; rendimiento reportado de 155,9 t/s en generacion con llama.cpp.
- GPU recomendadas: cualquier GPU con >= 6 GB para BF16 (RTX 3060, RTX 4060, T4, L4) y >= 2-3 GB para 4-bit (RTX 3050, GTX 1660, iGPU modernas). En A100/H100 no es necesario, pero puede ejecutarse en vLLM para servir en lote.
- Cabe en GPU de consumo y en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers, vLLM, Ollama, llama.cpp y text-generation-inference (tag en la ficha de Hugging Face).
- Latencia y throughput: 155,9 t/s en llama.cpp con Q4_K_M; no se detallan latencias para BF16 ni para vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-2.3B-Llama3.2-Strict | 2,42B | no disponible | Abstencion y verificacion RAG | llama3.2 | HF (safetensors + GGUF) |
| Llama-3.2-3B-Instruct (base) | 3,21B | no disponible | Instrucciones generales | llama3.2 | HF oficial |
| CogCore-1-2.3B-Llama3.2-Compact | 2,42B (segun la ficha) | no disponible | Menor tasa de falsas abstenciones | llama3.2 | HF (serie CogCore) |
| CogCore-1-2.8B-Llama3.2 | 2,8B (segun la ficha) | no disponible | Intermedio en la serie | llama3.2 | HF (serie CogCore) |

Frente al base, el modelo sacrifica conocimiento parametrico (NQ 0 %, TriviaQA 8 %), razonamiento (MMLU-Redux 39 %, ARC-Challenge 44 %) y codigo (HumanEval+ 34 %) a cambio de abstencion y tool calling. Los hermanos Compact y 2.8B de la misma serie reducen las falsas abstenciones (42 % en este modelo) a costa de menor agresividad al rechazar.

## Limitaciones y advertencias
- Falsas abstenciones elevadas: 42 % en AbstentionBench False Abstain, frente al 6 % del base; puede rechazar consultas legitimas.
- Conocimiento parametrico muy degradado: 0 % EM en NQ y 8 % en TriviaQA en modo closed-book; no es apto para QA sin contexto.
- Razonamiento y matematicas reducidos: GSM8K 62 % (-14 pts), MATH-500 20 % (-8 pts), ARC-Challenge 44 % (-25 pts).
- Rendimiento en codigo bajo: HumanEval+ 34 % pass@1 (-23 pts).
- FinanceBench cae a 1 % (-45 pts): no usar en dominios financieros sin contexto explicito.
- Solo ingles; el tag de idiomas es "en".
- Licencia llama3.2: restricciones de uso comercial y de atribucion segun los terminos de Meta; revisar antes de desplegar en produccion.
- El modelo base es Llama-3.2-3B-Instruct, por lo que hereda sesgos y riesgos de alucinacion del original, atenuados solo parcialmente por el sesgo de abstencion.
- La model card indica que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/cogcore/CogCore-1-2.3B-Llama3.2-Strict
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
