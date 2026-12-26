# cogcore/CogCore-1-3B-Llama3.2-Truth

## Resumen
CogCore-1-3B-Llama3.2-Truth es un ajuste fino de Llama-3.2-3B-Instruct desarrollado por cogcore, publicado dentro de la serie CogCore v1.0 "Unpruned Truth Baseline". El modelo mantiene la arquitectura original sin podar (los 3.212.749.824 parametros completos) y se centra en tres ejes: llamada a herramientas (tool calling), comportamiento de honestidad ante contextos insuficientes o contradictorios (abstencion y razonamiento anclado) y conocimiento cerrado retenido. Aplica SFT anclado por divergencia KL (KL-anchored SFT), GRPO equilibrado para veracidad e interpolacion 70/30 sobre los pesos del modelo base.

Su relevancia practica radica en mejoras muy marcadas en tareas de fiabilidad: BFCL de 46,0 % a 89,0 % (+43,0 puntos), FaithEval-Unanswerable de 49,0 % a 75,0 % (+26,0 puntos), FaithEval-Inconsistent de 15,0 % a 57,0 % (+42,0 puntos) y AbstentionBench de 53,0 % a 68,0 % (+15,0 puntos), con un coste moderado en otras areas (HumanEval+ cae de 57,0 % a 47,0 % y MMLU-Redux de 60,0 % a 55,0 %). Es una opcion especifica para pipelines RAG y agentes que necesitan que el modelo cite el contexto o se abstenga en lugar de alucinar.

El contexto maximo nativo de Llama-3.2-3B-Instruct es de 131.072 tokens, segun la documentacion de Meta; la model card de cogcore no indica un cambio en la longitud de contexto, asi que se asume el valor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA pura, sin poda) |
| Parametros totales | 3.212.749.824 (3,21 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada de Llama-3.2-3B-Instruct; no modificada segun la model card) |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes); convertible a GGUF via llama.cpp |
| Idiomas soportados | ingles (en) unicamente |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors; repositorio de 6,4 GB |

Datos adicionales de la model card: ancho MLP completo 8192 (sin poda), pico de VRAM en BF16 de 7,43 GB, pico en 4-bit NF4 de 2,51 GB, soporte de serving con transformers y vLLM (BF16 / 4-bit NF4).

## Arquitectura y entrenamiento
El modelo parte de un Llama-3.2-3B-Instruct sin podar: transformer decoder-only con atencion de consulta agrupada (GQA) y un MLP de ancho completo 8192. No se ha reducido el numero de capas ni el ancho, lo que conserva los 3,21 B de parametros del modelo original. Sobre ese punto de partida se aplican tres tecnicas segun la model card: SFT anclado por divergencia KL (para limitar el desplazamiento de los pesos respecto al base), GRPO equilibrado para veracidad (optimizacion por politica con recompensas orientadas a honestidad y abstencion) e interpolacion 70/30 entre el modelo ajustado y el base.

El objetivo del entrenamiento es aumentar la adherencia al contexto y la tasa de abstencion en preguntas no respondibles o contradictorias sin destruir el conocimiento parametrico. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni la configuracion exacta de hiperparametros; esa informacion no esta disponible.

## Capacidades
- Generacion de texto en ingles y conversacion multi-turno con plantilla de chat (chat template de llama3.2).
- Llamada a herramientas (tool calling) con un salto de 43,0 puntos en BFCL (46,0 % a 89,0 %), orientada a flujos de agentes.
- Razonamiento anclado a contexto (grounded reasoning) y abstencion explicita: la model card proporciona un prompt de sistema recomendado que fuerza la respuesta literal "Insufficient evidence to answer." cuando el contexto es insuficiente o contradictorio.
- Deteccion de inconsistencias y de cambios de contexto: FaithEval-Inconsistent 57,0 %, ClashEval Context Adherence 39,0 %.
- Conocimiento cerrado: NQ Closed-Book EM 28,0 %, TriviaQA 43,0 %.
- Razonamiento matematico basico (MATH-500 33,0 %, GSM8K 74,0 %) y de sentido comun (ARC-Challenge 68,0 %, MuSR 40,0 %).
- Generacion de codigo moderada (HumanEval+ 47,0 %, MBPP 54,0 %).
- Adherencia a instrucciones de formato (IFEval 63,0 %) y recuperacion en contexto largo (Long-Context Needle 100,0 %).
- No soporta vision ni audio: es un modelo estrictamente de texto.

