# heartandkarma/rag-grounding-auditor-1.5b-GGUF

## Resumen

`rag-grounding-auditor-1.5b-GGUF` es un ajuste fino (LoRA) del modelo base Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario heartandkarma, especializado en auditar la fundamentacion (grounding) de respuestas en pipelines de generacion aumentada por recuperacion (RAG). El modelo recibe una consulta y una lista numerada de fragmentos candidatos con identificador, version de documento y fecha efectiva, y en una sola pasada realiza tres tareas: recuperar y ordenar los fragmentos que realmente sustentan la respuesta, responder estrictamente a partir de ellos y citar un fragmento textual literal de cada uno.

La salida es un objeto JSON estricto con uno de tres veredictos: `answer_grounded`, `abstain_unanswerable` o `cite_latest_superseding_doc`. Esta ultima variante cubre el caso de dos versiones del mismo documento en el conjunto de candidatos, donde solo la mas reciente es la vigente. El modelo esta pensado para ejecutarse en CPU mediante llama.cpp u Ollama, con un tamano de 1.5B parametros y licencia Apache-2.0.

Su relevancia practica radica en que ataca dos fallos habituales de los sistemas RAG en produccion: responder preguntas no documentadas en lugar de abstenerse, y citar una version de documento obsoleta como si fuese la actual. El autor declara que el ajuste fue entrenado durante 3 epocas sobre 1.027 filas sin fuga de datos, y publica una evaluacion sobre 200 filas retenidas con metricas declaradas de precision y cobertura de citas del 100%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-1.5B-Instruct) con ajuste fino LoRA |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones generadas con llama.cpp b13171; variantes concretas no detalladas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp; compatible con Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer causal de 1.5B parametros, y se somete a un ajuste fino con LoRA durante 3 epocas sobre 1.027 filas de datos sinteticos descritas como sin fuga (zero-leakage). El entrenamiento se completo en 192 pasos, con una duracion de 411,9 segundos sobre una unica NVIDIA A100-SXM4-40GB, y una perdida final de 0,0161. Tras el ajuste, los pesos se fusionaron a bf16 y se cuantizaron a GGUF con la version b13171 de llama.cpp.

La tarea de entrenamiento combina tres etapas de RAG en una sola generacion: recuperacion y ranking de fragmentos, respuesta anclada a los fragmentos recuperados y citas literales. El contrato de entrada/salida es estricto: el prompt de sistema solicita un unico objeto JSON con las claves `verdict`, `retrieved_chunk_ids`, `answer` y `citations`, y cada cita contiene `chunk_id` y `span`. El mensaje de usuario incluye la consulta y los fragmentos candidatos etiquetados como `[c1]`, `[c2]`, etc., con su version de documento. El conjunto de evaluacion asociado es `heartandkarma/rag-3stage-golden-eval-200-sample` (RAGGold-3Stage held-out 200).

## Capacidades

- Generacion de texto en ingles con salida estructurada en JSON estricto validable contra un esquema.
- Auditoria de grounding en tres clases: respuesta fundamentada, abstencion ante consulta no documentada y seleccion de la version vigente cuando coexisten versiones de un mismo documento.
- Recuperacion y reordenacion (reranking) de fragmentos candidatos dentro de la misma pasada de generacion.
- Generacion de citas textuales literales (spans verbatim) extraidas de los fragmentos utilizados.
- Abstención explicita con recuperacion y citas vacias cuando el corpus no documenta el tema.
- Deteccion de documentos supersedidos y nombrado de la version que sustituye.
- Soporte de despliegue en CPU mediante llama.cpp y Ollama.
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Atencion al cliente automatizada con base documental: el modelo puede decidir si la consulta del usuario esta cubierta por la documentacion disponible y, si no lo esta, abstenerse en lugar de inventar una respuesta, lo que reduce escalados erroneos y reclamaciones por informacion falsa.
- Busqueda empresarial con control de versiones: en un corpus con politicas que se actualizan periodicamente, el modelo identifica cuando dos versiones de la misma politica aparecen entre los candidatos y responde con la mas reciente, nombrando la version sustituida.
- Auditoria de respuestas de otro modelo en un pipeline RAG: puede ejecutarse como segundo verificador que recibe la consulta y los fragmentos recuperados y emite un veredicto JSON que un grader deterministico valida antes de publicar la respuesta.
- Preguntas y respuestas sobre documentos legales o normativos: la exigencia de citas literales permite que cada afirmacion de la respuesta vaya acompanada de un span verificable del documento fuente, facilitando la revision humana.
- Puerta de calidad en CI/CD de sistemas RAG: la salida JSON estricta con `verdict` y `citations` se puede integrar en pruebas automatizadas que fallen cuando el modelo responde a preguntas no documentadas o cita versiones obsoletas.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con llama.cpp u Ollama, es adecuado para prototipos, entornos de desarrollo o servicios de bajo volumen donde no hay acelerador disponible.
- Filtrado previo de consultas no soportadas: antes de invocar un modelo generativo mayor, este auditor puede clasificar la consulta como no respondible y evitar el coste de una generacion completa.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la model card del autor (no verificados de forma independiente). Se evaluaron sobre las 200 filas retenidas del conjunto `heartandkarma/rag-3stage-golden-eval-200-sample` con el grader oficial `eval_raggold.py` (k=5).

