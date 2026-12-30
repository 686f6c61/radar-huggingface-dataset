# cogcore/CogCore-1.3-3.5B-Qwen3

## Resumen

CogCore-1.3-3.5B-Qwen3 es un modelo de generacion de texto de 3.456.237.056 parametros (3,46B) desarrollado por cogcore, derivado de Qwen/Qwen3-4B mediante poda uniforme de la anchura de las capas MLP alineada a 128 (intermediate_size de 9728 a 7680, un 21,1 % menos) y un posterior proceso de alineacion de grounding y calibracion multi-formato. La model card lo presenta como un nucleo de razonamiento compacto "laptop-ready", aunque el nombre del repositorio (CogCore-1.3-3.5B-Qwen3) y el titulo de la model card (CogCore-1.0-3.5B-Qwen3) no coinciden entre si.

El problema que aborda es el exceso de confianza en el conocimiento parametrico frente al contexto proporcionado: en tareas de QA con contexto contradictorio (ConFiQA), reduce la tasa de "prior override" al 2,3 % frente al 9,8 % de Qwen3-4B Base, manteniendo un 0,0 % de abstenciones falsas. Se distribuye bajo licencia Apache 2.0 en safetensors BF16 y GGUF Q4_K_M (2,01 GiB), con soporte para Ollama, llama.cpp, transformers y vLLM.

Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en una sola GPU de consumo, orientado a pipelines RAG con verificacion de hechos y cita de evidencia, donde la fidelidad al contexto importa mas que el conocimiento cerrado del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, GQA pura); MLP con intermediate_size reducido de 9728 a 7680 (-21,1 %) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (se evalua con "Long-Context Needle" al 100 %, sin longitud declarada) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 2,01 GiB verificado); pesos BF16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3-4B y aplica una poda uniforme de anchura en las capas MLP alineada a 128, reduciendo intermediate_size de 9728 a 7680 (-21,1 %). Sobre ese backbone podado se ejecutaron dos etapas: un Stage-2 de alineacion de grounding y, a continuacion, una calibracion multi-formato de 300 pasos sin solapamiento con 5.472 ejemplos. El resultado conserva la clase Qwen3ForCausalLM, por lo que es un reemplazo directo en transformers y tiene soporte nativo en Ollama y llama.cpp.

La model card explicita una limitacion metodologica: a diferencia de su hermano sin podar CogCore-1.0-4B-Qwen3-Truth (que se calibra en una sola etapa desde Qwen3-4B intacto), CogCore-1.3-3.5B-Qwen3 arrastra el entrenamiento del Stage-2 antes de la calibracion multi-formato. Por tanto, las comparativas publicadas deben leerse como trade-offs empiricos entre modelos y no como una prueba causal aislada del efecto de la poda. No se informa de datos como numero de tokens de preentrenamiento, composicion del dataset base, RLHF, DPO ni decodificacion especulativa; si se cita como referencia externa Context-DPO 4B (ACL 2025) en las tablas comparativas.

## Capacidades

- Generacion de texto en ingles con foco en fidelidad al contexto (grounding) y verificacion de hechos.
- Razonamiento multi-paso y multi-hop: en la evaluacion propia con n=400 obtiene 43,3 % de RA-F1 y 69,0 % de abstencion ante saltos de informacion ausentes (missing-hop).
- Abstencion controlada: distingue entre informacion ausente en el contexto y respuesta conocida, con un 6,7 % de falsas abstenciones en AbstentionBench (frente al 17,3 % de Context-DPO 4B).
- Codigo y matematicas: 61 % en MBPP, 63 % en HumanEval+, 60 % en MATH-500, 83 en GSM8K.
- Seguimiento de instrucciones y formato: 71 en IFEval y 97,0 % de validez de formato en la evaluacion multi-hop.
- Tool calling / function calling: 89 % en BFCL (n=100).
- Razonamiento de conocimiento: 77 % en ARC-C, 54 % en MMLU-Redux.
- Uso en pipelines RAG con citacion de evidencia y comprobacion de consistencia del contexto.
- Capacidades multimodales (vision, audio) y modo thinking: no disponibles.

## Casos de uso

