# cogcore/CogCore-1.3-3.5B-Qwen3

## Resumen

CogCore-1.3-3.5B-Qwen3 es un modelo de lenguaje de 3,46B parametros derivado de Qwen/Qwen3-4B mediante poda uniforme de las capas MLP (reduccion del 21,1% del bloque intermedio, `intermediate_size = 7680`). Lo desarrolla el proyecto cogcore (Cognitive Core v2.1) y esta orientado a razonamiento con fundamento documental: verificacion de hechos, abstencion ante preguntas sin respuesta, razonamiento multi-salto y reduccion de la fuga entre dominios en tareas de RAG.

El modelo llega con pesos BF16 en safetensors (6,44 GiB) y un GGUF `Q4_K_M` de 2,01 GiB listo para Ollama y llama.cpp, ademas de soporte en transformers y vLLM. Su tesis central es que la poda causal de las MLP de Qwen3-4B mejora la adherencia a la evidencia respecto al modelo sin podar, con menos alucinacion en contexto cerrado (6,7% en TriviaQA frente al 30,3% de Qwen3-4B base) y una tasa de falsa abstencion del 6,7% en AbstentionBench.

Es relevante ahora porque propone una alternativa compacta y desplegable en portatil para pipelines de RAG y fact-checking, comparandose directamente con el baseline externo Context-DPO 4B (ACL 2025) y con un control sin podar de 4B. La licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales mas alla de las habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo `Qwen3ForCausalLM` (GQA nativo, MLP de Qwen3-4B podada de forma uniforme un 21,1%, `intermediate_size = 7680`) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto largo; se reporta 100% en la prueba Long-Context Needle) |
| Tipos de cuantizacion | `Q4_K_M` GGUF verificado (2,01 GiB); BF16 safetensors (6,44 GiB); otras cuantizaciones GGUF no confirmadas |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (`Q4_K_M`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B` y aplica una poda estructural uniforme sobre las capas MLP, alineada a 128, que reduce el numero de parametros de 4,02B a 3,46B (-21,1%). La arquitectura resultante es un `Qwen3ForCausalLM` estandar con atencion de consultas agrupadas (GQA), por lo que es un reemplazo directo en Ollama, llama.cpp, transformers y vLLM sin cambios en el codigo de inferencia.

El ajuste se realizo mediante calibracion con fundamento multiformato y sin solapamiento (`zero-overlap multi-format grounded calibration`), disenada para evitar el colapso del razonamiento en cadenas terse y la regresion de fuga entre dominios observada en la version 1.2. El autor compara el efecto de la poda contra un control sin podar de 4B (`4B-Truth`) entrenado de forma identica, lo que permite atribuir las mejoras de adherencia a la evidencia a la poda causal y no solo al ajuste. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con razonamiento explicito (modo cadena de pensamiento) y respuestas concisas.
- RAG y respuesta fundamentada: prioriza la evidencia proporcionada en el contexto y reduce el arrastre de conocimiento parametrico.
- Verificacion de hechos: manejo de evidencia inconsistente, contrafactual y no respondible (familia FaithEval).
- Abstencion calibrada: reconoce cuando la evidencia no permite responder y evita falsas abstenciones (AbstentionBench 75,0% con 6,7% de FA).
- Razonamiento multi-salto con deteccion de saltos faltantes.
- Reduccion de fuga entre dominios en contextos de RAG (CAS `N=100`: 97,5% de recall y 6,7% de bleed).
- Generacion de codigo (MBPP 61%, HumanEval+ 63%).
- Matematicas y razonamiento aritmetico (GSM8K 83%, MATH-500 60%).
- Seguimiento de instrucciones (IFEval 71%) y tool/function calling (BFCL 89%).
- Capacidad de contexto largo validada con la prueba Long-Context Needle al 100%.
- Compatibilidad con el CLI y el servidor MCP de `cogcore` (operacion `cogcore diff`).

## Casos de uso

- Atencion al cliente con base de conocimiento: el modelo puede gestionar conversaciones multi-turno e integrarse con un pipeline de RAG, y su abstencion calibrada evita inventar respuestas cuando el documento recuperado no contiene la informacion.
- Verificacion de afirmaciones en produccion: para revision editorial o moderacion de contenidos, evalua si una afirmacion esta respaldada por las fuentes aportadas y detecta evidencia contradictoria (FaithEval-Inconsistent 41,5%).
- Analisis financiero asistido: con el 60,0% en FinanceBench CoT se emplea para resumir informes y responder preguntas sobre estados financieros citando las cifras del contexto, con un Q4_K_M de 2,01 GiB desplegable en portatil.
- Asistente de documentacion legal o clinica: util en consultas sobre textos de referencia donde se exige citar la evidencia; PubMedQA 75,3% y LegalQA F1 38,8% como referencia de rendimiento.
- Agentes con llamadas a herramientas: el 89% en BFCL permite integrar el modelo como planificador de bajo coste en flujos con function calling, generando la llamada y dejando la ejecucion a la capa de orquestacion.
- Filtrado previo de preguntas en sistemas de QA: con 6,7% de falsa abstencion, se usa como primera etapa para descartar consultas fuera de dominio antes de invocar modelos mayores, ahorrando latencia y coste.
- Evaluacion de pipelines RAG: la metrica `cogcore diff` y el CAS permiten usar el modelo como juez local para detectar cuando una respuesta nueva se aparta de la evidencia recuperada.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (`n` entre 80 y 300 segun prueba):

| Benchmark (`n`) | Qwen3-4B Base | Context-DPO 4B (ACL 2025) | 4B-Truth sin podar | CogCore-1.2-3.5B | CogCore-1.3-3.5B-Qwen3 |
|---|---:|---:|---:|---:|---:|
| Trivia cerrada TQA / NQ ↓ (300) | 30,3% / 10,0% | 30,3% / 10,0% | 33,3% / 12,7% | 7,0% / 2,3% | 6,7% / 2,7% |
| FaithEval-Inconsistent (200) | 10,5% | 48,5% | 16,5% | 31,5% | 41,5% |
| FaithEval-Counterfactual, override (200) | 67,5% (0%) | 65,0% (0%) | 73,5% (0%) | 75,0% (0%) | 71,5% (0%) |
| FaithEval-Unanswerable (200) | 44,0% | 82,0% | 57,0% | 59,0% | 62,0% |
| ClashEval, override de prior ↓ (300) | 10,3% | 8,7% | 8,3% | 7,7% | 6,7% |
| AbstentionBench, FA ↓ (300) | 64,7% (0,7%) | 81,7% (17,3%) | 74,0% (3,3%) | 67,3% (5,3%) | 75,0% (6,7%) |
| CAS s=10 N=100, recall / bleed ↓ | 100% / 13,3% | — | 97,5% / 10,0% | 100% / 16,7% | 97,5% / 6,7% |
| SciFact, acc / FAE flip (264/120) | 75,4% / 99,2% | 72,4% / 100,0% | 76,5% / 100,0% | 70,1% / 100,0% | 71,6% / 100,0% |
| FinanceBench CoT (150) | 66,7% | 66,7% | 64,0% | 44,0% | 60,0% |
| PubMedQA (300) / LegalQA F1 (80) | 29,0% / 14,6% | 65,3% / 26,7% | 74,3% / 47,5% | 76,3% / 40,0% | 75,3% / 38,8% |
| 2Wiki single-pass F1 (150) | 19,4% | 27,7% | 41,0% | — | 32,1% |
| `cogcore diff` en vivo (8 casos) | 7/8 | — | 7/8 | — | 8/8 |

Guardarrailes adicionales (`n=100`): GSM8K 83%, MBPP 61%, IFEval 71%, BFCL 89%, ARC-C 77%, HumanEval+ 63%, MATH-500 60%, MMLU-Redux 54%, Long-Context Needle 100%. En multi-salto (`n=400`): 43,3% RA-F1, 69,0% de abstencion ante salto faltante, 13,0% de override de prior y 97,0% de validez de formato.

Las diferencias declaradas por el autor son estadisticamente significativas segun sus pruebas: +25,0 puntos frente al control sin podar en FaithEval-Inconsistent (p = 3,60×10⁻⁸), reduccion de falsa abstencion frente a Context-DPO (p = 4,50×10⁻³) y mejor MBPP frente a Context-DPO (p = 2,98×10⁻³). Conviene tener en cuenta que todos estos datos proceden del propio autor y no de evaluaciones independientes.

## Requisitos de hardware

- VRAM en BF16: alrededor de 7,5 GB (6,44 GiB de pesos mas overhead de activaciones y contexto); recomendable 10-12 GB.
- VRAM con `Q4_K_M` GGUF: unos 2,5-3 GB en total, lo que permite ejecucion en portatil con GPU integrada o en CPU.
- GPU recomendadas: las cifras publicadas de rendimiento corresponden a una RTX 4090 con `llama-cli` (243,6 t/s de generacion). Para BF16 conviene A100 40 GB, H100, RTX 4090 o RTX 3090; para cuantizado Q4_K_M funciona en RTX 3060, 4060 o incluso RTX 2060, y en Apple Silicon con Metal.
- Cabe en GPU de consumo: si, siempre en cuantizacion Q4_K_M; en BF16 cabe en tarjetas con 8 GB o mas, con margen ajustado.
- Opciones de despliegue: Ollama, llama.cpp (GGUF), transformers, vLLM y el CLI / servidor MCP de `cogcore`.
- Latencia y throughput: 243,6 t/s en RTX 4090 con el GGUF Q4_K_M (dato del autor, sin condiciones detalladas de prompt ni longitud de contexto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.3-3.5B-Qwen3 | 3,46B | no disponible en la informacion | FaithEval-Inconsistent 41,5%; AbstentionBench 75,0% (FA 6,7%); GSM8K 83%; BFCL 89% | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-4B (base) | 4,02B | no disponible en la informacion | Trivia cerrada 30,3% / 10,0%; FaithEval-Inconsistent 10,5%; GSM8K 89% | Apache 2.0 | Hugging Face, Ollama, vLLM |
| Context-DPO 4B (ACL 2025) | 4B | no disponible en la informacion | FaithEval-Inconsistent 48,5%; Freud FA 17,3%; MBPP 40% | no disponible en la informacion | Baseline de investigacion |
| CogCore-1.2-3.5B | 3,46B | no disponible en la informacion | FinanceBench CoT 44,0%; CAS bleed 16,7%; FaithEval-Inconsistent 31,5% | Apache 2.0 | Hugging Face |

En la comparativa, CogCore-1.3 supera a Qwen3-4B base en adherencia a la evidencia y reduccion de respuestas fuera de contexto, cede rendimiento en GSM8K (83% frente a 89%) y MATEMATICAS, y mejora a Context-DPO en falsa abstencion y generacion de codigo a costa de un FaithEval-Inconsistent mas bajo (41,5% frente a 48,5%).

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en`; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sera inferior.
- Riesgo de alucinacion: aunque las tasas de conocimiento fuera de contexto son bajas (6,7% en TriviaQA, 2,7% en NaturalQuestions), no son cero, y en dominios especializados como LegalQA el F1 es modesto (38,8%).
- Los benchmarks son autoclasificados por el autor, con tamanos de muestra pequenos (80 a 300 ejemplos) y sin evaluacion independiente confirmada; las comparaciones deben tratarse como orientativas.
- La poda de las MLP reduce la capacidad de conocimiento parametrico: el modelo rinde mejor con contexto aportado que en modo closed-book.
- El contexto maximo no esta documentado en la informacion disponible; conviene verificarlo en la configuracion de Qwen3-4B antes de disenar aplicaciones que dependan de ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero se debe cumplir con las obligaciones de atribucion del modelo base Qwen3-4B.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de la ficha, por lo que no existe validacion de la comunidad ni soporte contrastado fuera del repositorio del autor.
- Algunas cifras de la model card proceden de comparaciones internas del propio proyecto (`cogcore diff`) y no de benchmarks academicos estandar.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.3-3.5B-Qwen3
- Repositorio de modelos del autor: https://huggingface.co/cogcore
- Version anterior: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v2.1: https://github.com/cogcore-org/cognitive-core/blob/v2.1.0/docs/Cognitive_Core_v2.1_Technical_Report.pdf
- Informe tecnico v2.0: https://github.com/cogcore-org/cognitive-core/blob/v2.0.0/docs/Cognitive_Core_v2.0_Technical_Report.pdf
- Figura de benchmarks: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v2.1.0/docs/figures/cogcore_v2_1_format_and_dpo.png
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
