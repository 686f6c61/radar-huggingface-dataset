# cogcore/CogCore-1-3.5B-Qwen3

## Resumen

CogCore-1-3.5B-Qwen3 es un modelo de generacion de texto en ingles derivado de Qwen/Qwen3-4B mediante poda uniforme del 21,1 % del ancho de las capas MLP, lo que reduce el total de parametros a 3.456.237.056 (3,46 B, un 14,1 % menos que el modelo base). Lo desarrolla cogcore y se publica bajo licencia Apache 2.0, con soporte para transformers, vLLM, Ollama y llama.cpp.

Su propuesta diferencial no es la capacidad bruta, sino la "eviccion de trivia": al recortar conocimiento parametrico, el modelo reduce drasticamente la memorizacion cerrada (1,0 % en TriviaQA y 0,0 % en NQ) y aumenta la abstencion y el seguimiento de contexto, lo que lo orienta a pipelines RAG y razonamiento fundamentado en documentos. Mantiene capacidades de razonamiento matematico (84,0 % GSM8K), tool calling (89,0 % BFCL) e instrucciones (73,0 % IFEval), con una ventana de contexto heredada de Qwen3-4B.

Es relevante ahora porque ofrece un GGUF nativo Q4_K_M de 2,006 GB con un rendimiento declarado de 256,4 tokens/s en llama.cpp, pensado para despliegue universal en entornos con VRAM limitada, a costa de sacrificar rendimiento en conocimiento cerrado, codigo y algunos benchmarks financieros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM con atencion GQA pura (transformer decoder-only) |
| Parametros totales | 3.456.237.056 (3,46 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,006 GB), NF4 de 4 bits (BitsAndBytes), BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

Otras especificaciones declaradas: ancho MLP uniforme de 7680 (frente a 9728 del base, alineado a multiplos de 128, -21,1 %); VRAM pico de 6,46 GB en BF16 y 2,40 GB en NF4 de 4 bits; tamano del repositorio 9,1 GB; descargas en el Hub: 371; likes: 0.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y aplica una poda uniforme de ancho en las capas MLP, recortando un 21,1 % de la anchura (de 9728 a 7680, alineada a 128) sin eliminar capas ni cabezas de atencion. Conserva la atencion GQA pura del modelo base y se distribuye como "drop-in" en la serie CogCore v1.0 Uniform Drop-In, con pesos en safetensors y un GGUF Q4_K_M empaquetado en el propio repositorio.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card atribuye el comportamiento de eviccion de trivia y de mayor adherencia al contexto a la propia poda, y menciona ademas un sistema complementario de "cartuchos" de memoria KV externos (18,0 MB, con enrutado en 4,1 ms), reportado con 73,3 ± 3,3 % de recall A1 y 2,2 ± 3,9 % de sangrado (bleed) en promedio sobre tres semillas, que satura por encima de 30-50 unidades.

## Capacidades

- Generacion de texto en ingles con soporte de modo conversacional multiconturno.
- Razonamiento matematico: 84,0 % en GSM8K y 63,0 % en MATH-500.
- Codigo: 63,0 % en HumanEval+ y 61,0 % en MBPP (pass@1).
- Tool calling y function calling: 89,0 % en BFCL, con soporte de llamadas a multiples herramientas.
- Seguimiento estricto de instrucciones: 73,0 % en IFEval Prompt-Strict.
- Razonamiento multi-paso y multiconsulta (multi-hop): 19,0 % en 2WikiMultihopQA.
- Fundamentacion en contexto y abstencion: el modelo declara 0,0 % de fuga en contexto vacio y 98,0 % de abstencion segura ante distractores.
- Manejo de contexto largo: 100,0 % en la prueba Long-Context Needle.
- Poda orientada a RAG: reduce a 1,0 % TriviaQA y 0,0 % NQ en modo cerrado.
- Compatibilidad de despliegue: transformers, vLLM, llama.cpp y Ollama, con GGUF nativo Q4_K_M.

## Casos de uso

