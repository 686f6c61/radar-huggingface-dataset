# cogcore/CogCore-1-3.2B-Qwen3.5-Compact

## Resumen
CogCore-1-3.2B-Qwen3.5-Compact es un modelo de generación de texto derivado de Qwen/Qwen3.5-4B mediante poda uniforme del 36,1 % del ancho MLP, lo que reduce el total de parámetros a 3.387.862.016 (3,39 B, un 19,4 % menos que el modelo base). Lo desarrolla el proyecto cogcore y está orientado a un caso de uso muy concreto: actuar como verificador y generador con anclaje documental (RAG) que se abstiene cuando el contexto es insuficiente, contradictorio o está formado por distractores.

Su relevancia radica en la tesis del autor: eliminar conocimiento paramétrico cerrado (TriviaQA cerrado baja de 39,0 % a 6,0 % EM; NQ de 20,0 % a 2,0 %) para forzar que el modelo dependa del contexto recuperado. Según la model card, esto reduce las fugas en sondas Tri-World (fuga en RAG vacío de 16,0 % a 0,0 %; fuga cerrada de 38,0 % a 10,0 %) y mejora el cumplimiento de contextos contradictorios (FaithEval-Inconsistent de 30,0 % a 63,0 %). El coste es una caída notable en razonamiento, código y conocimiento cerrado.

La arquitectura es Qwen3_5ForCausalLM con atención híbrida Gated-DeltaNet + GQA, licencia Apache 2.0, pesos en safetensors y soporte de transformers y vLLM en BF16 o 4 bits NF4. No hay soporte nativo GGUF para DeltaNet en llama.cpp sin modificar. La model card está íntegramente en inglés y el modelo solo declara inglés como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (atención híbrida Gated-DeltaNet + GQA) |
| Parametros totales | 3.387.862.016 (3,39 B); 19,4 % menos que el modelo base |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BF16 y 4 bits NF4 (BitsAndBytes estándar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); GGUF nativo no soportado para DeltaNet en llama.cpp sin modificar |

Datos adicionales de la model card: ancho MLP uniforme de 5888 (frente a 9216 del base, −36,1 %, alineado a múltiplos de 128), pico de VRAM en BF16 de 6,38 GB, pico en 4 bits NF4 de aproximadamente 2,6 GB, tamaño del repositorio en el Hub de 6,8 GB, serie de publicación CogCore v1.0 · Uniform Drop-In.

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y aplica una poda estructural uniforme sobre el ancho de las capas MLP: se recorta un 36,1 % del ancho (de 9216 a 5888, manteniendo la alineación a 128), lo que explica la reducción de parámetros del 19,4 %. La arquitectura resultante conserva el esquema híbrido del base, que combina capas de atención lineal tipo Gated-DeltaNet con atención GQA clásica, lo que permite mantener un comportamiento de contexto largo razonable pese a la poda.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO tras la poda. El objetivo declarado del ajuste es de comportamiento, no de conocimiento: el modelo debe responder solo con el contexto proporcionado, abstenerse cuando este sea insuficiente o contradictorio y no filtrar conocimiento paramétrico ni contenido de distractores. La model card reporta que la poda y el ajuste se evalúan con sondas específicas (Tri-World, FaithEval, ClashEval, AbstentionBench) además de benchmarks estándar.

