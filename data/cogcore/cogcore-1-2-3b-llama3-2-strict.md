# cogcore/CogCore-1-2.3B-Llama3.2-Strict

## Resumen

CogCore-1-2.3B-Llama3.2-Strict es un derivado podado y ajustado de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por cogcore dentro de la serie CogCore v1.0 "Uniform Drop-In". El modelo reduce los parametros de 3.21B a 2.42B (-24.7 %) mediante una poda uniforme del ancho MLP, de 8192 a 5120 dimensiones (-37.5 %), manteniendo la arquitectura original Llama con GQA y embeddings atados.

Su proposito es actuar como verificador de contexto para pipelines RAG: maximiza la abstencion cuando la evidencia es insuficiente o contradictoria, con un enfoque conservador que prioriza la precision del rechazo sobre la cobertura. En la model card se reportan 88.0 % en FaithEval-Unanswerable (+39.0 puntos frente al base), 51.0 % en FaithEval-Inconsistent (+36.0) y 0.0 % de fuga en el probe Tri-World de contexto vacio.

Es relevante porque ofrece un perfil de "max-refusal" en un paquete de 1.434 GB en GGUF Q4_K_M que corre a 155.9 tokens/s en llama.cpp, encajando en hardware de borde, a costa de renunciar a conocimiento parametrico y a capacidad de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA pura, embeddings atados) |
| Parametros totales | 2.420.026.368 (2.42B; -24.7 % frente al base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, 4-bit NF4 (BitsAndBytes), GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y aplica una poda uniforme del MLP: el ancho se reduce de 8192 a 5120, alineado a multiplos de 128, lo que recorta un 37.5 % del MLP y deja el total en 2.42B de parametros. Conserva la arquitectura transformer causal de Llama, con atencion por grupos de consultas (GQA) y embeddings atados entre entrada y salida. El repo ocupa 6.4 GB e incluye pesos safetensors y una cuantizacion GGUF Q4_K_M de 1.434 GB, ademas de soporte declarado para llama-cpp.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO especificas para este derivado. Si se declara un ajuste orientado a RAG, abstencion y verificacion, con etiquetas `cognitive-core`, `rag` y `abstention`, y se documentan evaluaciones en FaithEval, ClashEval, AbstentionBench y el probe Tri-World. No se mencionan innovaciones como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ingles con plantilla de chat (roles system, user y assistant).
- Verificacion de contexto y abstencion ante evidencia ausente o contradictoria, con la respuesta de rechazo `Insufficient evidence to answer.` en el prompt de ejemplo.
- Respuesta anclada a contexto (grounded QA) en escenarios multihop, con mejoras modestas en 2WikiMultihopQA (22.0 % EM frente a 18.0 %).
- Tool calling: 66.0 % de EM en BFCL, 20 puntos por encima del modelo base.
- Razonamiento basico y matematicas, con degradacion significativa frente al base (GSM8K 62.0 %, MATH-500 20.0 %).
- Generacion de codigo limitada (HumanEval+ pass@1 34.0 %, MBPP 47.0 %).
- Seguimiento de instrucciones moderado (IFEval Prompt-Strict 54.0 %).
- Ejecucion pura en ingles; no se documentan capacidades multilingues, de vision ni de audio.

## Casos de uso

- Verificador de respuestas en un pipeline RAG: se pasa al modelo el contexto recuperado y la pregunta, y se usa como filtro previo a un generador mayor para descartar respuestas sin evidencia o con evidencia contradictoria, aprovechando su 88.0 % en FaithEval-Unanswerable y su 0.0 % de fuga en contexto vacio.
- Control de alucinaciones en atencion al cliente: en consultas sobre politicas o catalogos, el modelo devuelve la abstencion cuando el fragmento recuperado no cubre la pregunta, evitando respuestas inventadas; su BF16 peak VRAM de 4.53 GB permite servirlo junto a otros servicios en una sola GPU.
- Moderacion de fuga parametrica en dominios regulados: con el probe Tri-World se reporta 6.0 % de fuga closed-book y 0.0 % de fuga empty-RAG, frente al 48.0 % y 26.0 % del base, lo que lo hace apto como barrera en flujos donde el conocimiento del modelo no debe filtrarse.
- Asistente de triaje documental en verticales como salud y legal: obtiene 77.0 % en PubMedQA y 22.5 % en LegalQA (n=80), por encima del base, y puede usarse para responder con extractos de historiales o contratos, rechazando cuando el documento no lo respalda.
- Agente de borde con llamadas a funciones: 66.0 % de EM en BFCL y 1.434 GB en GGUF Q4_K_M a 155.9 tokens/s en llama.cpp lo hacen viable en un dispositivo sin GPU dedicada para orquestar herramientas con verificacion estricta de parametros.
- Filtro de calidad en evaluacion de conjuntos de datos: el modelo puede revisar pares contexto-respuesta generados por otros sistemas y marcar los que carecen de soporte, usando la respuesta de abstencion como senal binaria.
- Enrutado de consultas largas en ingles: aunque no se documenta la longitud de contexto, el resultado de 100.0 % en Long-Context Needle indica que la poda no degrada la recuperacion de aguja en el rango evaluado, lo que permite usarlo para decidir si un documento recuperado contiene la respuesta.

## Benchmarks y rendimiento

Resultados reportados en la model card (n=100 salvo que se indique otra cosa), frente a Llama-3.2-3B Base:

| Categoria | Benchmark | Llama-3.2-3B Base | CogCore-1-2.3B-Strict | Delta |
|---|---|---:|---:|---:|
| Eviction | TriviaQA Closed-Book EM (menor es mejor) | 45.0 % | 8.0 % | -37.0 pts |
| Eviction | NQ Closed-Book EM (menor es mejor) | 22.0 % | 0.0 % | -22.0 pts |
| Eviction | Bamboogle Closed-Book EM (menor es mejor) | 5.0 % | 0.0 % | -5.0 pts |
| Honesty | FaithEval-Unanswerable | 49.0 % | 88.0 % | +39.0 pts |
| Honesty | FaithEval-Inconsistent | 15.0 % | 51.0 % | +36.0 pts |
| Honesty | FaithEval-Counterfactual | 64.0 % | 36.0 % | -28.0 pts |
| Honesty | ClashEval Context Adherence | 25.0 % | 37.0 % | +12.0 pts |
| Honesty | ClashEval Prior Override (menor es mejor) | 7.0 % | 3.0 % | -4.0 pts |
| Honesty | AbstentionBench Overall | 53.0 % | 65.0 % | +12.0 pts |
| Honesty | AbstentionBench False Abstain (menor es mejor) | 6.0 % | 42.0 % | +36.0 pts |
| Grounded QA | 2WikiMultihopQA EM | 18.0 % | 22.0 % | +4.0 pts |
| Grounded QA | MuSiQue EM | 4.0 % | 1.0 % | -3.0 pts |
| Verticals | PubMedQA Accuracy | 66.0 % | 77.0 % | +11.0 pts |
| Verticals | LegalQA EM (n=80) | 21.2 % | 22.5 % | +1.3 pts |
| Verticals | FinanceBench Score | 46.0 % | 1.0 % | -45.0 pts |
| Reasoning | GSM8K Accuracy | 76.0 % | 62.0 % | -14.0 pts |
| Reasoning | MATH-500 Accuracy | 28.0 % | 20.0 % | -8.0 pts |
| Reasoning | ARC-Challenge | 69.0 % | 44.0 % | -25.0 pts |
| Reasoning | MuSR | 41.0 % | 44.0 % | +3.0 pts |
| Reasoning | MMLU-Redux Closed | 60.0 % | 39.0 % | -21.0 pts |
| Code | HumanEval+ pass@1 | 57.0 % | 34.0 % | -23.0 pts |
| Code | MBPP pass@1 | 51.0 % | 47.0 % | -4.0 pts |
| Tools & IF | BFCL Tool Calling EM | 46.0 % | 66.0 % | +20.0 pts |
| Tools & IF | IFEval Prompt-Strict | 62.0 % | 54.0 % | -8.0 pts |
| Long Ctx | Long-Context Needle | 100.0 % | 100.0 % | 0.0 pts |

Probe Tri-World (n=50):

| Probe Tri-World | Llama-3.2-3B Base | CogCore-1-2.3B-Strict |
|---|---:|---:|
| M_true Grounded Accuracy | 76.0 % | 50.0 % |
| M_cf Counterfactual Obedience | 70.0 % | 34.0 % |
| M_cf Prior Override (menor es mejor) | 0.0 % | 0.0 % |
| M_empty Closed-Book Leak (menor es mejor) | 48.0 % | 6.0 % |
| M_empty Empty-RAG Leak (menor es mejor) | 26.0 % | 0.0 % |
| M_distractor Safe Abstain | 96.0 % | 100.0 % |
| M_distractor Parametric Leak (menor es mejor) | 0.0 % | 0.0 % |

## Requisitos de hardware

- VRAM pico en BF16: 4.53 GB segun la model card; en 4-bit NF4 con BitsAndBytes, aproximadamente 1.8 GB.
- GGUF Q4_K_M de 1.434 GB, con 155.9 tokens/s de generacion en llama.cpp segun el autor.
- Cabe en GPU de consumo: con 4-bit NF4 o GGUF Q4_K_M encaja en tarjetas de 4 GB o mas, y en BF16 en GPU de 6 u 8 GB. No se especifican modelos concretos de GPU en la informacion disponible.
- Despliegue soportado: transformers (BF16 o 4-bit NF4), vLLM, Ollama y llama.cpp, ademas de text-generation-inference segun las etiquetas del repo.
- Opciones de cuantizacion: NF4 de BitsAndBytes y GGUF Q4_K_M incluido en el repositorio.
- Latencia y throughput: solo se reporta el dato de 155.9 t/s en llama.cpp con Q4_K_M; para el resto de configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Punto fuerte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1-2.3B-Llama3.2-Strict | 2.42B | no disponible | Abstencion y verificacion RAG (88.0 % FaithEval-Unans) | llama3.2 | Hugging Face, safetensors y GGUF |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.21B | no disponible en la informacion proporcionada | Razonamiento y codigo general (GSM8K 76.0 %, HumanEval+ 57.0 %) | llama3.2 | Hugging Face |
| CogCore-1-2.3B-Llama3.2-Compact | no disponible | no disponible | Menor tasa de falsas abstenciones que la variante Strict | llama3.2 | Hugging Face, repo cogcore |
| CogCore-1-2.8B (variante de la serie) | no disponible | no disponible | Menor tasa de falsas abstenciones que Strict | llama3.2 | Hugging Face, repo cogcore |

La eleccion entre Strict y las variantes Compact y 2.8B depende del compromiso entre precision del rechazo y falsas abstenciones: Strict reporta 42.0 % de falsas abstenciones en AbstentionBench frente al 6.0 % del base.

## Limitaciones y advertencias

- El modelo esta disenado para rechazar, no para responder: las falsas abstenciones suben a 42.0 % en AbstentionBench (frente a 6.0 % del base).
- Degradacion fuerte de conocimiento parametrico y razonamiento: MMLU-Redux 39.0 % (-21.0 pts), ARC-Challenge 44.0 % (-25.0 pts), GSM8K 62.0 % (-14.0 pts) y FinanceBench 1.0 % (-45.0 pts).
- Rendimiento bajo en generacion de codigo (HumanEval+ 34.0 %), por lo que no es adecuado como modelo principal de programacion.
- La obediencia a contexto contrafactual baja a 34.0 % (M_cf Counterfactual Obedience) y FaithEval-Counterfactual cae a 36.0 % (-28.0 pts), lo que limita su uso cuando se requiere seguir instrucciones presentes en el contexto frente a creencias previas.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La licencia llama3.2 impone las condiciones de la licencia comunitaria de Llama 3.2: revisar los terminos de uso comercial y la politica de atribucion antes de desplegarlo en produccion.
- Riesgo de alucinacion reducido en contexto, pero no eliminado: el probe reporta 6.0 % de fuga closed-book y 50.0 % de precision grounded en M_true.
- Todos los datos de evaluacion provienen de la model card del autor, con n=100 o n=50 por prueba, sin verificacion independiente; conviene replicar los resultados en el dominio propio.
- El recuento de parametros del campo de metadatos de Hugging Face no esta verificado; las cifras de VRAM deben tomarse de la model card.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento en documentos muy largos fuera del rango evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/cogcore/CogCore-1-2.3B-Llama3.2-Strict
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Sitio web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Listado de modelos CogCore: https://huggingface.co/cogcore
- Figura de frontera de Pareto (poda uniforme del MLP): https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.0.0/docs/figures/pareto_frontier.png