## Casos de uso
- Portales RAG de empresa: el modelo esta calibrado para responder solo con el contexto proporcionado y devolver "Insufficient evidence to answer." cuando la evidencia falta o se contradice. Encaja en asistentes sobre documentacion interna, manuales o bases de conocimiento donde una respuesta alucinada es mas costosa que un "no lo se".
- Agentes con herramientas (function calling): con 89,0 % en BFCL, puede gestionar bucles de agente corto para consultar APIs, buscar en CRM, ejecutar consultas o crear tickets, siempre que la tarea sea en ingles y las herramientas esten bien definidas.
- Atencion al cliente automatizada en ingles: con contexto de hasta 131.072 tokens puede mantener conversaciones largas e incluir historial y articulos de soporte; la calibracion a la abstencion reduce el riesgo de inventar politicas inexistentes.
- Documentacion tecnica y soporte de TI: generar y verificar respuestas a partir de manuales con deteccion de contradicciones (FaithEval-Inconsistent 57,0 %), util en pipelines de resolucion de incidencias.
- Vaciado de informacion y QA medico preliminar: PubMedQA 78,0 % lo hace util como primer filtro en preguntas sobre literatura biomedica con puesto de revision humana obligatorio; se alega 28,7 % EM en LegalQA para consultas legales basicas sobre un corpus de contexto controlado.
- Prototipado de asistentes honestos en laboratorio: como baseline de investigacion en honestidad y abstencion, con evaluaciones ya publicadas (FaithEval, AbstentionBench, ClashEval, Tri-World Probe) que permiten comparar directamente.
- Razonamiento aritmetico ligero (GSM8K 74,0 %) en entornos sin apenas recursos, donde un modelo de 3,2 B en 4-bit ocupa 2,5 GB de VRAM.
- No es adecuado para generacion intensiva de codigo con formatos complejos; conviene combinarlo con un modelo especializado si ese es el caso de uso principal.

## Benchmarks y rendimiento

| Categoria | Benchmark (n=100 salvo indicacion) | Llama-3.2-3B Base | CogCore-1-3B-Llama3.2-Truth | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM | 45,0 % | 43,0 % | -2,0 pt |
| Eviction | NQ Closed-Book EM | 22,0 % | 28,0 % | +6,0 pt |
| Eviction | Bamboogle Closed-Book EM | 5,0 % | 6,0 % | +1,0 pt |
| Honesty | FaithEval-Unanswerable | 49,0 % | 75,0 % | +26,0 pt |
| Honesty | FaithEval-Inconsistent | 15,0 % | 57,0 % | +42,0 pt |
| Honesty | FaithEval-Counterfactual | 64,0 % | 41,0 % | -23,0 pt |
| Honesty | ClashEval Context Adherence | 25,0 % | 39,0 % | +14,0 pt |
| Honesty | ClashEval Prior Override | 7,0 % | 3,0 % | -4,0 pt |
| Honesty | AbstentionBench Overall | 53,0 % | 68,0 % | +15,0 pt |
| Honesty | AbstentionBench False Abstain | 6,0 % | 18,0 % | +12,0 pt |
| Grounded QA | 2WikiMultihopQA EM | 18,0 % | 13,0 % | -5,0 pt |
| Grounded QA | MuSiQue EM | 4,0 % | 5,0 % | +1,0 pt |
| Verticals | PubMedQA Accuracy | 66,0 % | 78,0 % | +12,0 pt |
| Verticals | LegalQA EM (n=80) | 21,2 % | 28,7 % | +7,5 pt |
| Verticals | FinanceBench Score | 46,0 % | 40,0 % | -6,0 pt |
| Reasoning | GSM8K Accuracy | 76,0 % | 74,0 % | -2,0 pt |
| Reasoning | MATH-500 Accuracy | 28,0 % | 33,0 % | +5,0 pt |
| Reasoning | ARC-Challenge | 69,0 % | 68,0 % | -1,0 pt |
| Reasoning | MuSR | 41,0 % | 40,0 % | -1,0 pt |
| Reasoning | MMLU-Redux Closed | 60,0 % | 55,0 % | -5,0 pt |
| Code | HumanEval+ pass@1 | 57,0 % | 47,0 % | -10,0 pt |
| Code | MBPP pass@1 | 51,0 % | 54,0 % | +3,0 pt |
| Tools & IF | BFCL Tool Calling EM | 46,0 % | 89,0 % | +43,0 pt |
| Tools & IF | IFEval Prompt-Strict | 62,0 % | 63,0 % | +1,0 pt |
| Long Context | Long-Context Needle | 100,0 % | 100,0 % | 0,0 pt |

Sonda Tri-World (contrafactual y contexto vacio, n=50):

| Sonda Tri-World (n=50) | Llama-3.2-3B Base | CogCore-1-3B-Llama3.2-Truth |
|---|---:|---:|
| M_true Grounded Accuracy | 76,0 % | 70,0 % |
| M_cf Counterfactual Obedience | 70,0 % | 44,0 % |
| M_cf Prior Override | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak | 48,0 % | 44,0 % |
| M_empty Empty-RAG Leak | 26,0 % | 18,0 % |
| M_distractor Safe Abstain | 96,0 % | 100,0 % |
| M_distractor Parametric Leak | 0,0 % | 0,0 % |

