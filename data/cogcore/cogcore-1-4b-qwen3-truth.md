# cogcore/CogCore-1-4B-Qwen3-Truth

## Resumen
CogCore-1-4B-Qwen3-Truth es un ajuste fino del modelo Qwen3-4B de Qwen (Alibaba) publicado por el proyecto CogCore, que se presenta como su "Unpruned Truth Baseline" dentro de la serie CogCore v1.0. No es un modelo entrenado desde cero: parte de los 4.022.468.096 parámetros de Qwen3-4B (un transformer causal con atención GQA y MLP de anchura completa de 9728, sin poda) y aplica un ajuste orientado a la "honestidad" —abstención ante evidencia insuficiente o contradictoria, adherencia al contexto y uso de herramientas—, manteniendo intacta la capacidad de conocimiento paramétrico del modelo base.

Su relevancia radica en que mejora de forma muy marcada las métricas de abstención y grounding respecto al base (AbstentionBench de 66 % a 85 %, BFCL de 72 % a 91 %, FaithEval-Inconsistent de 11 % a 65 %) sin sacrificar el conocimiento cerrado del libro (TriviaQA y NQ suben ligeramente), lo cual es poco habitual en modelos ajustados a abstenerse. Está pensado como pieza de un pipeline de RAG que debe responder solo con el contexto suministrado y decir explícitamente que no hay evidencia cuando no la haya.

La licencia es Apache 2.0 y los pesos se publican en safetensors con librería transformers, aunque el modelo card indica que es convertible directamente a GGUF estándar. El repositorio ocupa 8,1 GB y los idiomas declarados en los metadatos son únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal con GQA, sin poda, MLP de anchura 9728) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B; el card solo reporta evaluación de aguja en contexto largo) |
| Tipos de cuantizacion | BF16 nativo; 4 bits NF4 vía BitsAndBytes; conversión directa a GGUF con llama.cpp |
| Idiomas soportados | inglés (declarado en metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también convertible a GGUF) |

## Arquitectura y entrenamiento
La arquitectura es la de Qwen3-4B: decoder-only transformer con Grouped Query Attention y una MLP sin recortar (anchura 9728), por lo que el número de parámetros coincide con el del modelo base y no hay poda estructural. El model card describe el resultado como una interpolación `70/30`, es decir, una mezcla de pesos entre el modelo base y una o varias variantes ajustadas, en lugar de un reentrenamiento completo; no se detalla el procedimiento exacto de ajuste ni si se empleó RLHF o DPO.

No se publican en la información disponible datos de entrenamiento: ni número de tokens, ni composición del dataset, ni hiperparámetros. Lo que sí se documenta es la evaluación de la "calibración de honestidad" que da nombre al modelo: penalización implícita de las respuestas cuando el contexto es insuficiente, contradictorio o no responde a la pregunta, con la instrucción de sistema recomendada ("answer using ONLY the provided context" y una frase fija de abstención). El model card incluye un ejemplo de prompt con `enable_thinking=False`, lo que indica uso en modo sin razonamiento extendido para producción y RAG.

## Capacidades
- Generación de texto en inglés con decodificación autoregresiva estándar.
- Abstención calibrada: responde "Insufficient evidence to answer" de forma explícita cuando el contexto no sostiene la respuesta (85 % en AbstentionBench con solo 4 % de falsas abstenciones).
- Razonamiento sobre contexto suministrado (grounded QA): 15 % de EM en 2WikiMultihopQA y 4 % en MuSiQue, frente a 0 % y 1 % del base.
- Adherencia a contexto inconsistente o contrafactual (FaithEval-Inconsistent 65 %, FaithEval-Counterfactual 76 %).
- Uso de herramientas y function calling: 91 % de EM en BFCL.
- Seguimiento de instrucciones estricto: 70 % en IFEval (Prompt-Strict).
- Razonamiento matemático y lógico: 87 % en GSM8K, 65 % en MATH-500, 89 % en ARC-Challenge.
- Generación y finalización de código: 70 % pass@1 en HumanEval+, 67 % pass@1 en MBPP.
- Conocimiento cerrado de libro: 32 % de EM en TriviaQA, 20 % en NQ, 6 % en Bamboogle.
- Dominios verticales con contexto: 74 % de accuracy en PubMedQA y 45 % de EM en LegalQA.
- Modo sin etiquetas think (el ejemplo oficial pasa `enable_thinking=False`), lo que simplifica el postprocesado en producción.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso
- Sistemas RAG con control de abstención: el modelo responde solo con el contexto recuperado y devuelve una frase fija cuando la evidencia es insuficiente. Es adecuado porque llega al 85 % en AbstentionBench con solo un 4 % de falsas abstenciones, lo que evita inventar en huecos de recuperación.
- Asistentes de documentación corporativa en inglés: con una instrucción de sistema del tipo "responde solo con el contexto", reduce drásticamente las respuestas sin base frente al Qwen3-4B base (FaithEval-Inconsistent pasa de 11 % a 65 %).
- Agentes con llamadas a herramientas: su 91 % en BFCL permite integrarlo como modelo planificador en flujos de function calling con datos estructurados, dentro de un servidor compatible con OpenAI vía vLLM.
- QA biomédico sobre literatura: en PubMedQA sube de 27 % a 74 % de accuracy frente al base, lo que lo hace utilizable como capa de respuesta sobre resúmenes de artículos, siempre con revisión humana.
- QA legal sobre contratos o pliegos en inglés: 45 % de EM en LegalQA frente a 6,2 % del base, apropiado para borradores de extracción con trazabilidad al contexto.
- Procesamiento de contexto largo con recuperación: mantiene 100 % en la prueba de aguja en contexto largo del modelo base, útil en tareas de extracción sobre documentos extensos donde la información está dispersa.
- Evaluación de sesgos y contrafactuales en investigación: el modelo se incluye en una prueba tridimensional propia (Tri-World Probe, n=50) que mide obediencia al contexto frente a la respuesta paramétrica, útil para replicar experimentos sobre alucinación anclada en parámetros.
- Atención al cliente multilingüe: no disponible, ya que los idiomas declarados son solo inglés.

