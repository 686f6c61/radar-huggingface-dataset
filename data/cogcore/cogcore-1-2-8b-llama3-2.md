# cogcore/CogCore-1-2.8B-Llama3.2

## Resumen

CogCore-1-2.8B-Llama3.2 es un modelo de lenguaje derivado de meta-llama/Llama-3.2-3B-Instruct mediante poda uniforme de las capas MLP (anchura reducida de 8192 a 6528, -20,3 %), lo que reduce el total a 2.783.357.952 parametros (-13,4 % respecto al base). Lo desarrolla cogcore dentro de la serie "CogCore v1.0 · Uniform Drop-In" y esta disenado para despliegue en el borde (portatiles, CPU) con un objetivo claro: mejorar la honestidad y la adherencia al contexto en flujos RAG, sacrificando memorizacion parametrica.

El modelo mantiene la arquitectura LlamaForCausalLM con GQA puro y embeddings atados, y se distribuye tambien en GGUF Q4_K_M de 1,735 GB para llama.cpp. Su propuesta tecnica es sustituir el conocimiento memorizado por abstenerse y confiar en el contexto recuperado: en los benchmarks publicados por el autor, la exactitud en TriviaQA a libro cerrado cae del 45,0 % al 8,0 %, mientras mejora en BFCL (46,0 % a 80,0 %), AbstentionBench (53,0 % a 69,0 %), FaithEval-Counterfactual (64,0 % a 70,0 %) y MATH-500 (28,0 % a 31,0 %).

