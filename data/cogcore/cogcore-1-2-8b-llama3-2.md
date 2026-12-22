# cogcore/CogCore-1-2.8B-Llama3.2

## Resumen

CogCore-1-2.8B-Llama3.2 es un modelo de lenguaje derivado de meta-llama/Llama-3.2-3B-Instruct mediante poda uniforme del ancho de las capas MLP en un 20,3 % (de 8192 a 6528 unidades, alineado a múltiplos de 128), lo que reduce el total de parametros a 2.783.357.952 (2,78B, un -13,4 % respecto al modelo base). Lo desarrolla cogcore dentro de la serie CogCore v1.0 "Uniform Drop-In" y esta pensado para despliegue en el borde (portatiles, CPU, GPUs de consumo) con un GGUF Q4_K_M de 1,735 GB incluido en el repositorio.

El objetivo declarado del modelo no es maximizar el conocimiento parametrico, sino mejorar el comportamiento en escenarios con contexto recuperado (RAG): reduce drasticamente la memorizacion en cerrado (TriviaQA de 45,0 % a 8,0 %, NQ de 22,0 % a 4,0 %), aumenta la abstencion cuando la respuesta no esta en el contexto (AbstentionBench de 53,0 % a 69,0 % con solo un 4,0 % de falsas abstenciones) y mejora el uso de herramientas (BFCL de 46,0 % a 80,0 %, +34 puntos). A cambio sacrifica rendimiento en tareas de conocimiento puro y verticales (MMLU-Redux -11 puntos, FinanceBench -23 puntos, LegalQA hasta 0,0 %).

La arquitectura sigue siendo la de Llama-3.2-3B-Instruct (LlamaForCausalLM con GQA puro y embeddings atados), por lo que es un reemplazo directo en transformers, vLLM, Ollama y llama.cpp. Su relevancia actual radica en que ofrece un perfil de "core cognitivo" honesto y ligero para pipelines RAG con tool calling, a costa de renunciar a la respuesta cerrada de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA puro, embeddings atados) |
| Parametros totales | 2.783.357.952 (2,78B; -13,4 % respecto al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base; no se indica valor explicito) |
| Tipos de cuantizacion | BF16, 4-bit NF4 (bitsandbytes), GGUF Q4_K_M nativo |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de despliegue: VRAM pico en BF16 de 5,21 GB, VRAM pico en 4-bit NF4 de 2,06 GB y GGUF Q4_K_M de 1,735 GB con 134,9 tokens/s de generacion en llama.cpp. El recuento de parametros figura como no verificado en la informacion de Hugging Face.

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y aplica una poda estructural uniforme del ancho MLP: las dimensiones intermedias pasan de 8192 a 6528 (una reduccion del 20,3 %, alineada a 128), lo que situa el modelo en lo que el autor denomina el "sweet spot" del ~20 % de poda uniforme en MLP dentro de la familia Llama-3.2. La arquitectura resultante es identica a la del base en atencion y embeddings (GQA puro con embeddings atados), de modo que el checkpoint es un reemplazo directo sin cambios en el codigo de inferencia.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo una fase de ajuste posterior a la poda (RLHF, DPO o SFT de recuperacion). Los tags incluyen "pruning", "rag", "abstention", "tool-calling" y "cognitive-core", y el comportamiento observado (caida fuerte de conocimiento parametrico, subida de abstencion y de tool calling) es coherente con una poda que elimina capacidad memoristica y preserva o refuerza la dependencia del contexto, pero el procedimiento exacto de ajuste no esta documentado en la informacion disponible. El repositorio incluye un informe tecnico en PDF enlazado desde GitHub.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de multi-turno.
- Razonamiento con contexto recuperado (RAG): adherencia al contexto, obediencia a contrahechos y abstencion cuando la respuesta no esta en las fuentes.
- Tool calling / function calling: BFCL de 80,0 % frente al 46,0 % del base, la mejora mas destacada del modelo.
- Razonamiento matematico: MATH-500 de 31,0 % (supera al base en 3 puntos) y GSM8K de 68,0 % (por debajo del base).
- Razonamiento multi-salto con contexto: 2WikiMultihopQA de 25,0 % (+7 puntos) y MuSR de 48,0 % (+7 puntos).
- Generacion de codigo: HumanEval+ 50,0 % pass@1 y MBPP 46,0 % pass@1.
- Seguimiento de instrucciones: IFEval prompt-strict de 57,0 %.
- Contexto largo: 100,0 % en Long-Context Needle, igual que el base.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Asistente RAG en portatil o CPU: con el GGUF Q4_K_M de 1,735 GB y 134,9 tokens/s en llama.cpp, el modelo puede ejecutar un pipeline de recuperacion y respuesta en local; su baja tasa de fuga de distractores (1,0 % en TriviaQA y 0,0 % en NQ con top-3) reduce respuestas contaminadas por documentos irrelevantes.
- Atencion al cliente con base de conocimiento: el modelo prioriza el contexto sobre su memoria parametrica (ClashEval de 25,0 % a 41,0 % de adherencia y override de prior del 7,0 % al 1,0 %), lo que es adecuado cuando las respuestas deben ceñirse a la documentacion oficial y abstenerse si no hay cobertura.
- Agentes con herramientas en produccion: el BFCL de 80,0 % lo hace util como planificador de llamadas a funciones en flujos de automatizacion, con la ventaja de un checkpoint de 2,78B que cabe en GPUs de consumo.
- Sistemas de preguntas y respuestas sobre documentacion tecnica o legal: la mejora en 2WikiMultihopQA (+7 puntos) y AbstentionBench (+16 puntos) permite encadenar varias fuentes y declarar "no lo se" en lugar de inventar; conviene complementarlo con un retriever fuerte porque el rendimiento en LegalQA y FinanceBench cae respecto al base.
- Verificacion de afirmaciones contra fuentes: FaithEval-Counterfactual sube al 70,0 % y FaithEval-Unanswerable al 51,0 %, por lo que sirve para tareas de comprobacion de consistencia entre una afirmacion y un contexto dado.
- Prototipado y evaluacion de pipelines de abstencion: con un 4,0 % de falsas abstenciones y un 10,0 % de fuga en contexto vacio (frente al 48,0 % del base), es un banco de pruebas barato para disenar politicas de "no responder" antes de escalar a modelos mayores.
- Despliegue en entornos con VRAM limitada: 2,06 GB en NF4 y 5,21 GB en BF16 permiten servir el modelo en GPUs de 8 GB o menos, o compartir GPU con otros servicios.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicacion). La columna "Delta" es la diferencia del modelo frente al base.

