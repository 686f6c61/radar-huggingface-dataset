# Bunemon/llm2026-bge-reranker-v2-m3-hop-v1

## Resumen

Bunemon/llm2026-bge-reranker-v2-m3-hop-v1 es un modelo de reranking (clasificación de pares consulta-documento) obtenido por ajuste fino del conocido BAAI/bge-reranker-v2-m3 sobre datos en japonés. Lo desarrolla el usuario de Hugging Face Bunemon en el contexto del curso "LLM講座2 2026", y su propósito concreto es actuar como segunda etapa de un pipeline de recuperación en dos fases (two-hop retrieval): dado un par formado por una pregunta y un fragmento de artículo de Wikipedia en japonés, el modelo asigna una puntuación de relevancia.

El modelo parte de la arquitectura XLM-RoBERTa de BAAI/bge-reranker-v2-m3 (567.755.777 parámetros) y se ha reentrenado para una tarea muy específica: cuando la consulta combina una pregunta con el nombre de un artículo puente, el reranker debe priorizar el fragmento que contiene la respuesta. La ventana de entrada es de 512 tokens, y la salida es un único logit de relevancia.

Es relevante ahora por dos motivos: demuestra el patrón de especialización de rerankers para dominios y tareas muy concretas (preguntas de dos saltos sobre Wikipedia japonesa) y publica bajo licencia Apache-2.0, lo que facilita su reutilización. Sus datos de entrenamiento derivan de fuentes CC BY-SA 4.0, un detalle importante para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, clasificación de secuencias) |
| Parámetros totales | 567.755.777 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrada) |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en float32/bfloat16 según entrenamiento) |
| Idiomas soportados | japonés (ja); hereda multilingüismo del modelo base, no evaluado |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder XLM-RoBERTa con cabeza de clasificación para una sola etiqueta (un logit de relevancia), heredado de BAAI/bge-reranker-v2-m3. La entrada es un par "(pregunta) (nombre del artículo sin desambiguación)" junto con el fragmento candidato, con max_length 512. El uso es idéntico al del modelo base: AutoModelForSequenceClassification, puntuación escalar por par.

El entrenamiento se realizó sobre 16.357 pares construidos a partir de cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y del conjunto de chunks del curso derivado de Wikipedia japonesa (CC BY-SA 4.0). Las preguntas de un salto se filtraron por reglas fijas, se sustituyó el nombre del artículo por un pronombre y se añadió al final; las preguntas de dos saltos se compusieron por reglas a partir de pares de preguntas de un salto. Cada par incluye un positivo (el chunk que contiene la respuesta entre los primeros 120 chunks del artículo) y hasta 7 negativos del mismo artículo, cuatro de ellos seleccionados por ser los que el reranker original puntuaba más alto. La pérdida es entropía cruzada sobre softmax de los logits del grupo, con learning rate 1e-5, calentamiento y decaimiento coseno, batch efectivo de 16, 1.023 pasos, cálculo en bfloat16 con pesos en float32. Se seleccionó el checkpoint del paso 1.023 evaluado sobre preguntas de artículos no usados en entrenamiento. No se usó JEMHopQA para entrenar (solo para excluir solapamientos).

## Capacidades

- Reranking de pares consulta-documento en japonés: asigna una puntuación de relevancia a un fragmento dado una pregunta.
- Recuperación de dos saltos: diseñado para la segunda etapa de pipelines donde la consulta incluye un artículo puente.
- Clasificación de texto (text-classification) con una única etiqueta de salida.
- Integración directa con AutoModelForSequenceClassification y tokenizer del modelo base.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso por sí mismo; su función es puramente de scoring.
- Capacidades multilingües no evaluadas; el autor solo declara japonés.

## Casos de uso

