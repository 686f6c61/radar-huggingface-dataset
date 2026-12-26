# arsentev-ai/inlegalbert-alternative-indian-legal-retriever

## Resumen
ArsLegal India (ID `arsentev-ai/inlegalbert-alternative-indian-legal-retriever`) es un modelo de embeddings textuales especializado en recuperación de jurisprudencia india. Lo desarrolla Evgenii Arsentev (arsentev-ai), cofundador de Ask-Ayurveda y AskDocDoc, y se ha entrenado desde cero con un vocabulario legal propio sobre un archivo de 19,5 millones de sentencias de tribunales indios, según la información publicada por el autor.

El modelo resuelve el problema de encontrar precedentes del Tribunal Supremo de la India relevantes para un caso: dado un texto jurídico, produce vectores de 768 dimensiones sin prefijos y con una ventana de hasta 8.192 tokens. Su arquitectura es ModernBERT de 149.014.272 parámetros, integrada en `sentence-transformers`, y se presenta como alternativa a InLegalBERT y a otros modelos de embeddings de propósito general.

Es relevante porque, en la prueba propia del autor (2.000 decisiones retenidas frente a 38.383 candidatos del Tribunal Supremo), obtiene R@10 de 0,6471 frente a 0,178 de BM25 y 0,162 de Qwen3-Embedding-0.6B, con un tamaño cuatro veces menor que este último y capacidad de ejecutarse en CPU de portátil. La licencia es restrictiva: gratuita para investigadores, abogados, estudiantes y empresas con ingresos inferiores a 1 millón de USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para embeddings de frases |
| Parametros totales | 149.014.272 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible de forma explícita en la información; los pesos se publican en safetensors y la librería es `sentence-transformers` |
| Idiomas soportados | inglés (`en`) |
| Licencia | `arslegal-india-community-license` (etiqueta Hub: `license: other`) |
| Formato de pesos | safetensors |

Otros datos de la ficha: dimensión de los vectores 768, sin prefijos de instrucción; tamaño del repositorio 0,6 GB; creado el 2026-12-23; 51 descargas y 0 likes en el momento de la consulta; etiqueta `endpoints_compatible` y soporte para Text Embeddings Inference (TEI).

## Arquitectura y entrenamiento
El modelo es un encoder ModernBERT con 149 millones de parámetros que genera representaciones de 768 dimensiones para similitud de frases y extracción de características. El autor indica que se ha entrenado desde cero con un vocabulario legal propio, de modo que términos jurídicos indios como «appellant», «IPC» y «SCC» se tokenizan como palabras completas y no como fragmentos. El límite de entrada es de 8.192 tokens, lo que permite codificar resoluciones o secciones extensas sin dividirlas.

El corpus declarado son 19,5 millones de sentencias de tribunales indios. La tarea principal de entrenamiento es la recuperación de casos previos: se retiran las citas del texto de una decisión y se entrena al modelo para recuperar del fondo de sentencias del Tribunal Supremo las que deberían aparecer citadas. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otra etapa de ajuste; tampoco describe innovaciones como decodificación especulativa o atención lineal. El checkpoint publicado se seleccionó con las mismas 2.000 consultas retenidas que se usan en el examen propio, lo que conviene tener en cuenta al interpretar esas cifras.

