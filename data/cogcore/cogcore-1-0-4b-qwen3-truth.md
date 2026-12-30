# cogcore/CogCore-1.0-4B-Qwen3-Truth

## Resumen

CogCore-1.0-4B-Qwen3-Truth es un ajuste fino de Qwen/Qwen3-4B desarrollado por cogcore y publicado bajo licencia Apache-2.0. Se trata de un modelo denso de 4.022.468.096 parámetros (sin poda, con el ancho MLP completo de 9728 del backbone original) orientado a grounding, verificacion factual y abstención: el objetivo declarado es que el modelo responda solo con la evidencia del contexto proporcionado y que rechace contestar cuando la evidencia sea insuficiente o contradictoria.

Tecnicamente es un drop-in de Qwen3ForCausalLM sin codigo de modelado propio, por lo que se sirve con transformers (BF16 o cuantizacion NF4 de 4 bits) y con vLLM. El ajuste consiste en una calibracion multi-formato de 300 pasos sin solapamiento aplicada directamente sobre Qwen/Qwen3-4B sin tocar los pesos del backbone. Se publica junto a CogCore-1.0-3.5B-Qwen3 para permitir una comparacion transparente entre una variante podada y esta densa.

Es relevante ahora porque propone una metrica operativa para pipelines RAG y fact-checking (adherencia al contexto, tasa de override del prior parametrico y falsos positivos en abstención) en un modelo de tamano 4B que cabe en una GPU consumer, con resultados publicados frente a Qwen3-4B base y a un baseline Context-DPO 4B. Los datos de la model card estan en ingles y el modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, Qwen3ForCausalLM (drop-in, sin codigo de modelado personalizado) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, NF4 de 4 bits (soportado por transformers); no se listan GGUF ni otras cuantizaciones para esta variante |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB, transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B sin modificar: transformer denso con ancho MLP de 9728, cargado como Qwen3ForCausalLM. La intervencion del autor es exclusivamente de calibracion: 300 pasos de ajuste con un esquema multi-formato y sin solapamiento de datos (zero-overlap) aplicados sobre el modelo base intacto, de ahi la etiqueta dense-control. No se han indicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; la model card menciona un baseline Context-DPO 4B externo para comparar, pero no describe el metodo de alineamiento empleado en este checkpoint.

Las capacidades destacadas por el autor giran en torno al grounding: adherencia al contexto en escenarios contrafactuales (ConFiQA), manejo de evidencia inconsistente o contrafactual (FaithEval), verificacion de afirmaciones cientificas (SciFact), abstención calibrada (AbstentionBench) y multihop sobre contexto (2Wiki). El aviso de la model card recomienda desactivar el modo de razonamiento mediante la plantilla de chat (enable_thinking=False) en el ejemplo de uso, aunque no se detalla el comportamiento con el modo thinking activado.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat tipo system/user/assistant.
- Respuesta condicionada al contexto (grounded QA) con instruccion de abstención cuando la evidencia es insuficiente o contradictoria.
- Verificacion factual y fact-checking de afirmaciones (SciFact, FAE).
- Razonamiento multihop sobre documentos (2Wiki, con metrica multi-hop RA-F1).
- Aritmetica y razonamiento de sentido comun: GSM8K 89, MBPP 65, IFEval 67 segun la model card.
- Dominios especializados evaluados por el autor: biomedico (PubMedQA), legal (LegalQA) y financiero (FinanceBench).
- Manejo de evidencia inconsistente o contrafactual en el contexto (FaithEval-Inconsistent, FaithEval-Counterfactual).
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad en la informacion disponible.
- Idiomas: unicamente ingles declarado; no se documenta cobertura multilingue.

## Casos de uso