- Segunda etapa de un pipeline RAG sobre Wikipedia japonesa: tras recuperar candidatos con un retriever denso o BM25, el modelo reordena los fragmentos usando la consulta aumentada con el nombre del artículo puente, mejorando la precisión del contexto entregado al LLM generador.
- Preguntas de dos saltos (multi-hop QA): en preguntas que requieren encadenar dos artículos, el reranker prioriza el chunk que contiene la respuesta dentro del artículo puente, reduciendo el ruido en la ventana de contexto del generador.
- Búsqueda interna en bases documentales japonesas: reordenar resultados de un buscador corporativo cuando las consultas son preguntas naturales y los documentos son fragmentos de artículos o fichas.
- Filtrado de contexto para LLMs con ventana limitada: al seleccionar los mejores chunks con una puntuación calibrada, se reduce el número de tokens enviados al modelo generador y el coste de inferencia.
- Evaluación y depuración de retrievers: usar el reranker como juez de relevancia para medir la calidad de un retriever de primera etapa sobre un corpus japonés.
- Sistemas de atención al cliente con base de conocimiento en japonés: reordenar artículos de ayuda antes de que un LLM componga la respuesta, con la ventaja de que el scoring es barato (encoder de 568M parámetros) frente a un LLM generador.
- Investigación académica en recuperación multihop: el modelo sirve como baseline reproducible y especializado para experimentos de two-hop retrieval en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas numéricas (nDCG, MRR, accuracy) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 2,3 GB de pesos más overhead de activaciones; en float16/bfloat16, alrededor de 1,2 GB; en cuantización de 8 bits, en torno a 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100/H100 no son necesarias para este tamaño, pero aportan throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), Text Embeddings Inference (TEI) si se adapta la cabeza de clasificación, ONNX Runtime, o servidores propios con batching; llama.cpp/Ollama no aplican de forma nativa a este tipo de reranker.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder de 568M parámetros con entradas de hasta 512 tokens, se espera un coste por par bajo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Bunemon/llm2026-bge-reranker-v2-m3-hop-v1 | 567,8 M | 512 | ja | Apache-2.0 | Especializado en two-hop sobre Wikipedia japonesa |
| BAAI/bge-reranker-v2-m3 | 567,8 M | 8192 (según model card del base) | multilingüe | Apache-2.0 | Modelo base, propósito general, sin especialización en two-hop |
| BAAI/bge-reranker-base | ~278 M | 512 | multilingüe | MIT | Alternativa más ligera, menor calidad en tareas complejas |
| jina-reranker-v2-base-multilingual | ~278 M | 1024 | multilingüe | CC BY-NC 4.0 | No apto para uso comercial por licencia |

La comparación de rendimiento numérico no está disponible: el autor no publica métricas frente al modelo base ni frente a alternativas.

## Limitaciones y advertencias

- Especialización estrecha: entrenado para preguntas de dos saltos sobre Wikipedia japonesa; su rendimiento fuera de ese dominio (otros idiomas, otros tipos de documento) no está evaluado.
- Idioma: solo se declara japonés; el multilingüismo del modelo base puede degradarse tras el ajuste fino.
- Ventana de 512 tokens: fragmentos más largos deben truncarse, con riesgo de perder la respuesta.
- Riesgo de sesgo heredado: los datos provienen de Wikipedia japonesa y de auto-wiki-qa, con los sesgos de cobertura y redacción de esas fuentes.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí puede asignar puntuaciones altas a fragmentos incorrectos si el patrón superficial se parece al de entrenamiento.
- Datos de entrenamiento con licencia CC BY-SA 4.0: aunque el modelo se distribuye como Apache-2.0, la procedencia de los datos exige revisar obligaciones de atribución si se redistribuyen derivados del corpus.
- Sin métricas publicadas: no hay evidencia cuantitativa de mejora frente al modelo base, lo que dificulta justificar su uso en producción sin una evaluación propia.
- Modelo de nicho con muy poca tracción (157 descargas, 0 likes en el momento de la consulta): soporte y mantenimiento no garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bunemon/llm2026-bge-reranker-v2-m3-hop-v1
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