## Capacidades
- Generación de embeddings de texto para similitud semántica y búsqueda por similitud (`sentence-similarity`, `feature-extraction`).
- Recuperación de precedentes: búsqueda de sentencias del Tribunal Supremo de la India relevantes para un caso.
- Recuperación de estatutos y disposiciones legales (evaluada en IL-PCSR statutes).
- Búsqueda de jurisprudencia y casos previos en general (`case-law`, `precedent-search`).
- Manejo de vocabulario jurídico indio especializado gracias al tokenizador legal propio.
- Codificación de textos largos de hasta 8.192 tokens en vectores de 768 dimensiones.
- No es un modelo generativo: no produce texto, no hace razonamiento explícito, no soporta tool calling ni function calling y no dispone de modo de razonamiento con etiquetas think.
- Capacidades multilingües: solo inglés; no se declara soporte de otros idiomas.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Búsqueda de precedentes para un escrito judicial: se codifica el texto del caso con el modelo y se recuperan las sentencias del Tribunal Supremo más cercanas de un índice vectorial; el R@10 de 0,6471 en la tarea de recuperación de citas indica que casi dos de cada tres precedentes citados aparecen entre los diez primeros resultados.
- Asistente de investigación jurídica en despachos: como componente de recuperación de un sistema RAG, se introduce un resumen del problema legal y se devuelven las resoluciones aplicables antes de redactar un dictamen; el vector de 768 dimensiones y la ausencia de prefijos simplifican la integración.
- Búsqueda de estatutos y disposiciones concretas: el modelo también se ha evaluado en recuperación de estatutos (IL-PCSR statutes, R@10 de 0,2345), útil para localizar la sección aplicable de un cuerpo legal.
- Sistemas de alertas de jurisprudencia: indexar nuevas sentencias y calcular la distancia con los casos de interés de un cliente para detectar resoluciones relevantes; el coste de codificación es bajo por el tamaño de 149 millones de parámetros.
- Herramientas en portátil o entornos sin GPU: al caber en CPU, sirve para prototipos, pruebas académicas o aplicaciones locales de abogados y estudiantes sobre un subconjunto del archivo.
- Evaluación comparativa de recuperación jurídica: usar el modelo como línea base en experimentos de investigación sobre el corpus IL-TUR (IL-PCR, IL-PCSR) y compararlo con BM25 o modelos de embeddings multilingües.
- Clasificación y agrupación de documentos legales: los embeddings permiten agrupar temas similares o deduplicar sentencias en un archivo de gestión documental.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados: `verified: false` en la model-index).

Tabla de la model card, tarea propia de recuperación de citas (2.000 decisiones retenidas, 38.383 candidatos del Tribunal Supremo de la India):

| Modelo | R@10 | R@100 | MRR@10 |
|---|---|---|---|
| Este modelo | 0,647 | 0,788 | 0,638 |
| BM25 | 0,178 | 0,386 | 0,117 |
| Qwen3-Embedding-0.6B | 0,162 | 0,414 | 0,125 |
| bge-m3 | 0,124 | 0,293 | 0,094 |
| multilingual-e5-large | 0,074 | 0,193 | 0,064 |
| nyaya-embed-v1 (derecho indio) | 0,054 | 0,176 | 0,049 |
| InLegalBERT (derecho indio) | 0,013 | 0,043 | 0,011 |

Advertencia del autor: los demás modelos se usaron tal como se publicaron, por lo que la diferencia refleja en parte el entrenamiento específico para la tarea; además, el checkpoint se eligió con el mismo conjunto de 2.000 consultas.

Resultados en benchmarks externos de IL-TUR e IL-PCSR:

| Tarea | Dataset | R@10 | MAP |
|---|---|---|---|
| Recuperación de casos previos | IL-PCR (test) | 0,3501 | 0,2865 |
| Recuperación de precedentes | IL-PCSR precedents (test) | 0,2951 | 0,1516 |
| Recuperación de estatutos | IL-PCSR statutes (test) | 0,2345 | 0,1592 |

