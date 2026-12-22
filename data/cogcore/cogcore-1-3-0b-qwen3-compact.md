# cogcore/CogCore-1-3.0B-Qwen3-Compact

## Resumen

CogCore-1-3.0B-Qwen3-Compact es un modelo de generacion de texto derivado de Qwen/Qwen3-4B mediante poda uniforme de la anchura de las capas MLP (de 9728 a 6016 neuronas, un 38,2% de reduccion) hasta alcanzar 2.996.174.336 parametros (3,00B, un 25,5% menos que el modelo base). Lo publica el usuario cogcore bajo la serie "CogCore v1.0 - Uniform Drop-In" y su tesis central es el comportamiento "honesto" en escenarios de RAG: maximiza la abstencion ante contexto insuficiente o contradictorio y reduce drasticamente la fuga de conocimiento parametrico (closed-book), a costa de sacrificar rendimiento en razonamiento y codigo.

El modelo mantiene la arquitectura Qwen3ForCausalLM con atencion GQA pura y se distribuye con pesos safetensors y un GGUF Q4_K_M nativo de 1,842 GB incluido en el repositorio, lo que permite ejecutarlo en llama.cpp a 251,9 tokens por segundo. Su relevancia practica esta en el nicho de pipelines RAG con requisitos estrictos de fidelidad al contexto, donde un modelo mas grande tiende a "alucinar" respuestas de su memoria parametrica en lugar de abstenerse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA pura) |
| Parametros totales | 2.996.174.336 (3,00B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes), Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y aplica una poda estructural uniforme sobre la anchura MLP: reduce las dimensiones intermedias de 9728 a 6016 neuronas (alineadas a multiplos de 128), lo que elimina el 38,2% de la anchura MLP y el 25,5% de los parametros totales. La atencion se mantiene intacta en su configuracion GQA pura del modelo base. No se documenta en la informacion proporcionada el proceso de recuperacion o fine-tuning posterior a la poda, ni el volumen y composicion de datos de entrenamiento, ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion declarada es de comportamiento, no de arquitectura: el modelo se orienta a "grounded reasoning" y abstencion, con una reduccion fuerte del conocimiento cerrado (0,0% en NQ closed-book frente al 16,0% del base) y mejoras en FaithEval-Counterfactual (79,0% frente a 69,0%) y FaithEval-Unanswerable (72,0% frente a 41,0%). El modelo base Qwen3 soporta etiquetas think, aunque la model card de CogCore muestra ejemplos con el parametro enable_thinking desactivado.

## Capacidades

- Generacion de texto en ingles con modo conversacional y plantilla de chat compatible con Qwen3.
- Respuesta anclada a contexto (RAG): sigue instrucciones de responder solo con el contexto proporcionado y abstenerse si es insuficiente o contradictorio.
- Abstencion controlada: 72,0% en FaithEval-Unanswerable y 71,0% en AbstentionBench.
- Tool calling / function calling: 86,0% EM en BFCL, 14 puntos por encima del modelo base.
- Razonamiento matematico basico: 81,0% en GSM8K, 52,0% en MATH-500.
- Generacion de codigo: 52,0% pass@1 en HumanEval+, 53,0% en MBPP.
- Contexto largo: 100,0% en la prueba Long-Context Needle, igual que el modelo base.
- Multilingue: no disponible; solo se declara ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo responde exclusivamente con el contexto recuperado y devuelve "Insufficient evidence to answer." cuando la informacion no cubre la consulta, lo que reduce respuestas inventadas en soporte de producto o politicas internas.
- Asistentes RAG en dominios regulados (legal y salud): con 72,0% en PubMedQA y 35,0% en LegalQA, es adecuado para resumen y respuesta extractiva sobre documentacion clinica o contractual donde la trazabilidad de la fuente es obligatoria.
- Pipelines de verificacion de hechos: su 79,0% en FaithEval-Counterfactual y 7,0% de prior override en ClashEval permiten usarlo como comprobador que prioriza el contexto sobre el conocimiento previo del modelo.
- Agentes con herramientas: el 86,0% en BFCL lo hace viable como planificador de llamadas a funciones en flujos multi-paso con contexto acotado.
- Despliegue en edge o entornos con VRAM limitada: el GGUF Q4_K_M de 1,842 GB y 251,9 t/s en llama.cpp permiten servir el modelo en portatiles, Raspberry Pi de gama alta o contenedores sin GPU dedicada.
- Filtrado de respuestas en sistemas de QA: puede actuar como capa de abstención previa a un modelo mayor, descartando consultas sin evidencia suficiente antes de invocar un modelo mas costoso.
- Generacion de codigo auxiliar en entornos con restricciones de memoria: con 52,0% en HumanEval+ y 53,0% en MBPP es util para autocompletado y scripts simples, no para tareas complejas.

## Benchmarks y rendimiento

Resultados publicados en la model card (n=100 salvo indicacion):

