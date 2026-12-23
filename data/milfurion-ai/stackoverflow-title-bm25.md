# Milfurion-AI/stackoverflow-title-bm25

## Resumen

`Mifurion-AI/stackoverflow-title-bm25` es un recuperador (retriever) léxico basado en BM25 con ponderación por título, diseñado para rankear documentos largos de Stack Overflow ante consultas técnicas. No es un modelo neuronal: no contiene pesos aprendidos ni requiere entrenamiento, y se ejecuta en CPU mediante un script Python (`retriever.py`) incluido en el repositorio. El autor es Milfurion-AI y el repositorio se publica en Hugging Face con la etiqueta de pipeline `text-ranking`.

La idea central es que, en preguntas de Stack Overflow, la primera línea suele resumir el problema mientras el cuerpo contiene código y logs. El sistema asigna una unidad extra de IDF a cada palabra distinta y a cada par de palabras adyacentes de esa primera línea, y puntúa con BM25 estándar (k1 = 1,2; b = 0,75). El parser descarta nombres de un solo carácter y puntuación, y advierte de que la primera línea puede ser texto repetitivo o plantilla.

Su relevancia es acotada pero práctica: sirve como línea base de recuperación léxica sin coste de GPU, útil para comparar frente a retrievers densos en tareas de recuperación de documentos largos (BRIGHT) y para desplegar búsqueda sobre corpus técnicos en entornos con recursos limitados. Solo soporta inglés y no se ha publicado información sobre licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Recuperador léxico BM25 con ponderación por título (sin red neuronal) |
| Parámetros totales | 0 (no tiene pesos aprendidos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo generativo; indexa documentos completos) |
| Tipos de cuantización | No aplica (no hay pesos que cuantizar) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | No aplica; implementación en código Python (`retriever.py`) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. El sistema es un índice invertido con puntuación BM25 clásica (k1 = 1,2, b = 0,75) al que se añade una señal estructural: la primera línea del documento (habitualmente el título de la pregunta) aporta un peso IDF adicional por cada término distinto y por cada bigrama adyacente presente en ella. El parser elimina tokens de un solo carácter y signos de puntuación antes de construir las características dispersas.

La implementación calcula características dispersas para un lote de consultas y recorre el corpus completo para cada lote, lo que implica un coste de búsqueda lineal en el tamaño del corpus por lote. No hay fases de preentrenamiento, ajuste fino, RLHF ni DPO. El autor indica explícitamente que el benchmark BRIGHT estuvo visible durante el desarrollo e influyó en la selección del método, por lo que los resultados deben interpretarse como autoinformados y potencialmente optimistas.

## Capacidades

- Recuperación y ranking de documentos largos en inglés mediante coincidencia léxica ponderada.
- Ponderación específica de la primera línea del documento (título) mediante IDF extra por término y por bigrama.
- Ejecución en CPU sin dependencias de GPU ni modelos preentrenados.
- Indexación de corpus arbitrarios mediante la API `Retriever.index()` y búsqueda con `Retriever.search()` y parámetro `top_k`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda interna sobre exportaciones de Stack Overflow o foros técnicos: el retriever indexa preguntas y respuestas y devuelve los documentos más relevantes para una consulta técnica, aprovechando que el título pondera los términos clave del problema.
- Línea base para evaluar retrievers densos: al no requerir GPU ni entrenamiento, sirve como referencia léxica en experimentos de recuperación sobre BRIGHT u otros benchmarks de documentos largos.
- Recuperación previa a un pipeline RAG en dominios técnicos con vocabulario muy específico (nombres de API, errores, identificadores), donde la coincidencia exacta de términos suele ser crítica.
- Asistencia a desarrolladores en herramientas internas de documentación: localizar fragmentos de código o discusiones relevantes a partir de una descripción del error.
- Filtrado de candidatos en sistemas de soporte técnico: reducir un corpus grande a los k documentos más probables antes de aplicar un reranker neuronal más costoso.
- Despliegue en entornos sin GPU o con restricciones de memoria: el índice y la búsqueda se ejecutan íntegramente en CPU con Python 3.12.
- Detección de preguntas duplicadas o relacionadas en plataformas de preguntas y respuestas, comparando títulos y cuerpos mediante BM25 ponderado.

## Benchmarks y rendimiento

| Tarea y dataset fijado | Consultas | Métrica | Puntuación | Hub ×100 | Evidencia |
|---|---:|---|---:|---:|---|
| BrightStackoverflowLongRetrieval (revisión c26703e6) | 117 | Recall@1 | 0,27350 | 27,350 | `results/BrightStackoverflowLongRetrieval/metrics.json` y `top10.json` |

Los resultados son ejecuciones locales autoinformadas con MTEB 2.10.12. El benchmark estuvo visible durante el desarrollo e informó la selección del método. El ranking usa únicamente texto de consulta y documento, sin etiquetas de relevancia. No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el sistema funciona en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo con CPU y memoria suficiente para almacenar el índice del corpus; el consumo de RAM escala con el tamaño del corpus indexado.
- Opciones de despliegue: script Python propio (`retriever.py`) con Python 3.12 y dependencias en `requirements.txt`. No hay integración documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles. La implementación escanea el corpus completo por lote de consultas, por lo que el coste por lote crece linealmente con el número de documentos.
- Entorno de referencia declarado por el autor: macOS arm64.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa de la categoría:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Milfurion-AI/stackoverflow-title-bm25 | BM25 ponderado por título | 0 | No aplica | No disponible | Hugging Face |
| BM25 estándar (p. ej. Pyserini/Lucene) | Recuperador léxico | 0 | No aplica | Según implementación | Amplia |
| Retrievers densos tipo BGE/E5 | Transformer bi-encoder | Cientos de millones | 512-8192 tokens | Variable | Hugging Face |

La ventaja diferencial de este modelo frente a BM25 estándar es la ponderación de la primera línea del documento; frente a los retrievers densos, su coste computacional nulo en inferencia y su comportamiento predecible en coincidencia exacta de términos.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evaluación en otros idiomas.
- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido.
- Los resultados de benchmark son autoinformados y el benchmark BRIGHT estuvo visible durante el desarrollo, lo que introduce riesgo de sobreajuste al conjunto evaluado.
- El parser descarta nombres de un solo carácter y puntuación, lo que puede perder términos relevantes en consultas con identificadores cortos.
- La primera línea del documento puede ser texto repetitivo o plantilla, lo que degrada la ponderación por título en esos casos.
- La búsqueda escanea el corpus completo por lote de consultas; no es adecuada para corpus muy grandes sin optimizaciones adicionales de indexación.
- No captura sinonimia ni paráfrasis más allá de la coincidencia léxica y de bigramas.
- No hay información sobre sesgos, pues no es un modelo generativo; el riesgo de alucinación no aplica, pero sí el de recuperar documentos léxicamente similares pero semánticamente irrelevantes.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Milfurion-AI/stackoverflow-title-bm25
- Dataset BRIGHT (revisión fijada): https://huggingface.co/datasets/mteb/BRIGHT/tree/c26703e6600d97c579ee2985f16cf307db13ed85
- MTEB 2.10.12: https://github.com/embeddings-benchmark/mteb
