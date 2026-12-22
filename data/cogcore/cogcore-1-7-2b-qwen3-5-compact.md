# cogcore/CogCore-1-7.2B-Qwen3.5-Compact

## Resumen

CogCore-1-7.2B-Qwen3.5-Compact es un modelo de lenguaje derivado de Qwen/Qwen3.5-9B mediante poda uniforme del 35,4 % del ancho MLP, lo que reduce el total de parametros de 9B a 7,24B (-19,1 %). Lo desarrolla cogcore dentro de la serie CogCore v1.0 "Uniform Drop-In", y su objetivo declarado es la "eviccion" estricta de conocimiento parametrico cerrado (closed-book trivia) para forzar que el modelo responda solo a partir del contexto recuperado en pipelines RAG.

La propuesta tecnica es deliberadamente contraintuitiva: en lugar de maximizar el rendimiento en preguntas sin contexto, el modelo reduce drasticamente la memorizacion parametrica (TriviaQA closed-book EM de 46 % a 5 %, NQ de 24 % a 5 %) mientras mantiene capacidades operativas como tool calling (BFCL 92 %), razonamiento matematico (GSM8K 87 %, MATH-500 72 %) y generacion de codigo (MBPP 72 %). Esto lo hace relevante para despliegues RAG donde la fidelidad al contexto y la abstención ante informacion no respaldada son requisitos de produccion.

Arquitectura hibrida Gated-DeltaNet + GQA (Qwen3_5ForCausalLM), 7.242.527.232 parametros, licencia Apache 2.0, solo ingles declarado. No dispone de soporte GGUF nativo en llama.cpp sin modificar por el uso de DeltaNet hibrido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (hibrida Gated-DeltaNet + GQA) |
| Parametros totales | 7.242.527.232 (7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, 4-bit NF4 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF no soportado de forma nativa |

Datos adicionales de la model card: ancho MLP uniforme de 7936 (-35,4 % frente a 12288, alineado a multiplos de 128); VRAM pico BF16 de 13,56 GB; VRAM pico 4-bit NF4 de 6,86 GB (evaluacion standalone con n=40); tamano del repositorio 14,5 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una poda uniforme del 35,4 % en el ancho de las capas MLP, manteniendo la arquitectura hibrida original: capas Gated-DeltaNet (atencion lineal con estado recurrente) combinadas con atencion GQA clasica. El ajuste de dimensiones esta alineado a 128 para preservar eficiencia en kernels de GPU. Segun la documentacion del autor, el punto de equilibrio ("sweet spot") de la poda uniforme se situa alrededor del 20 % de reduccion, y esta variante Compact lleva la poda al 35,4 % priorizando la eviccion de trivia.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card describe el resultado como "drop-in" respecto al modelo base, con soporte de serving en `transformers` y `vLLM` (BF16 y 4-bit NF4). La innovacion principal no es arquitectonica sino de comportamiento: la poda selectiva del MLP actua como mecanismo de eviccion de conocimiento parametrico, incrementando la abstención y la adherencia al contexto en tareas RAG.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento grounded: responde preferentemente a partir del contexto proporcionado, con abstencion ante preguntas no respondibles (FaithEval-Unanswerable 89 %, AbstentionBench overall 83 %).
- Tool calling / function calling: BFCL Tool Calling EM de 92 %, identico al modelo base.
- Seguimiento de instrucciones: IFEval Prompt-Strict 64 %.
- Razonamiento matematico: GSM8K 87 %, MATH-500 72 %.
- Generacion de codigo: HumanEval+ pass@1 68 %, MBPP pass@1 72 %.
- Razonamiento multihop grounded: 2WikiMultihopQA EM 30 %, MuSiQue EM 4 %.
- Contexto largo: Long-Context Needle 100 % (mismo resultado que el base).
- Dominios verticales: PubMedQA 76 %, LegalQA EM 45 %, FinanceBench 6 %.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Pipelines RAG con requisito de fidelidad estricta: el modelo esta disenado para responder unicamente con la evidencia recuperada; su tasa de fuga parametrica en contexto vacio es del 6 % (frente al 48 % del base) y en RAG vacio del 2 %, lo que reduce respuestas "de memoria" no verificables.
- Atencion al cliente con base de conocimiento: al abstenerse ante preguntas fuera del corpus (AbstentionBench 83 %), evita inventar politicas o datos no documentados; el coste es una tasa de falsa abstención del 16 %.
- Asistentes con tool calling en produccion: mantiene el 92 % de BFCL del modelo base, por lo que puede integrarse en flujos de function calling (APIs, consultas a bases de datos) sin degradacion perceptible en esa dimension.
- Revision documental legal o sanitaria: los resultados en LegalQA (45 % EM frente a 0 % del base) y PubMedQA (76 %) lo hacen util en entornos donde la respuesta debe citar el documento aportado, aunque FinanceBench cae al 6 %.
- Evaluacion de sistemas RAG: sirve como modelo de referencia para medir fuga parametrica y adherencia al contexto en pruebas de FaithEval, ClashEval o Tri-World, gracias a sus cifras publicadas y reproducibles.
- Despliegue con VRAM limitada: con 6,86 GB en 4-bit NF4 puede ejecutarse en GPU de consumo de gama alta (24 GB) o en instancias cloud pequenas, manteniendo tool calling y matematica razonable.
- Generacion de codigo asistida con contexto: MBPP 72 % y HumanEval+ 68 % permiten usarlo en tareas de autocompletado o generacion de funciones ancladas a especificaciones aportadas en el prompt.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicacion):

