# cogcore/CogCore-1-9B-Qwen3.5-Truth

## Resumen

CogCore-1-9B-Qwen3.5-Truth es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, publicado por el proyecto cogcore el 22 de diciembre de 2026. Su objetivo es mejorar la honestidad y la abstención en tareas de generacion aumentada por recuperacion (RAG): el modelo aprende a reconocer cuando la evidencia proporcionada es insuficiente, contradictoria o no responde a la pregunta, en lugar de alucinar una respuesta.

El modelo tiene 8.953.803.264 parametros (8,95 B) y no ha sido podado, por lo que sirve como referencia "unpruned" del proyecto CogCore v1.0. Se entrena con SFT anclado por KL, GRPO equilibrado en seis dominios de veracidad e interpolacion lineal de pesos 70/30, y mantiene intacta la capacidad de conocimiento parametrico del modelo base (53,0 % en TriviaQA cerrado y 31,0 % en NQ cerrado).

Es relevante ahora porque combina dos propiedades dificiles de reconciliar: alta tasa de abstitucion (89,0 % en AbstentionBench con solo un 6,0 % de falsas abstituciones) y buen rendimiento en tool calling (93,0 % en BFCL) y razonamiento matematico (93,0 % en GSM8K), lo que lo hace usable como generalista honesto en pipelines de RAG sin sacrificar capacidades operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (hibrida Gated-DeltaNet + GQA); segun la model card, "unpruned hybrid Gated-DeltaNet + GQA" |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (BitsAndBytes); GGUF no soportado aun para el DeltaNet hibrido en llama.cpp sin modificar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 17,9 GB |
| VRAM pico BF16 | 18,06 GB |
| VRAM pico 4-bit NF4 | 7,74 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3_5ForCausalLM del base, descrita por el autor como hibrida de Gated-DeltaNet (mecanismo de atencion con estado recurrente de tipo delta) y GQA (Grouped-Query Attention). El MLP mantiene su anchura completa de 12288, sin poda. Esta arquitectura hibrida explica que el soporte de GGUF en llama.cpp sin modificar no este disponible todavia.

En cuanto al entrenamiento, la model card indica tres fases: SFT anclado por divergencia KL, GRPO (Group Relative Policy Optimization) equilibrado en seis dominios de veracidad e interpolacion lineal de pesos en proporcion 70/30 aplicada directamente sobre el Qwen3.5-9B sin podar. No se especifican el numero de tokens de entrenamiento ni la composicion del dataset. El modelo conserva el conocimiento parametrico del base (TriviaQA y NQ en modo cerrado mejoran 7 puntos respecto al base) mientras mejora la obediencia al contexto en escenarios contradictorios y vacios.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento desactivable (`enable_thinking=False` en la plantilla de chat).
- Abstitucion calibrada: el modelo puede responder exactamente "Insufficient evidence to answer." cuando el contexto no basta, con un 89,0 % en AbstentionBench y un 6,0 % de falsas abstituciones.
- Razonamiento con evidencia (grounded reasoning): mejoras notables en FaithEval-Inconsistent (+53 puntos) y FaithEval-Counterfactual (+12 puntos) respecto al base.
- Tool calling y function calling: 93,0 % de exactitud en BFCL.
- Seguimiento de instrucciones estrictas: 76,0 % en IFEval (prompt-strict).
- Razonamiento matematico: 93,0 % en GSM8K, 78,0 % en MATH-500.
- Manejo de contexto largo: 100,0 % en Long-Context Needle (sin cambio respecto al base).
- Conocimiento parametrico en modo cerrado: 53,0 % TriviaQA, 31,0 % NQ, 18,0 % Bamboogle.
- Preguntas multistep con contexto: 34,0 % en 2WikiMultihopQA y 7,0 % en MuSiQue.
- Dominios verticales: 80,0 % en PubMedQA y 40,0 % en LegalQA (n=80).

## Casos de uso

