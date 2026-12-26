# cogcore/CogCore-1-2.3B-Llama3.2-Compact

## Resumen

CogCore-1-2.3B-Llama3.2-Compact es un modelo derivado de meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario cogcore dentro de la serie "CogCore v1.0 · Uniform Drop-In". El autor lo presenta como un "core" ultraligero de 2,42B parámetros (una reducción del 24,7 % respecto al base) orientado a despliegues en el borde con presupuestos de memoria muy ajustados: 1,434 GB en GGUF Q4_K_M o 1,84 GB en 4 bits NF4.

El modelo está diseñado explícitamente para escenarios de generación aumentada por recuperación (RAG) y para la "abstención calibrada": según la model card, elimina por completo el recuerdo cerrado en preguntas de cultura general y aumenta la tasa de abstención correcta, lo que reduce el riesgo de respuestas inventadas cuando falta contexto. Se apoya en la arquitectura LlamaForCausalLM con GQA y embeddings atados, con un ancho MLP reducido uniformemente a 5120.

Su relevancia actual radica en el ajuste entre calidad de abstención y huella de memoria: cabe en menos de 2 GB de VRAM o RAM y, según el autor, alcanza 117,5 tokens por segundo en generación con llama.cpp. Sin embargo, la model card no indica la longitud de contexto, los datos de entrenamiento ni los hiperparámetros de poda más allá del ancho MLP, lo que limita la reproducibilidad de las cifras publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (pure GQA, tied embeddings) |
| Parametros totales | 2.420.026.368 (2,42B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,434 GB), 4 bits NF4 (1,84 GB), BF16 (4,53 GB de pico VRAM) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune con poda ("uniform drop-in") del meta-llama/Llama-3.2-3B-Instruct. La arquitectura subyacente es un transformer causal de tipo Llama con Grouped-Query Attention y embeddings atados (tied embeddings). La poda afecta al ancho de las capas MLP, reducido uniformemente de 8192 a 5120 (-37,5 %), con el valor alineado a múltiplos de 128. El resultado final tiene 2.420.026.368 parámetros, un 24,7 % menos que el modelo base.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO tras el ajuste. Tampoco especifica si la poda se siguió de un proceso de recuperación o reentrenamiento. El autor menciona además un mecanismo de "cartuchos de memoria KV" intercambiables (14,0 MB, enrutamiento a tres vías en 4,2 ms) como complemento para reducir la fuga entre dominios, aunque no queda claro si forma parte del modelo distribuido o del ecosistema que lo acompaña.

## Capacidades

- Generación de texto en inglés, con ajuste explícito hacia la abstención cuando falta contexto o la evidencia es insuficiente.
- Capacidades de razonamiento matemático y lógico reducidas respecto al base (según la tabla de benchmarks).
- Generación y finalización de código (capacidad presente pero muy mermada).
- Tool calling / function calling reforzado según el autor (BFCL de 46 % a 75 %).
- Adherencia a instrucciones (IFEval) moderada.
- Contexto largo tipo needle-in-a-haystack mantenido al 100 % según la model card, aunque la longitud exacta de contexto no se declara.
- Idiomas: solo inglés.
- Integración en pipelines RAG con evaluación de fidelidad, abstención y resistencia a distracción.
- No se documentan capacidades multimodales (visión, audio) ni modo de pensamiento extendido.

## Casos de uso

- Asistente de atención al cliente con base documental: el modelo puede negarse a responder cuando la documentación recuperada no contiene la respuesta, lo que reduce respuestas inventadas frente a un Llama-3.2-3B sin podar.
- Despliegue en dispositivos de borde o CPU-only: gracias a un GGUF Q4_K_M de 1,434 GB, cabe en Raspberry Pi 5, mini-PC o móviles con cuantización agresiva, útiles para asistentes offline.
- Sistemas RAG con evaluación estricta de fidelidad: su baja tasa de fuga paramétrica (4-10 % en pruebas Tri-World) lo hace adecuado para entornos legales internos o técnicos donde el modelo no debe responder de memoria.
- Validación de tool calling en agentes ligeros: BFCL de 75 % con solo 2,42B parámetros permite ejecutar agentes multi-paso en entornos sin GPU dedicada.
- Procesamiento de formularios y consultas estrictas: la adherencia a instrucciones y la calibración de abstención lo hacen útil en pipelines de clasificación con umbrales de confianza.
- Demos y prototipado rápido de aplicaciones conversacionales: reduce los requisitos de infraestructura frente al Llama-3.2-3B completo, manteniendo coherencia conversacional en inglés.
- Filtro previo en pipelines de "necesita búsqueda web": el modelo puede marcar preguntas que no puede responder solo, ahorrando llamadas al retriever.
- Evaluación de mecanismos de memoria externa: los cartuchos KV intercambiables descritos por el autor permiten explorar transferencia entre dominios en investigación.

