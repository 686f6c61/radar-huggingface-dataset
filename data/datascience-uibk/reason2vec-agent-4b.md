# DataScience-UIBK/Reason2Vec-Agent-4B

## Resumen

Reason2Vec-Agent-4B es un modelo de recuperación densa (encoder de embeddings) de 4,02 mil millones de parámetros desarrollado por el grupo DataScience-UIBK de la Universidad de Innsbruck. Parte de Qwen3-Embedding-4B y se entrena específicamente para actuar como herramienta de búsqueda dentro de agentes de deep-research: a diferencia de un retriever convencional, codifica conjuntamente el razonamiento previo del agente y su consulta de búsqueda en un único vector, de modo que cada llamada de búsqueda se interpreta en el contexto de lo que el agente intenta averiguar.

El modelo se construye como promedio uniforme de los pesos de tres adaptaciones LoRA entrenadas sobre los datos liberados por AgentIR (5.238 filas procedentes de 249 trayectorias de agente): la receta original de AgentIR, una variante con etiquetas re-graduadas por un modelo Qwen3.8-27B y una variante de auto-destilación con "hindsight", en la que el profesor (Reason2Vec-8B-teacher) lee el razonamiento que el agente escribió después de ver los resultados. Es relevante ahora porque los agentes de investigación profunda dependen críticamente de la calidad del recuperador, y este modelo es una sustitución directa de AgentIR-4B dentro de pipelines tipo BrowseComp-Plus.

Su ventana de contexto operativa es de 8.192 tokens (límite de truncado usado en la implementación de referencia), un vector por texto, licencia Apache-2.0 y soporte únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso basado en Qwen3-Embedding-4B (pooling con el último token oculto) |
| Parametros totales | 4.021.774.336 (4,02 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (max_length usado en la implementación de referencia; no se indica el máximo teórico de Qwen3-Embedding-4B) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la cuantización depende del backend, p. ej. FP16/BF16, GGUF no documentado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 8,1 GB) |

## Arquitectura y entrenamiento

Reason2Vec-Agent-4B es un encoder transformer denso derivado de Qwen3-Embedding-4B. Genera un único embedding por texto normalizado L2, extraído del último token oculto tras aplicar un prefijo de instrucción y la plantilla de entrada de AgentIR: `Instruct: Given a user's reasoning followed by a web search query, ... Query: Reasoning: {r} Query: {q}`. Los documentos se codifican sin transformación adicional, lo que lo convierte en un reemplazo directo de AgentIR-4B en herramientas de búsqueda de estilo BrowseComp-Plus.

El entrenamiento se realiza sobre Tevatron/AgentIR-data (5.238 filas de 249 trayectorias de agente) siguiendo la receta de AgentIR: LoRA de rango 16, α = 64, learning rate 1e-4, temperatura 0.01, siete negativos y dos épocas. Se entrenan tres variantes desde el mismo base y se promedian uniformemente sus pesos: (1) la receta original tal cual, (2) una variante con etiquetas positivas y negativas re-graduadas por Qwen3.8-27B, sustituyendo o excluyendo los positivos débiles, y (3) una variante de auto-destilación con "hindsight", donde el profesor Reason2Vec-8B-teacher recibe el razonamiento escrito por el agente después de ver los resultados (información privilegiada, sólo disponible en entrenamiento) junto con el razonamiento previo a la búsqueda y la consulta. Como las tres comparten base, el promedio equivale a sumar a la base la media de sus actualizaciones LoRA.

## Capacidades

- Codificación de consultas de agente: combina razonamiento previo y consulta de búsqueda en un único vector L2-normalizado.
- Recuperación densa de pasajes de evidencia para deep-research y agentic search.
- Recuperación condicionada por razonamiento: la consulta se interpreta en función del objetivo declarado del agente.
- Compatibilidad directa con la plantilla de entrada de AgentIR (prefijo `Instruct: ... Query: Reasoning: ... Query: ...`).
- Soporte de pooling con el último token oculto y ejecución en FP16 con `transformers`.
- Despliegue como endpoint de embeddings compatible con text-embeddings-inference (según los tags del repositorio).
- Sin capacidades de generación de texto, tool calling, visión ni modo de pensamiento: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Recuperación para agentes de investigación profunda: sustitución directa de AgentIR-4B en un scaffold de búsqueda de estilo BrowseComp-Plus (herramientas `search`, `get_document`, `find`), manteniendo la misma plantilla de consulta.
- Re-ranking de evidencia en pipelines de búsqueda multi-paso: cada llamada de búsqueda del agente se codifica con su razonamiento previo, lo que mejora el nDCG@10 de los documentos de evidencia frente a un retriever que sólo ve la consulta.
- Sistemas de preguntas multifase donde la consulta intermedia depende del historial: el razonamiento aporta el contexto de la meta final al vector de búsqueda.
- Búsqueda semántica corporativa con consultas reescritas por un agente o LLM que incluyan la justificación de la reescritura.
- Evaluación offline de agentes: codificar trayectorias guardadas (razonamiento + consulta) para puntuar y depurar qué documentos se habrían recuperado, con métricas nDCG@10 frente al conjunto de evidencia de cada pregunta.
- Integración en backend de embeddings (text-embeddings-inference) para un servicio HTTP de recuperación consumido por agentes que ya generan, en el prompt, el campo `Reasoning`.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre BrowseComp-Plus (agente MiniMax-M2.5 con herramientas `search`, `get_document` y `find`; exactitud y recall son medias de dos ejecuciones):

