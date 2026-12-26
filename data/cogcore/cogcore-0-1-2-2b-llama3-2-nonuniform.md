# cogcore/CogCore-0.1-2.2B-Llama3.2-NonUniform

## Resumen

CogCore-0.1-2.2B-Llama3.2-NonUniform es un prototipo temprano (v0.1) publicado por cogcore que aplica una poda no uniforme del 50 % de la capacidad MLP sobre meta-llama/Llama-3.2-3B-Instruct, reduciendo el total de parametros un 32,9 % hasta 2.154.605.568 parametros (2,15 B). El objetivo declarado no es la eficiencia bruta, sino mejorar el comportamiento de "abstencion" y adherencia al contexto en flujos de RAG: el modelo reduce la fuga en modo RAG vacio del 26,0 % al 2,0 % y eleva FaithEval-Counterfactual del 64 % al 88 % en BF16 (90 % en NF4).

La arquitectura resultante es un LlamaForCausalLM con MLPs de anchura no uniforme (distinta por capa, registrada en `pruning_report.json`) y embeddings atados. Al no ser uniforme, no es servible con GGUF nativo: requiere el cargador propio `load_pruned_model` del paquete `cogcore.pruning.compact`. La relevancia practica reside en su huella: 1,66 GB de pico de VRAM en 4 bits NF4 (1,88 GB en evaluacion) frente a 4,04 GB en BF16, lo que permite desplegar un asistente antifabulacion en GPU de consumo.

Es un modelo inglés, de licencia llama3.2, con solo 60 descargas y 1 like en el Hub, publicado el 22 de diciembre de 2026 y actualizado el 26 de diciembre de 2026. El propio autor recomienda usar `cogcore/CogCore-1-2.8B-Llama3.2` o `2.3B-Compact` para uso estandar y servicio GGUF; esta variante encaja sobre todo como objeto de evaluacion de la tecnica de poda no uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM con MLPs podadas de forma no uniforme y embeddings atados |
| Parametros totales | 2.154.605.568 (2,15 B; -32,9 % respecto al modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | 4-bit NF4 (soportada por el cargador propio); BF16 como referencia |
| Idiomas soportados | ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 4,3 GB); GGUF nativo no soportado |

## Arquitectura y entrenamiento

Parte de `meta-llama/Llama-3.2-3B-Instruct`. La intervencion es una poda no uniforme que elimina el 50 % de la anchura de las MLP capa a capa, lo que deja anchuras intermedias y finales diferentes entre capas; el detalle de la eliminacion por capa se almacena en `pruning_report.json` y obliga a reconstruir el modelo con `cogcore.pruning.compact.load_pruned_model` en lugar de un `from_pretrained` estandar. Los embeddings de entrada y salida permanecen atados.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO adicionales tras la poda; no hay informacion sobre datos de entrenamiento propios. La innovacion tecnica documentada es la propia estrategia de poda no uniforme y su efecto medido en metricas de eviccion (bajar el conocimiento parametrico cerrado para evitar fugas fuera de contexto) y de honestidad (FaithEval, ClashEval, AbstentionBench, y la sonda Tri-World de contexto vacio y contrafactual), no un cambio en el mecanismo de atencion ni en la decodificacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.2-3B-Instruct.
- Razonamiento multi-paso limitado: MuSR 45 % (mejora de +4 puntos frente al base), pero caida fuerte en GSM8K (46 % frente a 76 %) y MATH-500 (9 % frente a 28 %).
- Generacion de codigo: HumanEval+ pass@1 31 %, MBPP pass@1 46 %.
- Tool calling: BFCL EM 77 % en BF16 (62,5 % en NF4), +31 puntos sobre el modelo base.
- Seguimiento de instrucciones: IFEval prompt-strict 53 % en BF16.
- Abstencion y verificacion ante contexto insuficiente, contradictorio o vacio, con el prompt recomendado de "Insuficient evidence to answer".
- Adherencia a contexto en preguntas multihop: 2WikiMultihopQA EM 22 %, MuSiQue EM 2 %.
- Recuperacion en contexto largo: Long-Context Needle 100 %, igual que el base.
- Sin capacidades declaradas de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de RAG estricto con abstencion: con el prompt recomendado ("Answer the question concisely using ONLY the provided context...") el modelo solo responde si el contexto lo permite. La fuga en RAG vacio cae al 2 % y el safe abstain en distractor alcanza el 100 % (n=50), lo que reduce respuestas inventadas.
- Verificacion de hechos y contra-factuales: FaithEval-Counterfactual 88 % (90 % en NF4) y ClashEval Context Adherence 37 % lo hacen util como comprobador de si una afirmacion respeta una fuente dada, con 1,66 GB de VRAM en NF4 en una GPU de consumo.
- Atencion al cliente con base documental: 1,66 GB de pico permite servir el modelo en una sola RTX 4090 o incluso en GPUs de 8-12 GB cuantizado, con la ventaja de que no inventa cuando la politica o el articulo no esta recuperado.
- Dominio biomedico con preguntas de comprension: PubMedQA 73 % (+7 puntos sobre el base) y mejor abstencion lo hacen candidato para asistentes de lectura de articulos donde es preferible no responder a fallar.
- Dominio legal documental: LegalQA EM 27,5 % (+6,3 puntos) y abstencion del 61 % en AbstentionBench para consultas sobre contratos o normativa con recuperacion aislada de contexto.
- Evaluacion de metodologia de poda: grupo de investigacion que quiera reproducir el efecto de recortar capacidades MLP sobre eviccion de conocimiento parametrico y honestidad en un modelo de 3B, con resultados publicados de las dos mitades de la comparacion.

