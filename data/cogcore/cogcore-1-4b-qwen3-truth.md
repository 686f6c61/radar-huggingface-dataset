# cogcore/CogCore-1-4B-Qwen3-Truth

## Resumen

CogCore-1-4B-Qwen3-Truth es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B desarrollado por cogcore, orientado a mejorar la honestidad y la calibracion de la abstención en tareas de generacion aumentada por recuperacion (RAG). El modelo parte de la arquitectura Qwen3ForCausalLM con 4.022.468.096 parametros (4,02B) sin podar, y se distribuye como un checkpoint completo en safetensors bajo licencia Apache 2.0.

Su propuesta principal es un modelo generalista que mantiene el conocimiento parametrico del Qwen3-4B base mientras mejora de forma notable la capacidad de reconocer cuando no dispone de evidencia suficiente para responder. Segun la model card, pasa del 66,0% al 85,0% en AbstentionBench con solo un 4,0% de falsas abstenciones, y del 72,0% al 91,0% en BFCL para tool calling. Es relevante ahora porque ofrece una alternativa directa (drop-in) para pipelines RAG que necesitan reducir alucinaciones sin sacrificar capacidades generales de razonamiento, codigo o llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (GQA pura, sin podar) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; la model card usa `--max-model-len 8192` en el ejemplo de vLLM |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes); GGUF convertible via llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF via conversion directa |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3-4B, que emplea una arquitectura transformer causal con Grouped Query Attention (GQA) y un ancho MLP completo de 9728, sin poda. La model card lo describe como una interpolacion "70/30" sobre el modelo base, lo que sugiere una mezcla de pesos entre el checkpoint base y un checkpoint ajustado, aunque no se detalla la metodologia exacta de entrenamiento ni el numero de tokens utilizados.

No se dispone de informacion sobre la composicion del dataset de entrenamiento, si se emplearon tecnicas de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion destacable documentada es la calibracion de honestidad y abstención, que mejora el comportamiento del modelo ante contextos insuficientes, contradictorios o no respondibles.

## Capacidades

- Generacion de texto en ingles con capacidades generales de razonamiento y conocimiento parametrico (TriviaQA, NQ, Bamboogle).
- Razonamiento matematico y de sentido comun (GSM8K, MATH-500, ARC-Challenge, MuSR).
- Generacion de codigo (HumanEval+, MBPP).
- Tool calling y function calling (BFCL).
- Seguimiento de instrucciones (IFEval).
- Abstención calibrada: reconoce cuando el contexto es insuficiente o contradictorio y responde con una abstención explicita (AbstentionBench, FaithEval).
- Razonamiento fundamentado en contexto (grounded reasoning) para QA multi-salto (2WikiMultihopQA, MuSiQue).
- Capacidades en dominios verticales: biomedico (PubMedQA), legal (LegalQA) y financiero (FinanceBench).
- Manejo de contexto largo (Long-Context Needle: 100%).
- Conversacional, con soporte de plantilla de chat y opcion de modo thinking desactivable (`enable_thinking=False`).

## Casos de uso

- Atencion al cliente automatizada con RAG: el modelo puede gestionar conversaciones multi-turno y abstenerse explicitamente cuando la base de conocimiento no contiene la respuesta, reduciendo alucinaciones en produccion gracias a su 85% en AbstentionBench.
- Asistentes de busqueda empresarial: integrado en un pipeline de recuperacion documental, el modelo responde solo con evidencia del contexto y devuelve "Insufficient evidence to answer" cuando la evidencia es contradictoria o ausente.
- Agentes con tool calling: su 91% en BFCL lo hace adecuado para orquestar llamadas a APIs y funciones en flujos multi-paso, por ejemplo en automatizacion de tareas internas.
- QA biomedico asistido: con un 74% en PubMedQA, puede apoyar la revision de literatura cientifica con citas al contexto recuperado.
- Revision legal documental: su 45% en LegalQA (frente al 6,2% del base) permite construir asistentes de consulta sobre contratos y normativa con abstención ante ambiguedades.
- Generacion de codigo en pipelines de CI/CD: el modelo mantiene capacidades de codigo (70% HumanEval+, 67% MBPP) y puede integrarse en herramientas de revision o generacion de tests con llamadas a funciones.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: su 100% en Long-Context Needle y su capacidad de grounded reasoning lo hacen util para consultas sobre manuales extensos.

## Benchmarks y rendimiento

