# Milfurion-AI/sustainable-living-bm25

## Resumen

`sustainable-living-bm25` es un recuperador léxico basado en BM25 desarrollado por Milfurion-AI y publicado en Hugging Face bajo el pipeline `text-ranking`. No es un modelo neuronal: se trata de una implementación en Python (fichero `retriever.py`) que puntúa documentos largos mediante coincidencia de términos, sin pesos aprendidos ni entrenamiento. Está especializado en preguntas sobre vida sostenible y trabaja exclusivamente con texto en inglés.

La innovación principal es su definición de "content-word BM25": solo contribuyen a la puntuación las palabras individuales que no aparecen en la lista de stop words en inglés de scikit-learn, y la normalización por longitud emplea el recuento total de palabras y pares adyacentes del documento original. Usa los parámetros estándar k1 = 1.2 y b = 0.75. Su relevancia actual es limitada pero útil como línea base reproducible y ligera (solo CPU) para tareas de recuperación de información en el benchmark BRIGHT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recuperador léxico BM25 (sin red neuronal, sin pesos aprendidos) |
| Parametros totales | 0 (sin parametros entrenados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; recuperacion sobre documentos completos) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (implementacion en codigo Python: `retriever.py`) |

## Arquitectura y entrenamiento

El sistema es un recuperador BM25 implementado en Python puro, pensado para ejecutarse en CPU y sin necesidad de GPU. La indexación y la búsqueda se realizan mediante un script (`retriever.py`) que procesa el corpus por lotes de consultas. La variante "content-word" filtra las stop words en inglés de scikit-learn, de modo que solo las palabras individuales restantes aportan puntuación de coincidencia. La normalización por longitud del documento se calcula con el total de palabras y pares adyacentes del texto original, y los parámetros BM25 son k1 = 1.2 y b = 0.75.

No hay entrenamiento, ajuste fino ni pesos aprendidos: el método es determinista y reproducible. La evaluación se realizó con MTEB 2.10.12 en local, con el benchmark visible durante el desarrollo, lo que el propio autor reconoce e indica que influyó en la selección del método. El script de reproducción (`run_mteb.py`) descarga revisiones fijadas del dataset y genera métricas, los 10 documentos principales por consulta y un digest SHA-256 del código del recuperador.

## Capacidades

- Recuperación y ranking de documentos largos para consultas en inglés sobre vida sostenible.
- Puntuación BM25 con filtrado de stop words en inglés (lista de scikit-learn).
- Normalización por longitud basada en palabras y pares adyacentes del documento.
- Ejecución en CPU sin dependencias de GPU ni de pesos entrenados.
- API de búsqueda en Python: indexación de documentos (`index`) y consulta por lotes con `top_k` (`search`).
- Reproducibilidad completa: script de evaluación MTEB con dataset fijado por revisión y digest del código.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Línea base de recuperación en investigación: sirve como referencia léxica (BM25) frente a recuperadores densos en benchmarks como BRIGHT, permitiendo medir cuánto aporta un modelo neuronal sobre una línea base trivial y reproducible.
- Búsqueda documental en corpus de sostenibilidad: indexar guías, informes o artículos sobre compostaje, reciclaje o eficiencia energética y recuperar los documentos más relevantes para preguntas en inglés.
- Prototipado rápido de sistemas RAG en entornos sin GPU: al ejecutarse en CPU y no requerir pesos, permite validar pipelines de recuperación antes de invertir en un retriever neuronal.
- Filtrado previo en pipelines de atención al cliente: recuperar pasajes candidatos de una base de conocimiento en inglés para que un modelo generativo los use como contexto.
- Evaluación reproducible en CI: el script `run_mteb.py` con dataset fijado por revisión y digest SHA-256 permite integrar comprobaciones de regresión de calidad de recuperación en un pipeline de integración continua.
- Clasificación y enrutado de consultas: usar la puntuación BM25 como señal para decidir si una consulta pertenece al dominio de sostenibilidad antes de pasarla a un sistema más costoso.
- Búsqueda en documentación técnica larga: la normalización por longitud con palabras y pares adyacentes favorece documentos extensos, útil para recuperar secciones de manuales o informes.

## Benchmarks y rendimiento

Resultados autoinformados por el autor en ejecuciones locales de MTEB 2.10.12:

| Tarea y dataset fijado | Consultas | Métrica | Score | Hub ×100 |
|---|---:|---|---:|---:|
| BrightSustainableLivingLongRetrieval (mteb/BRIGHT, rev. c26703e) | 108 | Recall@1 | 0.21019 | 21.019 |

No se han publicado resultados de benchmarks adicionales en la información disponible. El autor advierte que el benchmark estuvo visible durante el desarrollo e influyó en la selección del método, por lo que los resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: 0 GB; el recuperador se ejecuta íntegramente en CPU.
- GPU recomendadas: no aplica (no requiere GPU).
- Cabe en cualquier equipo: funciona en CPU, incluidos portátiles y entornos sin acelerador.
- Opciones de despliegue: script Python (`retriever.py`) con Python 3.12 y dependencias de `requirements.txt`; el entorno de referencia fue macOS arm64. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un recuperador léxico).
- Latencia y throughput: no disponibles. El autor señala que el método escanea el corpus completo por cada lote de consultas, lo que condiciona el coste a medida que crece el corpus.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sustainable-living-bm25 | BM25 léxico (content-word) | 0 | no aplica | no disponible | Hugging Face (Milfurion-AI) |
| BM25 estándar (p. ej. rank_bm25) | BM25 léxico | 0 | no aplica | según implementación | Librerías open source |
| Recuperadores densos MTEB (p. ej. familia BGE, E5) | Transformer con embeddings | cientos de millones | 512–8192 tokens | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento en BRIGHT para estos modelos en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- No captura sinónimos: al ser un método léxico puro, consultas con términos distintos a los del documento no recuperan resultados relevantes.
- Descarta tokens cortos, lo que puede perder coincidencias significativas en dominios técnicos.
- Escanea el corpus completo por cada lote de consultas; el coste escala linealmente con el tamaño del corpus.
- Solo inglés: no hay soporte multilingüe.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Resultados de evaluación autoinformados con el benchmark visible durante el desarrollo, lo que introduce sesgo de selección de método.
- Riesgo de sobreajuste al dominio "sustainable living" y a la tarea concreta de BRIGHT.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Las estadísticas auxiliares indefinidas se almacenan como null y los resultados publicados omiten el texto de consultas y documentos, lo que limita la inspección externa.

## Enlaces

- Hugging Face: https://huggingface.co/Milfurion-AI/sustainable-living-bm25
- Dataset BRIGHT (revisión fijada): https://huggingface.co/datasets/mteb/BRIGHT/tree/c26703e6600d97c579ee2985f16cf307db13ed85
- MTEB: https://github.com/embeddings-benchmark/mteb
- Evidencia de métricas: ./results/BrightSustainableLivingLongRetrieval/metrics.json
- Evidencia top 10: ./results/BrightSustainableLivingLongRetrieval/top10.json