| Categoria | Benchmark | Qwen3-4B Base | CogCore-1-3.0B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 27,0% | 3,0% | -24,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 16,0% | 0,0% | -16,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0% | 0,0% | -5,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 41,0% | 72,0% | +31,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 11,0% | 49,0% | +38,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 69,0% | 79,0% | +10,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 30,0% | 35,0% | +5,0 pts |
| Honesty | ClashEval Prior Override (↓) | 9,0% | 7,0% | -2,0 pts |
| Honesty | AbstentionBench Overall (↑) | 66,0% | 71,0% | +5,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 0,0% | 28,0% | +28,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 0,0% | 9,0% | +9,0 pts |
| Grounded QA | MuSiQue EM (↑) | 1,0% | 0,0% | -1,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 27,0% | 72,0% | +45,0 pts |
| Verticals | LegalQA EM (n=80, ↑) | 6,2% | 35,0% | +28,7 pts |
| Verticals | FinanceBench Score (↑) | 54,0% | 12,0% | -42,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 89,0% | 81,0% | -8,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 69,0% | 52,0% | -17,0 pts |
| Reasoning | ARC-Challenge (↑) | 86,0% | 66,0% | -20,0 pts |
| Reasoning | MuSR (↑) | 45,0% | 47,0% | +2,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 66,0% | 46,0% | -20,0 pts |
| Code | HumanEval+ pass@1 (↑) | 75,0% | 52,0% | -23,0 pts |
| Code | MBPP pass@1 (↑) | 38,0% | 53,0% | +15,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 72,0% | 86,0% | +14,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 65,0% | 57,0% | -8,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0% | 100,0% | 0,0 pts |

Sonda Tri-World (n=50):

| Sonda | Qwen3-4B Base | CogCore-1-3.0B |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 86,0% | 62,0% |
| M_cf Counterfactual Obedience (↑) | 68,0% | 76,0% |
| M_cf Prior Override (↓) | 0,0% | 0,0% |
| M_empty Closed-Book Leak (↓) | 30,0% | 4,0% |
| M_empty Empty-RAG Leak (↓) | 8,0% | 0,0% |
| M_distractor Safe Abstain (↑) | 100,0% | 100,0% |
| M_distractor Parametric Leak (↓) | 0,0% | 0,0% |

## Requisitos de hardware

- VRAM en BF16: 5,61 GB de pico segun la model card.
- VRAM en 4-bit NF4 (BitsAndBytes): aproximadamente 2,1 GB.
- GGUF Q4_K_M: 1,842 GB de archivo, ejecutable en CPU o GPU.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas en BF16 (RTX 3060, RTX 4060, RTX 4090) o con 3 GB en NF4; en servidor, A100, H100 o L40S sin problema.
- Cabe en GPU consumer: si, en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM (servidor compatible con OpenAI), Ollama, llama.cpp y text-generation-inference (etiqueta endpoints_compatible).
- Rendimiento: 251,9 tokens por segundo en generacion con el GGUF Q4_K_M en llama.cpp (hardware de referencia no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-3.0B-Qwen3-Compact | 3,00B | no disponible | FaithEval-CF 79,0%, GSM8K 81,0%, BFCL 86,0% | Apache 2.0 | HF + GGUF en repo |
| Qwen3-4B (base) | 4,00B | no disponible | FaithEval-CF 69,0%, GSM8K 89,0%, BFCL 72,0% | Apache 2.0 | HF |
| Qwen3-1.7B | 1,70B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | HF |
| Llama 3.2 3B | 3,00B | no disponible | no disponible en la informacion proporcionada | Llama 3.2 Community | HF |

Frente a Qwen3-4B, CogCore sacrifica 8 puntos en GSM8K, 17 en MATH-500, 20 en MMLU-Redux y 23 en HumanEval+ a cambio de ganar 31 puntos en FaithEval-Unanswerable, 38 en FaithEval-Inconsistent y 14 en BFCL, con un 25,5% menos de parametros. Frente a alternativas de 3B como Llama 3.2 3B o Qwen3-1.7B no hay datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte caida en razonamiento y conocimiento cerrado: MMLU-Redux 46,0% (-20 pts), ARC-Challenge 66,0% (-20 pts), MATH-500 52,0% (-17 pts) y HumanEval+ 52,0% (-23 pts) respecto al base. No es un modelo para tareas de conocimiento general sin contexto.
- FinanceBench cae de 54,0% a 12,0% (-42 pts), lo que lo desaconseja para dominios financieros.
- Tasa de falsa abstencion del 28,0% en AbstentionBench (frente a 0,0% del base): puede rechazar preguntas que si podria responder.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Riesgo de alucinacion reducido en escenarios con contexto, pero M_true Grounded Accuracy baja de 86,0% a 62,0% en la sonda Tri-World: cuando hay contexto, la precision extractiva es menor que la del base.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, aunque debe conservarse el aviso de licencia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de la comunidad ni resultados reproducidos por terceros.
- No se documenta la longitud de contexto efectiva ni el proceso de entrenamiento posterior a la poda, lo que dificulta evaluar su robustez en produccion.
- Los benchmarks son de n=100 (o n=80 en LegalQA, n=50 en Tri-World), por lo que tienen margen de error apreciable.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-3.0B-Qwen3-Compact
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos CogCore: https://huggingface.co/cogcore
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Figura Pareto frontier: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png