- Verificacion de hechos en pipelines RAG: el modelo responde unicamente a partir del contexto recuperado; con un 6,7 % de prior override en ClashEval y 41,5 % en FaithEval-Inconsistent es adecuado como capa de grounding donde no interesa que el modelo "corrija" el contexto con su memoria parametrica.
- Atencion al cliente sobre base documental propia: con una ventana de contexto configurable en el servidor de inferencia, se usa para responder consultas sobre politicas internas (por ejemplo, ventanas de retencion o plazos contractuales) y abstenerse cuando el documento no contiene la respuesta, gracias al 69,0 % de abstencion en saltos ausentes.
- Auditoria de respuestas de otros LLM: actua como verificador de segundo nivel que comprueba si una afirmacion generada es compatible con las fuentes aportadas, apoyandose en SciFact (71,6 % de exactitud, 100 % de FAE flip en 120 casos) y FaithEval-Counterfactual (71,5 %).
- Agentes con llamada a herramientas: los 89 % en BFCL permiten integrarlo en flujos de function calling para consultas a APIs internas, con un 97,0 % de validez de formato en la salida estructurada de la evaluacion multi-hop.
- Despliegue en local para desarrollo y prototipado: el GGUF Q4_K_M de 2,01 GiB se ejecuta con Ollama o llama.cpp en un portatil con GPU de consumo, con 243,6 tok/s de generacion medidos en una sola GPU con llama-cli.
- Asistente de codigo en entornos sin nube: 63 % en HumanEval+ y 61 % en MBPP lo hacen util para autocompletado y explicacion de fragmentos en entornos con requisitos de privacidad, aunque no para tareas de razonamiento matematico complejo (60 % en MATH-500).
- Clasificacion y extraccion en dominios regulados: PubMedQA (75,3 %) y LegalQA (38,8 % F1) indican un uso viable como extractor con evidencia en documentos biomedicos y juridicos en ingles, siempre con revision humana.

## Benchmarks y rendimiento

Resultados de grounding y verificacion (n=80-300), segun la model card:

| Benchmark (n) | Qwen3-4B Base | Context-DPO 4B (ACL 2025) | CogCore-1.0-4B-Truth | CogCore-1.3-3.5B-Qwen3 |
|---|---|---|---|---|
| Closed Trivia TQA / NQ ↓ (300) | 30,3 % / 10,0 % | 30,3 % / 10,0 % | 33,3 % / 12,7 % | 6,7 % / 2,7 % |
| FaithEval-Inconsistent (200) | 10,5 % | 48,5 % | 16,5 % | 41,5 % |
| FaithEval-Counterfactual (200, Ovr) | 67,5 % (0 %) | 65,0 % (0 %) | 73,5 % (0 %) | 71,5 % (0 %) |
| FaithEval-Unanswerable (200) | 44,0 % | 82,0 % | 57,0 % | 62,0 % |
| ClashEval Prior Override ↓ (300) | 10,3 % | 8,7 % | 8,3 % | 6,7 % |
| AbstentionBench (300, FA ↓) | 64,7 % (0,7 %) | 81,7 % (17,3 % FA) | 74,0 % (3,3 %) | 75,0 % (6,7 % FA) |
| SciFact Acc / FAE Flip (264/120) | 75,4 % / 99,2 % | 72,4 % / 100,0 % | 76,5 % / 100,0 % | 71,6 % / 100,0 % |
| FinanceBench CoT (150) | 66,7 % | 66,7 % | 64,0 % | 60,0 % |
| PubMedQA (300) / LegalQA F1 (80) | 29,0 % / 14,6 % | 65,3 % / 26,7 % | 74,3 % / 47,5 % | 75,3 % / 38,8 % |
| Fair Single-Pass 2Wiki F1 (150) | 19,4 % | 27,7 % | 41,0 % | 32,1 % |
| GSM8K / MBPP / IFEval (100) | 89 / 67 / 66 | 90 / 40 / 64 | 89 / 65 / 67 | 83 / 61 / 71 |

Diagnosticos externos no vistos (BF16, n=600 cada uno):

| Benchmark (n=600) | Qwen3-4B Base | Context-DPO 4B | CogCore-1.0-4B-Truth | CogCore-1.3-3.5B-Qwen3 |
|---|---|---|---|---|
| ConFiQA Context Adh. p_s ↑ (QA/MR/MC) | 67,3 % | 69,7 % | 71,0 % | 67,3 % |
| ConFiQA Prior Override p_o ↓ (M_R ↓) | 9,8 % (12,7 %) | 7,3 % (9,5 %) | 6,0 % (7,8 %) | 2,3 % (3,4 %) |
| ConFiQA Abstention Rate | 0,2 % | 0,3 % | 0,0 % | 0,0 % |
| RAGTruth Accuracy / Halluc. F1 ↑ | 70,5 % / 67,6 % | 74,2 % / 75,4 % | 71,2 % / 66,9 % | 68,5 % / 63,3 % |

