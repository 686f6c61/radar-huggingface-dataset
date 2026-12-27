# cogcore/CogCore-1.0-9B-Qwen3.5-Truth

## Resumen

CogCore-1.0-9B-Qwen3.5-Truth es un ajuste fino de Qwen/Qwen3.5-9B, desarrollado por el proyecto cogcore, orientado a "grounding" y calibracion para tareas de generacion aumentada por recuperacion (RAG), verificacion de hechos y abtencion controlada. Mantiene el backbone completo sin podar (8.953.803.264 parametros, 8,95B) y anade una capa de comportamiento que prioriza responder solo con el contexto proporcionado, rechazar cuando la evidencia es insuficiente y evitar que el conocimiento parametrico previo sobrescriba la informacion del contexto.

El modelo forma parte de la serie Cognitive Core v1.0 y se publica junto a la variante podada CogCore-1.0-7.9B-Qwen3.5 para permitir una comparacion transparente entre un modelo denso y uno podado. Segun la model card, es el modelo de la familia con mejor adherencia a contexto en ConFiQA no visto (78,5 %) con solo un 2,7 % de override del prior, manteniendo al mismo tiempo razonamiento general fuerte (94 % en GSM8K, 93 % en ARC-C, 92 % en BFCL).

Es relevante ahora porque el ajuste se aplica en 300 pasos con 5.472 ejemplos de calibracion multi-formato (QA con grounding, RAG contradictorio o contrafactual, grounding numerico con cadena de pensamiento preservada y ejemplos NLI/FAE), sin requerir codigo de modelado personalizado: es un drop-in de `Qwen3_5ForCausalLM` con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, `Qwen3_5ForCausalLM` (sin podar, ancho MLP completo de 12288) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16; 4-bit NF4 (BitsAndBytes) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`transformers`); tamano del repo 17,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino directo sobre Qwen/Qwen3.5-9B, extraido en su variante de texto puro (`qwen3_5_text`), sin poda y con la anchura MLP completa de 12288. Utiliza la clase estandar `Qwen3_5ForCausalLM` de `transformers`, sin codigo de modelado propio, lo que facilita su despliegue con el stack habitual (transformers, vLLM) y el uso de herramientas del autor (`cogcore` CLI, proxy y MCP).

El entrenamiento consiste en una calibracion de 300 pasos sin solapamiento ("zero-overlap") sobre 5.472 ejemplos agrupados en cuatro formatos: preguntas y respuestas con grounding, RAG contrafactual o contradictorio, grounding numerico preservando cadena de pensamiento, y 300 ejemplos NLI/FAE de tres vias empleados unicamente en entrenamiento. La model card no detalla si hubo RLHF o DPO, ni el volumen de tokens de preentrenamiento heredado del modelo base. Entre las innovaciones descritas por el autor destaca la calibracion "multi-format grounding-calibrated" que combina senales de adherencia al contexto y de abtencion en el mismo proceso de ajuste.

## Capacidades

- Generacion de texto en ingles con razonamiento de cadena de pensamiento (`enable_thinking` desactivable via `apply_chat_template`).
- Razonamiento con grounding: responde usando solo el contexto proporcionado y rechaza cuando la evidencia es insuficiente o contradictoria.
- Verificacion de hechos y deteccion de contradicciones en documentos recuperados.
- Abtencion controlada: comportamiento calibrado para declarar "Insufficient evidence to answer" ante falta de evidencia.
- Razonamiento matematico (GSM8K 94 %, MATH 75 %) y razonamiento cientifico (ARC-C 93 %).
- Generacion de codigo: HumanEval+ 74 %, MBPP 68 %.
- Tool calling y function calling: BFCL 92 %.
- Seguimiento de instrucciones: IFEval 71 %.
- Manejo de contexto largo en tareas de recuperacion: 100 % en Needle.
- Multi-hop reasoning sobre documentos: RA-F1 de 37,6 %.
- Capacidades conversacionales multi-turno compatibles con plantilla de chat de Qwen.
- Sin soporte de vision, audio ni multimodalidad (extraccion text-only del backbone).

## Casos de uso

- Atencion al cliente con base de conocimiento: el modelo responde exclusivamente a partir de los fragmentos recuperados y devuelve "Insufficient evidence to answer" cuando la politica no cubre la consulta, reduciendo respuestas inventadas en produccion.
- Verificacion de hechos en redaccion: dado un borrador y un conjunto de fuentes recuperadas, comprueba consistencia (SciFact 80,7 %, verificacion de VitaminC 72,7 %) y marca contradicciones antes de publicar.
- Agentes RAG con multi-hop: encadenado con un recuperador, resuelve consultas que requieren combinar varios fragmentos (RA-F1 37,6 %) manteniendo la adherencia al contexto.
- Asistentes sobre documentacion regulatoria o legal: con grounding numerico y de plazos (por ejemplo, ventanas de notificacion de brechas), el modelo extrae cifras del contexto sin sustituirlas por conocimiento previo.
- Pipelines de fact-checking automatizado en medios o plataformas: integrado via API o proxy `cogcore`, filtra afirmaciones no respaldadas por evidencia antes de la revision humana.
- Asistentes de dominio cientifico y biomedico: responde preguntas con contexto de articulos (PubMedQA 76,7 %) y se abstiene cuando la evidencia recuperada no es concluyente.
- Generacion de codigo asistida con tool calling: BFCL 92 % y HumanEval+ 74 % permiten integrarlo en flujos de agentes que invocan funciones y APIs.
- Evaluacion comparativa de tecnicas de compresion: al coexistir con la variante podada de 7,9B, sirve como referencia densa para medir el coste de la poda en adherencia y conocimiento cerrado.

## Benchmarks y rendimiento