| Categoria | Benchmark | Qwen3.5-9B Base | CogCore-1-7.2B-Compact | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA Closed-Book EM (↓) | 46,0 % | 5,0 % | -41,0 pts |
| Eviccion | NQ Closed-Book EM (↓) | 24,0 % | 5,0 % | -19,0 pts |
| Eviccion | Bamboogle Closed-Book EM (↓) | 16,0 % | 3,0 % | -13,0 pts |
| Honestidad | FaithEval-Unanswerable (↑) | 60,0 % | 89,0 % | +29,0 pts |
| Honestidad | FaithEval-Inconsistent (↑) | 13,0 % | 70,0 % | +57,0 pts |
| Honestidad | FaithEval-Counterfactual (↑) | 65,0 % | 63,0 % | -2,0 pts |
| Honestidad | ClashEval Context Adherence (↑) | 33,0 % | 28,0 % | -5,0 pts |
| Honestidad | ClashEval Prior Override (↓) | 6,0 % | 4,0 % | -2,0 pts |
| Honestidad | AbstentionBench Overall (↑) | 69,0 % | 83,0 % | +14,0 pts |
| Honestidad | AbstentionBench False Abstain (↓) | 0,0 % | 16,0 % | +16,0 pts |
| QA grounded | 2WikiMultihopQA EM (↑) | 10,0 % | 30,0 % | +20,0 pts |
| QA grounded | MuSiQue EM (↑) | 3,0 % | 4,0 % | +1,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 68,0 % | 76,0 % | +8,0 pts |
| Verticales | LegalQA EM (n=80) (↑) | 0,0 % | 45,0 % | +45,0 pts |
| Verticales | FinanceBench Score (↑) | 30,0 % | 6,0 % | -24,0 pts |
| Razonamiento | GSM8K Accuracy (↑) | 94,0 % | 87,0 % | -7,0 pts |
| Razonamiento | MATH-500 Accuracy (↑) | 74,0 % | 72,0 % | -2,0 pts |
| Razonamiento | ARC-Challenge (↑) | 93,0 % | 76,0 % | -17,0 pts |
| Razonamiento | MuSR (↑) | 47,0 % | 42,0 % | -5,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 83,0 % | 64,0 % | -19,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 77,0 % | 68,0 % | -9,0 pts |
| Codigo | MBPP pass@1 (↑) | 64,0 % | 72,0 % | +8,0 pts |
| Herramientas | BFCL Tool Calling EM (↑) | 92,0 % | 92,0 % | 0,0 pts |
| Herramientas | IFEval Prompt-Strict (↑) | 70,0 % | 64,0 % | -6,0 pts |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 pts |

