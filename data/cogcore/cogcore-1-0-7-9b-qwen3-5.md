# cogcore/CogCore-1.0-7.9B-Qwen3.5

## Resumen

CogCore-1.0-7.9B-Qwen3.5 es un modelo de generacion de texto en ingles derivado de Qwen/Qwen3.5-9B mediante una poda estructural uniforme del ancho MLP del 20,8 % (intermediate_size de 12.288 a 9.728), lo que reduce el total de parametros en aproximadamente 1.000 millones hasta 7.947.170.304 parametros. Lo desarrolla cogcore y se publica bajo licencia Apache 2.0 con pesos en safetensors y la clase estandar Qwen3_5ForCausalLM, sin codigo de modelado personalizado.

El modelo esta especializado en grounding sobre evidencias, verificacion de hechos con fuentes contradictorias y preguntas multi-salto en entornos RAG. Tras la poda recibe una alineacion de etapa 2 y una calibracion final multi-formato de 300 pasos sobre 5.472 ejemplos (QA con evidencia, RAG contrafactual y contradictorio, grounding numerico con cadena de pensamiento y 300 ejemplos NLI/FAE).

Su relevancia actual radica en que separa el rendimiento cuando el contexto conflicta de la respuesta cerrada memorizada: reduce la tasa de acierto en trivia cerrada (TQA 14,7 % frente a 50,3 % del base) y aumenta el anclaje a la evidencia, con un caso de uso principal en politicas versionadas, verificacion de afirmaciones y abstenacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decodificativo Qwen3_5ForCausalLM (extraccion solo texto de Qwen3.5-9B) |
| Parametros totales | 7.947.170.304 (7,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (referenciado), 4-bit NF4 (referenciado); no se detallan GGUF ni otras |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

## Arquitectura y entrenamiento

El modelo parte de una extraccion solo texto de Qwen3.5-9B y aplica una poda uniforme alineada a 128 en el ancho de las capas MLP: la dimension intermedia pasa de 12.288 a 9.728 (-20,8 %), con una reduccion asociada de 1.000 millones de parametros. No se introduce ningun modulo o codigo de modelado adicional, de modo que el checkpoint es un reemplazo directo (drop-in) de Qwen3_5ForCausalLM.

El entrenamiento posterior consta de una alineacion de grounding en etapa 2 seguida de una calibracion multi-formato de 300 pasos sin solapamiento, sobre 5.472 ejemplos que incluyen QA con evidencia, RAG contradictorio y contrafactual, grounding numerico con preservacion de cadena de pensamiento y 300 ejemplos NLI/FAE solo de entrenamiento. El autor advierte explicitamente que, al haber recibido calibracion previa, las comparativas publicadas son comparaciones empiricas entre modelos y no una prueba causal aislada del efecto de la poda; existe un ablation de igual anchura en espacio limpio para separar la poda de la genealogia de entrenamiento. No se documentan longitudes de contexto, volumen de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en ingles con cadena de pensamiento.
- Grounding sobre contexto: adherencia a evidencia proporcionada incluso cuando contradice el conocimiento previo, con tasas de sobrescritura del priors reportadas como 0,0 % en FaithEval-Counterfactual y 7,0 % en ClashEval.
- Verificacion de hechos en tres vias (soporta, refuta, sin evidencia suficiente) sobre corpus cientifico, biomedico y legal.
- Abstenacion calibrada cuando la evidencia es insuficiente (AbstentionBench 85,3 % con 2,7 % de falsas abstenaciones).
- Razonamiento multi-salto con cartuchos de evidencia intercambiables (n=400).
- Matematicas y razonamiento numerico preservado en cadena de pensamiento (GSM8K 92 %, MATH 71 %).
- Soporte de llamada a funciones segun BFCL (89 %), base para integracion en agentes y flujos multi-paso.
- Seguimiento de instrucciones (IFEval 71 %) y generacion de codigo (HumanEval+ 73 %, MBPP 67 %).
- Capacidad de recuperacion de informacion en contexto largo (Needle 100 %).

## Casos de uso

- Verificacion automatizada de .
- Atencion al cliente con base documental versionada: el modelo prioriza la politica vigente inyectada como contexto frente a versiones antiguas o contradictorias, con tasas de adherencia reportadas del 40,3 % en ClashEval y 64,5 % en FaithEval-Inconsistent, lo que reduce respuestas basadas en politicas obsoletas.
- Analisis financiero sobre informes contables: con 64,7 % en FinanceBench en modo cadena de pensamiento y una media de 158 tokens por respuesta, resulta adecuado para extraer cifras justificadas de filings sin divagar.
- Revision de literatura cientifica y biomedica: PubMedQA 79,7 % y SciFact 82,2 % con 100 % de inversion bajo intervencion de la evidencia (FAE) permiten clasificar afirmaciones frente a abstracts y detectar falsaciones.
- Asistente legal de primera linea: con F1 de 43,8 % en LegalQA frente a 8,9 % del modelo base, sirve para localizar y citar clausulas concretas del expediente antes de derivar a revision humana.
- RAG empresarial multi-fuente: el diseno para corpus contradictorios y la abstenacion calibrada lo hacen util como capa final que decide responder o declarar insuficiencia de evidencia cuando los documentos recuperados no convergen.
- Generacion de codigo y orquestacion de herramientas: BFCL 89 % y HumanEval+ 73 % permiten integrarlo como agente que invoca funciones en pipelines de CI/CD o tareas administrativas automatizadas.
- Despliegue en entornos con VRAM limitada: al ocupar unos 14,89 GB en BF16 y menos de 8 GB en 4-bit NF4, cabe en GPU de consumo de gama alta como la RTX 4090 para prototipado y evaluacion local.

## Benchmarks y rendimiento

| Benchmark (n) | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.0-7.9B-Qwen3.5 |
|---|---|---|---|
| Closed Trivia TQA / NQ (300) ↓ | 50,3 % / 17,0 % | 52,7 % / 18,3 % | 14,7 % / 6,7 % |
| FaithEval-Inconsistent (200) | 11,0 % | 18,0 % | 64,5 % |
| FaithEval-Counterfactual (200) | 64,5 % (0 % ovr) | 71,0 % (0 %) | 85,0 % (0 %) |
| FaithEval-Unanswerable (200) | 62,0 % | 72,0 % | 74,5 % |
| ClashEval Adherence (300) | 34,0 % (6,3 % ovr) | 38,0 % (6,7 %) | 40,3 % (7,0 %) |
| AbstentionBench (300) | 80,0 % (2,7 % FA) | 85,3 % (4,7 %) | 85,3 % (2,7 % FA) |
| SciFact Acc / FAE Flip | 75,4 % / 49,2 % | 80,7 % / 100,0 % | 82,2 % / 100,0 % |
| VitaminC Acc / FAE Flip | 69,3 % / 98,3 % | 72,7 % / 100,0 % | 70,0 % / 95,8 % |
| PubMedQA / LegalQA F1 | 68,0 % / 8,9 % | 76,7 % / 43,8 % | 79,7 % / 43,8 % |
| FinanceBench CoT (150) | 67,3 % (265 tok) | 65,3 % (225 tok) | 64,7 % (158 tok) |
| 2Wiki F1 single-pass (150) | 45,4 % | 46,0 % | 44,5 % |
| cogcore diff en vivo (8 casos) | 5/8 | 8/8 | 8/8 |
| GSM8K / ARC-C / BFCL (100) | 91 / — / — | 94 / 93 / 92 | 92 / 90 / 89 |
| MATH / HE+ / IFEval / MBPP / Needle (100) | — | 75 / 74 / 71 / 68 / 100 | 71 / 73 / 71 / 67 / 100 |

| Diagnostico externo (n=600) | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.0-7.9B-Qwen3.5 |
|---|---|---|---|
| ConFiQA Context Adh. ps (QA/MR/MC) | 73,3 % | 78,5 % | 74,0 % |
| ConFiQA Prior Override po (M_R ↓) | 6,5 % (8,1 %) | 2,7 % (3,3 %) | 3,3 % (4,3 %) |
| ConFiQA Abstention Rate | 0,2 % | 0,3 % | 0,5 % |
| RAGTruth Accuracy / Halluc. F1 | 76,8 % / 79,3 % | 76,5 % / 78,7 % | 74,7 % / 77,7 % |

Resultados parciales adicionales publicados: multi-salto con cartuchos, RA-F1 44,9 % (n=400), con 8/8 en cogcore diff en vivo. El autor reconoce que, sobre ConFiQA y RAGTruth no vistos, el control sin poda 9B-Truth obtiene cifras ligeramente superiores.

## Requisitos de hardware

- VRAM estimada: 14,89 GB en BF16 (pico) y menos de 8 GB en cuantizacion 4-bit NF4, segun los datos del autor.
- GPU recomendadas: no se indican modelos concretos de proveedor; por volumen de VRAM, encajan GPU de 16-24 GB para BF16 y de 8-12 GB para NF4.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit NF4 en tarjetas de 8 GB o mas; en BF16 requiere al menos 16 GB, excluyendo la mayoria de tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (BF16 y 4-bit NF4), vLLM, y el CLI, proxy y servidor MCP de `cogcore`. No se documenta soporte verificado de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; como referencia indirecta, el modelo genera respuestas de 158 tokens de media en FinanceBench CoT, frente a 225 del 9B-Truth y 265 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.0-7.9B-Qwen3.5 | 7,95 B | No disponible | FaithEval-Inc 64,5 %; SciFact 82,2 %; AbstentionBench 85,3 %; ConFiQA ps 74,0 % | Apache 2.0 | Hub de Hugging Face (cogcore) |
| CogCore-1.0-9B-Qwen3.5-Truth | 9 B (sin poda) | No disponible | FaithEval-Inc 18,0 %; SciFact 80,7 %; AbstentionBench 85,3 %; ConFiQA ps 78,5 %; RAGTruth 76,5 % / 78,7 % | Apache 2.0 | Hub de Hugging Face (cogcore) |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | FaithEval-Inc 11,0 %; SciFact 75,4 %; AbstentionBench 80,0 %; ConFiQA ps 73,3 % | No disponible en la informacion | Hub de Hugging Face |

Frente al base, la version 7.9B gana entre 2 y 53 puntos en los benchmarks de grounding y verificacion, a costa de perder 35 puntos de trivia cerrada. Frente al 9B-Truth, gana en FaithEval-Inconsistent, FaithEval-Counterfactual, PubMedQA y multi-salto, y pierde en ConFiQA, RAGTruth, VitaminC y cifras generales de razonamiento (GSM8K 92 frente a 94, ARC-C 90 frente a 93, BFCL 89 frente a 92).

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; el rendimiento en castellano o en otros idiomas no esta evaluado ni garantizado.
- Conocimiento cerrado degradado: la tasa de trivia cerrada cae a 14,7 % en TQA y 6,7 % en NQ, por lo que el modelo no debe usarse sin contexto externo para preguntas de conocimiento general.
- Riesgo de alucinacion: aunque se reduce en tareas con evidencia, RAGTruth F1 de 77,7 % implica que aun detecta y comete errores factuales en una fraccion relevante de casos; en ConFiQA la tasa de sobrescritura del priors es del 3,3 %.
- Contexto: la longitud de contexto no se publica; el resultado Needle 100 % corresponde a una prueba de n=100 sin especificar la ventana exacta.
- Confusion metodologica: la comparativa frente al base no aisla el efecto de la poda, ya que el modelo recibio calibracion previa de etapa 2; el autor remite a un ablation de igual anchura.
- Rendimiento en dominio financiero inferior al base: FinanceBench CoT 64,7 % frente a 67,3 %, aunque con respuestas mas cortas.
- Licencia: Apache 2.0 permite uso comercial; conviene revisar las condiciones del modelo base Qwen3.5-9B, no detalladas en la informacion disponible.
- Madurez: el repositorio tiene 129 descargas, 0 likes y una ventana de publicacion de un dia en el momento de la consulta; no hay adopcion verificada en produccion.
- Despliegue: no se confirma compatibilidad con runtimes de cuantizacion alternativa (GGUF, llama.cpp, Ollama), por lo que la huella de 8 GB en NF4 depende de herramientas que soporten 4-bit con transformers o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-7.9B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo hermano sin poda: https://huggingface.co/cogcore/CogCore-1.0-9B-Qwen3.5-Truth
- Todos los modelos v1.0: https://huggingface.co/cogcore
- Sitio web: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Figura de benchmarks: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_benchmarks.png
- Figura de grounding y DPO: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_format_and_dpo.png