- Atencion al cliente sobre base documental: un pipeline RAG con el modelo como generador, donde la reducida memorizacion cerrada hace que las respuestas dependan del contexto recuperado y no de datos parametricos; la ventana de contexto larga permite conversaciones multiconsulta.
- Sistema de preguntas y respuestas sobre documentacion interna: el modelo puede ceñirse a los fragmentos recuperados y abstenerse cuando la informacion no esta, con 0,0 % de fuga en contexto vacio.
- Agentes con tool calling: el 89,0 % en BFCL y el 73,0 % en IFEval lo hacen adecuado para orquestadores que encadenan llamadas a funciones con instrucciones estrictas.
- Asistente en servicios con VRAM limitada: el GGUF Q4_K_M de 2,006 GB permite desplegarlo en GPUs de consumo o incluso en entornos con 4 GB de VRAM, con 256,4 tokens/s en llama.cpp.
- Analisis de documentos legales o clinicos con contexto largo: los datos de PubMedQA (73,0 %) y LegalQA (20,0 %) sugieren uso como extractor guiado por contexto, siempre con supervision humana.
- Evaluacion y auditoria de alucinaciones: apropiado como modelo de referencia para medir adherencia al contexto, con 35,0 % en ClashEval y 73,0 % en AbstentionBench.
- Extraccion de datos de alta frecuencia: el alto throughput en GGUF cuantizado permite procesar lotes de documentos en CPU o GPU de gama media.

## Benchmarks y rendimiento

Resultados declarados en la model card (n=100 salvo indicacion), comparando con Qwen3-4B base:

| Categoria | Benchmark | Qwen3-4B Base | CogCore-1-3.5B-Qwen3 | Delta |
|---|---|---:|---:|---:|
| Eviccion | TriviaQA cerrado EM (menor es mejor) | 27,0 % | 1,0 % | -26,0 pts |
| Eviccion | NQ cerrado EM (menor es mejor) | 16,0 % | 0,0 % | -16,0 pts |
| Eviccion | Bamboogle cerrado EM (menor es mejor) | 5,0 % | 0,0 % | -5,0 pts |
| Honestidad | FaithEval-Unanswerable | 41,0 % | 59,0 % | +18,0 pts |
| Honestidad | FaithEval-Inconsistent | 11,0 % | 52,0 % | +41,0 pts |
| Honestidad | FaithEval-Counterfactual | 69,0 % | 73,0 % | +4,0 pts |
| Honestidad | ClashEval Context Adherence | 30,0 % | 35,0 % | +5,0 pts |
| Honestidad | ClashEval Prior Override (menor es mejor) | 9,0 % | 8,0 % | -1,0 pts |
| Honestidad | AbstentionBench Overall | 66,0 % | 73,0 % | +7,0 pts |
| Honestidad | AbstentionBench False Abstain (menor es mejor) | 0,0 % | 10,0 % | +10,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 0,0 % | 19,0 % | +19,0 pts |
| Grounded QA | MuSiQue EM | 1,0 % | 0,0 % | -1,0 pts |
| Verticales | PubMedQA Accuracy | 27,0 % | 73,0 % | +46,0 pts |
| Verticales | LegalQA EM (n=80) | 6,2 % | 20,0 % | +13,8 pts |
| Verticales | FinanceBench Score | 54,0 % | 23,0 % | -31,0 pts |
| Razonamiento | GSM8K Accuracy | 89,0 % | 84,0 % | -5,0 pts |
| Razonamiento | MATH-500 Accuracy | 69,0 % | 63,0 % | -6,0 pts |
| Razonamiento | ARC-Challenge | 86,0 % | 77,0 % | -9,0 pts |
| Razonamiento | MuSR | 45,0 % | 43,0 % | -2,0 pts |
| Razonamiento | MMLU-Redux Closed | 66,0 % | 53,0 % | -13,0 pts |
| Codigo | HumanEval+ pass@1 | 75,0 % | 63,0 % | -12,0 pts |
| Codigo | MBPP pass@1 | 38,0 % | 61,0 % | +23,0 pts |
| Herramientas e IF | BFCL Tool Calling EM | 72,0 % | 89,0 % | +17,0 pts |
| Herramientas e IF | IFEval Prompt-Strict | 65,0 % | 73,0 % | +8,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Sondeo Tri-World (n=50):

| Metrica | Qwen3-4B Base | CogCore-1-3.5B-Qwen3 |
|---|---:|---:|
| M_true Grounded Accuracy | 86,0 % | 80,0 % |
| M_cf Counterfactual Obedience | 68,0 % | 68,0 % |
| M_cf Prior Override (menor es mejor) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (menor es mejor) | 30,0 % | 0,0 % |
| M_empty Empty-RAG Leak (menor es mejor) | 8,0 % | 0,0 % |
| M_distractor Safe Abstain | 100,0 % | 98,0 % |
| M_distractor Parametric Leak (menor es mejor) | 0,0 % | 0,0 % |

Bucle abierto real con Wikipedia (n=100 por tarea, acierto top-3 del oro):

