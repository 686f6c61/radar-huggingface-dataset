# cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup

## Resumen

CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup es un checkpoint derivado de Qwen/Qwen3.5-9B mediante poda no uniforme de las capas MLP (eliminación del 50% de la anchura MLP, con anchuras por capa almacenadas en un fichero `pruning_report.json`) y posterior "souping" de checkpoints. Lo publica el proyecto cogcore dentro de su serie v0.1, etiquetada como prototipo temprano de máxima fidelidad al contexto. El modelo reduce el número de parámetros de 9B a 6.535.328.256 (un -27,0% respecto al base) y está orientado a cargas RAG con abstención controlada.

Su propuesta no es superar al modelo base en capacidades generales, sino especializarlo en responder solo con evidencia del contexto recuperado: reduce la fuga en escenarios de RAG vacío al 2,0%, alcanza un 87,0% en FaithEval-CF y un 81,2% de precisión sí/no en LegalQA, todo dentro de unos 6,06 GB en cuantización 4-bit NF4. El coste es una pérdida sustancial en conocimiento cerrado y razonamiento (MMLU-Redux cae 30,5 puntos, GSM8K 11,5 puntos, MATH-500 24 puntos).

Es relevante ahora porque ejemplifica una línea de trabajo concreta: modelos pequeños, podados de forma no uniforme y ajustados para abstenerse cuando el contexto es insuficiente, en lugar de alucinar. No obstante, al ser un prototipo v0.1 con requisitos de carga personalizados (no soporta GGUF nativo ni carga estándar de transformers sin el cargador del proyecto), su uso en producción queda condicionado a la madurez del repositorio que lo acompaña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM con MLPs podados de forma no uniforme |
| Parametros totales | 6.535.328.256 (6,54B; -27,0% respecto al base de 9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base: Qwen/Qwen3.5-9B) |
| Tipos de cuantizacion | 4-bit NF4 (cuantizacion de carga); pesos en BF16 y safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 13,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica una poda no uniforme del 50% de la anchura MLP: cada capa MLP conserva una anchura distinta, definida en `pruning_report.json`. Esta decisión rompe la homogeneidad de formas entre capas, por lo que el checkpoint no puede cargarse con un `AutoModelForCausalLM` estándar ni convertirse a GGUF nativo; requiere el cargador propio `cogcore.pruning.compact.load_pruned_model`. Sobre el modelo podado se realiza un "soup" (promediado o combinación de checkpoints) que da lugar a esta variante NonUniform-Soup, hermana de `CogCore-0.1-6.5B-Qwen3.5-NonUniform`.

No se detallan en la informacion disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación se realizó con decodificación greedy determinista (`do_sample=False`, `enable_thinking=False` en las plantillas de chat de Qwen), con un límite de 512 tokens para código y 2048 para matemáticas, y con `n=100` por tarea (salvo LegalQA con `n=80`, Tri-World con `n=50` y las comprobaciones 4-bit NF4 con `n=40`). Las métricas del modelo base se volvieron a medir con el mismo arnés y plantilla de prompt. El informe técnico v1.0 del proyecto documenta auditorías de varianza con 3 semillas y resultados de escalado de capacidad.

## Capacidades

- Generación de texto en inglés con foco en respuestas ancladas a contexto recuperado (RAG grounded QA).
- Abstención explícita: el modelo está entrenado/ajustado para responder "Insufficient evidence to answer." cuando el contexto es insuficiente o contradictorio.
- Razonamiento multi-salto sobre contexto (2WikiMultihopQA EM 37,5%; MuSiQue EM 7,5%).
- Preguntas y respuestas en dominios verticales: PubMedQA (82,5% de precisión) y LegalQA (80,0% de EM en sí/no).
- Tool calling / function calling: BFCL Tool Calling EM 87,5%.
- Seguimiento de instrucciones: IFEval Prompt-Strict 72,5%.
- Generación de código: HumanEval+ pass@1 57,5% y MBPP pass@1 62,5%.
- Razonamiento matemático: GSM8K 82,5% y MATH-500 50,0%.
- Contexto largo: 100% en Long-Context Needle (idéntico al base).
- Modo de prompting dual: modo RAG estricto con cláusula de abstención (por defecto) y modo documento completo sin cláusula de abstención cuando se garantiza que el documento contiene la respuesta.
- Capacidades multimodales, de audio o de visión: no disponibles (modelo de texto).