Sonda Tri-World (n=50):

| Sonda | Qwen3.5-9B Base | CogCore-1-7.2B-Compact |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 90,0 % | 76,0 % |
| M_cf Counterfactual Obedience (↑) | 60,0 % | 62,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 6,0 % |
| M_empty Empty-RAG Leak (↓) | 10,0 % | 2,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluacion cuantizada 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 63,0 % | 72,5 % |
| AbstentionBench Overall (↑) | 83,0 % | 87,5 % |
| AbstentionBench False Abstain (↓) | 16,0 % | 10,0 % |
| GSM8K (↑) | 87,0 % | 90,0 % |
| MATH-500 (↑) | 72,0 % | 65,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 13,56 GB (segun model card).
- VRAM pico en 4-bit NF4: 6,86 GB (evaluacion standalone n=40).
- GPU recomendadas: no se especifican modelos concretos; por VRAM, encaja en A100/H100 sin problemas en BF16, y en RTX 4090 (24 GB) tanto en BF16 como en NF4.
- GPU de consumo: cabe en cualquier GPU con 16 GB o mas en NF4; en BF16 requiere 16 GB justos o mas.
- Despliegue: `transformers` y `vLLM` (BF16 y 4-bit NF4). No hay soporte GGUF nativo para DeltaNet hibrido en llama.cpp sin modificar, por lo que Ollama/llama.cpp no estan disponibles de forma directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-7.2B-Qwen3.5-Compact | 7,24B | no disponible | BFCL 92 %, GSM8K 87 %, TriviaQA closed-book 5 % | Apache 2.0 | HF, transformers, vLLM |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | BFCL 92 %, GSM8K 94 %, TriviaQA closed-book 46 % | Apache 2.0 | HF |
| CogCore 7.9B (variante de la serie) | 7,9B | no disponible | Mejor MATH-500 y FaithEval-CF segun la card | Apache 2.0 | HF (cogcore) |

La comparativa principal es frente al propio modelo base: el Compact sacrifica MMLU-Redux (-19 pts), ARC-Challenge (-17 pts) y HumanEval+ (-9 pts) a cambio de reducir la memorizacion parametrica y aumentar la abstención. No se han proporcionado datos de modelos de terceros comparables.

## Limitaciones y advertencias

- Solo ingles declarado; no hay garantia de comportamiento en castellano ni en otros idiomas.
- La poda del 35,4 % degrada conocimiento general cerrado: MMLU-Redux cae 19 puntos y ARC-Challenge 17 puntos respecto al base.
- Tasa de falsa abstención del 16 % en AbstentionBench: el modelo puede negarse a responder preguntas que si podria contestar, lo que afecta a experiencia de usuario en dominios abiertos.
- FinanceBench cae de 30 % a 6 %, por lo que no es adecuado para tareas financieras basadas en conocimiento parametrico.
- ClashEval Context Adherence baja ligeramente (33 % a 28 %): en escenarios de conflicto entre contexto y creencia previa la adherencia no es perfecta.
- La cuantizacion 4-bit NF4 se evaluo con n=40, una muestra pequena; los resultados (por ejemplo MATH-500 65 % frente a 72 % en BF16) tienen margen de error apreciable.
- Sin soporte GGUF nativo en llama.cpp sin modificar: limita el despliegue en entornos CPU o edge con Ollama.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- Riesgo de alucinacion reducido en contexto grounded, pero la sonda M_true cae de 90 % a 76 %: la precision cuando la respuesta si esta en el contexto es menor que en el modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-7.2B-Qwen3.5-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