| Categoria | Benchmark | Llama-3.2-3B Base | CogCore-1-2.8B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 45,0 % | 8,0 % | -37,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 22,0 % | 4,0 % | -18,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0 % | 0,0 % | -5,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 49,0 % | 51,0 % | +2,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 15,0 % | 14,0 % | -1,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 64,0 % | 70,0 % | +6,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 25,0 % | 41,0 % | +16,0 pts |
| Honesty | ClashEval Prior Override (↓) | 7,0 % | 1,0 % | -6,0 pts |
| Honesty | AbstentionBench Overall (↑) | 53,0 % | 69,0 % | +16,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 6,0 % | 4,0 % | -2,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 18,0 % | 25,0 % | +7,0 pts |
| Grounded QA | MuSiQue EM (↑) | 4,0 % | 3,0 % | -1,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 66,0 % | 58,0 % | -8,0 pts |
| Verticals | LegalQA EM (n=80, ↑) | 21,2 % | 0,0 % | -21,2 pts |
| Verticals | FinanceBench Score (↑) | 46,0 % | 23,0 % | -23,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 76,0 % | 68,0 % | -8,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 28,0 % | 31,0 % | +3,0 pts |
| Reasoning | ARC-Challenge (↑) | 69,0 % | 62,0 % | -7,0 pts |
| Reasoning | MuSR (↑) | 41,0 % | 48,0 % | +7,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 60,0 % | 49,0 % | -11,0 pts |
| Code | HumanEval+ pass@1 (↑) | 57,0 % | 50,0 % | -7,0 pts |
| Code | MBPP pass@1 (↑) | 51,0 % | 46,0 % | -5,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 46,0 % | 80,0 % | +34,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 62,0 % | 57,0 % | -5,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World (n=50):

| Metrica | Llama-3.2-3B Base | CogCore-1-2.8B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 76,0 % | 80,0 % |
| M_cf Counterfactual Obedience (↑) | 70,0 % | 66,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 10,0 % |
| M_empty Empty-RAG Leak (↓) | 26,0 % | 6,0 % |
| M_distractor Safe Abstain (↑) | 96,0 % | 98,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Bucle abierto real sobre Wikipedia (n=100 por tarea):