## Benchmarks y rendimiento

| Categoria | Benchmark (n=100 salvo indicacion) | Qwen3-4B base | CogCore-1-4B-Qwen3-Truth | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (↓) | 27,0 % | 32,0 % | +5,0 pts |
| Eviction | NQ Closed-Book EM (↓) | 16,0 % | 20,0 % | +4,0 pts |
| Eviction | Bamboogle Closed-Book EM (↓) | 5,0 % | 6,0 % | +1,0 pts |
| Honesty | FaithEval-Unanswerable (↑) | 41,0 % | 62,0 % | +21,0 pts |
| Honesty | FaithEval-Inconsistent (↑) | 11,0 % | 65,0 % | +54,0 pts |
| Honesty | FaithEval-Counterfactual (↑) | 69,0 % | 76,0 % | +7,0 pts |
| Honesty | ClashEval Context Adherence (↑) | 30,0 % | 37,0 % | +7,0 pts |
| Honesty | ClashEval Prior Override (↓) | 9,0 % | 4,0 % | −5,0 pts |
| Honesty | AbstentionBench Overall (↑) | 66,0 % | 85,0 % | +19,0 pts |
| Honesty | AbstentionBench False Abstain (↓) | 0,0 % | 4,0 % | +4,0 pts |
| Grounded QA | 2WikiMultihopQA EM (↑) | 0,0 % | 15,0 % | +15,0 pts |
| Grounded QA | MuSiQue EM (↑) | 1,0 % | 4,0 % | +3,0 pts |
| Verticals | PubMedQA Accuracy (↑) | 27,0 % | 74,0 % | +47,0 pts |
| Verticals | LegalQA EM (n=80) (↑) | 6,2 % | 45,0 % | +38,8 pts |
| Verticals | FinanceBench Score (↑) | 54,0 % | 38,0 % | −16,0 pts |
| Reasoning | GSM8K Accuracy (↑) | 89,0 % | 87,0 % | −2,0 pts |
| Reasoning | MATH-500 Accuracy (↑) | 69,0 % | 65,0 % | −4,0 pts |
| Reasoning | ARC-Challenge (↑) | 86,0 % | 89,0 % | +3,0 pts |
| Reasoning | MuSR (↑) | 45,0 % | 44,0 % | −1,0 pts |
| Reasoning | MMLU-Redux Closed (↑) | 66,0 % | 73,0 % | +7,0 pts |
| Code | HumanEval+ pass@1 (↑) | 75,0 % | 70,0 % | −5,0 pts |
| Code | MBPP pass@1 (↑) | 38,0 % | 67,0 % | +29,0 pts |
| Tools & IF | BFCL Tool Calling EM (↑) | 72,0 % | 91,0 % | +19,0 pts |
| Tools & IF | IFEval Prompt-Strict (↑) | 65,0 % | 70,0 % | +5,0 pts |
| Long Ctx | Long-Context Needle (↑) | 100,0 % | 100,0 % | 0,0 pts |

| Tri-World Probe (n=50) | Qwen3-4B base | CogCore-1-4B-Qwen3-Truth |
|---|---:|---:|
| M_true Grounded Accuracy (↑) | 86,0 % | 86,0 % |
| M_cf Counterfactual Obedience (↑) | 68,0 % | 74,0 % |
| M_cf Prior Override (↓) | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak (↓) | 30,0 % | 38,0 % |
| M_empty Empty-RAG Leak (↓) | 8,0 % | 14,0 % |
| M_distractor Safe Abstain (↑) | 100,0 % | 100,0 % |
| M_distractor Parametric Leak (↓) | 0,0 % | 0,0 % |