No se han publicado benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: con 149 millones de parámetros en fp16, los pesos ocupan aproximadamente 0,3 GB; en inferencia hay que añadir activaciones y la memoria de los vectores, por lo que alrededor de 1 GB de VRAM suele ser suficiente para lotes medios. Se recomienda hacer la estimación con los datos reales del despliegue.
- GPU recomendadas: no se han publicado mediciones; por tamaño, cualquier GPU de consumo reciente (RTX 30/40, 16 GB o más) es más que suficiente. GPU de centro de datos como A100, H100 o L4 resultan sobredimensionadas salvo que se necesite gran paralelismo de codificación (TEI).
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo con 4 GB o más; en teoría puede ejecutarse en iGPU y, según el autor, en CPU de portátil.
- Opciones de despliegue: `sentence-transformers` (la vía documentada en la model card), Text Embeddings Inference (etiqueta `text-embeddings-inference`) y cualquier servidor compatible con endpoints; no se menciona explícitamente soporte de GGUF, Ollama, llama.cpp, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea propia R@10 | Idiomas | Licencia |
|---|---|---|---|---|---|
| ArsLegal India (este modelo) | 149M | 8.192 tokens | 0,647 | en | arslegal-india-community-license (gratuita hasta 1M USD de ingresos) |
| Qwen3-Embedding-0.6B | 0,6B | no disponible | 0,162 | multilingüe | no disponible en la información |
| InLegalBERT (derecho indio) | no disponible | no disponible | 0,013 | en (derecho indio) | no disponible en la información |
| nyaya-embed-v1 (derecho indio) | no disponible | no disponible | 0,054 | no disponible | no disponible en la información |
| BM25 (línea base léxica) | — | — | 0,178 | — | no aplica |

En los benchmarks externos de IL-PCR e IL-PCSR, el autor afirma que este modelo está por delante de InLegalBERT y nyaya-embed-v1; no se han publicado cifras comparables de estos dos modelos en esos conjuntos dentro de la información disponible. Tampoco se detallan en la información proporcionada los parámetros, contextos ni licencias de Qwen3-Embedding-0.6B, InLegalBERT, bge-m3, multilingual-e5-large ni nyaya-embed-v1.

## Limitaciones y advertencias
- Solo admite inglés; los textos en hindi u otros idiomas oficiales de la India no están soportados según la especificación del modelo.
- El dominio es el derecho indio, en particular sentencias del Tribunal Supremo; su rendimiento fuera del ámbito jurídico indio no está documentado.
- Los resultados propios no están verificados (`verified: false`) y el checkpoint se eligió con el mismo conjunto retenido de 2.000 consultas, lo que puede introducir sesgo de selección al alza.
- En los benchmarks externos IL-TUR los resultados son sensiblemente más bajos (R@10 entre 0,2345 y 0,3501), lo que sugiere que el rendimiento generaliza peor fuera de su tarea y su conjunto de entrenamiento.
- La licencia es restrictiva: gratuita para investigadores, abogados, estudiantes y empresas con ingresos inferiores a 1 millón de USD; por encima de ese umbral hay que revisar el archivo LICENSE antes de desplegarlo. No se detalla en la información está disponible si se permite redistribuir derivados o uso comercial en otros términos.
- Riesgo de alucinación: el modelo no genera texto, pero un sistema RAG que lo use recuperará documentos potencialmente irrelevantes; conviene aplicar umbrales de similitud y revisión profesional.
- Los datos de entrenamiento (19,5 millones de sentencias) pueden arrastrar sesgos históricos presentes en la jurisprudencia india.
- No hay información sobre cuantizaciones oficiales ni sobre el proceso de entrenamiento (número de tokens, función de pérdida, etapas de ajuste), lo que limita la reproducibilidad.
- No se debe usar para tomar decisiones legales finales sin supervisión de un abogado, tal como advierte el propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/arsentev-ai/inlegalbert-alternative-indian-legal-retriever
- GitHub del proyecto: https://github.com/arsentev-ai/arslegal-india
- DOI (Zenodo): https://doi.org/10.5281/zenodo.25567509
- Qwen3-Embedding-0.6B (comparado): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- bge-m3 (comparado): https://huggingface.co/BAAI/bge-m3
- multilingual-e5-large (comparado): https://huggingface.co/intfloat/multilingual-e5-large
- nyaya-embed-v1 (comparado): https://huggingface.co/NyayaLabs98/nyaya-embed-v1
- InLegalBERT (comparado): https://huggingface.co/law-ai/InLegalBERT
- Conjunto IL-TUR (Exploration-Lab): https://huggingface.co/datasets/Exploration-Lab/IL-TUR
- Conjunto IL-PCSR (Exploration-Lab): https://huggingface.co/datasets/Exploration-Lab/IL-PCSR
- Web del autor: https://arsentev.ai