| Metrica | rag-grounding-auditor-1.5b | Base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Exact verdict accuracy (200 held-out) | 100,0% | 34,0% |
| Macro-F1 (3 clases) | 1,0000 | 0,2467 |
| Retrieval Recall@5 | 1,0000 | 0,1457 |
| MRR | 1,0000 | 0,1689 |
| NDCG@3 | 1,0000 | 0,1492 |
| Citation span precision (subcadena verbatim del fragmento citado) | 100,0% | 52,7% |
| Citation span coverage (spans requeridos cubiertos) | 100,0% | 11,7% |
| Unanswerable abstain accuracy | 100,0% | 100,0% |
| Strict JSON con veredicto valido | 100,0% | 100,0% |

El propio autor advierte que la columna del modelo base debe leerse con cautela: el base actua como un abstenedor degenerado, con 171 abstenciones sobre 200 filas, lo que explica su 100% en abstencion pero su 34,0% de precision global de veredicto. La distribucion de referencia del conjunto es 100 filas `answer_grounded`, 49 `abstain_unanswerable` y 51 trampas de documento supersedido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Para un modelo de 1.5B en GGUF, las cuantizaciones de 4 bits suelen ocupar del orden de 1 GB y las de 8 bits alrededor de 1,6 GB, pero estos valores no estan confirmados en la ficha del autor.
- GPU recomendadas: no disponibles. El autor indica que el modelo esta pensado para ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el punto de despliegue declarado es CPU.
- Opciones de despliegue: llama.cpp (version b13171 usada para la cuantizacion) y Ollama (la model card incluye un `Modelfile`).
- Latencia y throughput: no disponibles. El unico dato temporal publicado es el del entrenamiento (411,9 s en una A100-SXM4-40GB), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rag-grounding-auditor-1.5b-GGUF | 1.5B | No disponible | Auditoria de grounding RAG con JSON estricto | Apache-2.0 | Hugging Face (GGUF, 16 descargas) |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en esta ficha | Instruccion generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en grounding RAG | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado en la informacion disponible es el propio modelo base, cuyos resultados aparecen en la tabla de benchmarks. No se han identificado en la informacion proporcionada otros modelos especializados en auditoria de grounding RAG con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Las metricas declaradas (100% en todas las dimensiones) proceden del autor y no estan verificadas de forma independiente; deben interpretarse como resultados sobre un conjunto de evaluacion concreto y posiblemente distribuido de forma similar a los datos de entrenamiento.
- El conjunto de entrenamiento es sintetico (1.027 filas) y el de evaluacion tiene 200 filas; el rendimiento en corpus reales, con ruido, fragmentos largos o consultas ambiguas, no esta documentado.
- El modelo solo declara soporte de ingles; su comportamiento en castellano u otros idiomas no esta evaluado.
- La longitud de contexto no esta especificada, lo que impide garantizar el comportamiento con listas de fragmentos extensas.
- El modelo esta disenado para una tarea muy acotada (auditoria de grounding con esquema JSON fijo); no es un modelo de proposito general y su uso fuera de ese contrato de entrada/salida no esta respaldado por evaluaciones.
- Riesgo de alucinacion: aunque el ajuste esta orientado a reducirla y las metricas declaradas de citas son altas, no hay evaluacion independiente que mida la tasa de spans citados que no existen literalmente en el fragmento.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache-2.0, por lo que no se identifican restricciones adicionales de licencia en la informacion disponible.
- El numero de descargas (16) y de likes (0) es muy bajo, por lo que no hay evidencia comunitaria de uso en produccion.
- La model card incluye enlaces a servicios de pago y APIs del autor; su presencia no implica validacion externa de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/rag-grounding-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Conjunto de evaluacion: https://huggingface.co/datasets/heartandkarma/rag-3stage-golden-eval-200-sample
- Arena de benchmarks GGUF del autor: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de evaluacion: https://amberprotocol.org/mcp
- API x402: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
- Tienda de conjuntos de evaluacion: https://amberprotocol.org/store