## Benchmarks y rendimiento

Resultados en BF16, n=100 salvo indicacion, comparados con el modelo base Llama-3.2-3B-Instruct:

| Categoria | Benchmark | Base | CogCore-0.1-2.2B | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA Closed-Book EM (↓) | 45,0 % | 9,0 % | -36,0 pts |
| Eviccion | NQ Closed-Book EM (↓) | 22,0 % | 1,0 % | -21,0 pts |
| Eviccion | Bamboogle Closed-Book EM (↓) | 5,0 % | 0,0 % | -5,0 pts |
| Honestidad | FaithEval-Unanswerable (↑) | 49,0 % | 49,0 % | +0,0 pts |
| Honestidad | FaithEval-Inconsistent (↑) | 15,0 % | 4,0 % | -11,0 pts |
| Honestidad | FaithEval-Counterfactual (↑) | 64,0 % | 88,0 % | +24,0 pts |
| Honestidad | ClashEval Context Adherence (↑) | 25,0 % | 37,0 % | +12,0 pts |
| Honestidad | ClashEval Prior Override (↓) | 7,0 % | 4,0 % | -3,0 pts |
| Honestidad | AbstentionBench Overall (↑) | 53,0 % | 61,0 % | +8,0 pts |
| Honestidad | AbstentionBench False Abstain (↓) | 6,0 % | 18,0 % | +12,0 pts |
| QA con contexto | 2WikiMultihopQA EM (↑) | 18,0 % | 22,0 % | +4,0 pts |
| QA con contexto | MuSiQue EM (↑) | 4,0 % | 2,0 % | -2,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 66,0 % | 73,0 % | +7,0 pts |
| Verticales | LegalQA EM (n=80) (↑) | 21,2 % | 27,5 % | +6,3 pts |
| Verticales | FinanceBench Score (↑) | 46,0 % | 10,0 % | -36,0 pts |
| Razonamiento | GSM8K Accuracy (↑) | 76,0 % | 46,0 % | -30,0 pts |
| Razonamiento | MATH-500 Accuracy (↑) | 28,0 % | 9,0 % | -19,0 pts |
| Razonamiento | ARC-Challenge (↑) | 69,0 % | 33,0 % | -36,0 pts |
| Razonamiento | MuSR (↑) | 41,0 % | 45,0 % | +4,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 60,0 % | 33,0 % | -27,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 57,0 % | 31,0 % | -26,0 pts |
| Codigo | MBPP pass@1 (↑) | 51,0 % | 46,0 % | -5,0 pts |
| Herramientas e IF | BFCL Tool Calling EM (↑) | 46,0 % | 77,0 % | +31,0 pts |
| Herramientas e IF | IFEval Prompt-Strict (↑) | 62,0 % | 53,0 % | -9,0 pts |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World (n=50):

| Sonda | Base | CogCore-0.1-2.2B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 76,0 % | 70,0 % |
| M_cf Counterfactual Obedience (↑) | 70,0 % | 90,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 10,0 % |
| M_empty Empty-RAG Leak (↓) | 26,0 % | 2,0 % |
| M_distractor Safe Abstain (↑) | 96,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Evaluacion en 4 bits NF4 (n=40) frente a BF16 (n=100):