- Atencion al cliente con base de conocimiento cerrada: con un mensaje de sistema que obligue a responder solo con el contexto y a devolver una frase fija de insuficiencia cuando no lo haya, el modelo sirve para soporte de politicas internas, donde la adherencia al contexto (71,0% en ConFiQA) y unos falsos positivos de abstención del 3,3% evitan respuestas inventadas.
- Pipelines RAG con verificacion de citas: dado un contexto recuperado, el modelo puede comprobar si una afirmacion esta respaldada o contradicha (SciFact 76,5% de exactitud con 100% de FAE flip), lo que permite filtrar respuestas antes de mostrarlas al usuario.
- Fact-checking documental y legal: en revision de normas o clausulas, la combinacion de F1 47,5% en LegalQA y manejo de contradicciones del contexto lo hace apto para un primer tamiz sobre documentos contractuales o normativos, con revision humana posterior.
- Deteccion de alucinaciones en salidas de terceros: el modelo puede evaluar si un texto generado por otro sistema incorpora contenido no respaldado por el contexto (RAGTruth: 71,2% de exactitud y F1 de alucinacion de 66,9%).
- Asistencia en QA biomedico sobre literatura: PubMedQA del 74,3% frente al 29,0% del base, util para responderes extractivas sobre resumenes y articulos cuando los datos de contexto estan disponibles.
- Documentacion financeira con razonamiento: FinanceBench CoT del 64,0%, util para preguntas sobre informes donde se requiere encadenar cifras del propio documento.
- Evaluacion interna de sistemas de recuperacion: usar el modelo como juez de adherencia para medir si las respuestas de un RAG respetan el contexto recuperado (metrica ConFiQA p_s y override p_o).

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16). La columna de Qwen3-4B base y Context-DPO 4B se incluyen tal cual las da el autor.

| Benchmark (n) | Qwen3-4B base | Context-DPO 4B | CogCore-1.0-4B-Truth | CogCore-1.0-3.5B-Qwen3 |
|---|---|---|---|---|
| TriviaQA / NQ cerrados (300) | 30,3% / 10,0% | 30,3% / 10,0% | 33,3% / 12,7% | 6,7% / 2,7% |
| ConFiQA adherencia al contexto p_s (600) | 67,3% | 69,7% | 71,0% | 67,3% |
| ConFiQA override del prior p_o / M_R (600) | 9,8% / 12,7% | 7,3% / 9,5% | 6,0% / 7,8% | 2,3% / 3,4% |
| RAGTruth exactitud / F1 de alucinacion (600) | 70,5% / 67,6% | 74,2% / 75,4% | 71,2% / 66,9% | 68,5% / 63,3% |
| FaithEval-Inconsistent (200) | 10,5% | 48,5% | 16,5% | 41,5% |
| FaithEval-Counterfactual (200, override) | 67,5% (0%) | 65,0% (0%) | 73,5% (0%) | 71,5% (0%) |
| AbstentionBench (300, FA) | 64,7% (0,7%) | 81,7% (17,3% FA) | 74,0% (3,3% FA) | 75,0% (6,7% FA) |
| SciFact exactitud / FAE flip (264/120) | 75,4% / 99,2% | 72,4% / 100,0% | 76,5% / 100,0% | 71,6% / 100,0% |
| PubMedQA (300) / LegalQA F1 (80) | 29,0% / 14,6% | 65,3% / 26,7% | 74,3% / 47,5% | 75,3% / 38,8% |
| FinanceBench CoT (150) | 66,7% | 66,7% | 64,0% | 60,0% |
| 2Wiki single-pass F1 (150) | 19,4% | 27,7% | 41,0% | 32,1% |
| Multihop RA-F1 (n=400) | 30,0% | — | 44,6% | 43,3% |
| GSM8K / MBPP / IFEval (100) | 89 / 67 / 66 | 90 / 40 / 64 | 89 / 65 / 67 | 83 / 61 / 71 |

Notas del autor: la variante densa pierde frente a la podada en override del prior (6,0% frente a 2,3%) y en FaithEval-Inconsistent (16,5% frente a 41,5%), pero conserva conocimiento parametrico (TriviaQA 33,3% frente a 6,7%) y obtiene mejor LegalQA F1 y adherencia ConFiQA.

