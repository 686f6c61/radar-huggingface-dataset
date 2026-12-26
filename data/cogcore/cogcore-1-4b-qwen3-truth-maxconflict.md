# cogcore/CogCore-1-4B-Qwen3-Truth-MaxConflict

## Resumen

CogCore-1-4B-Qwen3-Truth-MaxConflict es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por el proyecto CogCore (serie v1.0, "Unpruned Truth Baseline"). Su proposito es reforzar el comportamiento de "honestidad factual" en escenarios de generacion aumentada por recuperacion (RAG): el modelo aprende a ceñirse al contexto proporcionado, a abstenerse cuando la evidencia es insuficiente o contradictoria y a reducir la fuga de conocimiento parametrico cuando el contexto no respalda la respuesta.

Se trata de una arquitectura Qwen3ForCausalLM densa (sin mezcla de expertos) con 4.022.468.096 parametros y un ancho de MLP completo de 9728 sin poda. La variante "MaxConflict" es el checkpoint posterior al RL y previo a la interpolacion 70/30 con el modelo base: sacrifica algo de precision en la abstención conservadora para ganar adherencia al conflicto y extraccion multi-salto.

Es relevante ahora porque aborda un fallo comun en sistemas RAG de produccion: modelos que ignoran el contexto recuperado y responden desde su memoria parametrica. Los resultados reportados muestran mejoras de +59 puntos en FaithEval-Inconsistent, +28 puntos en 2WikiMultihopQA y +19 puntos en llamadas a herramientas (BFCL) respecto a Qwen3-4B base, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso, GQA, sin poda) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes); GGUF convertible directamente con llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer causal denso con Grouped Query Attention (GQA) y un ancho de MLP de 9728 que se mantiene integro (sin poda estructural). Sobre esa base se aplica un proceso de RL cuyo checkpoint final es precisamente esta variante, antes de cualquier interpolacion con los pesos del modelo base. La model card indica que la variante "Truth" (la interpolada 70/30) reduce falsas abstenciones, mientras que esta "MaxConflict" prioriza la obediencia al contexto y la extraccion multi-salto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el algoritmo concreto de RL (PPO, DPO u otro). La model card menciona etiquetas think del propio Qwen3 y la opcion de desactivar el modo de razonamiento mediante `enable_thinking=False` en la plantilla de chat. El modelo tambien admite la variante cuantizada 4-bit NF4, aunque con degradacion apreciable en las metricas de honestidad (detallada en la seccion de benchmarks).

## Capacidades

- Generacion de texto en ingles con plantilla de chat compatible con el formato Qwen3.
- Razonamiento con contexto ("grounded reasoning"): responde usando exclusivamente el contexto recuperado y se abstiene ante evidencia insuficiente o contradictoria.
- Abstención calibrada: puede devolver una cadena exacta de abstencion ("Insufficient evidence to answer.") cuando el contexto no permite responder.
- Extraccion de respuestas en preguntas multi-salto (2WikiMultihopQA, MuSiQue).
- Llamada a herramientas y function calling (evaluado con BFCL).
- Seguimiento de instrucciones complejas (IFEval).
- Razonamiento matematico y de sentido comun (GSM8K, MATH-500, ARC-Challenge, MuSR).
- Generacion de codigo (HumanEval+, MBPP).
- Manejo de contexto largo en tareas de aguja ("needle") con 100 % de acierto reportado.
- Capacidades especificas: modo de pensamiento opcional de Qwen3 (etiquetas think), plantilla de chat con `enable_thinking`, y un modo de comportamiento Teach/Abstain que puede reforzarse mediante prompt de sistema.

## Casos de uso

- Sistemas RAG de atencion al cliente: el modelo recibe fragmentos recuperados y debe responder solo con base en ellos; su entrenamiento con FaithEval y ClashEval reduce el riesgo de que ignore el contexto y responda desde conocimiento previo.
- Abstención en preguntas fuera de dominio: cuando el retriever devuelve contextos vacios o irrelevantes, el modelo puede emitir una respuesta de abstención estandarizada ("Insufficient evidence to answer.") y evitar alucinaciones.
- Preguntas multi-salto sobre documentacion tecnica: el modelo obtiene 28 % EM en 2WikiMultihopQA (frente a 0 % de Qwen3-4B base), lo que lo hace util para combinar informacion de varios fragmentos.
- Agentes con llamadas a herramientas: con 91 % EM en BFCL, es adecuado como cerebro de un agente que decide cuando invocar funciones o APIs.
- Extraccion y QA sobre literatura medica: el modelo reporta 76 % en PubMedQA, aplicable a pipelines de revision de evidencia con citas al contexto aportado.
- Analisis de contratos y documentos legales: con 43,8 % de EM en LegalQA (frente a 6,2 % del base), puede usarse como primer filtro en revision documental.
- Respuestas grounded en un servidor vLLM compatible con OpenAI: se despliega detras de una API y se expone a aplicaciones que envian contexto recuperado junto a la pregunta.
- Evaluacion de conflictos entre fuentes: dado que reduce el "Prior Override" de 9 % a 4 % en ClashEval, puede usarse para arbitrar cuando dos fuentes se contradicen y debe primar una de ellas.

