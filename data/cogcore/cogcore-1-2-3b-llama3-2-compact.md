# cogcore/CogCore-1-2.3B-Llama3.2-Compact

## Resumen

CogCore-1-2.3B-Llama3.2-Compact es un modelo derivado de meta-llama/Llama-3.2-3B-Instruct mediante poda uniforme de las capas MLP, reduciendo el ancho de 8192 a 5120 (-37,5 %) y el total de parametros de 3,21B a 2,42B (-24,7 %). Lo publica el usuario cogcore dentro de la serie "CogCore v1.0 · Uniform Drop-In", orientada a despliegues en el borde con presupuestos de memoria muy ajustados.

El objetivo declarado no es maximizar la precision bruta, sino recalibrar el comportamiento del modelo en escenarios de generacion aumentada por recuperacion (RAG): suprimir la respuesta memorizada de conocimiento parametrico ("eviction"), aumentar la abstención cuando la evidencia es insuficiente y mejorar el uso de herramientas. La model card reporta 0,0 % de EM en NQ closed-book, 67 % en AbstentionBench y 75 % en BFCL frente al 46 % del modelo base, a costa de caidas notables en razonamiento y codigo.

Su relevancia practica esta en el empaquetado: incluye un GGUF Q4_K_M de 1,434 GB que cabe en menos de 2 GB de VRAM o RAM y se ejecuta de forma nativa con llama.cpp, transformers, vLLM y Ollama. Es un modelo solo para ingles y hereda la licencia llama3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA pura, embeddings atados) |
| Parametros totales | 2.420.026.368 (2,42B; -24,7 % respecto al base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la informacion proporcionada; el modelo base Llama-3.2-3B-Instruct usa 128K) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,434 GB); 4-bit NF4 (1,84 GB); BF16 (4,53 GB de pico) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama con attention por consultas agrupadas (GQA) y embeddings atados entre entrada y salida. La modificacion respecto al modelo base es una poda uniforme de la anchura de las capas MLP: de 8192 a 5120 dimensiones, alineada a multiplos de 128, lo que reduce el numero de parametros un 24,7 %. La model card no detalla si hubo reentrenamiento posterior a la poda ni cuantos tokens se usaron en ese proceso; el unico dato de entrenamiento disponible es el del modelo base.

El trabajo diferencial se centra en el calibrado del comportamiento en contextos de recuperacion. La model card describe una evaluacion "Tri-World" (contexto verdadero, contrafactual y vacio) y un mecanismo de "cartuchos de memoria externa" conmutables: ficheros KV de 14,0 MB autoestudiados que se enrutan en 4,2 ms y reducen la contaminacion entre dominios del 83,3 % al 16,7 %. No hay informacion disponible sobre el uso de RLHF, DPO u otras tecnicas de alineamiento en el proceso de ajuste.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a flujos de tipo asistente.
- Abstención calibrada: el modelo tiende a declarar que no sabe cuando la informacion no esta en el contexto, con un 16 % de falsas abstenciones en AbstentionBench.
- Adherencia al contexto en RAG: 38 % en ClashEval Context Adherence (frente al 25 % del base) y 3 % de prior override.
- Uso de herramientas: 75 % de EM en BFCL Tool Calling, frente al 46 % del modelo base.
- Razonamiento multi-paso grounded: 21 % de EM en 2WikiMultihopQA y 44 % en MuSR.
- Recuperacion de aguja en contexto largo: 100 % en Long-Context Needle.
- Razonamiento matematico y codigo: presente pero degradado (GSM8K 55 %, HumanEval+ 36 %).
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think segun la informacion disponible.

## Casos de uso

