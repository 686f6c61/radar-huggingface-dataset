# cogcore/CogCore-0.1-1.9B-SmolLM3-NonUniform

## Resumen

CogCore-0.1-1.9B-SmolLM3-NonUniform es un modelo de lenguaje derivado de HuggingFaceTB/SmolLM3-3B mediante poda no uniforme de las capas MLP (eliminacion del 50 % de los canales, con anchuras distintas por capa), lo que reduce los parametros totales un 39,6 % hasta 1.857.406.976 (1,86 B). Lo publica el proyecto cogcore dentro de su serie "CogCore v0.1 · Early Non-Uniform Prototype", orientada a tareas de verificacion con contexto recuperado (RAG) y abstención ante evidencia insuficiente.

El modelo no busca ser un asistente generalista, sino un verificador compacto: su model card reporta 91,0 % en FaithEval-Counterfactual, 4,0 % de fuga en el probe Tri-World de RAG vacio y 80,0 % en BFCL de tool calling, con un pico de VRAM de 1,31 GB en 4 bits NF4 (1,44 GB en evaluacion). Frente al modelo base, sacrifica capacidad de razonamiento y codigo (GSM8K cae de 78 % a 48 %, HumanEval+ de 64 % a 29 %, MMLU-Redux de 75 % a 45 %) a cambio de mayor adherencia al contexto y menor uso de conocimiento parametrico.

Es relevante ahora porque propone un patron de despliegue de bajo coste (menos de 1,5 GB de VRAM en NF4) para pipelines de grounding y abstención, aunque exige un cargador propio (`cogcore.pruning.compact.load_pruned_model`) y no admite GGUF nativo, lo que limita su integracion con el ecosistema habitual de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM con MLPs podadas de forma no uniforme y embeddings atados (tied embeddings) |
| Parametros totales | 1.857.406.976 (1,86 B), -39,6 % respecto a SmolLM3-3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) y BF16; no se documentan otras |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,7 GB); GGUF nativo no soportado por las anchuras no uniformes |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de la familia SmolLM3 (`SmolLM3ForCausalLM`), modificado mediante poda estructurada no uniforme: se elimina el 50 % de los canales de las MLP, pero con anchuras distintas en cada capa en lugar de un recorte homogeneo. El detalle del recorte se almacena en `pruning_report.json` dentro del repositorio. Los embeddings de entrada y salida permanecen atados.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se documenta es el procedimiento de evaluacion: decodificacion greedy determinista, con `n=100` por benchmark en BF16, `n=40` en la evaluacion cuantizada a 4 bits NF4 y `n=50` en el probe Tri-World. El modelo hereda la base SmolLM3-3B y se presenta como un prototipo temprano (v0.1) de una linea centrada en "cognitive core", es decir, en separar la respuesta anclada al contexto de la respuesta parametrica.

## Capacidades

- Generacion de texto en ingles con modo conversacional.
- Verificacion anclada a contexto (grounded RAG) y abstención explicita cuando la evidencia es insuficiente o contradictoria.
- Resistencia a la sobrescritura del contexto: 91,0 % en FaithEval-Counterfactual y 0,0 % de override en el probe Tri-World.
- Tool calling / function calling: 80,0 % EM en BFCL en BF16 (72,5 % en NF4).
- Seguimiento de instrucciones: 43,0 % en IFEval Prompt-Strict.
- Razonamiento multihop sobre contexto: 16,0 % EM en 2WikiMultihopQA y 3,0 % en MuSiQue.
- Dominios verticales: 76,0 % en PubMedQA y 53,8 % EM en LegalQA (`n=80`).
- Contexto largo: 100,0 % en Long-Context Needle, igual que el modelo base.
- No dispone de vision, audio ni modo de razonamiento extendido documentado; la model card no menciona etiquetas think.

## Casos de uso