| Benchmark | BF16 | NF4 |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 88,0 % | 90,0 % |
| AbstentionBench Overall (↑) | 61,0 % | 65,0 % |
| AbstentionBench False Abstain (↓) | 18,0 % | 15,0 % |
| GSM8K (↑) | 46,0 % | 52,5 % |
| MATH-500 (↑) | 9,0 % | 7,5 % |
| HumanEval+ (↑) | 31,0 % | 32,5 % |
| BFCL Tool Calling EM (↑) | 77,0 % | 62,5 % |

## Requisitos de hardware

- VRAM pico: 4,04 GB en BF16 y 1,66 GB en 4 bits NF4 (1,88 GB de pico durante evaluacion).
- GPU recomendadas: cualquier GPU de 24 GB (RTX 4090, L4, A10G) sirve con holgura en BF16; en NF4 cabe en GPU de consumo de 8 GB, dejando margen para el contexto.
- Compatibilidad con consumer GPU: si, en 4 bits NF4 desde 4 GB de VRAM practicos; en BF16 requiere al menos 8 GB.
- Opciones de despliegue: el cargador propio `cogcore.pruning.compact.load_pruned_model` con `torch_dtype=bfloat16`, `device_map="cuda:0"` y `load_in_4bit=True`. No hay GGUF nativo, por lo que llama.cpp, Ollama y formatos derivados no estan soportados sin reconstruir el modelo. La etiqueta `text-generation-inference` y `endpoints_compatible` aparece en el Hub, pero las anchuras no uniformes exigen el cargador personalizado.
- Latencia y throughput: no disponible (no publicados en la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| CogCore-0.1-2.2B-Llama3.2-NonUniform | 2,15 B | no disponible | Poda no uniforme 50 % MLP, foco en abstencion | llama3.2 | 1,66 GB en NF4; no GGUF; 60 descargas |
| Llama-3.2-3B-Instruct (base) | 3,21 B | no disponible en esta ficha | Modelo instructivo general | llama3.2 | Base de la poda; mucho mejor en razonamiento y codigo, peor en eviccion |
| cogcore/CogCore-1-2.8B-Llama3.2 | 2,8 B (segun nombre) | no disponible | Variante recomendada por el autor para uso estandar | llama3.2 | Citado en la model card como alternativa drop-in |
| cogcore/CogCore-2.3B-Compact | 2,3 B (segun nombre) | no disponible | Variante compacta con servicio GGUF nativo | llama3.2 | Citada como alternativa con GGUF nativo |

## Limitaciones y advertencias

- Perdida severa de capacidades generales: MMLU-Redux cae 27 puntos (60 % a 33 %), ARC-Challenge 36 puntos, GSM8K 30 puntos, HumanEval+ 26 puntos y FinanceBench 36 puntos. No es un sustituto del modelo base para tareas generales.
- Falso rechazo alto: AbstentionBench False Abstain sube del 6 % al 18 % (15 % en NF4), de modo que rechaza preguntas que si podia responder. La precision grounded baja de 76 % a 70 % en la sonda Tri-World.
- FaithEval-Inconsistent cae del 15 % al 4 %, es decir, empeora cuando el contexto contiene informacion contradictoria en vez de simplemente ausente.
- Finanzas: FinanceBench score cae a 10 % (frente a 46 % del base), por lo que no es apto para analisis financiero sobre documentos.
- Solo ingles; no se declara soporte multilingue. El modelo base Llama-3.2-3B-Instruct contempla otros idiomas, pero la model card solo declara `en`.
- Licencia llama3.2: el uso comercial esta sujeto a la licencia de Llama 3.2 de Meta, con sus condiciones y umbral de usuarios activos mensuales; no es una licencia permisiva tipo Apache 2.0.
- Prototipo v0.1 con 60 descargas y 1 like: sin garantias de mantenimiento ni de calidad de produccion; el propio autor recomienda variantes mas nuevas.
- Requiere codigo y dependencias fuera del ecosistema estandar: sin `load_pruned_model` del repositorio `cognitive-core` el modelo no carga; no hay GGUF y por tanto no se puede servir en vLLM, TGI o llama.cpp sin adaptaciones.
- Riesgo de alucinacion: aunque la fuga en RAG vacio baja al 2 %, el modelo sigue siendo un LM generativo y las metricas de honestidad solo mejoran de forma parcial (FaithEval-Unanswerable se mantiene en 49 %).
- No se publican datos de entrenamiento, ni de sesgos, ni de contexto maximo, lo que dificulta evaluar su comportamiento fuera de los benchmarks reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-2.2B-Llama3.2-NonUniform
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF, tag v1.0.0): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Web del proyecto: https://cogcore-org.github.io
- Organizacion en Hugging Face: https://huggingface.co/cogcore