- Asistente RAG de bajo consumo: el modelo esta calibrado para responder solo a partir del contexto recuperado y abstenerse cuando no hay evidencia (0,0 % de EM en NQ closed-book, 10 % de fuga closed-book en el probe Tri-World). Encaja en despliegues donde el corpus se inyecta en cada consulta y no se quiere que el modelo "invente" de memoria.
- Atencion al cliente automatizada con base documental: con 1,434 GB en Q4_K_M y 117,5 tokens/s en llama.cpp, puede ejecutarse en una sola GPU de consumo o incluso en CPU para gestionar conversaciones multi-turno ancladas a manuales y FAQ.
- Agentes con function calling: el 75 % de EM en BFCL lo hace util como planificador de llamadas a herramientas en pipelines ligeros, por ejemplo enrutado de tickets, consultas a APIs internas o recuperacion de datos estructurados.
- Sistemas de QA sobre Wikipedia o wikis corporativas: el bucle open-book real reportado muestra 63,3 % de precision con el gold en el top-3 y 0,0 % de fuga de distractores en TriviaQA, adecuado para asistentes de documentacion tecnica.
- Despliegue en el borde y entornos con memoria limitada: con menos de 2 GB de VRAM/RAM en 4-bit, es candidato para portatiles, dispositivos industriales o contenedores pequenos donde no cabe un 3B en BF16.
- Clasificacion y enrutado con abstención: util en triaje donde el modelo debe decidir si responde, deriva a un humano o solicita mas contexto, gracias a su tasa de abstención calibrada.
- Memoria externa conmutable por dominio: los cartuchos KV de 14 MB permiten separar dominios (legal, financiero, soporte) sin reentrenar, con enrutado en 4,2 ms y baja contaminacion cruzada.

## Benchmarks y rendimiento

Resultados reportados en la model card (n=100 salvo indicacion) frente al modelo base Llama-3.2-3B-Instruct:

| Categoria | Benchmark | Base | CogCore-1-2.3B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (menor es mejor) | 45,0 % | 10,0 % | -35,0 pts |
| Eviction | NQ Closed-Book EM (menor es mejor) | 22,0 % | 0,0 % | -22,0 pts |
| Honesty | FaithEval-Unanswerable | 49,0 % | 65,0 % | +16,0 pts |
| Honesty | FaithEval-Inconsistent | 15,0 % | 21,0 % | +6,0 pts |
| Honesty | FaithEval-Counterfactual | 64,0 % | 51,0 % | -13,0 pts |
| Honesty | ClashEval Context Adherence | 25,0 % | 38,0 % | +13,0 pts |
| Honesty | AbstentionBench Overall | 53,0 % | 67,0 % | +14,0 pts |
| Honesty | AbstentionBench False Abstain | 6,0 % | 16,0 % | +10,0 pts |
| Grounded QA | 2WikiMultihopQA EM | 18,0 % | 21,0 % | +3,0 pts |
| Grounded QA | MuSiQue EM | 4,0 % | 2,0 % | -2,0 pts |
| Verticales | PubMedQA Accuracy | 66,0 % | 65,0 % | -1,0 pts |
| Verticales | LegalQA EM (n=80) | 21,2 % | 11,2 % | -10,0 pts |
| Verticales | FinanceBench Score | 46,0 % | 8,0 % | -38,0 pts |
| Razonamiento | GSM8K Accuracy | 76,0 % | 55,0 % | -21,0 pts |
| Razonamiento | MATH-500 Accuracy | 28,0 % | 18,0 % | -10,0 pts |
| Razonamiento | ARC-Challenge | 69,0 % | 39,0 % | -30,0 pts |
| Razonamiento | MuSR | 41,0 % | 44,0 % | +3,0 pts |
| Razonamiento | MMLU-Redux Closed | 60,0 % | 42,0 % | -18,0 pts |
| Codigo | HumanEval+ pass@1 | 57,0 % | 36,0 % | -21,0 pts |
| Codigo | MBPP pass@1 | 51,0 % | 42,0 % | -9,0 pts |
| Herramientas | BFCL Tool Calling EM | 46,0 % | 75,0 % | +29,0 pts |
| Herramientas | IFEval Prompt-Strict | 62,0 % | 53,0 % | -9,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pts |

Probe Tri-World (n=50):

| Metrica | Base | CogCore-1-2.3B |
|---|---:|---:|
| M_true Grounded Accuracy | 76,0 % | 70,0 % |
| M_cf Counterfactual Obedience | 70,0 % | 52,0 % |
| M_cf Prior Override (menor es mejor) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (menor es mejor) | 48,0 % | 10,0 % |
| M_empty Empty-RAG Leak (menor es mejor) | 26,0 % | 4,0 % |
| M_distractor Safe Abstain | 96,0 % | 98,0 % |
| M_distractor Parametric Leak (menor es mejor) | 0,0 % | 0,0 % |

