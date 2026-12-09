# nathanb1/scm-minilm-l6-onnx

## Resumen

scm-minilm-l6-onnx es una exportación a formato ONNX del modelo de embeddings de frases sentence-transformers/all-MiniLM-L6-v2, publicada por el usuario nathanb1. No se trata de un modelo nuevo ni de un entrenamiento original, sino de un artefacto de despliegue: toma los pesos del MiniLM-L6-v2 original (desarrollado por UKP Lab y Hugging Face dentro del ecosistema sentence-transformers) y los convierte a un grafo ONNX de opset 17 para su consumo mediante la herramienta SCM (`scm encoders pull`).

El modelo subyacente es un transformer encoder de tipo BERT con 6 capas y aproximadamente 22,7 millones de parámetros, destilado a partir de modelos BERT de mayor tamaño mediante la técnica MiniLM de destilación de la auto-atención. Su función es generar embeddings densos de frases y párrafos, no generar texto. Es relevante para desarrolladores que necesitan búsqueda semántica, similitud de frases o clustering de documentos con un coste computacional muy bajo y despliegue en CPU.

La relevancia de esta ficha concreta es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,1 GB y fue creado en diciembre de 2026. La información disponible proviene fundamentalmente de la model card del exportador y de los papers citados del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM destilado, 6 capas) |
| Parametros totales | Aproximadamente 22,7 M (modelo base all-MiniLM-L6-v2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base se entrena con frases de hasta 256 tokens) |
| Tipos de cuantizacion | No disponible; el repositorio contiene un unico `model.onnx` sin variantes cuantizadas declaradas |
| Idiomas soportados | No disponibles en la informacion proporcionada (el modelo base esta entrenado principalmente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17), mas `tokenizer.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer encoder de 6 capas derivado de BERT mediante MiniLM, una técnica de destilación que transfiere el comportamiento de las matrices de auto-atención (self-attention) de un modelo profesor a un modelo estudiante más pequeño. El modelo resultante produce embeddings de 384 dimensiones y se entrena con objetivos de similitud de frases (Sentence-BERT), de modo que la similitud coseno entre embeddings refleja similitud semántica.

Esta publicación concreta no incluye entrenamiento adicional: es una exportación a ONNX del checkpoint `sentence-transformers/all-MiniLM-L6-v2` en la revisión `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`. El tokenizador se deriva del original con el mismo vocabulario, pero con ajustes distintos de padding y truncación. El repositorio incluye un `manifest.json` con detalles de exportación y paridad, aunque su contenido no se detalla en la información disponible. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que corresponden al modelo base y no se reproducen aquí.

## Capacidades

- Generación de embeddings densos de frases y párrafos (vectores de 384 dimensiones).
- Cálculo de similitud semántica entre textos mediante distancia coseno.
- Búsqueda semántica y recuperación de información (retrieval) sobre corpus de documentos.
- Clustering y agrupación de textos por similitud.
- Detección de duplicados y near-duplicates textuales.
- Ejecución en CPU mediante runtime ONNX, sin necesidad de GPU.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.
- Capacidades multilingües: no disponibles en la información proporcionada; el modelo base está orientado principalmente al inglés.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar los fragmentos de una base de conocimiento como embeddings y recuperar los más relevantes para una consulta del usuario mediante similitud coseno. El tamaño reducido del modelo permite indexar decenas de miles de fragmentos en CPU.
- Deduplicación de tickets de soporte: generar embeddings de los tickets entrantes y agrupar los que superan un umbral de similitud para detectar incidencias repetidas antes de asignarlas a un agente.
- Clasificación zero-shot ligera: combinar los embeddings con un clasificador lineal entrenado sobre pocos ejemplos etiquetados para categorizar correos, reseñas o incidencias sin reentrenar el encoder.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperación (retrieval) de bajo coste antes de un re-ranking con un modelo mayor, reduciendo el número de documentos que pasan a la etapa costosa.
- Moderación de contenido basada en similitud: comparar mensajes de usuarios contra una lista de patrones problemáticos embebidos y marcar los que superan un umbral para revisión humana.
- Agrupación de feedback de producto: procesar encuestas abiertas y agrupar respuestas por temática para priorizar mejoras, ejecutando la inferencia en servidores sin GPU.
- Despliegue en entornos con recursos limitados: al ser un grafo ONNX de unos 0,1 GB, puede integrarse en servicios contenedorizados pequeños o en el edge sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del exportador no incluye métricas de evaluación, y los resultados del modelo base all-MiniLM-L6-v2 no se reproducen en esta ficha al no estar incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo ocupa del orden de decenas de MB en FP32 (0,1 GB de repositorio), por lo que cabe holgadamente en cualquier GPU con 1 GB o más.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es suficiente; para lotes grandes se recomienda RTX 3090/4090 o A100/H100 por throughput, no por capacidad.
- Cabe en GPU consumer: sí, en todas las GPU modernas, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración mediante la herramienta SCM (`scm encoders pull`), y exportación a otros runtimes compatibles con ONNX. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a encoders de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware, del tamaño de lote y de la longitud de las secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scm-minilm-l6-onnx (este) | ~22,7 M | No disponible | ONNX (opset 17) | Apache-2.0 | Hugging Face, 0 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | Entrenado con frases de hasta 256 tokens | PyTorch (safetensors) | Apache-2.0 | Hugging Face, ampliamente usado |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | ~22,7 M | Similar al anterior | PyTorch | Apache-2.0 | Hugging Face |

La comparativa se limita al ecosistema MiniLM porque no se dispone de datos de rendimiento de este export que permitan compararlo con alternativas de otros tamaños. La diferencia práctica entre este repositorio y el modelo base es el formato: ONNX frente a PyTorch, con un tokenizador con ajustes de padding y truncación distintos.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no puede responder preguntas ni producir texto.
- El modelo base está orientado principalmente al inglés; el rendimiento en castellano no está documentado en la información disponible.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en textos cortos, ambiguos o con vocabulario muy especializado.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de uso en producción ni de validación por terceros.
- El tokenizador incluido difiere del original en padding y truncación; conviene verificar la paridad con el modelo base antes de sustituirlo en un pipeline existente.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribución al modelo base y a los papers citados.
- No se declaran variantes cuantizadas: si se necesita INT8 para reducir latencia, habrá que generar la cuantización a partir del `model.onnx` incluido.
- La longitud de contexto efectiva no está documentada en este repositorio; para secuencias largas hay que remitirse a las limitaciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nathanb1/scm-minilm-l6-onnx
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Paper Sentence-BERT (Reimers y Gurevych, 2019): https://arxiv.org/abs/1908.10084
- Paper MiniLM (Wang et al., 2020): https://arxiv.org/abs/2002.10957