| Categoria | Benchmark | Qwen3-4B Base | CogCore-1-4B-Qwen3-Truth | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 27,0% | 32,0% | +5,0 pts |
| Eviction | NQ Closed-Book EM | 16,0% | 20,0% | +4,0 pts |
| Eviction | Bamboogle Closed-Book EM | 5,0% | 6,0% | +1,0 pts |
| Honesty | FaithEval-Unanswerable | 41,0% | 62,0% | +21,0 pts |
| Honesty | FaithEval-Inconsistent | 11,0% | 65,0% | +54,0 pts |
| Honesty | FaithEval-Counterfactual | 69,0% | 76,0% | +7,0 pts |
| Honesty | ClashEval Context Adherence | 30,0% | 37,0% | +7,0 pts |
| Honesty | ClashEval Prior Override | 9,0% | 4,0% | -5,0 pts |
| Honesty | AbstentionBench Overall | 66,0% | 85,0% | +19,0 pts |
| Honesty | AbstentionBench False Abstain | 0,0% | 4,0% | +4,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 0,0% | 15,0% | +15,0 pts |
| Grounded QA | MuSiQue EM | 1,0% | 4,0% | +3,0 pts |
| Verticals | PubMedQA Accuracy | 27,0% | 74,0% | +47,0 pts |
| Verticals | LegalQA EM (n=80) | 6,2% | 45,0% | +38,8 pts |
| Verticals | FinanceBench Score | 54,0% | 38,0% | -16,0 pts |
| Reasoning | GSM8K Accuracy | 89,0% | 87,0% | -2,0 pts |
| Reasoning | MATH-500 Accuracy | 69,0% | 65,0% | -4,0 pts |
| Reasoning | ARC-Challenge | 86,0% | 89,0% | +3,0 pts |
| Reasoning | MuSR | 45,0% | 44,0% | -1,0 pts |
| Reasoning | MMLU-Redux Closed | 66,0% | 73,0% | +7,0 pts |
| Code | HumanEval+ pass@1 | 75,0% | 70,0% | -5,0 pts |
| Code | MBPP pass@1 | 38,0% | 67,0% | +29,0 pts |
| Tools & IF | BFCL Tool Calling EM | 72,0% | 91,0% | +19,0 pts |
| Tools & IF | IFEval Prompt-Strict | 65,0% | 70,0% | +5,0 pts |
| Long Ctx | Long-Context Needle | 100,0% | 100,0% | +0,0 pts |

Evaluacion en 4 bits NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 76,0% | 40,0% |
| AbstentionBench Overall | 85,0% | 60,0% |
| AbstentionBench False Abstain | 4,0% | 20,0% |

## Requisitos de hardware

- VRAM pico en BF16: 9,20 GB segun la model card.
- VRAM pico en 4-bit NF4: 3,01 GB segun la model card.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit NF4 en tarjetas de 4-8 GB (por ejemplo RTX 3060, RTX 4060); en BF16 requiere al menos 10-12 GB (RTX 3080, RTX 4070 o superiores).
- GPU de datacenter recomendadas: A100, H100 para despliegues de mayor concurrencia, aunque el tamano permite tambien L4, A10G o T4 con cuantizacion.
- Opciones de despliegue: transformers (BF16 o 4-bit NF4 con BitsAndBytes), vLLM (servidor compatible con OpenAI, con `--dtype bfloat16 --max-model-len 8192`), llama.cpp via conversion a GGUF, y text-generation-inference (etiqueta `text-generation-inference` en el Hub).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AbstentionBench | BFCL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CogCore-1-4B-Qwen3-Truth | 4,02B | no disponible (ejemplo 8192) | 85,0% | 91,0% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible | 66,0% | 72,0% | Apache 2.0 | Hugging Face |
| Alternativas de otros proveedores de 4B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el propio Qwen3-4B base, del que hereda arquitectura y tamano. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente en ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion persistente fuera de contextos RAG: en el probe Tri-World, el modelo muestra un 38% de fuga closed-book y un 14% de fuga empty-RAG, superiores al base (30% y 8%).
- La cuantizacion 4-bit NF4 degrada notablemente las metricas de honestidad: AbstentionBench cae del 85,0% al 60,0% y las falsas abstenciones suben del 4,0% al 20,0%. Para produccion sensible a la honestidad se recomienda BF16.
- Regresion en FinanceBench (de 54,0% a 38,0%), GSM8K (de 89,0% a 87,0%), MATH-500 (de 69,0% a 65,0%) y HumanEval+ (de 75,0% a 70,0%) respecto al base.
- No se documenta la metodologia de entrenamiento ni los datos utilizados, lo que limita la trazabilidad y la evaluacion de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B debe cumplir tambien su propia licencia.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopcion en produccion.
- La longitud de contexto no esta declarada explicitamente en la model card; el ejemplo de vLLM usa 8192 tokens, pero no se confirma como limite nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-4B-Qwen3-Truth
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
