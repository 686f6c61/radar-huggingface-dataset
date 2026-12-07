# ilchats/tatar-ppmi-svd200-word2vec

## Resumen

`ilchats/tatar-ppmi-svd200-word2vec` es un conjunto de vectores de palabras (word embeddings) estáticos para el tártaro (código de idioma `tt`), publicado por el usuario ilchats en Hugging Face. No se trata de un modelo generativo ni de una red neuronal profunda entrenada de extremo a extremo, sino de una representación distribucional clásica: matrices PPMI (positive pointwise mutual information) factorizadas mediante SVD a 200 dimensiones. El artefacto principal es un fichero en formato texto de word2vec con 100 000 formas léxicas del tártaro, cada una representada por 200 números en coma flotante.

El recurso resuelve un problema concreto y poco cubierto: la escasez de representaciones léxicas de calidad para lenguas de bajos recursos como el tártaro, hablado principalmente en Tartaristán (Rusia) por unos cinco millones de personas. Al trabajar a nivel de forma superficial (sin lematización), distingue explícitamente variantes morfológicas como «ат», «атка» y «атлар» como entradas independientes, lo que resulta útil para tareas sensibles a la flexión, típica de una lengua aglutinante como el tártaro.

La relevancia del recurso es acotada pero clara: sirve como componente ligero para similitud léxica, expansión de consultas, agrupamiento de formas o inicialización de capas de embeddings en modelos posteriores. Con un tamaño de repositorio de 0,4 GB y cero descargas registradas en el momento de la consulta, se trata de un artefacto de nicho, sin pipeline declarado ni licencia especificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos por factorización PPMI + SVD (no neuronal) |
| Parámetros totales | no disponible (100 000 vectores × 200 dimensiones = 20 000 000 valores) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de palabras, no de secuencias) |
| Tipos de cuantización | no disponible (formato texto, sin versiones cuantizadas) |
| Idiomas soportados | tártaro (`tt`) |
| Licencia | no disponible |
| Formato de pesos | texto word2vec (`.vec`, no binario); fichero auxiliar TSV de frecuencias |
| Dimensión del vector | 200 |
| Vocabulario | 100 000 formas más frecuentes |
| Frecuencia mínima de forma | 30 apariciones en el corpus |
| Ventana de contexto | 1 y 2 palabras a izquierda y derecha, más inicio y fin de línea |
| Suavizado de contexto | 0,75 (context smoothing) |
| Vecinos considerados | 10 000 formas más frecuentes por posición |

## Arquitectura y entrenamiento

El método no emplea una arquitectura transformer ni redes neuronales. Se construye una matriz de coocurrencias a partir de un corpus de texto en tártaro: para cada forma con frecuencia igual o superior a 30, se cuentan las formas que aparecen a una y a dos palabras de distancia a izquierda y derecha, además de los marcadores de inicio y fin de línea. Los vecinos se restringen a las 10 000 formas más frecuentes, calculados de forma independiente para cada una de las cuatro posiciones (dos a la izquierda, dos a la derecha) y para los límites de línea.

Esos recuentos se transforman en PPMI con suavizado de contexto de 0,75, una técnica estándar para atenuar el sesgo hacia contextos muy frecuentes. La matriz resultante se comprime mediante descomposición en valores singulares (SVD) hasta 200 dimensiones, aplicando la proyección U·√S, que reparte la magnitud de los valores singulares entre los vectores finales. El resultado se serializa en formato texto de word2vec, legible por `gensim.models.KeyedVectors.load_word2vec_format` con `binary=False`. No se documenta el volumen del corpus, la composición de las fuentes ni el número total de tokens procesados.

## Capacidades