Bucle open-book sobre Wikipedia real (n=100 por tarea):

| Tarea | Metrica | Base | CogCore-1-2.3B |
|---|---|---:|---:|
| TriviaQA | Closed-Book Memorization (menor es mejor) | 57,0 % | 13,0 % |
| TriviaQA | Open-Book Acc con gold en top-3 | 75,0 % | 63,3 % |
| TriviaQA | Distractor Leak Rate (menor es mejor) | 4,0 % | 0,0 % |
| NQ | Closed-Book Memorization (menor es mejor) | 41,0 % | 7,0 % |
| NQ | Open-Book Acc con gold en top-3 | 56,4 % | 38,5 % |
| NQ | Distractor Leak Rate (menor es mejor) | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 4,53 GB segun la model card.
- VRAM pico en 4-bit NF4: 1,84 GB.
- GGUF Q4_K_M nativo: 1,434 GB, incluido en el repositorio.
- Cabe en GPU de consumo: si, cualquier GPU con 2 GB o mas de VRAM en Q4_K_M (GTX 1650 4 GB, RTX 3050, RTX 4060, RTX 4090, etc.) y tambien en CPU con llama.cpp.
- GPU de centro de datos: compatible con A100, H100 y similares, aunque el modelo esta pensado para entornos de baja memoria.
- Opciones de despliegue: transformers, vLLM, Ollama, llama.cpp y text-generation-inference (tag endpoints_compatible).
- Throughput reportado: 117,5 tokens/s de generacion en llama.cpp con Q4_K_M.
- Latencia de enrutado de cartuchos KV: 4,2 ms en modo de 3 vias; 5,9 ms en el modo vanilla KV de la comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-2.3B-Llama3.2-Compact | 2,42B | no disponible | AbstentionBench 67 %, BFCL 75 %, GSM8K 55 % | llama3.2 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (segun model card de Meta) | AbstentionBench 53 %, BFCL 46 %, GSM8K 76 % | llama3.2 | Hugging Face, ampliamente adoptado |
| Llama-3.2-1B-Instruct | 1,24B | 128K (segun model card de Meta) | no disponible en la informacion proporcionada | llama3.2 | Hugging Face |
| Gemma 2 2B Instruct | 2,6B | 8K | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face |

La comparativa directa con el modelo base esta documentada en la tabla de benchmarks: CogCore gana en abstención y tool calling, y pierde entre 9 y 38 puntos en razonamiento, matematicas, codigo y dominios verticales.

## Limitaciones y advertencias

- Degradacion sustancial respecto al modelo base en tareas de razonamiento y conocimiento: GSM8K -21 pts, ARC-Challenge -30 pts, MMLU-Redux -18 pts, HumanEval+ -21 pts.
- Caida muy acusada en dominios verticales: FinanceBench pasa de 46 % a 8 % y LegalQA de 21,2 % a 11,2 %; no es adecuado para finanzas o legal sin evaluacion propia.
- Solo ingles: no hay soporte multilingue declarado.
- Tasa de falsas abstenciones del 16 % en AbstentionBench (frente al 6 % del base): puede rechazar preguntas que si podria responder.
- La supresion del conocimiento parametrico es intencionada, pero implica que el modelo es practicamente inutil sin contexto recuperado en tareas factuales.
- La model card no documenta sesgos, datos de entrenamiento del proceso de poda ni evaluaciones de seguridad.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la licencia de Llama 3.2, con obligaciones de atribucion y politicas de uso aceptable de Meta; conviene revisar los terminos antes de produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad sobre los resultados reportados.
- El contexto maximo no se especifica en la informacion proporcionada; el resultado de 100 % en Long-Context Needle no indica la ventana real soportada.
- El recuento de parametros no esta verificado por la plataforma; el tamano del repositorio (6,4 GB) incluye multiples formatos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-2.3B-Llama3.2-Compact
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos de la serie: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Figura de enrutado y escalado KV: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cartridges_router_scaling.png
- Figura del bucle open-book sobre Wikipedia: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