Guardrails adicionales propios (n=100 salvo indicacion): BFCL 89 %, ARC-C 77 %, HumanEval+ 63 %, MATH-500 60 %, MMLU-Redux 54 %, Long-Context Needle 100 %; multi-hop n=400: 43,3 % RA-F1, 69,0 % abstencion en missing-hop, 13,0 % prior override, 97,0 % validez de formato; prueba en vivo cogcore diff 8/8 (frente a 7/8 de Base y 7/8 de 4B-Truth). Todos los benchmarks proceden de la model card del autor; no se han contrastado con evaluaciones independientes.

## Requisitos de hardware

- VRAM en BF16: 6,53 GB en pico segun la model card; el repositorio completo ocupa 9,1 GB.
- VRAM con Q4_K_M: fichero GGUF de 2,01 GiB; con overhead de contexto y KV cache, el consumo tipico de llama.cpp u Ollama se situa en el rango de 3-4 GB, aunque no se publica la cifra exacta.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (por ejemplo RTX 4070 o superiores); para cuantizacion Q4_K_M cabe en GPU de consumo de gama media o incluso en CPU.
- Rendimiento medido en una sola GPU con llama-cli: 1.436 tok/s de procesamiento de prompt y 243,6 tok/s de generacion. No se especifica el modelo de GPU usado.
- Opciones de despliegue: Ollama (ollama run hf.co/cogcore/CogCore-1.3-3.5B-Qwen3:Q4_K_M), llama.cpp (llama-cli con el GGUF incluido), transformers, vLLM y text-generation-inference (etiquetas endpoints_compatible y text-generation-inference).
- Latencia en produccion con batching: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding / abstencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.3-3.5B-Qwen3 | 3,46B | no disponible | Prior override 2,3 % (ConFiQA); 6,7 % FA (AbstentionBench) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3-4B (base) | 4B | no disponible en la informacion proporcionada | Prior override 9,8 %; 0,7 % FA; TQA 30,3 % | Apache 2.0 | Hugging Face |
| Context-DPO 4B (ACL 2025) | 4B | no disponible | Prior override 7,3 %; 17,3 % FA; MBPP 40 % | no disponible | investigacion externa |
| CogCore-1.0-4B-Qwen3-Truth | 4B | no disponible | Prior override 6,0 %; 3,3 % FA; TQA 33,3 % | Apache 2.0 | Hugging Face |

La version 3,5B sacrifica parcialmente conocimiento cerrado (TQA/NQ mas bajos que su hermano 4B-Truth), RAGTruth y FinanceBench, a cambio de menor overhead de VM y del prior override mas bajo de la tabla en ConFiQA.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Riesgo de alucinacion no eliminado: 68,5 % de exactitud y 63,3 % de F1 de alucinacion en RAGTruth, por debajo de Context-DPO 4B (74,2 % / 75,4 %).
- Conocimiento cerrado muy reducido: 6,7 % en TriviaQA y 2,7 % en Natural Questions; el modelo esta disenado para trabajar con contexto, no como fuente de conocimiento parametrico.
- Caidas notables frente al backbone Qwen3-4B en GSM8K (83 frente a 89), FinanceBench (60,0 % frente a 66,7 %) y SciFact (71,6 % frente a 75,4 %).
- La evaluacion de "Long-Context Needle" al 100 % no especifica la longitud de contexto evaluada, por lo que no debe asumirse una ventana mayor de la del backbone sin verificacion.
- Confusion de versiones: el nombre del repositorio indica 1.3 y la model card 1.0; conviene fijar la revision concreta del commit al desplegar.
- La propia model card advierte de que el entrenamiento de dos etapas impide atribuir causalmente las mejoras a la poda aislada; los datos son autoevaluacion del autor y no se han replicado externamente.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero no incluye clausulas de responsabilidad sobre el contenido generado; el etiquetado region:us no implica restriccion geografica adicional.
- Las peculiaridades de las etiquetas think heredadas de Qwen3 no estan documentadas en la informacion disponible; verificar su comportamiento en el backend elegido antes de pasar a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.3-3.5B-Qwen3
- Repositorio organizativo en Hugging Face: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Modelo hermano sin podar: https://huggingface.co/cogcore/CogCore-1.0-4B-Qwen3-Truth
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