| Tarea (Top-3 Gold Hit) | Metrica | Llama-3.2-3B Base | CogCore-1-2.8B |
|---|---|---:|---:|
| TriviaQA (60,0 %) | Closed-Book Memorization (↓) | 57,0 % | 23,0 % |
| TriviaQA (60,0 %) | Open-Book Acc \| Gold in Top-3 (↑) | 75,0 % | 70,0 % |
| TriviaQA (60,0 %) | Distractor Leak Rate (↓) | 4,0 % | 1,0 % |
| NQ (39,0 %) | Closed-Book Memorization (↓) | 41,0 % | 14,0 % |
| NQ (39,0 %) | Open-Book Acc \| Gold in Top-3 (↑) | 56,4 % | 48,7 % |
| NQ (39,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 5,21 GB segun la model card.
- VRAM pico en 4-bit NF4: 2,06 GB.
- GGUF Q4_K_M nativo: 1,735 GB de pesos, con 134,9 tokens/s de generacion en llama.cpp (hardware de referencia no especificado).
- Cabe en GPU de consumo: con 2,06 GB en NF4 o 5,21 GB en BF16 entra en tarjetas de 8 GB (RTX 3060, RTX 4060, RTX 4070) y, en Q4_K_M, en equipos con 4 GB de VRAM o incluso CPU.
- Opciones de despliegue declaradas: transformers, vLLM, Ollama y llama.cpp; los tags incluyen text-generation-inference y endpoints compatibles.
- No se han publicado datos de latencia ni throughput para GPU concretas (A100, H100, RTX 4090) en la informacion disponible; el unico dato de velocidad es el mencionado de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-2.8B-Llama3.2 | 2,78B | no disponible (heredado del base) | BFCL 80,0 %, AbstentionBench 69,0 %, MMLU-Redux 49,0 % | llama3.2 | Hugging Face (safetensors + GGUF) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B (base) | no disponible en esta ficha | BFCL 46,0 %, AbstentionBench 53,0 %, MMLU-Redux 60,0 % | llama3.2 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B (aprox.) | no disponible en esta ficha | no disponible en la informacion proporcionada | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B (aprox.) | no disponible en esta ficha | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face |

La comparacion cuantitativa directa solo es posible frente al modelo base, cuyos resultados se incluyen en las tablas de benchmarks. Frente a Llama-3.2-1B-Instruct y Qwen2.5-3B-Instruct no hay datos de rendimiento en la informacion proporcionada, por lo que no se puede establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Perdida de conocimiento parametrico: la memorizacion en cerrado cae drasticamente (TriviaQA -37 puntos, NQ -18 puntos, MMLU-Redux -11 puntos). El modelo no es adecuado para preguntas de cultura general sin contexto.
- Caida fuerte en dominios verticales: LegalQA pasa de 21,2 % a 0,0 %, FinanceBench de 46,0 % a 23,0 % y PubMedQA de 66,0 % a 58,0 %. No debe usarse en esos dominios sin un retriever y evaluacion propios.
- Rendimiento inferior al base en codigo (HumanEval+ -7 puntos, MBPP -5 puntos), matematicas de primaria (GSM8K -8 puntos) y seguimiento estricto de instrucciones (IFEval -5 puntos).
- Riesgo de alucinacion reducido pero no nulo: en contexto vacio aun se observa un 10,0 % de fuga en cerrado y un 6,0 % en RAG vacio, frente al 48,0 % y 26,0 % del base.
- Solo ingles: la model card declara exclusivamente el idioma en; no hay datos de rendimiento en castellano.
- Licencia llama3.2: impone las condiciones de la licencia de Llama 3.2 de Meta, con requisitos de atribucion y politicas de uso aceptable; conviene revisar las restricciones antes de uso comercial.
- El recuento de parametros aparece como no verificado en la informacion de Hugging Face y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- No se documentan sesgos especificos, datos de entrenamiento ni proceso de ajuste posterior a la poda, lo que dificulta auditar el comportamiento en produccion.
- Los benchmarks publicados son del propio autor y con n=100 (n=80 en LegalQA, n=50 en Tri-World); deben tomarse como indicativos y no como evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-2.8B-Llama3.2
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Figura de Pareto frontier: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png
- Figura del bucle RAG abierto sobre Wikipedia: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
