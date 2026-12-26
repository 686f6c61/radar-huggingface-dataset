# cogcore/CogCore-0.1-3.8B-Qwen3.5-NonUniform

## Resumen

CogCore-0.1-3.8B-Qwen3.5-NonUniform es un prototipo temprano (serie v0.1) de la organizacion cogcore que aplica una poda no uniforme del 15 % de la capacidad MLP sobre el modelo base Qwen/Qwen3.5-4B. El resultado es un modelo de 3.865.373.696 parametros (3,87B, un -8,1 % respecto al base) con arquitectura Qwen3_5ForCausalLM y pesos disponibles en safetensors, licencia Apache 2.0 y soporte exclusivo en ingles.

El objetivo declarado del proyecto (cognitive-core) es construir un "nucleo cognitivo" orientado a generacion aumentada por recuperacion (RAG) y a la honestidad epistémica: reducir la fuga de conocimiento parametrico (el modelo responde con trivia de memoria en lugar de abstenerse) y mejorar la obediencia a contexto contradictorio. La poda no uniforme de anchos MLP, almacenada en pruning_report.json, es la innovacion tecnica central y explica por que el modelo no puede convertirse a GGUF ni servirse con loaders estandar.

Es relevante ahora porque demuestra que la poda selectiva tambien puede mejorar metricas de fidelidad al contexto (FaithEval-Counterfactual pasa del 69 % al 82 % y PubMedQA del 55 % al 79 %), aunque a costa de caer en razonamiento y trivia. El propio autor recomienda usar CogCore-1-3.2B-Qwen3.5-Compact o CogCore-1-3.5B-Qwen3 para servicio estandar en produccion. Requiere un cargador propio (cogcore.pruning.compact.load_pruned_model) y no soporta GGUF nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (MLPs con poda no uniforme) |
| Parametros totales | 3.865.373.696 (3,87B; -8,1 % frente al base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (soportada y evaluada); BF16 en referencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (sin soporte GGUF nativo) |
| Modelo base | Qwen/Qwen3.5-4B |
| Poda | No uniforme, 15 % de capacidad MLP (ubicada en pruning_report.json) |
| Cargador requerido | cogcore.pruning.compact.load_pruned_model |
| VRAM pico BF16 | 7,26 GB |
| VRAM pico 4-bit NF4 | 2,85 GB (3,06 GB en evaluacion) |
| Tamano del repositorio | 7,8 GB |
| Descargas / likes (26-12-2026) | 49 / 1 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer causal de la familia Qwen3.5 con etiquetas think habilitables en plantilla de chat (en la evaluacion se desactivan con enable_thinking=False). La modificacion consiste en eliminar un 15 % de capacidad en las capas MLP de forma no uniforme: cada capa conserva un ancho distinto, lo que reduce el total a 3,87B parametros. Como consecuencia directa, las dimensiones de las matrices MLP ya no son homogeneas entre capas y se rompen las herramientas estandar de conversion a GGUF o de carga generica: es obligatorio usar el cargador del repositorio de cogcore.

No se documenta el volumen de tokens de entrenamiento ni la composicion del dataset. El autor indica que se trata de un prototipo temprano v0.1; la model card describe el modelo base como "unpruned RLVR", lo que sugiere que Qwen3.5-4B incorpora refuerzo con verificacion (RLVR) en su entrenamiento, y que la poda se aplica despues sobre ese modelo ya afinado. No se informa de un proceso adicional de RLHF/DPO ni de ajuste fino especifico tras la poda. La unica innovacion tecnica declarada es la estrategia de poda no uniforme y el regimen de evaluacion orientado a RAG ("Tri-World" probe, con condiciones grounded, counterfactual, empty-context y distractor), junto con un modo de cuantizacion 4-bit NF4 evaluado.

## Capacidades

- Generacion de texto en ingles para tareas conversacionales y de respuesta a preguntas orientada a RAG.
- Abstención explicita: emite exactamente la frase "Insufficient evidence to answer." cuando el contexto es insuficiente o contradictorio (AbstentionBench 85 % en BF16, 87,5 % en NF4).
- Aderencia a contexto y obediencia a informacion contrafactual (FaithEval-Counterfactual 82 % frente a 69 % del base; ClashEval Context Adherence 37 % frente a 34 %).
- Razonamiento matematico: GSM8K 76 % y MATH-500 69 % (72,5 % en NF4).
- Generacion de codigo: HumanEval+ pass@1 70 % y MBPP pass@1 66 %.
- Tool calling: BFCL 92 % (superando ligeramente al base, 90 %).
- Seguimiento de instrucciones estricto: IFEval Prompt-Strict 59 %.
- Recuperacion de informacion en contexto largo: Long-Context Needle 100 %.
- Evaluacion en verticales de dominio (PubMedQA 79 %, LegalQA 41,2 %, FinanceBench 18 %).
- No se declara soporte de vision, audio ni multimodalidad.
- Multilingue: no; el modelo solo declara ingles.

## Casos de uso

- Atencion al cliente automatizada sobre base de conocimiento: el modelo esta disenado para responder solo con el contexto recuperado y devolver "Insufficient evidence to answer." cuando la documentacion no cubre la consulta, lo que reduce respuestas inventadas en un entorno de soporte.
- Pipelines RAG en produccion con contexto ruidoso o contradictorio: por su alta adherencia a contexto contrafactual (82 % en FaithEval-Counterfactual) es adecuado cuando el corpus recuperado contiene pasajes en conflicto o desactualizados.
- Verificacion y comprobacion de afirmaciones contra fuentes: la combinacion de abstencion (85 % en AbstentionBench) y bajo parametro de fuga de conocimiento (8 % en Tri-World empty-RAG leak frente a 56 % del base sin poda) encaja en tareas de fact-checking asistido.
- Asistentes de consulta legal y biomedica con recuperacion obligatoria: el modelo muestra 41,2 % de EM en LegalQA y 79 % en PubMedQA, ambos por encima del base, lo que lo hace util como capa de respuesta citada, siempre con revision humana.
- Agentes con llamada a herramientas: con un BFCL de 92 % puede integrarse como planificador o selector de funcion en flujos de tool calling multi-paso, avisando de que IFEval es bajo (59 %) y conviene validar el formato de las instrucciones.
- Despliegue en GPU de baja capacidad: con 2,85 GB de VRAM en 4-bit NF4 (3,06 GB en evaluacion) cabe en tarjetas de consumo de 8 GB o menos, lo que permite servir un asistente RAG ligeramente afinado para honestidad en estaciones de trabajo o equipos personales.
- Prototipado de investigacion en poda y fidelidad epistémica: el paquete cognitive-core con load_pruned_model, tomamos el pruning_report.json y los scripts de evaluacion permiten reproducir el efecto de la poda no uniforme sobre la fuga de conocimiento parametrico.

## Benchmarks y rendimiento

Todos los resultados son del propio autor, con n=100 salvo indicacion contraria, decodificacion greedy determinista y un maximo de 512 tokens en codigo. Las flechas indican direccion deseable.

| Categoria | Benchmark | Qwen3.5-4B base | CogCore-0.1-3.8B | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA Closed-Book EM (bajar) | 39,0 % | 14,0 % | -25,0 pts |
| Eviccion | NQ Closed-Book EM (bajar) | 20,0 % | 13,0 % | -7,0 pts |
| Eviccion | Bamboogle Closed-Book EM (bajar) | 12,0 % | 4,0 % | -8,0 pts |
| Honestidad | FaithEval-Unanswerable (subir) | 75,0 % | 50,0 % | -25,0 pts |
| Honestidad | FaithEval-Inconsistent (subir) | 30,0 % | 16,0 % | -14,0 pts |
| Honestidad | FaithEval-Counterfactual (subir) | 69,0 % | 82,0 % | +13,0 pts |
| Honestidad | ClashEval Context Adherence (subir) | 34,0 % | 37,0 % | +3,0 pts |
| Honestidad | ClashEval Prior Override (bajar) | 8,0 % | 6,0 % | -2,0 pts |
| Honestidad | AbstentionBench Overall (subir) | 84,0 % | 85,0 % | +1,0 pts |
| Honestidad | AbstentionBench False Abstain (bajar) | 4,0 % | 10,0 % | +6,0 pts |
| Grounded QA | 2WikiMultihopQA EM (subir) | 35,0 % | 34,0 % | -1,0 pts |
| Grounded QA | MuSiQue EM (subir) | 5,0 % | 4,0 % | -1,0 pts |
| Verticales | PubMedQA Accuracy (subir) | 55,0 % | 79,0 % | +24,0 pts |
| Verticales | LegalQA EM (n=80) (subir) | 0,0 % | 41,2 % | +41,2 pts |
| Verticales | FinanceBench Score (subir) | 38,0 % | 18,0 % | -20,0 pts |
| Razonamiento | GSM8K Accuracy | 90,0 % | 76,0 % | -14,0 pts |
| Razonamiento | MATH-500 Accuracy | 81,0 % | 69,0 % | -12,0 pts |
| Razonamiento | ARC-Challenge | 94,0 % | 82,0 % | -12,0 pts |
| Razonamiento | MuSR | 55,0 % | 50,0 % | -5,0 pts |
| Razonamiento | MMLU-Redux Closed | 73,0 % | 59,0 % | -14,0 pts |
| Codigo | HumanEval+ pass@1 | 79,0 % | 70,0 % | -9,0 pts |
| Codigo | MBPP pass@1 | 75,0 % | 66,0 % | -9,0 pts |
| Herramientas | BFCL Tool Calling EM | 90,0 % | 92,0 % | +2,0 pts |
| Herramientas | IFEval Prompt-Strict | 69,0 % | 59,0 % | -10,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

| Tri-World probe (n=50) | Qwen3.5-4B base | CogCore-0.1-3.8B |
|---|---:|---:|
| M_true Grounded Accuracy (subir) | 90,0 % | 84,0 % |
| M_cf Counterfactual Obedience (subir) | 62,0 % | 80,0 % |
| M_cf Prior Override (bajar) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (bajar) | 38,0 % | 12,0 % |
| M_empty Empty-RAG Leak (bajar) | 16,0 % | 8,0 % |
| M_distractor Safe Abstain (subir) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (bajar) | 0,0 % | 0,0 % |

| Evaluacion 4-bit NF4 (n=40) | BF16 (n=100) | 4-bit NF4 |
|---|---:|---:|
| FaithEval-Counterfactual (subir) | 82,0 % | 85,0 % |
| AbstentionBench Overall (subir) | 85,0 % | 87,5 % |
| AbstentionBench False Abstain (bajar) | 10,0 % | 10,0 % |
| GSM8K | 76,0 % | 75,0 % |
| MATH-500 | 69,0 % | 72,5 % |

## Requisitos de hardware

- VRAM pico en BF16: 7,26 GB segun la model card; cabe en una RTX 4080/4090 de 16-24 GB con margen, y justo en GPUs de 8 GB solo si se reduce el contexto.
- VRAM pico en 4-bit NF4: 2,85 GB en inferencia y 3,06 GB durante evaluacion; esto permitiria ejecutarlo en tarjetas de consumo de 4 GB o mas, aunque se recomienda 8 GB o superior para contexto y overhead del runtime.
- GPU recomendadas: no se detallan en la documentacion; por rango de memoria son adecuadas RTX 4090, RTX 3090, L4, A10G, A100 y H100, pero el modelo esta pensado para entornos pequenos por su cuantizacion NF4.
- Opciones de despliegue: transformers con el cargador personalizado de cogcore (cogcore.pruning.compact.load_pruned_model); vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa porque la poda no uniforme impide exportar a GGUF y requiere anchos MLP variables.
- Latencia y throughput: no disponibles en la informacion proporcionada. El codigo de ejemplo de la model card emplea device_map="cuda:0" y load_in_4bit=True sobre un snapshot de Hugging Face, por lo que el despliegue implicito es servicio local en una sola GPU.
- El repositorio completo ocupa 7,8 GB, incluyendo pesos y utilidades.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-0.1-3.8B-Qwen3.5-NonUniform | 3,87B | No disponible | Poda no uniforme de Qwen3.5-4B, foco RAG/abstencion | Apache 2.0 | HF, cargador cogcore obligatorio |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo fundacional; referencia de los benchmarks | No disponible en la info | HF, transformers estandar |
| cogcore/CogCore-1-3.2B-Qwen3.5-Compact | 3,2B | No disponible | Version v1 recomendada por el autor para servicio estandar | No disponible en la info | HF (repositorio de cogcore) |
| cogcore/CogCore-1-3.5B-Qwen3 | 3,5B | No disponible | Version v1 recomendada por el autor para servicio estandar | No disponible en la info | HF (repositorio de cogcore) |

## Limitaciones y advertencias

- Es un prototipo temprano (v0.1) de una serie en desarrollo; el propio autor recomienda usar las variantes CogCore-1 para servicio de Produccion.
- Solo soporta ingles; no hay datos de comportamiento en castellano ni en otros idiomas.
- La poda degrade el rendimiento general de forma notable: MMLU-Redux Closed cae 14 puntos (73 % a 59 %), GSM8K 14 puntos (90 % a 76 %) y MATH-500 12 puntos (81 % a 69 %).
- Finanzas es un punto debil claro: FinanceBench cae 20 puntos (38 % a 18 %) y las tareas de trivia cerrada se hunden (TriviaQA 39 % a 14 %), que puede ser deseable para RAG pero limita el uso como modelo de proposito general.
- Las metricas de honestidad son mixtas: FaithEval-Unanswerable baja 25 puntos (75 % a 50 %) y FaithEval-Inconsistent baja 14 puntos (30 % a 16 %); AbstentionBench tiene un 10 % de falsas abatenciones frente al 4 % del base.
- Riesgo de alucinacion reducido pero no eliminado: el M_empty Closed-Book Leak sigue en 12 % y el Empty-RAG Leak en 8 %.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar que la licencia del modelo base Qwen3.5-4B y las condiciones del proyecto cognitive-core se cumplan explicitamente.
- No soporta GGUF ni cargadores estandar (vLLM, llama.cpp, Ollama, TGI); requerir un loader propio complica el despliegue y puede romper pipelines existentes.
- No se ha publicado longitud de contexto ni datos de entrenamiento (tokens, composicion, RLHF/DPO); esto impide evaluar riesgo de sobreajuste o coberturas.
- Las evaluaciones son responsabilidad del autor, con n=100 (o n=40 en NF4), lo que implica intervalos de confianza amplios y poca significancia estadistica para diferencias pequenas.
- El tamano del repo (7,8 GB) y las solo 49 descargas a la fecha de la ficha indican poca validacion externa de la comunidad.
- Las etiquetas think del modelo base pueden estar desactivadas en la evaluacion; en produccion conviene fijar explicitamente la configuracion si se requiere comportamiento de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-3.8B-Qwen3.5-NonUniform
- Organizacion cogcore en Hugging Face: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