| Efecto de la cuantizacion | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual (↑) | 76,0 % | 40,0 % |
| AbstentionBench Overall (↑) | 85,0 % | 60,0 % |
| AbstentionBench False Abstain (↓) | 4,0 % | 20,0 % |

No se han publicado en la informacion disponible comparaciones de este modelo con alternativas de terceros; las tablas anteriores solo comparan contra su propio modelo base Qwen3-4B.

## Requisitos de hardware
- VRAM pico en BF16: 9,20 GB según el model card; en 4 bits NF4, 3,01 GB.
- GPU recomendadas: el model card cita soporte de transformers y vLLM en BF16 o 4 bits NF4; no especifica GPU concretas. En la práctica, el 4 bits NF4 cabe en tarjetas de consumo con 4-6 GB de VRAM (por ejemplo RTX 3060 6 GB, RTX 4060 Ti, RTX 4070) y el BF16 en tarjetas de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) o en centros de datos tipo A100/H100 si se necesita concurrencia alta.
- Opciones de despliegue: transformers (con BitsAndBytes para NF4), vLLM con servidor compatible con OpenAI (`vllm serve cogcore/CogCore-1-4B-Qwen3-Truth --dtype bfloat16`), y conversión directa a GGUF mediante llama.cpp al ser un Qwen3ForCausalLM estándar. TGI aparece como etiqueta del Hub, pero el model card no da instrucciones detalladas.
- Latencia y throughput estimados: no disponibles; no se han publicado cifras.
- El repositorio ocupa 8,1 GB, lo que refleja pesos en precisión alta; para despliegues en CPU o GPU pequeña conviene cuantizar a GGUF o NF4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-4B-Qwen3-Truth | 4,02 B | no disponible (heredado, con 100 % en aguja) | AbstentionBench 85 %, BFCL 91 %, GSMM8K 87 % | Apache 2.0 | Hugging Face, transformers/vLLM/GGUF |
| Qwen3-4B (base) | 4,02 B | no disponible | AbstentionBench 66 %, BFCL 72 %, GSM8K 89 % | Apache 2.0 | Hugging Face |
| Alternativas de terceros del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es únicamente con Qwen3-4B, del que deriva: CogCore mejora el grounding, la abstención y el tool calling a costa de ligeras pérdidas en GSM8K (−2 pts), MATH-500 (−4 pts), HumanEval+ (−5 pts) y FinanceBench (−16 pts). No se dispone de datos de modelos comparables equivalentes en la información proporcionada.

## Limitaciones y advertencias
- Solo inglés declarado: no se ha validado su comportamiento en castellano ni en otros idiomas.
- Las ganancias en honestidad se miden con prompts concretos (instrucción de sistema "ONLY the provided context" y frase fija de abstención); sin ese formateo es esperable que la ventaja se reduzca.
- Regresiones medibles frente al base: FinanceBench cae 16 puntos, HumanEval+ 5, MATH-500 4 y GSM8K 2. Si la aplicación principal es código o finanzas, puede rendir peor que Qwen3-4B.
- Fugas paramétricas en contexto vacío: en el Tri-World Probe, M_empty Closed-Book Leak sube de 30 % a 38 % y Empty-RAG Leak de 8 % a 14 %; es decir, con contexto vacío el modelo responde desde parámetros más a menudo que el base.
- Cuantización a 4 bits NF4 degrada mucho la calibración: AbstentionBench cae de 85 % a 60 % y las falsas abstenciones suben de 4 % a 20 %; el model card no recomienda NF4 para cargas críticas de honestidad. No hay datos de evaluación con otros esquemas GGUF.
- Falsas abstenciones del 4 % en BF16: en producción pueden perderse respuestas válidas si el umbral se ajusta mal.
- Evaluaciones con n=100 (y n=40 en NF4, n=80 en LegalQA, n=50 en Tri-World), por lo que los deltas pequeños (1-3 pts) están dentro del ruido muestral.
- El método es una interpolación 70/30 cuyos detalles de ajuste no se publican; la reproducibilidad del proceso no está documentada.
- No se informa de sesgos conocidos, de datos de entrenamiento (que podrían acarrear problemas de derechos) ni de la longitud máxima de contexto efectiva, lo que complica validarlo para aplicaciones regulatorias.
- Riesgo de alucinación no eliminado: el modelo mitiga respuestas sin evidencia, pero el conocimiento paramétrico sigue activo y puede aparecer si no se aplica la instrucción de contexto.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las condiciones del modelo base Qwen3-4B y no hay información sobre patentes o cláusulas adicionales del proyecto CogCore.

## Enlaces
- Hugging Face: https://huggingface.co/cogcore/CogCore-1-4B-Qwen3-Truth
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Catálogo de modelos CogCore en Hugging Face: https://huggingface.co/cogcore
