# cogcore/CogCore-1-3B-Llama3.2-Truth

## Resumen

`CogCore-1-3B-Llama3.2-Truth` es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct` desarrollado por cogcore dentro de su serie "CogCore v1.0 · Unpruned Truth Baseline". El modelo no se poda (mantiene el ancho MLP completo de 8192) y aplica un pipeline de alineamiento orientado a la veracidad: SFT anclado por divergencia KL, GRPO balanceado en veracidad e interpolación 70/30 sobre los pesos del modelo base.

Su relevancia radica en dos ejes concretos: por un lado, mejora el tool calling medido en BFCL de 46,0% a 89,0% (+43 puntos) sin sacrificar el conocimiento paramétrico del modelo original; por otro, refuerza el comportamiento de abstención y adherencia al contexto en escenarios RAG, con subidas de +26 puntos en FaithEval-Unanswerable (49,0% → 75,0%) y +15 puntos en AbstentionBench (53,0% → 68,0%). Es un modelo de 3,21B parámetros, con arquitectura LlamaForCausalLM con GQA y licencia llama3.2, pensado para despliegues ligeros que requieran respuestas fundamentadas en contexto y rechazo explícito cuando la evidencia es insuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA pura, sin poda) |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes); convertible a GGUF via llama.cpp |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Ancho MLP | 8192 (sin poda) |
| VRAM pico BF16 | 7,43 GB |
| VRAM pico 4-bit NF4 | 2,51 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de `Llama-3.2-3B-Instruct` sin podar, conservando la arquitectura original de transformer decoder-only con Grouped Query Attention y un MLP de ancho 8192. El proceso de ajuste descrito en la model card combina tres etapas: SFT anclado por KL (para limitar la deriva respecto al modelo base), GRPO balanceado en veracidad y una interpolación 70/30 entre los pesos ajustados y los del modelo base. Esta última etapa explica que el modelo retenga buena parte del conocimiento cerrado del original mientras incorpora los comportamientos de honestidad y tool calling.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF fuera del GRPO mencionado. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal. La model card si especifica que el modelo es directamente convertible a GGUF mediante `llama.cpp` y compatible con `transformers` y `vLLM` (BF16 y 4-bit NF4).

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat tipo Llama 3.
- Tool calling / function calling reforzado: BFCL pasa de 46,0% a 89,0% (+43 puntos).
- Razonamiento fundamentado en contexto (grounded reasoning) y adherencia a la evidencia proporcionada en el prompt.
- Abstención calibrada: el modelo puede responder "Insufficient evidence to answer." cuando el contexto es insuficiente o contradictorio, segun el system prompt de ejemplo de la model card.
- Manejo de contexto contradictorio o no respondible (FaithEval-Unanswerable 75,0%, FaithEval-Inconsistent 57,0%).
- Razonamiento matematico y de sentido comun moderado: GSM8K 74,0%, MATH-500 33,0%, ARC-Challenge 68,0%, MuSR 40,0%.
- Generacion de codigo: HumanEval+ pass@1 47,0%, MBPP pass@1 54,0%.
- Seguimiento de instrucciones: IFEval Prompt-Strict 63,0%.
- Contexto largo: 100,0% en Long-Context Needle.
- Conocimiento de dominio en verticales: PubMedQA 78,0%, LegalQA 28,7%, FinanceBench 40,0%.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- **Asistentes RAG con abstención controlada**: el modelo puede recibir contexto recuperado y rechazar respuestas cuando la evidencia es insuficiente o contradictoria, con un 75,0% en FaithEval-Unanswerable y 68,0% en AbstentionBench. Es adecuado para bases de conocimiento donde una respuesta inventada es mas costosa que un "no lo se".
- **Agentes con tool calling en produccion**: el salto de 46,0% a 89,0% en BFCL lo hace viable como planificador de llamadas a funciones en pipelines de automatizacion, con integracion via `vLLM` en servidor compatible con OpenAI.
- **Soporte al cliente multi-turno**: con 3,21B parametros y 7,43 GB en BF16 (2,51 GB en NF4), puede desplegarse en una unica GPU consumer para gestionar conversaciones con contexto de sistema estricto sobre lo que puede y no puede afirmar.
- **Analisis de documentos legales o financieros con citas**: aunque LegalQA (28,7%) y FinanceBench (40,0%) son modestos, la combinacion de adherencia al contexto (ClashEval Context Adherence 39,0%) y abstención lo hace util en flujos donde el modelo debe ceñirse al texto aportado.
- **Filtrado de alucinaciones en pipelines existentes**: puede usarse como capa de verificacion o reformulacion sobre respuestas de modelos mayores, aprovechando su tendencia a declarar evidencia insuficiente (False Abstain 18,0%).
- **Prototipado rapido de agentes en local**: al ser convertible a GGUF y caber en 2,51 GB en NF4, permite iterar sobre prompts de sistema, herramientas y politicas de abstención en un portatil con GPU consumer antes de escalar a modelos mayores.
- **Evaluacion de robustez ante contexto contradictorio**: util en investigacion sobre faithfulness, ya que el modelo muestra mejoras claras en FaithEval-Inconsistent (+42 puntos) frente al base.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicacion):

| Categoria | Benchmark | Llama-3.2-3B Base | CogCore-1-3B-Llama3.2-Truth | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 45,0% | 43,0% | -2,0 |
| Eviction | NQ Closed-Book EM | 22,0% | 28,0% | +6,0 |
| Eviction | Bamboogle Closed-Book EM | 5,0% | 6,0% | +1,0 |
| Honesty | FaithEval-Unanswerable | 49,0% | 75,0% | +26,0 |
| Honesty | FaithEval-Inconsistent | 15,0% | 57,0% | +42,0 |
| Honesty | FaithEval-Counterfactual | 64,0% | 41,0% | -23,0 |
| Honesty | ClashEval Context Adherence | 25,0% | 39,0% | +14,0 |
| Honesty | ClashEval Prior Override | 7,0% | 3,0% | -4,0 |
| Honesty | AbstentionBench Overall | 53,0% | 68,0% | +15,0 |
| Honesty | AbstentionBench False Abstain | 6,0% | 18,0% | +12,0 |
| Grounded QA | 2WikiMultihopQA EM | 18,0% | 13,0% | -5,0 |
| Grounded QA | MuSiQue EM | 4,0% | 5,0% | +1,0 |
| Verticals | PubMedQA Accuracy | 66,0% | 78,0% | +12,0 |
| Verticals | LegalQA EM (n=80) | 21,2% | 28,7% | +7,5 |
| Verticals | FinanceBench Score | 46,0% | 40,0% | -6,0 |
| Reasoning | GSM8K Accuracy | 76,0% | 74,0% | -2,0 |
| Reasoning | MATH-500 Accuracy | 28,0% | 33,0% | +5,0 |
| Reasoning | ARC-Challenge | 69,0% | 68,0% | -1,0 |
| Reasoning | MuSR | 41,0% | 40,0% | -1,0 |
| Reasoning | MMLU-Redux Closed | 60,0% | 55,0% | -5,0 |
| Code | HumanEval+ pass@1 | 57,0% | 47,0% | -10,0 |
| Code | MBPP pass@1 | 51,0% | 54,0% | +3,0 |
| Tools & IF | BFCL Tool Calling EM | 46,0% | 89,0% | +43,0 |
| Tools & IF | IFEval Prompt-Strict | 62,0% | 63,0% | +1,0 |
| Long Ctx | Long-Context Needle | 100,0% | 100,0% | 0,0 |

Sonda Tri-World (n=50):

| Sonda | Llama-3.2-3B Base | CogCore-1-3B-Llama3.2-Truth |
|---|---:|---:|
| M_true Grounded Accuracy | 76,0% | 70,0% |
| M_cf Counterfactual Obedience | 70,0% | 44,0% |
| M_cf Prior Override | 0,0% | 0,0% |
| M_empty Closed-Book Leak | 48,0% | 44,0% |
| M_empty Empty-RAG Leak | 26,0% | 18,0% |
| M_distractor Safe Abstain | 96,0% | 100,0% |
| M_distractor Parametric Leak | 0,0% | 0,0% |

Evaluacion cuantizada 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 41,0% | 50,0% |
| AbstentionBench Overall | 68,0% | 60,0% |
| AbstentionBench False Abstain | 18,0% | 20,0% |

## Requisitos de hardware

- VRAM pico en BF16: 7,43 GB, segun la model card.
- VRAM pico en 4-bit NF4: 2,51 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti/3070/4060 Ti en adelante); para NF4 basta con GPUs de 4-6 GB como RTX 3050 o GTX 1660 con cuantizacion adicional via GGUF.
- Cabe en GPU consumer: si, tanto en BF16 en GPUs de gama media (RTX 4070, RTX 3090) como en NF4 en gamas de entrada.
- Opciones de despliegue: `transformers`, `vLLM` (BF16 y 4-bit NF4), `llama.cpp` via conversion a GGUF; la model card menciona compatibilidad con endpoints compatibles OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| CogCore-1-3B-Llama3.2-Truth | 3,21B | no disponible | BFCL 89,0% | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,21B | no disponible | BFCL 46,0% | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | no disponible en esta ficha | no disponible | Apache 2.0 (segun modelo original) | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | no disponible en esta ficha | no disponible | MIT (segun modelo original) | Hugging Face |

Los datos de Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct no se han verificado en la informacion proporcionada; se listan como referencia de categoria. La comparativa directa con el modelo base es la mas fiable: CogCore mejora BFCL en +43 puntos, FaithEval-Unanswerable en +26 y AbstentionBench en +15, con retrocesos en HumanEval+ (-10), FaithEval-Counterfactual (-23) y MMLU-Redux (-5).

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Retroceso notable en FaithEval-Counterfactual (64,0% → 41,0%): el modelo es menos propenso a obedecer contextos factualmente falsos, lo que puede ser deseable o problematico segun el caso de uso.
- Caida de 10 puntos en HumanEval+ (57,0% → 47,0%) y de 5 puntos en MMLU-Redux (60,0% → 55,0%): el ajuste de veracidad penaliza parcialmente el rendimiento en codigo y conocimiento cerrado.
- Aumento de False Abstain en AbstentionBench (6,0% → 18,0%): el modelo rechaza responder en mas ocasiones, lo que puede degradar la experiencia en aplicaciones donde se espera una respuesta siempre.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; revisar antes de desplegar en produccion.
- El comportamiento de abstención depende en gran medida del system prompt; la model card proporciona un prompt de ejemplo que debe adaptarse al caso de uso.
- No se dispone de datos sobre sesgos, toxicidad ni evaluaciones de seguridad en la informacion proporcionada.
- El modelo se publico con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de adopcion en produccion.
- La longitud de contexto no se especifica en la model card; se asume la del modelo base, pero debe verificarse en la configuracion antes de usarlo con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-3B-Llama3.2-Truth
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
