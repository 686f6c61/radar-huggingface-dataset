# kkalyfo/geopres-gte-multilingual-base-32

## Resumen

`kkalyfo/geopres-gte-multilingual-base-32` no es un modelo de lenguaje, sino una matriz de proyección lineal (`W`, de 32 x 768) publicada en Hugging Face por el usuario kkalyfo y entrenada con el método GeoPres. Su función es reducir de 768 a 32 dimensiones los embeddings producidos por el modelo congelado `Alibaba-NLP/gte-multilingual-base`, conservando las distancias euclídeas por pares entre ellos. Es, por tanto, un artefacto de post-procesado de embeddings, no un encoder completo: el backbone no está incluido en el repositorio y debe descargarse aparte.

El proyecto se asocia al artículo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv 2612.29450, aceptado en EACL 2027) y a la librería de Python `geopres`, que ofrece tanto la pipeline completa de codificación y reducción como una interfaz de solo proyección sobre embeddings ya calculados. La relevancia actual es de tipo práctico: reducir 768 a 32 dimensiones supone una compresión de 24x en el vector almacenado, lo que reduce de forma directa el coste de memoria y de ancho de banda en bases de datos vectoriales y búsqueda semántica a gran escala.

El repositorio es de tamaño 0.0 GB, no declara licencia, idiomas ni pipeline, y presenta un uso muy bajo en la plataforma (37 descargas, 0 likes). Las capacidades lingüísticas heredadas dependen exclusivamente del backbone multilingüe subyacente, no de este artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección lineal (matriz `W` de 32 x 768); backbone transformer congelado `Alibaba-NLP/gte-multilingual-base` |
| Parametros totales | No disponible (el repositorio contiene únicamente la matriz de proyección; 24.576 valores) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone, no declarada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (multilingüe según el nombre del backbone, no declarado para este artefacto) |
| Licencia | No disponible |
| Formato de pesos | Pesos gestionados por la librería `geopres` (`from_pretrained`); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto consiste en un mapa lineal `W` de dimensión 32 x 768 entrenado con GeoPres para preservar las distancias euclídeas por pares entre los embeddings de `Alibaba-NLP/gte-multilingual-base`. El backbone está congelado y no se incluye en el repositorio: la inferencia se reduce a una única multiplicación de matrices, tal y como indica la propia model card.

La model card no detalla el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de alineación como RLHF o DPO. Tampoco se especifica el procedimiento de optimización de `W` (función de pérdida exacta, hiperparámetros o tamaño del conjunto de calibración). El único requisito documentado es que la entrada sean embeddings de `Alibaba-NLP/gte-multilingual-base` calculados con el mismo pooling, normalización y prefijos que los datos de entrenamiento, lo que implica que cualquier desviación en el pipeline de codificación degrada la fidelidad de la proyección.

## Capacidades

- Proyección de embeddings de 768 a 32 dimensiones mediante una multiplicación de matrices.
- Preservación explícita de distancias euclídeas por pares (objetivo de entrenamiento de GeoPres), orientada a tareas que dependen de similitud geométrica y no solo del ranking coseno.
- Interfaz dual: pipeline completa (`GeoPres.from_pretrained(...).embed(...)`, que codifica y reduce) y proyección aislada (`Projection.from_pretrained(...).project(embeddings)`), sin descargar el backbone.
- Compatibilidad con embeddings precalculados procedentes de TEI, bases de datos vectoriales o trabajos por lotes.
- No realiza generación de texto, razonamiento, código, matemáticas, tool calling ni razonamiento multi-paso.
- No soporta agentes ni funciones.
- Capacidades multilingües: heredadas del backbone GTE multilingüe, no verificadas ni declaradas para este artefacto.
- No dispone de modo de razonamiento ni de etiquetas think, ni de visión ni audio.

## Casos de uso