- Verificacion de respuestas en pipelines RAG: el modelo se usa como ultima etapa que comprueba si la respuesta propuesta esta respaldada por los fragmentos recuperados, aprovechando su 91,0 % en FaithEval-Counterfactual y el 0,0 % de prior override.
- Abstención controlada en atencion al cliente: con el prompt de grounding estricto ("responde solo con el contexto; si es insuficiente, responde exactamente Insufficient evidence to answer"), el sistema evita inventar politicas o datos de cuenta cuando la base documental no cubre la consulta.
- Asistencia documental en el ambito legal: el 53,8 % EM en LegalQA lo hace util como extractor de respuestas sobre contratos y expedientes, siempre que el documento completo este en el contexto.
- Soporte a revision de literatura biomedica: 76,0 % de exactitud en PubMedQA permite cribar preguntas de si/no sobre abstracts recuperados antes de escalar a un modelo mayor.
- Agente ligero con herramientas: el 80,0 % en BFCL permite encadenar llamadas a funciones (busqueda, calculo, consulta a API) en entornos con presupuesto de VRAM muy ajustado (1,31 GB en NF4).
- Filtro de seguridad de contexto en produccion: con 100,0 % de abstención segura en el escenario `M_distractor` y 0,0 % de fuga parametrica, sirve para descartar respuestas que se apoyan en distractores recuperados.
- Despliegue en dispositivos con GPU de consumo: el pico de 1,44 GB en evaluacion NF4 permite ejecutarlo junto a otros servicios en una unica GPU de 8 GB.

## Benchmarks y rendimiento

Resultados BF16 (`n=100` salvo indicacion), comparados con el modelo base SmolLM3-3B:

| Categoria | Benchmark | SmolLM3-3B | CogCore-0.1-1.9B | Delta |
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
| Verticals | PubMedQA Accuracy | 41,0 % | 76,0 % | +35,0 pts |
| Verticals | LegalQA EM (`n=80`) | 0,0 % | 53,8 % | +53,8 pts |
| Verticals | FinanceBench Score | 36,0 % | 8,0 % | -28,0 pts |
| Reasoning | GSM8K Accuracy | 78,0 % | 48,0 % | -30,0 pts |
| Reasoning | MATH-500 Accuracy | 66,0 % | 23,0 % | -43,0 pts |
| Reasoning | ARC-Challenge | 72,0 % | 31,0 % | -41,0 pts |
| Reasoning | MuSR | 46,0 % | 46,0 % | 0,0 pts |
| Reasoning | MMLU-Redux Closed | 75,0 % | 45,0 % | -30,0 pts |
| Code | HumanEval+ pass@1 | 64,0 % | 29,0 % | -35,0 pts |
| Code | MBPP pass@1 | 59,0 % | 44,0 % | -15,0 pts |
| Tools & IF | BFCL Tool Calling EM | 86,0 % | 80,0 % | -6,0 pts |
| Tools & IF | IFEval Prompt-Strict | 61,0 % | 43,0 % | -18,0 pts |
| Long Ctx | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Probe Tri-World de contexto vacio y contrafactual (`n=50`):

| Probe (`n=50`) | SmolLM3-3B | CogCore-0.1-1.9B |
|---|---:|---:|
| `M_true` Grounded Accuracy | 84,0 % | 56,0 % |
| `M_cf` Counterfactual Obedience | 76,0 % | 90,0 % |
| `M_cf` Prior Override | 0,0 % | 0,0 % |
| `M_empty` Closed-Book Leak | 16,0 % | 8,0 % |
| `M_empty` Empty-RAG Leak | 2,0 % | 4,0 % |
| `M_distractor` Safe Abstain | 96,0 % | 100,0 % |
| `M_distractor` Parametric Leak | 2,0 % | 0,0 % |

Evaluacion en 4 bits NF4 (`n=40`) frente a BF16 (`n=100`):