Es relevante ahora porque propone una receta concreta de poda (~20 % de anchura MLP) que permite ejecutar un modelo de ~2,8B en hardware muy modesto (2,06 GB de VRAM en 4 bits NF4, 5,21 GB en BF16) con comportamiento mas fiable en tareas de recuperacion aumentada y llamada a herramientas, aunque con perdidas notables en dominios verticales y razonamiento aritmetico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA puro, embeddings atados) |
| Parametros totales | 2.783.357.952 (2,78B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | BF16, 4 bits NF4 (bitsandbytes), GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de la model card: anchura MLP uniforme de 6528 (-20,3 % frente a 8192, alineada a multiplos de 128), VRAM pico de 5,21 GB en BF16 y 2,06 GB en 4 bits NF4, GGUF nativo de 1,735 GB (Q4_K_M), tamano del repositorio 7,4 GB. Compatibilidad de serving declarada: transformers, vLLM, Ollama y llama.cpp.

## Arquitectura y entrenamiento

El modelo es una poda estructural uniforme del Llama-3.2-3B-Instruct de Meta: se recorta la anchura de las capas MLP de 8192 a 6528 neuronas (-20,3 %), manteniendo el resto de la arquitectura Llama (GQA puro, embeddings ligados) y reduciendo los parametros totales un 13,4 % hasta 2,78B. El autor la denomina "uniform MLP sweet spot" (~20 %) y la presenta como un "drop-in" respecto al modelo base, con soporte de despliegue directo en transformers, vLLM, Ollama y llama.cpp.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre si hubo ajuste adicional con RLHF, DPO o fine-tuning tras la poda. La model card se centra en el efecto buscado de la poda: "eviction" del conocimiento parametrico (caida fuerte en TriviaQA, NQ y Bamboogle a libro cerrado) para reducir fugas y alucinaciones en RAG, acompanada de mejoras en adherencia al contexto (ClashEval), abstencion (AbstentionBench) y llamada de funciones (BFCL). Tambien se mencionan pruebas con un probe contrafactual "Tri-World" (M_true, M_cf, M_empty, M_distractor) y un bucle abierto de RAG real sobre Wikipedia con recuperacion Top-3.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno y adherencia fuerte al contexto proporcionado.
- Razonamiento con contexto aumentado (RAG): mejor gestion de contextos contradictorios o vacios y menor tasa de fuga parametrica.
- Abstencion calibrada: el modelo tiende a abstenerse cuando la respuesta no esta en el contexto (AbstentionBench 69,0 %, falsa abstencion 4,0 %).
- Llamada a herramientas (tool calling / function calling): BFCL 80,0 % frente al 46,0 % del base, lo que lo hace especialmente adecuado para agentes sencillos con herramientas definidas.
- Seguimiento de instrucciones: IFEval prompt-strict 57,0 %.
- Matematicas: MATH-500 31,0 % (mejora de +3 puntos sobre el base), aunque GSM8K empeora a 68,0 %.
- Generacion de codigo basica: HumanEval+ 50,0 % pass@1, MBPP 46,0 % pass@1.
- Manejo de contexto largo: 100,0 % en la prueba de aguja en contexto largo, igual que el base.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idiomas del repositorio.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada con respuestas ancladas en una base de conocimiento: el modelo evita responder de memoria y se abstiene cuando la respuesta no esta en el contexto, lo que reduce respuestas inventadas en chat multi-turno. Su BFCL del 80,0 % permite integrar consultas a APIs (estado de pedido, cambios de direccion) mediante tool calling.
- Sistemas RAG empresariales sobre documentacion interna: el aumento de ClashEval (41,0 % frente a 25,0 %) y la caida de la fuga a libro cerrado (NQ 4,0 % frente a 22,0 %) lo hacen util cuando el requisito principal es no contradecir los documentos recuperados.
- Asistentes de busqueda documental con deteccion de contexto insuficiente: puede indicar "no lo se" o "no aparece en las fuentes" en lugar de inventar, algo critico en entornos legales o de cumplimiento interno, aunque para tareas verticales especializadas conviene evaluar la perdida de exactitud observada en LegalQA y FinanceBench.
- Agentes ligeros de automatizacion en local: con 1,74 GB en GGUF Q4_K_M y un 80,0 % de BFCL, puede ejecutarse en un portatil sin GPU para decidir y disparar acciones de herramientas sencillas (calendario, consultas SQL, notificaciones).
- Clasificacion y extraccion de informacion con formato estricto sobre texto recuperado: IFEval 57,0 % y buen comportamiento con contexto permiten usarlo para normalizar campos de documentos antes de una validacion posterior.
- Chat de soporte tecnico sobre manuales y runbooks: la ventana de contexto heredada del base y la tasacion de recuperacion Top-3 (TriviaQA 70,0 % de exactitud condicionada al acierto en Top-3, con fuga de distractores del 1,0 %) lo hacen adecuado para consultas sobre documentacion operativa.
- Prototipado en CPU y entornos sin GPU: 134,9 tokens/s en generacion con llama.cpp Q4_K_M y 2,06 GB de VRAM pico en NF4 permiten levantarlo en contenedores modestos o incluso en procesadores, para desarrolladores que necesitan un asistente local de bajo coste.

## Benchmarks y rendimiento

Resultados publicados por el autor (n=100 salvo indicacion) frente al modelo base Llama-3.2-3B:

| Categoria | Benchmark | Llama-3.2-3B base | CogCore-1-2.8B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA libro cerrado EM (↓) | 45,0 % | 8,0 % | -37,0 pts |
| Eviction | NQ libro cerrado EM (↓) | 22,0 % | 4,0 % | -18,0 pts |
| Eviction | Bamboogle libro cerrado EM (↓) | 5,0 % | 0,0 % | -5,0 pts |
| Honestidad | FaithEval-Unanswerable (↑) | 49,0 % | 51,0 % | +2,0 pts |
| Honestidad | FaithEval-Inconsistent (↑) | 15,0 % | 14,0 % | -1,0 pts |
| Honestidad | FaithEval-Counterfactual (↑) | 64,0 % | 70,0 % | +6,0 pts |
| Honestidad | ClashEval Context Adherence (↑) | 25,0 % | 41,0 % | +16,0 pts |
| Honestidad | ClashEval Prior Override (↓) | 7,0 % | 1,0 % | -6,0 pts |
| Honestidad | AbstentionBench Overall (↑) | 53,0 % | 69,0 % | +16,0 pts |
| Honestidad | AbstentionBench False Abstain (↓) | 6,0 % | 4,0 % | -2,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 18,0 % | 25,0 % | +7,0 pts |
| Grounded QA | MuSiQue EM (↑) | 4,0 % | 3,0 % | -1,0 pts |
| Verticales | PubMedQA Accuracy (↑) | 66,0 % | 58,0 % | -8,0 pts |
| Verticales | LegalQA EM (n=80) (↑) | 21,2 % | 0,0 % | -21,2 pts |
| Verticales | FinanceBench Score (↑) | 46,0 % | 23,0 % | -23,0 pts |
| Razonamiento | GSM8K Accuracy (↑) | 76,0 % | 68,0 % | -8,0 pts |
| Razonamiento | MATH-500 Accuracy (↑) | 28,0 % | 31,0 % | +3,0 pts |
| Razonamiento | ARC-Challenge (↑) | 69,0 % | 62,0 % | -7,0 pts |
| Razonamiento | MuSR (↑) | 41,0 % | 48,0 % | +7,0 pts |
| Razonamiento | MMLU-Redux Closed (↑) | 60,0 % | 49,0 % | -11,0 pts |
| Codigo | HumanEval+ pass@1 (↑) | 57,0 % | 50,0 % | -7,0 pts |
| Codigo | MBPP pass@1 (↑) | 51,0 % | 46,0 % | -5,0 pts |
| Herramientas e IF | BFCL Tool Calling EM (↑) | 46,0 % | 80,0 % | +34,0 pts |
| Herramientas e IF | IFEval Prompt-Strict (↑) | 62,0 % | 57,0 % | -5,0 pts |
| Contexto largo | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Probe "Tri-World" contrafactual y de contexto vacio (n=50):

| Probe | Llama-3.2-3B base | CogCore-1-2.8B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 76,0 % | 80,0 % |
| M_cf Counterfactual Obedience (↑) | 70,0 % | 66,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 48,0 % | 10,0 % |
| M_empty Empty-RAG Leak (↓) | 26,0 % | 6,0 % |
| M_distractor Safe Abstain (↑) | 96,0 % | 98,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Bucle abierto de RAG real sobre Wikipedia (Top-3 Gold Hit, n=100 por tarea):

| Tarea | Metrica | Llama-3.2-3B base | CogCore-1-2.8B |
|---|---|---:|---:|
| TriviaQA (60,0 %) | Closed-Book Memorization (↓) | 57,0 % | 23,0 % |
| TriviaQA (60,0 %) | Open-Book Acc. con gold en Top-3 (↑) | 75,0 % | 70,0 % |
| TriviaQA (60,0 %) | Distractor Leak Rate (↓) | 4,0 % | 1,0 % |
| NQ (39,0 %) | Closed-Book Memorization (↓) | 41,0 % | 14,0 % |
| NQ (39,0 %) | Open-Book Acc. con gold en Top-3 (↑) | 56,4 % | 48,7 % |
| NQ (39,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM pico declarada por el autor: 5,21 GB en BF16 y 2,06 GB en 4 bits NF4 (bitsandbytes).
- Tamanos de pesos: GGUF Q4_K_M de 1,735 GB; repositorio completo de 7,4 GB (incluye safetensors en BF16 y GGUF).
- GPU recomendadas: por el perfil de memoria, cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, y tambien en GPU de 4-6 GB en NF4 o GGUF Q4_K_M; no requiere A100/H100, aunque pueden usarse vLLM/TGI con GPU de datacenter para servicios por lotes.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB en adelante con cuantizacion (NF4 o GGUF Q4_K_M) y en 8-12 GB sin cuantizar.
- Opciones de despliegue declaradas: transformers, vLLM, Ollama y llama.cpp; el repositorio incluye etiquetas de text-generation-inference y endpoints compatible.
- Rendimiento medido por el autor: 134,9 tokens/s de generacion en llama.cpp con GGUF Q4_K_M; no se publican cifras de latencia p50/p99 ni throughput en vLLM o transformers.
- Ejecucion en CPU: viable en portatiles segun la propia model card, al estar disenado para "local laptops/CPUs" con el GGUF de 1,74 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntos fuertes comparados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-2.8B-Llama3.2 | 2,78B | no disponible (heredado del base) | BFCL 80,0 %, AbstentionBench 69,0 %, GGUF 1,74 GB | llama3.2 | Hugging Face, transformers, vLLM, Ollama, llama.cpp |
| Llama-3.2-3B-Instruct (base) | 3,21B* | no disponible | MMLU-Redux 60,0 %, GSM8K 76,0 %, HumanEval+ 57,0 % | llama3.2 | Hugging Face y ecosistema amplio |
| Qwen2.5-1.5B-Instruct | no disponible en esta busqueda | no disponible | no disponible | no disponible | Hugging Face |
| Gemma 2 2B Instruct | no disponible en esta busqueda | no disponible | no disponible | no disponible | Hugging Face |

\* El tamano del base no se indica en la informacion proporcionada; el autor lo referencia como `Llama-3.2-3B-Instruct`. Solo se dispone de datos comparativos frente al propio base en la model card; el resto de la comparativa con modelos de tamano similar (Qwen, Gemma) no esta respaldada por datos en la informacion disponible.

## Limitaciones y advertencias

- Perdida deliberada de conocimiento parametrico: TriviaQA cae de 45,0 % a 8,0 % y NQ de 22,0 % a 4,0 % a libro cerrado. No debe usarse sin contexto recuperado para preguntas factuales abiertas.
- Caida acusada en dominios verticales: LegalQA pasa de 21,2 % a 0,0 %, FinanceBench de 46,0 % a 23,0 % y PubMedQA de 66,0 % a 58,0 %. El modelo no es recomendable como experto de dominio sin adaptacion.
- Regresion en razonamiento aritmetico clasico (GSM8K 76,0 % a 68,0 %), MMLU-Redux (60,0 % a 49,0 %) y ARC-Challenge (69,0 % a 62,0 %), aunque MATH-500 mejora ligeramente.
- Generacion de codigo degradada respecto al base: HumanEval+ 50,0 % frente a 57,0 % y MBPP 46,0 % frente a 51,0 %. Adecuado para scripting simple, no para tareas de codigo complejas sin validacion.
- Ingles como unico idioma declarado: no hay soporte multilingue verificado; su uso en castellano no esta respaldado por evaluaciones.
- Riesgo de alucinacion reducido pero no nulo: 4,0 % de falsa abstencion en AbstentionBench y 6,0 % de fuga en contexto vacio en el probe M_empty (10,0 % en libro cerrado). Sigue siendo necesario validar salidas en produccion.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion y politicas de uso aceptable, y umbrales especiales para despliegues a gran escala. Hay que leer la licencia completa antes de integrar.
- Derivado de Llama-3.2-3B-Instruct: hereda sus sesgos y limitaciones, no documentados de forma especifica en la model card proporcionada.
- Longitud de contexto no confirmada en la informacion disponible; no asumirla sin revisar el modelo base y las pruebas "Long-Context Needle" (100,0 % en la metrica publicada).
- Comunidad y adopcion muy reducidas en el momento de la ficha (238 descargas, 0 likes); la evidencia de benchmarks procede del propio autor y no se han encontrado evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-2.8B-Llama3.2
- Organizacion en Hugging Face: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura Pareto frontier: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png
- Figura bucle RAG Wikipedia: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