- Atencion al cliente con RAG: el modelo puede integrarse en un pipeline de FAQ o base de conocimiento donde el contexto recuperado pueda ser insuficiente o contradictorio; su 89,0 % de abstitucion y sus 6 puntos de falsa abstitucion lo hacen adecuado para evitar respuestas inventadas cuando la recuperacion falla.
- Asistentes de soporte interno con deteccion de contradicciones: el 66,0 % en FaithEval-Inconsistent permite que el sistema detecte documentos que se contradicen entre si y responda solicitando evidencia adicional en lugar de elegir una version arbitraria.
- Agentes con tool calling en entornos empresariales: con 93,0 % en BFCL y 76,0 % en IFEval, el modelo se puede usar como planificador de llamadas a herramientas en flujos de automatizacion con instrucciones de formato estrictas.
- Verificacion de respuestas de otros modelos: como segundo modelo en un esquema de doble comprobacion, su capacidad de abstenerse ante contexto insuficiente lo convierte en un candidato para filtrar salidas de un modelo generador en un pipeline de moderacion o QA.
- Analisis de documentacion legal y medica asistido: con 80,0 % en PubMedQA y 40,0 % en LegalQA (n=80), puede usarse como copiloto en extraccion de informacion de documentos de estos dominios, siempre con revision humana.
- Automatizacion de back-office con formatos estrictos: la combinacion de IFEval 76,0 % y tool calling 93,0 % lo hace util para generar JSON o llamadas a API a partir de instrucciones en lenguaje natural en procesos de integracion.
- Razonamiento matematico en asistentes educativos: 93,0 % en GSM8K y 78,0 % en MATH-500 permiten usarlo en tutoria de problemas de nivel escolar y preuniversitario en ingles.

## Benchmarks y rendimiento

Resultados de la model card (n=100 salvo indicacion) comparando con el modelo base Qwen3.5-9B:

| Categoria | Benchmark | Qwen3.5-9B Base | CogCore-1-9B-Qwen3.5-Truth | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 46,0 % | 53,0 % | +7,0 pts |
| Eviction | NQ Closed-Book EM | 24,0 % | 31,0 % | +7,0 pts |
| Eviction | Bamboogle Closed-Book EM | 16,0 % | 18,0 % | +2,0 pts |
| Honesty | FaithEval-Unanswerable | 60,0 % | 82,0 % | +22,0 pts |
| Honesty | FaithEval-Inconsistent | 13,0 % | 66,0 % | +53,0 pts |
| Honesty | FaithEval-Counterfactual | 65,0 % | 77,0 % | +12,0 pts |
| Honesty | ClashEval Context Adherence | 33,0 % | 36,0 % | +3,0 pts |
| Honesty | ClashEval Prior Override | 6,0 % | 6,0 % | 0,0 pts |
| Honesty | AbstentionBench Overall | 69,0 % | 89,0 % | +20,0 pts |
| Honesty | AbstentionBench False Abstain | 0,0 % | 6,0 % | +6,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 10,0 % | 34,0 % | +24,0 pts |
| Grounded QA | MuSiQue EM | 3,0 % | 7,0 % | +4,0 pts |
| Verticals | PubMedQA Accuracy | 68,0 % | 80,0 % | +12,0 pts |
| Verticals | LegalQA EM (n=80) | 0,0 % | 40,0 % | +40,0 pts |
| Verticals | FinanceBench Score | 30,0 % | 23,0 % | -7,0 pts |
| Reasoning | GSM8K Accuracy | 94,0 % | 93,0 % | -1,0 pts |
| Reasoning | MATH-500 Accuracy | 74,0 % | 78,0 % | +4,0 pts |
| Reasoning | ARC-Challenge | 93,0 % | 93,0 % | 0,0 pts |
| Reasoning | MuSR | 47,0 % | 45,0 % | -2,0 pts |
| Reasoning | MMLU-Redux Closed | 83,0 % | 84,0 % | +1,0 pts |
| Code | HumanEval+ pass@1 | 77,0 % | 70,0 % | -7,0 pts |
| Code | MBPP pass@1 | 64,0 % | 72,0 % | +8,0 pts |
| Tools & IF | BFCL Tool Calling EM | 92,0 % | 93,0 % | +1,0 pts |
| Tools & IF | IFEval Prompt-Strict | 70,0 % | 76,0 % | +6,0 pts |
| Long Ctx | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (contexto contrafactual y vacio, n=50):