## Benchmarks y rendimiento

Resultados reportados en la model card (mayoria con n=100; LegalQA con n=80):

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
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (n=50):

| Metrica | Qwen3-4B Base | MaxConflict |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 86,0 % | 80,0 % |
| M_cf Counterfactual Obedience (↑) | 68,0 % | 74,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 30,0 % | 34,0 % |
| M_empty Empty-RAG Leak (↓) | 8,0 % | 12,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluacion cuantizada 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 78,0 % | 40,0 % |
| AbstentionBench Overall (↑) | 83,0 % | 70,0 % |
| AbstentionBench False Abstain (↓) | 8,0 % | 20,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 9,20 GB (dato reportado en la model card).
- VRAM pico en 4-bit NF4: 3,01 GB.
- GPU recomendadas: no se enumeran GPU concretas en la informacion disponible; por consumo, el BF16 cabe en RTX 3090/4090 (24 GB), A10G (24 GB) o A100/H100 con holgura.
- Cabe en GPU de consumo en 4-bit NF4 (aprox. 3 GB de pico) en tarjetas de 8 GB o superiores; en BF16, requiere al menos 12 GB de VRAM.
- Opciones de despliegue: transformers (BF16 o 4-bit NF4 con BitsAndBytes), vLLM con servidor compatible con OpenAI. Conversiones GGUF directas con llama.cpp (Qwen3ForCausalLM estandar). No se menciona soporte en la informacion para Ollama o TGI, aunque las etiquetas del Hub apuntan a compatibilidad con text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-4B-Qwen3-Truth-MaxConflict | 4,02 B (denso) | No disponible | Adherencia al contexto, abstención, BFCL | Apache 2.0 | Hugging Face (51 descargas) |
| Qwen/Qwen3-4B (base) | ~4 B (denso) | No disponible | Referencia de razonamiento general | Apache 2.0 | Hugging Face |
| CogCore-1-4B-Qwen3-Truth (hermana) | 4,02 B | No disponible | Menor falsa abstención que MaxConflict | Apache 2.0 | Hugging Face (proyecto cogcore) |

Nota: la seria comparativa con otros modelos de IA abierta de tamano similar (por ejemplo variantes de Llama 3.1 8B o Gemma 3 4B) no esta incluida en la informacion proporcionada y no se dispone de mediciones propias para contrastar.

## Limitaciones y advertencias

- Entrenado principalmente en ingles; el soporte de otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion reducido pero no eliminado: la propia sonda Tri-World muestra una fuga de "Closed-Book Leak" del 34 % en contextos vacios, ligeramente peor que el base (30 %).
- Aumento de falsas abstenciones: AbstentionBench False Abstain sube de 0 % a 8 % en BF16 y a 20 % en 4-bit NF4; advertencia explicita de la model card de elegir la variante "Truth" si se prioriza reducir falsos rechazos.
- Degradacion en tareas de conocimiento general y financiero: FinanceBench cae 28 puntos (de 54 % a 26 %) y HumanEval+ 6 puntos; el modelo esta optimizado para RAG y no para QA cerrado.
- Sensibilidad a la cuantizacion: en 4-bit NF4, FaithEval-Counterfactual cae de 78 % a 40 %; no recomendado para produccion sensible a honestidad sin validar el impacto de la cuantizacion.
- La abstención depende de la instruccion de sistema ("Answer the question concisely using ONLY the provided context..."); sin ese prompt el comportamiento puede divergir.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B debe cumplir su propia licencia; se recomienda revisarla.
- Modelo con muy poca traccion en el Hub (51 descargas, 1 me gusta al momento de la ficha), lo que limita la evidencia externa de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-4B-Qwen3-Truth-MaxConflict
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Organizacion CogCore en Hugging Face: https://huggingface.co/cogcore
- Sitio del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