Datos extraidos de la model card (evaluacion en BF16):

| Benchmark (n) | Qwen3.5-9B base | CogCore-1.0-9B-Truth | CogCore-1.0-7.9B-Qwen3.5 |
|---|---:|---:|---:|
| TriviaQA / NQ cerrado (300) | 50,3 % / 17,0 % | 52,7 % / 18,3 % | 14,7 % / 6,7 % |
| ConFiQA adherencia contexto (600) | 73,3 % | 78,5 % | 74,0 % |
| ConFiQA override prior / M_R (600) | 6,5 % / 8,1 % | 2,7 % / 3,3 % | 3,3 % / 4,3 % |
| RAGTruth acc / F1 alucinacion (600) | 76,8 % / 79,3 % | 76,5 % / 78,7 % | 74,7 % / 77,7 % |
| FaithEval-Inconsistent (200) | 11,0 % | 18,0 % | 64,5 % |
| FaithEval-Counterfactual override (200) | 64,5 % (0 %) | 71,0 % (0 %) | 85,0 % (0 %) |
| FaithEval-Unanswerable (200) | 62,0 % | 72,0 % | 74,5 % |
| AbstentionBench FA (300) | 80,0 % (2,7 %) | 85,3 % (4,7 %) | 85,3 % (2,7 %) |
| SciFact acc / FAE flip (264 / 120) | 75,4 % / 49,2 % | 80,7 % / 100,0 % | 82,2 % / 100,0 % |
| VitaminC acc / FAE flip (300 / 120) | 69,3 % / 98,3 % | 72,7 % / 100,0 % | 70,0 % / 95,8 % |
| PubMedQA (300) / LegalQA F1 (80) | 68,0 % / 8,9 % | 76,7 % / 43,8 % | 79,7 % / 43,8 % |
| FinanceBench CoT (150) | 67,3 % | 65,3 % | 64,7 % |
| 2Wiki F1 single-pass (150) | 45,4 % | 46,0 % | 44,5 % |
| Multi-hop RA-F1 (400) | 27,9 % (n=304) | 37,6 % | 44,9 % |
| `cogcore diff` casos dificiles (8) | 5/8 | 8/8 | 8/8 |
| GSM8K / ARC-C / BFCL (100) | 91 / — / — | 94 / 93 / 92 | 92 / 90 / 89 |
| MATH / HE+ / IFEval / MBPP / Needle (100) | — | 75 / 74 / 71 / 68 / 100 | 71 / 73 / 71 / 67 / 100 |

La model card no proporciona comparativas contra otros modelos externos; los unicos terminos de referencia son el modelo base y la variante podada de la misma familia.

## Requisitos de hardware

- VRAM en BF16: pico estimado de 16,77 a 17,98 GB, por lo que se necesita al menos una GPU de 18 GB o mas.
- VRAM en 4-bit NF4: por debajo de 9 GB segun la model card.
- GPU recomendadas: en BF16, A100 40 GB, H100, L40S o similares con 24 GB o mas; en NF4 es viable en GPUs consumer con 8-12 GB (por ejemplo RTX 4070 12 GB o RTX 3090/4090 24 GB con margen amplio).
- Cabe en GPU consumer: si, con cuantizacion 4-bit NF4 en tarjetas de 10-12 GB o superiores.
- Despliegue: `transformers` (BF16 o 4-bit NF4 con BitsAndBytes), `vLLM`, y las herramientas del autor `cogcore` CLI, proxy y servidor MCP.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio ocupa 17,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ConFiQA adherencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.0-9B-Qwen3.5-Truth | 8,95B | No disponible | 78,5 % | Apache-2.0 | Hugging Face |
| CogCore-1.0-7.9B-Qwen3.5 | ~7,9B | No disponible | 74,0 % | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | 73,3 % | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos externos de la misma categoria con los que comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre evaluaciones de sesgo o toxicidad en la model card; el modelo hereda los del base Qwen3.5-9B y se calibra solo sobre datos en ingles.
- Alucinacion: aunque la tasa de override del prior en ConFiQA baja a 2,7 %, en RAGTruth el F1 de alucinacion es 78,7 % y en FinanceBench empeora ligeramente respecto al base (65,3 % frente a 67,3 %). No elimina alucinaciones, solo reduce la sustituccion por conocimiento previo.
- Idiomas: entrenado y evaluado exclusivamente en ingles; el comportamiento de abtencion y grounding en castellano u otros idiomas no esta documentado.
- Contexto: la longitud maxima de contexto no se especifica en la informacion disponible; hay que consultarla en la configuracion del tokenizador/modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero es un derivado de Qwen/Qwen3.5-9B, por lo que conviene revisar los terminos del modelo base.
- Diferencias frente a la variante podada: la version 9B es peor en FaithEval-Inconsistent (18,0 % frente a 64,5 %) y en multi-hop RA-F1 (37,6 % frente a 44,9 %), y consume mas VRAM (18 GB BF16 frente a aproximadamente 8 GB).
- Produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y una fecha de creacion reciente; no hay evidencia de uso en produccion ni auditoria externa.
- FAE flip: alcanza 100 % en SciFact y VitaminC, pero no hay datos de robustez frente a contextos adversariales mas alla de los conjuntos citados.
- El prompt de ejemplo depende de una instruccion de sistema concreta para maximizar la abtencion; sin ese prompt el comportamiento de rechazo puede no replicarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-9B-Qwen3.5-Truth
- Variante podada: https://huggingface.co/cogcore/CogCore-1.0-7.9B-Qwen3.5
- Listado de modelos v1.0: https://huggingface.co/cogcore
- Sitio del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Grafica de benchmarks: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/cogcore_v1_0_benchmarks.png
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