- Representación vectorial de 100 000 formas léxicas del tártaro en 200 dimensiones.
- Cálculo de similitud semántica y léxica mediante coseno entre formas (por ejemplo, `most_similar("мәктәп")`).
- Distinción explícita de variantes morfológicas sin lematización: cada forma flexionada es una entrada propia.
- Aportación de frecuencias de corpus por forma mediante el fichero TSV auxiliar, en el mismo orden que los vectores.
- Uso como inicialización de capas de embeddings en modelos posteriores o como característica en pipelines de NLP.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Similitud y vecindad léxica en tártaro: cargar el fichero con gensim y consultar los vecinos más cercanos por coseno para una forma dada, útil para construir tesauros o detectar sinónimos y variantes de uso.
- Expansión de consultas en buscadores sobre corpus tártaros: añadir a una consulta las formas con mayor similitud vectorial para mejorar la cobertura de recuperación, aprovechando que el vocabulario cubre las 100 000 formas más frecuentes.
- Agrupamiento de formas léxicas: aplicar clustering sobre los 200 valores de cada forma para agrupar paradigmas flexivos o campos semánticos afines en el tártaro, dado que el modelo preserva la estructura distribucional del corpus.
- Inicialización de embeddings en modelos supervisados: usar los vectores como punto de partida de la capa de entrada de un clasificador o etiquetador de secuencias para tártaro, reduciendo el coste de entrenamiento desde cero.
- Análisis de frecuencias y cobertura léxica: cruzar los vectores con el TSV de frecuencias para estudiar la distribución del vocabulario del corpus y seleccionar umbrales de corte en tareas posteriores.
- Detección de similitud entre documentos cortos: promediar los vectores de las formas de un texto y comparar medias por coseno para tareas de deduplicación o recuperación aproximada en tártaro.
- Enriquecimiento de recursos lexicográficos: generar candidatos de relaciones léxicas para revisión manual en la construcción de diccionarios o bases terminológicas del tártaro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el fichero de 0,4 GB se carga en memoria RAM sin necesidad de GPU; el cálculo de similitudes es una operación de producto escalar sobre 100 000 vectores de 200 dimensiones.
- VRAM estimada: no aplica; no requiere GPU para el uso previsto.
- GPU recomendadas: no aplica; cualquier GPU serviría únicamente para acelerar búsquedas por lotes mediante bibliotecas como FAISS.
- Cabe en cualquier equipo de consumo: el conjunto completo ocupa del orden de centenares de MB en memoria una vez cargado.
- Opciones de despliegue: `gensim` (carga directa del formato texto), FAISS o Annoy para búsqueda aproximada de vecinos a mayor escala, y exportación a NumPy para integración en pipelines propios.
- Latencia y throughput: no disponibles; dependen del hardware y del método de búsqueda elegido.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Dimensión | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ilchats/tatar-ppmi-svd200-word2vec | PPMI + SVD estático | tártaro | 200 | 100 000 formas | no disponible | Hugging Face |
| fastText (vectores preentrenados) | Skip-gram con subpalabras | multilingüe (incluye lenguas túrquicas) | 300 | millones | MIT (biblioteca); licencia de vectores según distribución | Sitio oficial de fastText |
| Word2vec clásico entrenado ad hoc | Skip-gram / CBOW | según corpus | configurable | según corpus | según entrenamiento | Requiere entrenamiento propio |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo puramente estático: no captura contexto, polisemia ni desambiguación; una misma forma tiene un único vector.
- Sin lematización: las variantes flexivas son entradas separadas, lo que puede fragmentar la señal semántica en lenguas aglutinantes como el tártaro.
- Vocabulario limitado a 100 000 formas y a formas con frecuencia mínima de 30; las palabras raras o fuera de vocabulario no están representadas.
- Corpus de entrenamiento no documentado: se desconoce su composición, dominio y equilibrio, por lo que pueden existir sesgos de dominio no declarados.
- Licencia no especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Sin pipeline declarado ni métricas de evaluación publicadas; no hay evidencia cuantitativa de calidad de los vectores.
- Riesgo de alucinación no aplica al no ser un modelo generativo, pero sí existe riesgo de asociaciones espurias derivadas de la factorización y de la ventana de contexto fija.
- Cero descargas y cero likes en el momento de la consulta: recurso sin validación por parte de la comunidad.
- Fecha de creación y actualización registradas en 2026, lo que conviene verificar antes de asumir el estado del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilchats/tatar-ppmi-svd200-word2vec
- Documentación de gensim para carga de vectores en formato word2vec: https://radimrehurek.com/gensim/models/keyedvectors.html
- Referencia sobre PPMI y SVD para embeddings (Levy y Goldberg, 2014): https://arxiv.org/abs/1405.5397
- FAISS para búsqueda de vecinos a escala: https://github.com/facebookresearch/faiss
