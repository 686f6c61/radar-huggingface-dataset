# mradermacher/Tencent-Yuanbao-Reranker-v1.5-0.4B-GGUF

## Resumen

Tencent-Yuanbao-Reranker-v1.5-0.4B-GGUF es una conversión a formato GGUF del modelo Tencent-Yuanbao-Reranker-v1.5-0.4B, un modelo de reordenamiento (reranker) de 0,4 mil millones de parámetros publicado originalmente por Tencent. El repositorio ha sido generado por mradermacher mediante cuantización estática del modelo base en Hugging Face, con el objetivo de facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles con GGUF.

Un reranker es un componente clave en pipelines de recuperación aumentada por generación (RAG) y búsqueda semántica: recibe una consulta y un conjunto de documentos candidatos y los reordena según su relevancia. Con 0,4B de parámetros, este modelo está diseñado para ser ligero y rápido, lo que permite ejecutarlo en CPU o en GPUs de consumo como etapa de refinamiento sobre los resultados de un retriever.

La relevancia de esta ficha radica en que el repositorio GGUF ofrece múltiples niveles de cuantización (desde Q2_K hasta Q8_0 y F16) que permiten ajustar el equilibrio entre precisión y consumo de memoria. No obstante, la información disponible sobre el modelo base es muy limitada: no se especifican licencia, idiomas, arquitectura detallada ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 0,4B (aproximadamente 400 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, convert_type: hf) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura del modelo base Tencent-Yuanbao-Reranker-v1.5-0.4B en la información disponible. Por el tipo de tarea (reranking) y el tamaño (0,4B), es presumible que se trate de un transformer encoder o cross-encoder, pero este dato no está confirmado en la documentación proporcionada.

Tampoco se dispone de detalles sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card del repositorio GGUF únicamente indica que se trata de cuantizaciones estáticas del modelo original alojado en `tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B`, generadas con `quantize_version: 2` y `output_tensor_quantised: 1`.

## Capacidades

- Reordenamiento de documentos: la tarea principal del modelo es asignar puntuaciones de relevancia a pares consulta-documento para reordenar resultados de búsqueda.
- Integración en pipelines RAG: puede utilizarse como etapa de refinamiento tras un retriever inicial (por ejemplo, BM25 o un modelo de embeddings).
- Ejecución ligera: al estar en formato GGUF, es compatible con llama.cpp y motores derivados, lo que permite inferencia en CPU o GPU de consumo.
- Múltiples niveles de cuantización: permite seleccionar el compromiso entre calidad y uso de memoria según el hardware disponible.
- Capacidades multilingües: no disponible.
- Soporte de tool calling o agentes: no disponible (no es una capacidad típica de un reranker).
- Modo de razonamiento o visión: no disponible.

## Casos de uso

- Refinamiento de resultados en sistemas RAG: tras recuperar los N documentos más relevantes con un retriever vectorial, el reranker reordena los candidatos para que los más pertinentes ocupen las primeras posiciones antes de pasarlos al LLM generador, mejorando la calidad de las respuestas.
- Búsqueda semántica en bases documentales internas: en un buscador corporativo, el modelo puntúa pares consulta-documento para ordenar los resultados por relevancia, con la ventaja de que su tamaño reducido permite desplegarlo en infraestructura modesta.
- Filtrado de contexto para LLMs: en aplicaciones donde el contexto de entrada es limitado, el reranker permite seleccionar los fragmentos más relevantes y descartar el resto, reduciendo el consumo de tokens y el coste de inferencia.
- Sistemas de preguntas y respuestas sobre documentación técnica: el modelo ordena pasajes extraídos de manuales o wikis para que el fragmento correcto aparezca primero, lo que reduce las alucinaciones del generador.
- Evaluación de relevancia en motores de recomendación de contenido: dado un texto de consulta o un perfil de usuario, el reranker puntúa candidatos textuales (artículos, noticias, fichas) para ordenar la presentación.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_M o Q5_K_M, el modelo puede ejecutarse en CPUs multinúcleo o en GPUs de gama media con poca VRAM, integrándose en servicios de búsqueda de bajo coste.
- Prototipado rápido de pipelines de recuperación: al estar en GGUF, se puede probar con llama.cpp u Ollama sin necesidad de infraestructura GPU dedicada, lo que acelera la experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,4B de parámetros, el consumo es reducido. En F16 ocuparía aproximadamente 0,8 GB; en Q8_0 alrededor de 0,4-0,5 GB; en Q4_K_M aproximadamente 0,25-0,3 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos confirmados en la documentación.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre puede alojar el modelo en cuantizaciones bajas; GPUs como RTX 3060, RTX 4060 o superiores son más que suficientes. En entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier motor compatible con GGUF (por ejemplo, servidores basados en llama.cpp). No se ha confirmado compatibilidad con vLLM o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos alternativos de reranking del mismo tamaño (por ejemplo, bge-reranker-base, mxbai-rerank o jina-reranker), ya que no se han proporcionado datos de benchmarks, licencia ni arquitectura del modelo base. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo base ni de la conversión GGUF, por lo que no se puede confirmar si el uso comercial está permitido. Es imprescindible consultar el repositorio original `tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B` antes de utilizarlo en producción.
- Idiomas no disponibles: se desconoce qué idiomas soporta el modelo, lo que impide garantizar su rendimiento en castellano u otros idiomas distintos del chino o el inglés.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento del modelo en tareas de reranking (por ejemplo, nDCG o MRR sobre datasets estándar).
- Riesgo de alucinación no aplicable directamente: al ser un reranker, no genera texto, pero sí puede asignar puntuaciones erróneas a documentos relevantes, lo que degradaría la calidad del pipeline.
- Cuantizaciones agresivas: las variantes Q2_K y Q3_K pueden degradar notablemente la precisión del reranking; se recomienda validar la calidad en el caso de uso concreto antes de desplegar cuantizaciones bajas.
- Conversión de terceros: el repositorio GGUF ha sido generado por mradermacher, no por Tencent, por lo que la fidelidad de la conversión no está garantizada por el autor original.
- Información muy escasa: la model card del repositorio GGUF no documenta el pipeline, los idiomas ni la licencia, lo que dificulta su evaluación rigurosa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tencent-Yuanbao-Reranker-v1.5-0.4B-GGUF
- Modelo base: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B