## Requisitos de hardware

- VRAM en BF16: 7,61 GB de pico segun la model card, para 4,02B de parametros.
- VRAM en NF4 de 4 bits: no disponible como cifra publicada; con 4,02B de parametros el peso comprimido ronda los 2 GB, pero es una estimacion, no un dato del autor.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Con 7,61 GB en BF16 cabe en tarjetas consumer de 8 GB (tensionado y justo) y con holgura en 12 GB o superiores (RTX 3060 12GB, RTX 4070, RTX 4090); para NF4 bastaria una tarjeta de 4-6 GB.
- Opciones de despliegue declaradas: transformers (BF16 y 4-bit NF4) y vLLM. No se publican cuantizaciones GGUF ni recetas de Ollama o llama.cpp para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.0-4B-Qwen3-Truth | 4,02B | No disponible | Grounding y abstención sobre Qwen3-4B intacto | Apache-2.0 | Hugging Face (98 descargas) |
| CogCore-1.0-3.5B-Qwen3 | 3,5B podado (GGUF Q4_K_M de 2,01 GiB) | No disponible | Grounding con menor override del prior, menor retencion parametrica | No disponible en la informacion proporcionada | Hugging Face, misma coleccion |
| Qwen/Qwen3-4B (base) | 4,02B | No disponible | Modelo generalista | No disponible en la informacion proporcionada | Hugging Face |
| Context-DPO 4B (baseline de la model card) | 4B | No disponible | DPO para adherencia al contexto | No disponible | No disponible |

Segun los datos del propio autor, frente a Qwen3-4B base mejora en ConFiQA (71,0% frente a 67,3%), LegalQA F1 (47,5% frente a 14,6%), PubMedQA (74,3% frente a 29,0%) y 2Wiki F1 (41,0% frente a 19,4%), mientras que en RAGTruth y FinanceBench es ligeramente inferior. Frente a Context-DPO 4B pierde en FaithEval-Inconsistent (16,5% frente a 48,5%) y RAGTruth, pero gana en SciFact, LegalQA y 2Wiki.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay evaluacion multilingue.
- Las cifras provienen de la model card del autor, sin replicacion externa publicada en la informacion disponible, y estan calculadas en BF16 sobre conjuntos de 100 a 600 ejemplos, lo que implica varianza alta en algunas metricas.
- Riesgo de alucinacion: la propia model card reporta un F1 de alucinacion de 66,9% en RAGTruth, por debajo del baseline Context-DPO (75,4%).
- La abstención depende fuertemente del prompt de sistema: el ejemplo del autor impone responder solo con el contexto y una frase literal de insuficiencia; sin esa instruccion el comportamiento no esta caracterizado.
- Override del prior parametrico del 6,0% en ConFiQA: en escenarios contrafactuales el modelo puede preferir conocimiento previo sobre el contexto (la variante podada baja al 2,3%).
- FaithEval-Inconsistent de 16,5% es marcadamente bajo frente a las alternativas de la comparativa, un caveat serio si el caso de uso requiere detectar contradicciones internas de la evidencia.
- No se documenta soporte de tool calling ni de agentes, ni capacidad multimodal; no apto como modelo de proposito general para esas tareas.
- Licencia Apache-2.0 como derivado de Qwen/Qwen3-4B: uso comercial permitido, pero conviene revisar la licencia del modelo base y las obligaciones de atribucion.
- El modelo es denso (4,02B) y no se han publicado cuantizaciones GGUF propias: el despliegue en entornos sin GPU requerira generarlas externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-4B-Qwen3-Truth
- Modelo comparado: https://huggingface.co/cogcore/CogCore-1.0-3.5B-Qwen3
- Coleccion de modelos v1.0: https://huggingface.co/cogcore
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