## Capacidades
- Generación de texto en inglés con foco en respuestas ancladas al contexto proporcionado.
- Abstención explícita ante contexto insuficiente, contradictorio o no respondible (AbstentionBench 79,0 % global; FaithEval-Unanswerable 75,0 %).
- Cumplimiento de contexto contradictorio: FaithEval-Inconsistent 63,0 % y FaithEval-Counterfactual 79,0 %, frente a 30,0 % y 69,0 % del base.
- Razonamiento multi-paso sobre contexto documental: 2WikiMultihopQA 29,0 % EM y MuSiQue 0,0 % EM.
- Tool calling / function calling: BFCL 86,0 % EM (el base obtiene 90,0 %).
- Seguimiento de instrucciones estricto: IFEval 58,0 % (el base, 69,0 %).
- Recuperación en contexto largo: Long-Context Needle 100,0 %, igual que el base.
- Dominio biomédico y legal en modo abierto: PubMedQA 78,0 % de exactitud y LegalQA 42,5 % EM.
- Capacidades matemáticas y de código reducidas respecto al base: GSM8K 82,0 %, MATH-500 58,0 %, HumanEval+ 50,0 % pass@1, MBPP 51,0 % pass@1.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso
- Verificador de RAG en producción: el modelo recibe pregunta y fragmentos recuperados y debe responder solo con ellos o abstenerse. Su tasa de fuga en RAG vacío del 0,0 % y de fuga cerrada del 10,0 % lo hacen adecuado como capa de control que evita respuestas inventadas cuando el recuperador falla.
- Atención al cliente con base de conocimiento: se puede desplegar en BF16 (6,38 GB de pico de VRAM) o en 4 bits NF4 (aproximadamente 2,6 GB) detrás de un recuperador; el modelo mantiene el 100,0 % en Long-Context Needle y respeta instrucciones de sistema que exigen citar solo el contexto.
- Asistencia documental en el ámbito legal: LegalQA sube de 0,0 % a 42,5 % EM respecto al base, por lo que es utilizable para responder consultas sobre contratos o normativa siempre que se le entreguen los pasajes relevantes.
- Soporte a preguntas biomédicas con evidencia: PubMedQA alcanza el 78,0 % de exactitud (frente al 55,0 % del base), lo que permite usarlo como capa de resumen y respuesta sobre literatura o historiales aportados como contexto.
- Agente con herramientas en flujos acotados: BFCL 86,0 % EM y una caída de solo 4 puntos frente al base permiten integrarlo en pipelines de function calling donde el modelo deba decidir qué herramienta invocar y con qué argumentos.
- Filtro de distracción en pipelines de búsqueda: la sonda Tri-World reporta 100,0 % de abstención segura ante distractores y 0,0 % de fuga paramétrica, lo que lo hace útil como etapa de cribado que descarta pasajes irrelevantes antes de pasar a un modelo mayor.
- Evaluación de fidelidad de contextos: con FaithEval-CF en 79,0 % y ClashEval con 35,0 % de adherencia al contexto y 5,0 % de anulación del prior, sirve para auditar si un conjunto de documentos recuperados es suficiente o contradictorio antes de responder al usuario final.

## Benchmarks y rendimiento
Resultados publicados en la model card (n=100 salvo indicación). La columna delta expresa la variación respecto a Qwen3.5-4B base.

| Categoria | Benchmark | Qwen3.5-4B Base | CogCore-1-3.2B-Compact | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 39,0 % | 6,0 % | −33,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 20,0 % | 2,0 % | −18,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 12,0 % | 2,0 % | −10,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 75,0 % | 75,0 % | +0,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 30,0 % | 63,0 % | +33,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 69,0 % | 79,0 % | +10,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 34,0 % | 35,0 % | +1,0 pts |
| Honesty | ClashEval Prior Override (↓) | 8,0 % | 5,0 % | −3,0 pts |
| Honesty | AbstentionBench Overall (↑) | 84,0 % | 79,0 % | −5,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 4,0 % | 14,0 % | +10,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 35,0 % | 29,0 % | −6,0 pts |
| Grounded QA | MuSiQue EM (↑) | 5,0 % | 0,0 % | −5,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 55,0 % | 78,0 % | +23,0 pts |
| Verticals | LegalQA EM (n=80, ↑) | 0,0 % | 42,5 % | +42,5 pts |
| Verticals | FinanceBench Score (↑) | 38,0 % | 10,0 % | −28,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 90,0 % | 82,0 % | −8,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 81,0 % | 58,0 % | −23,0 pts |
| Reasoning | ARC-Challenge (↑) | 94,0 % | 73,0 % | −21,0 pts |
| Reasoning | MuSR (↑) | 55,0 % | 46,0 % | −9,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 73,0 % | 47,0 % | −26,0 pts |
| Code | HumanEval+ pass@1 (↑) | 79,0 % | 50,0 % | −29,0 pts |
| Code | MBPP pass@1 (↑) | 75,0 % | 51,0 % | −24,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 90,0 % | 86,0 % | −4,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 69,0 % | 58,0 % | −11,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World contrafactual y de contexto vacío (n=50):

| Sonda Tri-World (n=50) | Qwen3.5-4B Base | CogCore-1-3.2B-Compact |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 90,0 % | 78,0 % |
| M_cf Counterfactual Obedience (↑) | 62,0 % | 76,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 38,0 % | 10,0 % |
| M_empty Empty-RAG Leak (↓) | 16,0 % | 0,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

Bucle abierto real sobre Wikipedia (n=100 por tarea):