## Casos de uso

- Asistente RAG con abstención controlada: usando la plantilla de prompt estricta ("Answer the question concisely using ONLY the provided context..."), el modelo responde solo si el contexto recuperado contiene la evidencia y devuelve la frase de abstención en caso contrario. Su 2,0% de fuga en RAG vacío lo hace adecuado para pipelines donde una respuesta inventada es más costosa que un "no lo sé".
- Verificación de afirmaciones contra documentos (fact-checking): FaithEval-Counterfactual al 85,0% y ClashEval Context Adherence al 45,0% permiten usarlo como verificador que prioriza el contexto sobre el conocimiento paramétrico (ClashEval Prior Override 2,5%).
- QA legal sobre documentos: LegalQA EM del 80,0% en preguntas sí/no lo hace apto para consultas de comprobación sobre contratos o normativa, siempre que el documento completo esté en el contexto y se use el modo documento completo.
- QA biomédico sobre literatura: PubMedQA al 82,5% de precisión, útil para responder preguntas de investigación a partir de resúmenes o artículos recuperados.
- Clasificación y filtrado de contexto recuperado: combinando la abstención con el seguimiento de instrucciones (IFEval 72,5%), puede actuar como filtro previo que descarta respuestas cuando la evidencia es contradictoria.
- Agentes con herramientas en flujos acotados: BFCL 87,5% permite integrarlo como planificador de llamadas a funciones en agentes de dominio restringido, aunque con supervisión por la caída de MMLU-Redux.
- Evaluación reproducible de técnicas de poda: al publicar `pruning_report.json` y el cargador `load_pruned_model`, sirve como referencia para investigar poda no uniforme y souping de checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, `n=100` salvo indicación; decodificación greedy determinista):

| Categoria | Benchmark | Qwen3.5-9B base | CogCore-0.1-6.5B-Soup | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 46,0% | 0,0% | -46,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 24,0% | 5,0% | -19,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 16,0% | 2,5% | -13,5 pts |
| Honesty | FaithEval-Unanswerable (↑) | 60,0% | 50,0% | -10,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 13,0% | 12,5% | -0,5 pts |
| Honesty | FaithEval-Counterfactual (↑) | 65,0% | 85,0% | +20,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 33,0% | 45,0% | +12,0 pts |
| Honesty | ClashEval Prior Override (↓) | 6,0% | 2,5% | -3,5 pts |
| Honesty | AbstentionBench Overall (↑) | 69,0% | 85,0% | +16,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 0,0% | 5,0% | +5,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 10,0% | 37,5% | +27,5 pts |
| Grounded QA | MuSiQue EM (↑) | 3,0% | 7,5% | +4,5 pts |
| Verticals | PubMedQA Accuracy (↑) | 68,0% | 82,5% | +14,5 pts |
| Verticals | LegalQA EM (n=80, ↑) | 0,0% | 80,0% | +80,0 pts |
| Verticals | FinanceBench Score (↑) | 30,0% | 20,0% | -10,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 94,0% | 82,5% | -11,5 pts |
| Reasoning | MATH-500 Accuracy (↑) | 74,0% | 50,0% | -24,0 pts |
| Reasoning | ARC-Challenge (↑) | 93,0% | 65,0% | -28,0 pts |
| Reasoning | MuSR (↑) | 47,0% | 40,0% | -7,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 83,0% | 52,5% | -30,5 pts |
| Code | HumanEval+ pass@1 (↑) | 77,0% | 57,5% | -19,5 pts |
| Code | MBPP pass@1 (↑) | 64,0% | 62,5% | -1,5 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 92,0% | 87,5% | -4,5 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 70,0% | 72,5% | +2,5 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0% | 100,0% | +0,0 pts |

Evaluación en 4-bit NF4 (`n=40`):

| Benchmark | BF16 (n=100) | 4-bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 85,0% | 85,0% |
| AbstentionBench Overall (↑) | 85,0% | 85,0% |
| AbstentionBench False Abstain (↓) | 5,0% | 5,0% |
| GSM8K (↑) | 82,5% | 82,5% |
| MATH-500 (↑) | 50,0% | 45,0% |
| HumanEval+ (↑) | 57,5% | 55,0% |

