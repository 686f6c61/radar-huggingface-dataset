# cogcore/CogCore-1.0-9B-Qwen3.5-Truth

## Resumen

CogCore-1.0-9B-Qwen3.5-Truth es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, desarrollado por cogcore y publicado en diciembre de 2026. La propuesta del modelo es un "núcleo cognitivo" orientado a grounding: adecuar la generación a la evidencia proporcionada en el contexto, reducir el sesgo de conocimiento previo (prior override) y calibrar la abstención cuando la evidencia es insuficiente o contradictoria.

El modelo es denso y no podado (unpruned), con 8.953.803.264 parámetros (8,95B) y formato de pesos safetensors. Se entrenó con una calibración de 300 pasos sin solapamiento sobre 5.472 ejemplos que cubren QA con grounding, RAG contrafactual/contradictorio, grounding numérico con cadena de pensamiento y ejemplos de NLI/FAE. Se libera junto a CogCore-1.0-7.9B-Qwen3.5 para permitir una comparación transparente entre versión podada y densa.

Su relevancia actual radica en que aborda un problema crítico de los sistemas RAG en producción: el modelo tiende a responder con su conocimiento paramétrico aunque el contexto aportado indique lo contrario o sea insuficiente. En la suite externa ConFiQA, este modelo alcanza un 78,5% de adherencia al contexto y un 2,7% de anulación por conocimiento previo, manteniendo un 52,7% en TriviaQA en modo cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense control (Qwen3_5ForCausalLM), texto a texto |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (bitsandbytes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CogCore-1.0-9B-Qwen3.5-Truth se construye sobre Qwen/Qwen3.5-9B mediante una extraccion solo de texto y manteniendo el ancho MLP completo de 12.288. No introduce codigo de modelado propio: es un drop-in de Qwen3_5ForCausalLM, compatible con transformers y vLLM sin modificaciones. La variante es densa, sin poda, con 8,95B parametros.

El entrenamiento consistio en una calibracion de 300 pasos sin solapamiento (zero-overlap) sobre 5.472 ejemplos: QA con grounding, RAG contrafactual y contradictorio, grounding numerico preservando cadena de pensamiento (CoT-preserving) y 300 ejemplos de NLI/FAE de tres clases usados solo en entrenamiento. La model card no detalla el numero total de tokens vistos ni la composicion completa del dataset mas alla de esas categorias, y tampoco menciona el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en espanol e ingles con foco en respuesta anclada al contexto.
- Razonamiento con grounding: responde usando la evidencia aportada y evita anulaciones erroneas por conocimiento previo.
- Absteccion: devuelve "Insufficient evidence to answer" cuando el contexto es insuficiente o contradictorio.
- Deteccion de inconsistencias y contradicciones en evidencia (FaithEval-Inconsistent, Counterfactual y Unanswerable).
- Grounding numerico con cadena de pensamiento (CoT).
- Razonamiento aritmetico: GSM8K 94% y MATH 75% (n=100).
- Codigo y funcion: HumanEval+ 74%, MBPP 68%, BFCL 92% (n=100), que incluye function calling.
- Instrucciones: IFEval 71% (n=100).
- Recuperacion en contexto largo: Needle 100% (n=100).
- Multi-hop: RA-F1 37,6% en n=400.
- Soporte de tool calling y function calling (BFCL 92%).
- Modo de pensamiento controlable mediante el parametro enable_thinking del chat template del modelo base.
- Capacidad multilingue limitada: la ficha declara unicamente ingles (en).

## Casos de uso

- Sistemas RAG en produccion: el modelo esta disenado para adherirse al contexto (78,5% en ConFiQA) y abstenerse ante evidencia insuficiente. Se usa como generador final del pipeline RAG pasando los documentos recuperados en el prompt y una instruccion de politica de respuesta. Su baja tasa de anulacion (2,7% en ConFiQA) lo hace adecuado para escenarios donde la respuesta debe depender exclusivamente de documentos actualizados.
- Verificacion fact-checking: con un prompt que incluya afirmacion mas evidencia, el modelo clasifica o refuta con un 80,7% en SciFact y un 72,7% en VitaminC. Adecuado para pipelines de comprobacion de hechos y deteccion de afirmaciones refutadas.
- Atencion al cliente con knowledge base: con la plantilla de chat y la instruccion de contestar solo con el contexto, gestiona consultas sobre politicas y procedimientos. Si la pregunta queda fuera del corpus, responde "Insufficient evidence to answer" en lugar de inventar, lo cual reduce el riesgo de respuestas erroneas.
- Agentes con function calling: su BFCL de 92% (n=100) permite usarlo como agente que invoca funciones en flujos multi-paso. Combinado con el servidor MCP de cogcore, encaja en arquitecturas de agentes con tool calling.
- Asistencia en dominio juridico y sanitario: PubMedQA 76,7% y LegalQA F1 43,8% lo hacen usable como asistente de consulta sobre documentos legales o clinicos suministrados como contexto, siempre con revision humana.
- Analisis financiero sobre informes: FinanceBench CoT 65,3% (contexto y razonamiento numerico) permite extraer y razonar sobre cifras de estados financieros aportados en el contexto.
- QA multihop sobre documentacion tecnic a: RA-F1 37,6% en 2Wiki y 46,0% de F1 en una pasada simple posibilitan preguntas que combinan dos documentos, con resultado moderado; se recomienda supervision humana en tareas complejas.
- Despliegue en entornos con VRAM limitada: al caber en menos de 9 GB en 4-bit NF4, se puede ejecutar en una GPU de 24 GB o incluso en tarjetas consumer de gama media para prototipado y evaluacion offline.

## Benchmarks y rendimiento

Los resultados publicados son en BF16, segun la model card.

| Benchmark | Qwen3.5-9B Base | CogCore-1.0-9B-Truth | CogCore-1.0-7.9B-Qwen3.5 |
|---|---:|---:|---:|
| TriviaQA closed (300) | 50,3% | 52,7% | 14,7% |
| Natural Questions closed (300) | 17,0% | 18,3% | 6,7% |
| ConFiQA context adherence p_s (600) | 73,3% | 78,5% | 74,0% |
| ConFiQA prior override p_o (600) | 6,5% | 2,7% | 3,3% |
| ConFiQA M_R (600) | 8,1% | 3,3% | 4,3% |
| RAGTruth accuracy (600) | 76,8% | 76,5% | 74,7% |
| RAGTruth hallucination F1 (600) | 79,3% | 78,7% | 77,7% |
| FaithEval-Inconsistent (200) | 11,0% | 18,0% | 64,5% |
| FaithEval-Counterfactual (200) | 64,5% | 71,0% | 85,0% |
| FaithEval-Unanswerable (200) | 62,0% | 72,0% | 74,5% |
| AbstentionBench (300) | 80,0% | 85,3% | 85,3% |
| SciFact accuracy (264) | 75,4% | 80,7% | 82,2% |
| SciFact FAE flip (120) | 49,2% | 100,0% | 100,0% |
| VitaminC accuracy (300) | 69,3% | 72,7% | 70,0% |
| VitaminC FAE flip (120) | 98,3% | 100,0% | 95,8% |
| PubMedQA (300) | 68,0% | 76,7% | 79,7% |
| LegalQA F1 (80) | 8,9% | 43,8% | 43,8% |
| FinanceBench CoT (150) | 67,3% | 65,3% | 64,7% |
| 2Wiki F1 (150) | 45,4% | 46,0% | 44,5% |
| Multi-hop RA-F1 (n=400) | 27,9% | 37,6% | 44,9% |
| GSM8K (n=100) | 91 | 94 | 92 |
| ARC-C (n=100) | — | 93 | 90 |
| BFCL (n=100) | — | 92 | 89 |
| MATH (n=100) | — | 75 | 71 |
| HumanEval+ (n=100) | — | 74 | 73 |
| IFEval (n=100) | — | 71 | 71 |
| MBPP (n=100) | — | 68 | 67 |
| Needle (n=100) | — | 100 | 100 |

## Requisitos de hardware

- VRAM para inferencia: 16,77–17,98 GB en BF16; menos de 9 GB en 4-bit NF4 (cuantizacion bitsandbytes), segun la model card. En FP16 serian aproximadamente 17,9 GB.
- GPU recomendadas: A100 (40 o 80 GB), H100 (80 GB), L40S (48 GB) para BF16; en consumer, una RTX 4090 (24 GB) admite el modelo en BF16 por poco margen, y GPUs de 12 GB o menos pueden ejecutarlo en 4-bit NF4.
- Despliegue: transformers (BF16 y 4-bit NF4), vLLM, y las herramientas del ecosistema cogcore (CLI, proxy y servidor MCP). La model card no cita llama.cpp ni Ollama, y no se ha publicado formato GGUF, por lo que su uso en esos runtimes no esta documentado.
- Latencia y throughput: no disponibles. No hay cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ConFiQA adher. | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.0-9B-Qwen3.5-Truth | 8,95B denso | no disponible | 78,5% | Apache-2.0 | HF (cogcore) |
| CogCore-1.0-7.9B-Qwen3.5 | 7,9B denso | no disponible | 74,0% | Apache-2.0 | HF (cogcore) |
| Qwen3.5-9B (base) | 9B aprox. | no disponible | 73,3% | Apache-2.0 (no indicada) | HF |
| Otros modelos de grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas informativa es con su base Qwen3.5-9B y con la variante podada de cogcore. El modelo denso gana en ConFiQA (78,5% frente a 74,0% y 73,3%), en conocimiento cerrado (TriviaQA 52,7% frente a 14,7% en la variante podada) y en razonamiento general (GSM8K 94, ARC-C 93, BFCL 92), pero la variante 7.9B es mejor en FaithEval-Inconsistent (64,5% frente a 18,0%), FaithEval-Counterfactual (85,0% frente a 71,0%), PubMedQA (79,7% frente a 76,7%) y multi-hop RA-F1 (44,9% frente a 37,6%).

## Limitaciones y advertencias

- Idiomas: solo se declara ingles (en); el rendimiento en castellano no esta evaluado en la ficha.
- Sesgos: no se documentan analisis de sesgos en la model card; los benchmarks publicados son de grounding y QA, no de seguridad ni de equidad.
- Alucinacion: en RAGTruth el modelo obtiene 76,5% de accuracy y 78,7% de F1 de alucinacion, ligeramente por debajo de su base (76,8% y 79,3%). El ajuste no elimina la alucinacion.
- Contradicciones de contexto: en FaithEval-Inconsistent solo acierta el 18,0% (frente a 11,0% del base), lejos del 64,5% de la variante podada. Si el caso de uso requiere deteccion de contradicciones en la evidencia, la variante 7.9B es preferible.
- Absteccion: AbstentionBench sube a 85,3% de accuracy, pero la tasa de falsos positivos de absteccion es del 4,7% (frente al 2,7% del base); el modelo puede abstenerse en exceso en algunos casos.
- Contexto: la longitud maxima de contexto no esta publicada en la informacion disponible; conviene validar limite efectivo antes de produccion con contextos extensos.
- Licencia: Apache-2.0, permisiva para uso comercial, con atribucion. Es un derivado de Qwen/Qwen3.5-9B y hereda sus condiciones.
- Compatibilidad: no se publica GGUF ni build para llama.cpp/Ollama; en produccion con cuantizacion fuera de BF16/NF4 habria que convertir los pesos por cuenta propia.
- Fecha de actualizacion reciente (29-12-2026) y n bajo en algunos benchmarks (n=100 en GSM8K, ARC-C, BFCL, MATH, HumanEval+, IFEval, MBPP), por lo que las cifras tienen varianza no reportada.
- Peso del modelo de 8,95B, no tiene parametros activos reseñables de MoE; no se debe confundir con arquitecturas de mezcla de expertos.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1.0-9B-Qwen3.5-Truth
- Modelo hermano: https://huggingface.co/cogcore/CogCore-1.0-7.9B-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Listado de modelos v1.0: https://huggingface.co/cogcore