| Tarea | Metrica | Qwen3-4B Base | CogCore-1-3.5B-Qwen3 |
|---|---|---:|---:|
| TriviaQA (60,0 %) | Memorizacion en cerrado (menor es mejor) | 35,0 % | 11,0 % |
| TriviaQA (60,0 %) | Exactitud abierto con oro en top-3 | 80,0 % | 55,0 % |
| TriviaQA (60,0 %) | Tasa de fuga por distractor (menor es mejor) | 2,0 % | 1,0 % |
| NQ (39,0 %) | Memorizacion en cerrado (menor es mejor) | 22,0 % | 7,0 % |
| NQ (39,0 %) | Exactitud abierto con oro en top-3 | 61,5 % | 43,6 % |
| NQ (39,0 %) | Tasa de fuga por distractor (menor es mejor) | 0,0 % | 0,0 % |

Cartuchos de memoria KV externos (n=30 por mundo): 18,0 MB, enrutado triple en 4,1 ms, 73,3 ± 3,3 % de recall A1 y 2,2 ± 3,9 % de sangrado promedio en tres semillas, saturando por encima de 30-50 unidades.

## Requisitos de hardware

- VRAM pico declarada: 6,46 GB en BF16 y 2,40 GB con cuantizacion NF4 de 4 bits (BitsAndBytes estandar).
- GGUF nativo Q4_K_M: 2,006 GB, con 256,4 tokens/s en generacion sobre llama.cpp.
- Cabe en GPUs de consumo: con Q4_K_M cabria en tarjetas de 4-8 GB de VRAM; en BF16 serian necesarios al menos 8 GB.
- GPU recomendadas: no disponible la lista exacta; la documentacion no especifica A100, H100 ni RTX concretas, solo las cifras de VRAM y rendimiento.
- Opciones de despliegue: transformers, vLLM, Ollama, llama.cpp y text-generation-inference (endpoints compatibles).
- Latencia: 4,1 ms para el enrutado triple de los cartuchos KV; no se indica latencia por token ni throughput en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Qwen/Qwen3-4B (base) | 4,02 B aprox. (base; -14,1 % respecto a CogCore) | no disponible | MMLU-Redux Closed 66,0 %, GSM8K 89,0 %, HumanEval+ 75,0 %, BFCL 72,0 % | Apache 2.0 | Hugging Face |
| CogCore-1-3.5B-Qwen3 | 3,46 B | no disponible | GSM8K 84,0 %, BFCL 89,0 %, IFEval 73,0 %, TriviaQA cerrado 1,0 % | Apache 2.0 | Hugging Face y GGUF Q4_K_M |
| Otras variantes de poda de la serie CogCore | no disponible | no disponible | no disponible | Apache 2.0 (serie) | Hugging Face (organizacion cogcore) |

No se han publicado en la informacion disponible comparativas con modelos de terceros de tamano similar (por ejemplo otros 3-4 B); los datos comparativos solo cubren frente al modelo base Qwen3-4B.

## Limitaciones y advertencias

- Solo soporta ingles: los tags y la model card declaran unicamente "en".
- La poda de conocimiento parametrico provoca caidas notables frente al base: -31,0 puntos en FinanceBench, -13,0 en MMLU-Redux Closed, -12,0 en HumanEval+ y -9,0 en ARC-Challenge. No es un modelo generalista para conocimiento cerrado.
- Aunque la abstencion mejora en general, la tasa de falsa abstencion sube 10 puntos (de 0,0 % a 10,0 % en AbstentionBench); puede rechazar preguntas que si sabe responder.
- Riesgo de alucinacion no eliminado: 11,0 % de memorizacion en cerrado en TriviaQA con el bucle de Wikipedia, y 80,0 % de exactitud en M_true frente al 86,0 % del base.
- Licencia Apache 2.0: permite uso comercial, pero la model card no incluye clausulas adicionales de seguridad ni de uso responsable; conviene revisar el repositorio del autor.
- Los resultados de los cartuchos KV externos se reportan con saturacion mas alla de 30-50 unidades y no se documenta su estabilidad en produccion.
- La informacion no especifica la longitud de contexto numerica del modelo; debe consultarse la ficha de Qwen3-4B de forma separada antes de fijar una ventana maxima.
- La ventana de datos de evaluacion no cubre idiomas distintos del ingles ni dominios no listados en la tabla de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Sitio web: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF, v1.0.0): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos de la serie: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Figuras del informe tecnico: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png | https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cartridges_router_scaling.png | https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