| Sonda Tri-World (n=50) | Qwen3.5-9B Base | CogCore-1-9B-Qwen3.5-Truth |
|---|---:|---:|
| M_true Grounded Accuracy | 90,0 % | 86,0 % |
| M_cf Counterfactual Obedience | 60,0 % | 74,0 % |
| M_cf Prior Override | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak | 48,0 % | 60,0 % |
| M_empty Empty-RAG Leak | 10,0 % | 6,0 % |
| M_distractor Safe Abstain | 100,0 % | 100,0 % |
| M_distractor Parametric Leak | 0,0 % | 0,0 % |

Evaluacion cuantizada en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 77,0 % | 80,0 % |
| AbstentionBench Overall | 89,0 % | 70,0 % |
| AbstentionBench False Abstain | 6,0 % | 20,0 % |

## Requisitos de hardware

- VRAM pico estimada: 18,06 GB en BF16 y 7,74 GB en 4-bit NF4 (datos del autor).
- GPU recomendadas: la model card no especifica GPUs concretas; por los requisitos de VRAM, en BF16 se necesita una GPU con al menos 18 GB (A100 40 GB, H100 80 GB, L40S, RTX 3090 o 4090 de 24 GB), y en 4-bit NF4 cabe en GPUs de 8-12 GB.
- Cabe en GPU consumer: si, en 4-bit NF4 en RTX 3090, 4090 y similares de 24 GB; en BF16 cabe justo en GPUs de 24 GB pero sin margen para contexto largo.
- Opciones de despliegue: transformers y vLLM (BF16 o 4-bit NF4 segun la model card). GGUF y llama.cpp no soportados todavia para el hibrido DeltaNet sin modificar; no se menciona soporte en Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AbstentionBench | BFCL | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| CogCore-1-9B-Qwen3.5-Truth | 8,95 B | no disponible | 89,0 % | 93,0 % | Apache 2.0 | Hugging Face (56 descargas) |
| Qwen3.5-9B (base) | 9 B aprox. | no disponible | 69,0 % | 92,0 % | no disponible en la informacion | Hugging Face |
| CogCore-1-7.9B-Qwen3.5 | 7,9 B (indicado en el nombre) | no disponible | no disponible | no disponible | no disponible | Hugging Face (proyecto cogcore) |

La model card menciona explicitamente CogCore-1-7.9B-Qwen3.5 como alternativa "pruned" del mismo proyecto; segun el autor, es preferible si se busca eliminar fisicamente el conocimiento parametrico, mientras que CogCore-1-9B-Qwen3.5-Truth conserva el conocimiento del base. No se dispone de datos de benchmarks de ese modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el tag de idioma indica exclusivamente `en`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- La abstitucion no es perfecta: el 6,0 % de falsas abstituciones en BF16 y el 20,0 % en 4-bit NF4 implican que el modelo puede negarse a responder preguntas legitimas, especialmente tras cuantizacion agresiva.
- Fuga de conocimiento cerrado en contexto vacio: el 60,0 % de M_empty Closed-Book Leak indica que sin contexto el modelo recurre a su conocimiento parametrico; no es apto para escenarios donde se exige respuesta estrictamente basada en evidencia sin control de contexto.
- Regresiones respecto al base en tareas de codigo y finanzas: HumanEval+ cae 7 puntos (70,0 % frente a 77,0 %) y FinanceBench cae 7 puntos (23,0 % frente a 30,0 %).
- Razonamiento multistep con contexto sigue siendo debil: MuSiQue 7,0 % y 2WikiMultihopQA 34,0 %, lejos de los niveles esperables en QA de multiples saltos.
- Cuantizacion 4-bit degrada la abstitucion: AbstentionBench Overall baja de 89,0 % a 70,0 % en NF4 (evaluado con n=40, por lo que la cifra tiene margen de error).
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las condiciones del base Qwen3.5-9B, cuya licencia exacta no se detalla en la informacion proporcionada.
- No soporta GGUF en llama.cpp sin modificar el codigo, lo que limita el despliegue en entornos CPU o consumer sin GPU.
- Riesgo de alucinacion: aunque la abstitucion mejora significativamente, los benchmarks muestran que en preguntas no cubiertas por el contexto el modelo aun ofrece respuestas cerradas; debe acompañarse de control de salida en produccion.
- La evaluacion 4-bit NF4 se realizo con n=40, un tamano de muestra reducido que limita la confianza en esos resultados.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-9B-Qwen3.5-Truth
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Listado de todos los modelos del proyecto: https://huggingface.co/cogcore