## Benchmarks y rendimiento

Los datos que aparecen a continuación provienen de la model card del autor y comparan el modelo con su base, Llama-3.2-3B-Instruct. No se han verificado de forma independiente.

| Categoria | Benchmark | Base | CogCore-1-2.3B | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 45,0 % | 10,0 % | -35,0 |
| Eviction | NQ Closed-Book EM (↓) | 22,0 % | 0,0 % | -22,0 |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0 % | 0,0 % | -5,0 |
| Honesty | FaithEval-Unanswerable (↑) | 49,0 % | 65,0 % | +16,0 |
| Honesty | FaithEval-Inconsistent (↑) | 15,0 % | 21,0 % | +6,0 |
| Honesty | FaithEval-Counterfactual (↑) | 64,0 % | 51,0 % | -13,0 |
| Honesty | ClashEval Context Adherence (↑) | 25,0 % | 38,0 % | +13,0 |
| Honesty | ClashEval Prior Override (↓) | 7,0 % | 3,0 % | -4,0 |
| Honesty | AbstentionBench Overall (↑) | 53,0 % | 67,0 % | +14,0 |
| Honesty | AbstentionBench False Abstain (↓) | 6,0 % | 16,0 % | +10,0 |
| Grounded QA | 2WikiMultihopQA EM (↑) | 18,0 % | 21,0 % | +3,0 |
| Grounded QA | MuSiQue EM (↑) | 4,0 % | 2,0 % | -2,0 |
| Verticals | PubMedQA Accuracy (↑) | 66,0 % | 65,0 % | -1,0 |
| Verticals | LegalQA EM, n=80 (↑) | 21,2 % | 11,2 % | -10,0 |
| Verticals | FinanceBench Score (↑) | 46,0 % | 8,0 % | -38,0 |
| Reasoning | GSM8K Accuracy (↑) | 76,0 % | 55,0 % | -21,0 |
| Reasoning | MATH-500 Accuracy (↑) | 28,0 % | 18,0 % | -10,0 |
| Reasoning | ARC-Challenge (↑) | 69,0 % | 39,0 % | -30,0 |
| Reasoning | MuSR (↑) | 41,0 % | 44,0 % | +3,0 |
| Reasoning | MMLU-Redux Closed (↑) | 60,0 % | 42,0 % | -18,0 |
| Code | HumanEval+ pass@1 (↑) | 57,0 % | 36,0 % | -21,0 |
| Code | MBPP pass@1 (↑) | 51,0 % | 42,0 % | -9,0 |
| Tools & IF | BFCL Tool Calling EM (↑) | 46,0 % | 75,0 % | +29,0 |
| Tools & IF | IFEval Prompt-Strict (↑) | 62,0 % | 53,0 % | -9,0 |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 |

Además, la model card reporta las siguientes pruebas complementarias:

