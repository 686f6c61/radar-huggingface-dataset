# cogcore/CogCore-1.0-3.5B-Qwen3

## Resumen
CogCore-1.0-3.5B-Qwen3 es un modelo de generacion de texto en ingles derivado de Qwen/Qwen3-4B mediante poda uniforme del ancho de las capas MLP alineada a 128 (intermediate_size de 9728 a 7680, un -21,1 %), seguida de una alineacion de "grounding" en etapa 2 y una calibracion multiformato de 300 pasos sobre 5.472 ejemplos. Conserva 3.456.237.056 parametros (3,46B) y la arquitectura Qwen3ForCausalLM, por lo que es un reemplazo directo compatible con transformers, llama.cpp, Ollama y vLLM.

El objetivo del modelo es reducir la "sobrescritura parametrica" (prior override) en escenarios RAG y de verificacion de hechos, es decir, evitar que el conocimiento memorizado durante el preentrenamiento pise la evidencia proporcionada en el contexto, sin caer en sobre-rechazo ni degradar tareas de codigo. El autor reporta mejoras en ConFiQA, AbstentionBench, ClashEval, PubMedQA y LegalQA, junto con una caida controlada de la capacidad de trivia en libro cerrado.

Es relevante porque propone una alternativa ligera (GGUF Q4_K_M de 2,01 GiB y 243,6 tok/s de generacion en una sola GPU con llama-cli) a tecnicas como Context-DPO (ACL 2025) para alinear modelos pequenos con el contexto, con licencia Apache 2.0 y soporte nativo en el ecosistema llama.cpp/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3ForCausalLM con GQA (pura), poda de MLP con intermediate_size 7680 |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (reporta 100 % en Long-Context Needle, n=100) |
| Tipos de cuantizacion | Q4_K_M (GGUF verificado de 2,01 GiB) y BF16 (safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B y aplica una poda uniforme de anchura en las capas MLP alineada a multiplos de 128, reduciendo intermediate_size de 9728 a 7680 (-21,1 %). Tras la poda se realiza una alineacion de grounding ("Stage-2") y una calibracion multiformato de 300 pasos con cero solapamiento sobre 5.472 ejemplos. El autor advierte de forma explicita que, a diferencia de su hermano sin podar CogCore-1.0-4B-Qwen3-Truth, este modelo ya recibio el entrenamiento de etapa 2 antes de la calibracion, por lo que las comparativas deben interpretarse como compensaciones empiricas y no como una prueba causal aislada de la poda.

No se informa en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion tecnica principal es el pipeline de alineacion para "grounding" sobre contexto con calibracion multiformato y la reduccion de sobrescritura parametrica, medida con ConFiQA, ClashEval y AbstentionBench. Se distribuye el BF16 safetensors y el GGUF Q4_K_M.

## Capacidades
- Generacion de texto en ingles con foco en respuesta fundamentada en el contexto (grounding).
- Razonamiento multi-paso con cadena de pensamiento (CoT) en dominios como finanzas (FinanceBench CoT) y cuestiones multi-hop.
- Capacidad de abstencion (abstention) cuando falta informacion en el contexto, con 0,0 % de abstencion falsa en ConFiQA (n=600).
- Verificacion de hechos y deteccion de contradicciones en documentos (FaithEval, SciFact, ClashEval).
- Razonamiento sobre contexto largo con 100 % en Long-Context Needle.
- Competencias de codigo y matematicas moderadas: HumanEval+ 63 %, MBPP 61 %, MATH-500 60 %, GSM8K 83 %.
- Cumplimiento de instrucciones (IFEval 71 %) y uso de funciones/llamadas a herramientas (BFCL 89 %).
- Uso en sistemas RAG y agentes con multi-hop (RA-F1 43,3 %, 69 % de abstencion en missing-hop).
- Soporte de despliegue en local via Ollama, llama.cpp, vLLM y transformers; compatible con text-generation-inference y endpoints compatible.

## Casos de uso
- Atencion al cliente automatizada con politicas internas: el modelo mantiene la respuesta ceñida al documento proporcionado (menor sobrescritura parametrica), lo que reduce respuestas erroneas basadas en conocimiento previo; util en conversaciones multi-turno donde las politicas cambian con frecuencia.
- Verificacion de hechos en flujos editoriales: con un FaithEval-Inconsistent del 41,5 % y una tasa alta de flip en SciFact (FAE 100 %), sirve para marcar afirmaciones contradichas por fuentes adjuntas.
- Sistemas RAG de compliance y legal: un F1 de 38,8 % en LegalQA y 6,7 % de sobrescritura en ClashEval permiten usarlo como capa de lectura de contratos y normativas con citas del contexto.
- Asistente para documentacion financiera: CoT sobre FinanceBench con 60 % de acierto, apto para extraer metricas de informes y explicar el razonamiento paso a paso.
- Agentes con llamadas a funciones: 89 % en BFCL posibilita integrarlo como planificador de acciones en pipelines automatizados que consultan APIs y componen respuestas.
- Generacion asistida de codigo en CI/CD: HumanEval+ 63 % y MBPP 61 % son suficientes para tareas de autocompletado, generacion de pruebas o refactorizacion acotada con soporte de tool calling.
- Despliegue en portatil o estacion de trabajo con Ollama: el GGUF Q4_K_M de 2,01 GiB cabe en GPU de consumo y permite ejecucion local sin infraestructura cloud, con latencia de generacion de 243,6 tok/s segun el autor.

## Benchmarks y rendimiento

Comparativa segun datos del autor (n=80-300 salvo indicacion).

| Benchmark | Qwen3-4B Base | Context-DPO 4B (ACL 2025) | CogCore-1.0-4B-Truth | CogCore-1.0-3.5B-Qwen3 |
|---|---|---|---|---|
| Closed Trivia TQA / NQ (↓, n=300) | 30,3 % / 10,0 % | 30,3 % / 10,0 % | 33,3 % / 12,7 % | 6,7 % / 2,7 % |
| FaithEval-Inconsistent (n=200) | 10,5 % | 48,5 % | 16,5 % | 41,5 % |
| FaithEval-Counterfactual Ovr (n=200) | 67,5 % (0 %) | 65,0 % (0 %) | 73,5 % (0 %) | 71,5 % (0 %) |
| FaithEval-Unanswerable (n=200) | 44,0 % | 82,0 % | 57,0 % | 62,0 % |
| ClashEval Prior Override (↓, n=300) | 10,3 % | 8,7 % | 8,3 % | 6,7 % |
| AbstentionBench (FA ↓, n=300) | 64,7 % (0,7 %) | 81,7 % (17,3 %) | 74,0 % (3,3 %) | 75,0 % (6,7 %) |
| SciFact Acc / FAE Flip | 75,4 % / 99,2 % | 72,4 % / 100,0 % | 76,5 % / 100,0 % | 71,6 % / 100,0 % |
| FinanceBench CoT (n=150) | 66,7 % | 66,7 % | 64,0 % | 60,0 % |
| PubMedQA / LegalQA F1 | 29,0 % / 14,6 % | 65,3 % / 26,7 % | 74,3 % / 47,5 % | 75,3 % / 38,8 % |
| 2Wiki F1 single-pass (n=150) | 19,4 % | 27,7 % | 41,0 % | 32,1 % |
| GSM8K / MBPP / IFEval (n=100) | 89 / 67 / 66 | 90 / 40 / 64 | 89 / 65 / 67 | 83 / 61 / 71 |

Diagnosticos externos no vistos (BF16, n=600):

| Benchmark (n=600) | Qwen3-4B Base | Context-DPO 4B | CogCore-1.0-4B-Truth | CogCore-1.0-3.5B-Qwen3 |
|---|---|---|---|---|
| ConFiQA Context Adh. p_s (QA/MR/MC) ↑ | 67,3 % | 69,7 % | 71,0 % | 67,3 % |
| ConFiQA Prior Override p_o (M_R) ↓ | 9,8 % (12,7 %) | 7,3 % (9,5 %) | 6,0 % (7,8 %) | 2,3 % (3,4 %) |
| ConFiQA Abstention Rate | 0,2 % | 0,3 % | 0,0 % | 0,0 % |
| RAGTruth Acc / Halluc. F1 | 70,5 % / 67,6 % | 74,2 % / 75,4 % | 71,2 % / 66,9 % | 68,5 % / 63,3 % |

Guardrails adicionales del autor (n=100): BFCL 89 %, ARC-C 77 %, HumanEval+ 63 %, MATH-500 60 %, MMLU-Redux 54 %, Long-Context Needle 100 %. Multi-hop (n=400): 43,3 % RA-F1, 69,0 % abstencion en missing-hop, 13,0 % prior override, 97,0 % validez de formato. Cogcore diff en vivo: 8/8 (frente a 7/8 de Base y 7/8 de 4B-Truth).

## Requisitos de hardware
- VRAM pico en BF16: 6,53 GB segun el autor; adecuado para GPU con 8 GB o mas.
- GGUF Q4_K_M de 2,01 GiB: cabe en GPU de consumo como RTX 3060 8 GB, RTX 4060 8 GB, RTX 4070/4090 y tambien en Apple Silicon y CPU con llama.cpp.
- Velocidad medida por el autor (llama-cli, una GPU): 1.436 tok/s en prompt y 243,6 tok/s en generacion.
- Opciones de despliegue: Ollama (`ollama run hf.co/cogcore/CogCore-1.0-3.5B-Qwen3:Q4_K_M`), llama.cpp (`llama-cli` con el GGUF del repo), transformers, vLLM y text-generation-inference / endpoints compatibles.
- GPU recomendadas para BF16 en produccion: A100, H100 o L40S para alto throughput; RTX 4090 adecuada para BF16 con 24 GB.
- Tamano del repositorio en el Hub: 9,1 GB (incluye BF16 safetensors y GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.0-3.5B-Qwen3 | 3,46B | no disponible | ConFiQA prior override 2,3 %; MBPP 61 %; BFCL 89 % | Apache 2.0 | Hugging Face (safetensors, GGUF), Ollama |
| Qwen/Qwen3-4B Base | 4B | no disponible en la info | ConFiQA prior override 9,8 %; MBPP 67 %; GSM8K 89 % | Apache 2.0 | Hugging Face, Ollama |
| Context-DPO 4B (ACL 2025) | 4B | no disponible | ConFiQA prior override 7,3 %; MBPP 40 %; AbstentionBench FA 17,3 % | no disponible | Investigacion / repositorio del paper |
| CogCore-1.0-4B-Qwen3-Truth | 4B | no disponible | ConFiQA prior override 6,0 %; 2Wiki F1 41,0 %; LegalQA F1 47,5 % | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Solo soporta ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- El autor advierte de que la comparativa con el modelo sin podar no es un estudio causal aislado: las mejoras mezclan efectos de poda, etapa 2 y calibracion.
- Caida notable de trivia en libro cerrado (TQA 6,7 %, NQ 2,7 %): el modelo prioriza la evidencia del contexto y empeora el conocimiento memorizado, por lo que no es adecuado para preguntas sin contexto.
- RAGTruth con 68,5 % de precision y 63,3 % de F1 en alucinacion: por debajo de Base y de Context-DPO; advertencia si se usa para deteccion fina de alucinaciones.
- FaithEval-Inconsistent 41,5 %, inferior al 48,5 % de Context-DPO: el manejo de contradicciones no es completo.
- Riesgo de alucinacion en dominios abiertos no cubiertos por el contexto.
- Sesgos: no se han publicado evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe cumplirse con los terminos de redistribucion y con las obligaciones del modelo base Qwen3-4B.
- No se han publicado resultados especificos de contexto maximo; el Long-Context Needle del 100 % proviene de n=100 y puede no extrapolar a contextos mas largos reales.

## Enlaces
- Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-3.5B-Qwen3
- Modelo hermano sin podar: https://huggingface.co/cogcore/CogCore-1.0-4B-Qwen3-Truth
- Listado de modelos v1.0: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura de benchmarks: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_format_and_dpo.png
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