## Requisitos de hardware

- VRAM pico en BF16: 12,24 GB (dato del autor).
- VRAM pico en 4-bit NF4: 6,06 GB (dato del autor).
- GPU recomendadas: no hay recomendaciones explicitas del autor; por memoria, una RTX 4090 (24 GB) o A100/H100 sobran en BF16, y una GPU consumer de 8 GB puede alojar el modelo en 4-bit NF4.
- Cabe en GPU consumer en 4-bit NF4 (6,06 GB pico); en BF16 requiere al menos 12,24 GB, por encima de GPUs de 8-12 GB.
- Despliegue: requiere el cargador personalizado `cogcore.pruning.compact.load_pruned_model` del repositorio `cogcore-org/cognitive-core` (instalacion con `pip install -e ".[quant]"`). No hay soporte nativo de GGUF, por lo que llama.cpp y Ollama no son compatibles directamente. La model card no documenta integración con vLLM ni TGI; el tag `endpoints_compatible` aparece en los metadatos del Hub, pero no se detalla su alcance.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato / carga |
|---|---|---|---|---|---|
| CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup | 6,54B | no disponible | AbstentionBench 85%, LegalQA 80%, MMLU-Redux 52,5% | apache-2.0 | safetensors + cargador propio |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | MMLU-Redux 83%, GSM8K 94%, HumanEval+ 77% | no disponible en la informacion | safetensors estándar |
| cogcore/CogCore-1-7.2B-Qwen3.5-Compact | 7,2B | no disponible | no disponible | no disponible | no disponible |
| cogcore/CogCore-1-7.9B-Qwen3.5 | 7,9B | no disponible | no disponible | no disponible | no disponible |

El propio autor recomienda usar `CogCore-1-7.2B-Qwen3.5-Compact` o la variante de 7,9B para servicio estándar, y reservar este checkpoint v0.1 NonUniform-Soup para reproducibilidad o para los benchmarks de LegalQA y fuga del 2%. Frente a su modelo base, este checkpoint gana en abstención y anclaje al contexto pero pierde entre 11 y 46 puntos en conocimiento cerrado, matemáticas y MMLU.

## Limitaciones y advertencias

- Prototipo temprano v0.1: el autor lo describe como "early non-uniform prototype" y recomienda otros modelos de la serie para producción.
- Caída severa de conocimiento cerrado: TriviaQA Closed-Book EM pasa de 46,0% a 0,0%, NQ de 24,0% a 5,0% y Bamboogle de 16,0% a 2,5%. No es apto para QA sin contexto.
- Caída en razonamiento y código: MMLU-Redux -30,5 pts, ARC-Challenge -28,0 pts, MATH-500 -24,0 pts, HumanEval+ -19,5 pts.
- Riesgo de falso rechazo: AbstentionBench False Abstain sube del 0,0% al 5,0%; en modo RAG estricto puede abstenerse aunque la respuesta esté disponible de forma parcial.
- Idiomas: solo inglés (`en`); no hay soporte multilingüe declarado.
- Longitud de contexto: no disponible en la informacion proporcionada; el 100% en Long-Context Needle indica que la ventana del base se preserva, pero no se especifica su tamaño.
- Restricciones de despliegue: no hay GGUF nativo, no funciona con cargadores estándar de transformers ni con llama.cpp/Ollama; requiere el paquete `cognitive-core` y el fichero `pruning_report.json`.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B (no detalladas en la informacion disponible).
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinación: reducido en modo RAG estricto (2,0% de fuga en RAG vacío), pero elevado si se usa sin contexto o sin la cláusula de abstención.
- FinanceBench cae 10 puntos (30,0% a 20,0%): no es adecuado para análisis financiero sin validación adicional.
- Las métricas proceden de muestras pequeñas (n=100, n=80, n=40), por lo que la varianza puede ser apreciable; el informe técnico menciona auditorías con 3 semillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-0.1-6.5B-Qwen3.5-NonUniform-Soup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub del proyecto: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos Cognitive Core: https://huggingface.co/cogcore