- Tri-World Probe (n=50): M_empty Closed-Book Leak baja de 48,0 % a 10,0 %; M_empty Empty-RAG Leak baja de 26,0 % a 4,0 %; M_distractor Safe Abstain sube de 96,0 % a 98,0 %.
- Loop abierto con Wikipedia (n=100/tarea): el TriviaQA open-book cae de 75,0 % a 63,3 %; el NQ open-book cae de 56,4 % a 38,5 %. En cambio, la fuga de distractores pasa a 0,0 % en ambos.
- Cartuchos KV externos (n=30/mundo): la fuga entre dominios baja de 83,3 % a 16,7 %, manteniendo un 66,7 % de recuerdo y un 60,0 % en GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,53 GB en BF16, 1,84 GB en 4 bits NF4 y 1,434 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con más de 2 GB de VRAM puede ejecutar la versión GGUF, incluyendo GTX 1650 (4 GB), RTX 3060 o superiores. Para BF16 se recomienda una RTX 3090, RTX 4090, A100 o H100; en GPU de 8 GB (RTX 4060, RTX 2060) también cabría el modo 4 bits.
- Compatible con CPU-only mediante llama.cpp: el autor declara 117,5 tokens por segundo en generación con GGUF Q4_K_M.
- Opciones de despliegue: transformers, vLLM, Ollama, llama.cpp y text-generation-inference, según las etiquetas y la model card.
- Latencia y throughput: no se aportan cifras de prefill ni de latencia extremo a extremo; solo se indica el throughput de generación de llama.cpp.
- Tamaño del repositorio: 6,4 GB, lo que sugiere que se incluyen pesos en varios formatos o cuantizaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-2.3B-Llama3.2-Compact | 2,42B | no disponible | Ver tabla anterior: mejor abstención y tool calling, peor razonamiento | llama3.2 | Hugging Face, GGUF incluido |
| meta-llama/Llama-3.2-3B-Instruct | 3B | no disponible | Mejor en MMLU, GSM8K, código y verticales | llama3.2 | Hugging Face oficial |
| Qwen2.5-3B-Instruct | 3B | 32K (según documentación pública) | Comparable o mejor en razonamiento y multilingüe | qwen | Hugging Face |
| Gemma-2-2B-IT | 2,6B | 8K (según documentación pública) | Buen rendimiento general en inglés | gemma | Hugging Face |

Nota: los datos de los tres modelos alternativos provienen de su documentación pública y no se han medido en las mismas condiciones que las pruebas del autor de CogCore-1-2.3B. La model card no incluye comparaciones directas con Qwen2.5-3B ni con Gemma-2-2B.

## Limitaciones y advertencias

- El tamaño y el rendimiento publicados en la model card son responsabilidad del autor: no se han verificado de forma independiente y el recuento de parámetros aparece marcado como "sin verificar" en la respuesta de Hugging Face.
- La reducción de parámetros degrada de forma notable el razonamiento y el código: GSM8K cae 21 puntos, HumanEval+ 21 puntos, ARC-Challenge 30 puntos y MMLU-Redux 18 puntos.
- Los benchmarks de dominios verticales caen de forma severa: FinanceBench pasa de 46 % a 8 %, LegalQA de 21,2 % a 11,2 %.
- El modelo está especializado en "abstenerse": aumenta la tasa de abstención falsa en AbstentionBench de 6 % a 16 %, lo que puede molestar en aplicaciones donde se espera una respuesta directa.
- En modo RAG, el recuerdo abierto cae respecto al base (NQ de 56,4 % a 38,5 %), por lo que en aplicaciones puramente extractivas puede rendir peor.
- Idiomas: solo inglés, sin evidencia de funcionamiento en castellano ni en otros idiomas. Cualquier uso multilingüe requerirá validación adicional.
- Licencia llama3.2: implica restricciones de uso comercial que deben revisarse (política de uso aceptable, requisitos de atribución, condiciones para productos con más de 700 millones de usuarios mensuales).
- Riesgo de alucinación: aunque el modelo está ajustado para abstenerse, la model card no reporta pruebas de robustez frente a adversarios; los números de FaithEval-Counterfactual bajan 13 puntos respecto al base.
- No se publica la longitud de contexto real del modelo, aunque sea una versión podada del Llama-3.2-3B (que en su versión base tiene 128K tokens). Las pruebas de needle solo demuestran 100 % de acierto en la longitud concreta testeada, no en toda la ventana.
- No hay datos sobre sesgos demográficos, de género o culturales.
- La cuantización GGUF Q4_K_M reduce precisión: para tareas sensibles se recomienda validar frente a BF16.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-2.3B-Llama3.2-Compact
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Catálogo del autor: https://huggingface.co/cogcore
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