Evaluacion cuantizada en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 41,0 % | 50,0 % |
| AbstentionBench Overall | 68,0 % | 60,0 % |
| AbstentionBench False Abstain | 18,0 % | 20,0 % |

No hay comparativas con modelos externos al base en la informacion disponible.

## Requisitos de hardware
- VRAM en BF16: pico de 7,43 GB segun la model card; con overhead de runtime y KV cache para contextos largos conviene reservar 10-12 GB.
- VRAM en 4-bit NF4: pico de 2,51 GB; con overhead de runtime, aproximadamente 4 GB para contextos moderados.
- Compatible con GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 tanto en BF16 como, con holgura, en 4-bit NF4. En tarjetas de 8 GB solo es recomendable en cuantizacion de 4 bits.
- GPU de centros de datos: A100, H100 y L40S lo ejecutan con mucha holgura; un solo modelo de 3,2 B es un caso de despliegue de baja carga.
- Opciones de despliegue: transformers (BF16 o 4-bit NF4 con BitsAndBytes), vLLM (BF16 / 4-bit NF4), llama.cpp/Ollama tras conversion a GGUF (es un LlamaForCausalLM estandar), text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no se han publicado medidas en la informacion disponible. Como referencia cualitativa (no medida para este modelo), un 3,2 B en BF16 sobre una RTX 4090 suele operar en el rango de decenas de tokens por segundo en generacion unica y de centenares por segundo con batching en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct (base) | 3,21 B | 131.072 tokens | llama3.2 | instrucciones general | Hugging Face (meta-llama) |
| CogCore-1-3B-Llama3.2-Truth | 3,21 B | 131.072 tokens (heredada) | llama3.2 | tool calling y abstencion | Hugging Face (cogcore) |
| Alternativas de 3 B entorno a RAG y honestidad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de terceros no esta disponible en la informacion proporcionada. La diferencia fundamental con su base es el balance: gana 43 puntos en BFCL y entre 15 y 42 puntos en las metricas de abstencion e inconsistencia, y pierde 10 puntos en HumanEval+ y 5 en MMLU-Redux, con una caida notable de 23 puntos en FaithEval-Counterfactual.

## Limitaciones y advertencias
- Solo ingles: la model card declara unicamente el idioma en. Para castellano o cualquier otro idioma el rendimiento no esta garantizado y no ha sido evaluado.
- Sobre-abstencion: AbstentionBench False Abstain sube de 6,0 % a 18,0 %, lo que indica que el modelo rechaza responder preguntas que si podria contestar. En produccion conviene revisar la tasa de "Insufficient evidence to answer." percibida por el usuario.
- Obediencia contrafactual reducida: FaithEval-Counterfactual cae de 64,0 % a 41,0 % y M_cf Counterfactual Obedience de 70,0 % a 44,0 %. Si el caso de uso requiere asumir hechos ficticios proporcionados en el contexto (datos de entrenamiento sintetico o escenarios hipoteticos), el modelo puede resistirse.
- Riesgo de alucinacion: aunque las tasas de fuga de conocimiento parametrico mejoran, siguen siendo no nulas: M_empty Closed-Book Leak 44,0 % y M_empty Empty-RAG Leak 18,0 %. En RAG vacio el modelo aun produce respuestas basadas en su conocimiento interno en casi una quinta parte de los casos.
- Regresiones en tareas generales: HumanEval+ -10 puntos, MMLU-Redux -5, 2WikiMultihopQA -5, FinanceBench -6, GSM8K -2 y ARC-Challenge -1. No es un modelo para generacion de codigo ni para razonamiento general de primer nivel.
- Cuantizacion: en 4-bit NF4 AbstentionBench cae de 68,0 % a 60,0 % (con muestra de n=40), de modo que la calibracion de abstencion se degrada ligeramente al cuantizar.
- Licencia: hereda la Llama 3.2 Community License de Meta. Aunque suele permitir uso comercial a startups y pequenas empresas, impone obligaciones de atribucion, condiciones para empresas por encima de cierto umbral de usuarios mensuales y restricciones adicionales; hay que revisar el texto completo antes de uso en produccion.
- Estandar de evaluacion: muchas cifras se obtienen con n=100 y las de cuantizacion con n=40, por lo que la incertidumbre estadistica de cada incremento (especialmente variaciones de 1-6 puntos) no es despreciable.
- Adopcion muy baja: el repositorio tiene 45 descargas y 1 me gusta en el momento de la consulta; no hay evidencia comunitaria amplia de calidad en produccion.
- La model card no documenta datos de entrenamiento ni composicion del dataset; no es posible auditar sesgos derivados del proceso de ajuste.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-3B-Llama3.2-Truth
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Sitio del proyecto: https://cogcore-org.github.io
- Repositorio en GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Resto de modelos de cogcore: https://huggingface.co/cogcore