| Retriever | Replay de llamadas del agente (run AgentIR), nDCG@10 | Replay de llamadas del agente (run Reason2Vec-DR), nDCG@10 | Exactitud del agente (830 preguntas) | Recall de evidencia |
|---|---|---|---|---|
| AgentIR-4B (liberado) | 48,44 | 47,30 | 79,34% | 83,7% |
| **Reason2Vec-Agent-4B** | **49,43** | **48,44** | 79,10% | **84,1%** |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros conjuntos fuera de BrowseComp-Plus.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en FP16/BF16 (4,02 mil millones de parámetros más los tensores del tokenizer y activaciones); el repositorio ocupa 8,1 GB en disco.
- GPU recomendadas: A100, H100, H200, L40S o cualquier GPU con 16 GB o más para FP16; también funciona en GPUs de consumo de 12-16 GB con cuantización o longitud de contexto reducida.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) sin problemas en FP16; en tarjetas de 12-16 GB probablemente con lotes pequeños y/o menor `max_length`.
- Opciones de despliegue: `transformers` (código de ejemplo en la model card), text-embeddings-inference (tags `text-embeddings-inference` y `endpoints_compatible`), el repositorio oficial de BrowseComp-Plus como herramienta de búsqueda, y backends de embeddings compatibles con safetensors.
- Latencia y throughput estimados: no disponibles; no se publican mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | nDCG@10 en replay (run AgentIR) | Exactitud del agente en BrowseComp-Plus |
|---|---|---|---|---|---|
| Reason2Vec-Agent-4B | 4,02 mil millones | 8.192 (truncado de referencia) | Apache-2.0 | 49,43 | 79,10% |
| AgentIR-4B (Tevatron) | 4 mil millones (aprox., no disponible exacto) | No disponible en la información | No disponible en la información | 48,44 | 79,34% |
| Reason2Vec-4B (DataScience-UIBK) | 4 mil millones (aprox., no disponible exacto) | No disponible en la información | Apache-2.0 (declarada en la model card de este modelo; no verificado para la variante) | No disponible | No disponible |
| Qwen3-Embedding-4B (base) | 4,02 mil millones | No disponible en la información | Apache-2.0 | No disponible | No disponible |

## Limitaciones y advertencias

- Diseñado y evaluado únicamente en inglés: no hay garantía de rendimiento en otros idiomas.
- Entrenado con los datos de Tevatron/AgentIR-data y con la plantilla de entrada de AgentIR: un formato de consulta distinto puede degradar significativamente la recuperación.
- Es un extractor de embeddings, no un modelo generativo: no puede razonar, generar texto, invocar herramientas ni responder preguntas directamente.
- Uso comercial permitido por la licencia Apache-2.0, pero deben respetarse también los términos del dataset Tevatron/AgentIR-data, según indica el autor.
- El modelo no está pensado para búsqueda web genérica ni para documentos largos más allá de los 8.192 tokens usados en la implementación de referencia; documentos o consultas más largos se truncan.
- La precisión del agente bajó de forma marginal frente a AgentIR-4B (79,10% frente a 79,34%), aunque el recall de evidencia y los nDCG@10 de replay mejoran.
- No se han publicado evaluaciones de robustez, sesgos ni tasas de alucinación; al ser un modelo entrenado sobre trayectorias de agentes, puede heredar sesgos del corpus y de los modelos generadores utilizados para crear las etiquetas.
- El repositorio tiene un número muy bajo de descargas y likes (0 en el momento de la consulta) y los resultados proceden principalmente del clúster de evaluación del propio autor; la reproducibilidad independiente no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DataScience-UIBK/Reason2Vec-Agent-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Código de Reason2Vec: https://github.com/DataScienceUIBK/Reason2Vec
- Variante Reason2Vec-4B: https://huggingface.co/DataScience-UIBK/Reason2Vec-4B
- Profesor Reason2Vec-8B-teacher: https://huggingface.co/DataScience-UIBK/Reason2Vec-8B-teacher
- Modelo comparable AgentIR-4B: https://huggingface.co/Tevatron/AgentIR-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tevatron/AgentIR-data
- Repositorio BrowseComp-Plus: https://github.com/texttron/BrowseComp-Plus