- Búsqueda semántica con almacenamiento reducido: aplicar `Projection.project` sobre un índice de embeddings GTE multilingüe ya indexado para pasar de 768 a 32 dimensiones y multiplicar por 24 la densidad de vectores almacenados, manteniendo la ordenación por similitud sin reindexar desde el texto.
- Recuperación aumentada en memoria en el edge: codificar con el backbone en un servidor y desplegar solo la matriz de proyección en dispositivos con memoria limitada, ya que la inferencia es una sola multiplicación de matrices sin carga del transformer.
- Deduplicación y clustering de grandes corpus: la preservación de distancias euclídeas por pares hace que las métricas geométricas (por ejemplo, agrupamiento aglomerativo o detección de duplicados por umbral de distancia) sean aplicables directamente sobre los vectores de 32 dimensiones.
- Pipelines de migración de vector stores: proyectos con embeddings GTE almacenados en una base vectorial pueden reducir sus vectores sin volver a codificar el corpus, siempre que se respeten el pooling, la normalización y los prefijos del entrenamiento.
- Evaluación comparativa de reducción dimensional: al ser una matriz aislada de 32 x 768, sirve como punto de referencia en experimentos sobre pérdida de calidad por compresión frente a otras técnicas de reducción post-hoc.
- Selección previa en búsqueda a dos etapas: filtrar candidatos con los vectores de 32 dimensiones y reordenar los mejores con los embeddings completos de 768, combinando bajo coste de memoria y precisión final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (nDCG, recall@k), de preservación de distancias (correlación de Spearman, error relativo de distancias) ni comparativas con otros métodos de reducción.

## Requisitos de hardware

- El artefacto de proyección es una matriz de 32 x 768 (24.576 valores en coma flotante, menos de 100 KB en FP32); su huella en VRAM es despreciable.
- CPU con AVX es suficiente para el modo `Projection`, y no requiere GPU.
- Para el modo `GeoPres` completo se necesita además cargar `Alibaba-NLP/gte-multilingual-base`, un transformer base multilingüe (tamaño exacto no disponible en la información proporcionada); cabe con holgura en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 con cuantización o FP16.
- Despliegue: la librería oficial es `geopres` (`pip install geopres`). vLLM, llama.cpp, Ollama y TGI no son aplicables a este artefacto, porque no es un modelo generativo ni GGUF.
- Latencia y throughput: no disponibles. Por construcción, el coste del modo `Projection` equivale a una multiplicación de matrices `(n, 768) x (768, 32)`.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `kkalyfo/geopres-gte-multilingual-base-32` | Proyeccion lineal GeoPres sobre GTE multilingue | 32 | Matriz 32 x 768 (backbone congelado no incluido) | No disponible | No disponible | HF, 37 descargas, 0 likes |
| `Alibaba-NLP/gte-multilingual-base` | Encoder de embeddings | 768 | No disponible en la informacion | No disponible | No disponible en la informacion | Backbone de referencia obligatorio |
| PCA truncado sobre embeddings GTE | Metodo estadistico de reduccion | Configurable (32) | Matriz 32 x 768 | No aplica | No aplica | Implementacion propia |
| Matryoshka Representation Learning (reduccion anidada) | Entrenamiento de embeddings con dimensiones anidadas | Configurable | No disponible | No disponible | No disponible | Requiere un modelo entrenado especificamente con MRL |

La comparativa con alternativas concretas no puede cerrarse con datos de la información proporcionada: no se dispone de resultados de rendimiento ni de la licencia del artefacto, por lo que la elección frente a PCA o a embeddings Matryoshka no puede justificarse numéricamente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite prompting, tool calling ni razonamiento.
- El backbone no está incluido; sin `Alibaba-NLP/gte-multilingual-base` no hay codificación de texto.
- La proyección solo es válida si la entrada se ha calculado con el mismo pooling, normalización y prefijos que los datos de entrenamiento de `W`; cualquier cambio en el pipeline invalida la preservación de distancias.
- La licencia no está declarada, lo que impide asumir uso comercial sin consultar al autor y a la licencia del backbone.
- Los idiomas no están declarados para este artefacto, por lo que no hay garantía explícita de cobertura multilingüe más allá del backbone.
- La compresión de 768 a 32 dimensiones introduce pérdida de información que la model card no cuantifica; no se han publicado métricas de calidad tras la reducción.
- No hay sesgos documentados ni evaluaciones de robustez, ni advertencias sobre alucinación (no aplica a generación), pero la ausencia de cualquier evaluación es en sí misma un riesgo para producción.
- Los resultados respecto a la línea base de 768 dimensiones se desconocen, por lo que no se recomienda reemplazar el backbone en tareas sensibles a la precisión sin validación propia.
- El historial de la plataforma (37 descargas, 0 likes, creado en noviembre de 2026) indica un artefacto muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-32
- Backbone de referencia: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Articulo: https://arxiv.org/abs/2612.29450 (On Post-Hoc Dimensionality Reduction of Text Embeddings, EACL 2027)
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