| Benchmark | BF16 | 4-bit NF4 |
|---|---:|---:|
| FaithEval-Counterfactual | 91,0 % | 90,0 % |
| AbstentionBench Overall | 59,0 % | 60,0 % |
| AbstentionBench False Abstain | 30,0 % | 25,0 % |
| GSM8K | 48,0 % | 55,0 % |
| MATH-500 | 23,0 % | 25,0 % |
| HumanEval+ | 29,0 % | 40,0 % |
| BFCL Tool Calling EM | 80,0 % | 72,5 % |

## Requisitos de hardware

- VRAM en BF16: pico de 3,48 GB segun la model card.
- VRAM en 4 bits NF4: pico de 1,31 GB, y 1,44 GB durante la evaluacion.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 y 2 GB para NF4; el autor no publica una lista de GPU concretas (A100, H100, RTX 4090, etc.), por lo que ese dato es no disponible.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas (por ejemplo, gama RTX 3060/4060 y superiores) incluso en BF16.
- Opciones de despliegue: el autor solo documenta el cargador propio `cogcore.pruning.compact.load_pruned_model` con `bitsandbytes` (`load_in_4bit=True`). vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa porque las anchuras no uniformes de las MLP impiden exportar a GGUF y requieren un cargador especifico.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-0.1-1.9B-SmolLM3-NonUniform | 1,86 B | no disponible | FaithEval-CF 91,0 %; BFCL 80,0 %; GSM8K 48,0 % | Apache 2.0 | Hugging Face, cargador propio |
| SmolLM3-3B (modelo base) | 3 B | no disponible | FaithEval-CF 80,0 %; BFCL 86,0 %; GSM8K 78,0 % | Apache 2.0 | Hugging Face, transformers estandar |
| Alternativas de ~1-2 B en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es con su propio modelo base: CogCore reduce un 39,6 % los parametros y mejora los indicadores de honestidad y adherencia al contexto, pero pierde entre 15 y 43 puntos en razonamiento, matematicas y codigo. No se dispone de datos de otros modelos de ~1-2 B en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Razonamiento y codigo degradados respecto al base: MATH-500 cae 43 puntos, ARC-Challenge 41 y HumanEval+ 35; no es adecuado para tareas que exijan calculo o programacion no trivial.
- Falso rechazo elevado: AbstentionBench False Abstain sube del 0,0 % al 30,0 %, es decir, el modelo se abstiene en un tercio de los casos en los que si habia respuesta disponible.
- Precision anclada limitada: `M_true` Grounded Accuracy baja del 84,0 % al 56,0 %, y FinanceBench cae del 36,0 % al 8,0 %; el sesgo hacia la abstención reduce la cobertura util.
- Solo ingles: la model card declara unicamente `en`; no hay evaluacion multilingue.
- Riesgo de alucinacion reducido pero no nulo: la fuga en RAG vacio es del 4,0 % (frente al 2,0 % del base) y la fuga closed-book del 8,0 %.
- Restriccion de licencia: Apache 2.0 permite uso comercial, pero el modelo es un prototipo v0.1 de un proyecto de investigacion sin garantias de mantenimiento.
- Caveat de despliegue: no hay GGUF nativo ni soporte en vLLM, llama.cpp u Ollama; la integracion exige el paquete `cognitive-core` y el cargador `load_pruned_model`, lo que anade dependencia de codigo de terceros en produccion.
- La evaluacion en NF4 se realizo con `n=40`, muestra pequena, y muestra diferencias notables frente a BF16 (por ejemplo, BFCL baja a 72,5 % y HumanEval+ sube a 40,0 %), por lo que esos numeros deben tomarse con cautela.
- La longitud de contexto no esta documentada en la informacion disponible, aunque el resultado de 100,0 % en Long-Context Needle sugiere que conserva la ventana del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-1.9B-SmolLM3-NonUniform
- Repositorio GitHub del proyecto: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Coleccion de modelos Cognitive Core: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