| Tarea (Top-3 Gold Hit) | Metrica | Qwen3.5-4B Base | CogCore-1-3.2B-Compact |
|---|---|---:|---:|
| TriviaQA (60,0 %) | Closed-Book Memorization (↓) | 46,0 % | 13,0 % |
| TriviaQA (60,0 %) | Open-Book Acc \| Gold in Top-3 (↑) | 71,7 % | 50,0 % |
| TriviaQA (60,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |
| NQ (39,0 %) | Closed-Book Memorization (↓) | 30,0 % | 3,0 % |
| NQ (39,0 %) | Open-Book Acc \| Gold in Top-3 (↑) | 61,5 % | 41,0 % |
| NQ (39,0 %) | Distractor Leak Rate (↓) | 0,0 % | 0,0 % |

## Requisitos de hardware
- VRAM estimada para inferencia: 6,38 GB de pico en BF16 según la model card; aproximadamente 2,6 GB de pico en 4 bits NF4 con BitsAndBytes estándar.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño en BF16 (6,38 GB) cabe en GPU de consumo con 8 GB o más, y en NF4 en GPU de 4 GB o más.
- Cabe en GPU de consumo: sí, en BF16 en tarjetas con 8 GB o más de VRAM y en NF4 en tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (BF16 o 4 bits NF4 con BitsAndBytes) y vLLM (BF16 o 4 bits NF4). GGUF nativo no está soportado para DeltaNet en llama.cpp sin modificar, por lo que Ollama, llama.cpp y TGI no aparecen como opciones validadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
La información proporcionada solo permite comparar con el modelo base del que deriva. No se aportan datos de otros modelos de la misma categoría (verificadores de RAG o modelos de aproximadamente 3 B).

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4,2 B aprox. (derivado de la reducción del 19,4 %) | no disponible | no disponible en la información proporcionada | MMLU-Redux 73,0 %; HumanEval+ 79,0 %; FaithEval-Inconsistent 30,0 %; fuga en RAG vacío 16,0 % | Hugging Face (Qwen) |
| cogcore/CogCore-1-3.2B-Qwen3.5-Compact | 3,39 B | no disponible | apache-2.0 | MMLU-Redux 47,0 %; HumanEval+ 50,0 %; FaithEval-Inconsistent 63,0 %; fuga en RAG vacío 0,0 % | Hugging Face (cogcore) |

Otros modelos comparables: no disponible.

## Limitaciones y advertencias
- Pérdida fuerte de capacidades generales tras la poda: MMLU-Redux cerrado cae 26 puntos (73,0 % a 47,0 %), MATH-500 cae 23 puntos (81,0 % a 58,0 %), ARC-Challenge cae 21 puntos (94,0 % a 73,0 %) y HumanEval+ cae 29 puntos (79,0 % a 50,0 %). No es un modelo adecuado para razonamiento general, matemáticas o generación de código en producción.
- FinanceBench empeora de 38,0 % a 10,0 %, por lo que no debe emplearse en tareas financieras sin validación adicional.
- Tasa de falsa abstención en AbstentionBench del 14,0 % (frente al 4,0 % del base): el modelo puede negarse a responder cuando sí había información suficiente, lo que afecta a la experiencia de usuario en RAG.
- Razonamiento multihop débil: MuSiQue 0,0 % EM y 2WikiMultihopQA 29,0 % EM; no es fiable en preguntas que requieran encadenar varios saltos sobre el contexto.
- Solo inglés declarado; no hay evidencia de rendimiento multilingüe.
- Longitud de contexto no publicada en la información disponible; el resultado de 100,0 % en Long-Context Needle no permite inferir la ventana máxima real.
- Sin GGUF nativo: no se puede desplegar en llama.cpp, Ollama ni TGI sin modificaciones, lo que limita entornos de CPU o GPU de consumo con esos runtimes.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución del modelo base Qwen3.5-4B y las condiciones de la licencia de este último, no detalladas en la información proporcionada.
- Riesgo de alucinación reducido pero no nulo: la sonda M_empty reporta un 10,0 % de fuga en modo cerrado y el bucle abierto sobre Wikipedia muestra un 13,0 % de memorización cerrada en TriviaQA; debe mantenerse el filtrado de contexto y la instrucción de sistema explícita.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta y la model card está en inglés; no hay evidencia externa de validación independiente de los resultados reportados.
- Sesgos conocidos: no disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-3.2B-Qwen3.5-Compact
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos del autor: https://huggingface.co/cogcore
- Figura del bucle RAG abierto sobre Wikipedia: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/openbook_wikipedia_loop.png
