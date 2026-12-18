# ilchats/tatar-ppmi-svd200-word2vec

## Resumen

`ilchats/tatar-ppmi-svd200-word2vec` es un conjunto de vectores de palabras (word embeddings) para la lengua tártara, publicado por el usuario ilchats en Hugging Face. No se trata de un modelo neuronal generativo, sino de una representación estática de palabras obtenida mediante técnicas clásicas de procesamiento del lenguaje natural: matriz de coocurrencia PPMI (positive pointwise mutual information) seguida de descomposición en valores singulares (SVD) truncada a 200 dimensiones.

El recurso contiene las 100 000 formas de palabra tártaras más frecuentes, cada una representada por un vector de 200 números en formato de texto word2vec. Las formas aparecen en minúsculas y sin lematizar, por lo que «ат», «атка» y «атлар» son entradas distintas. El repositorio incluye además un fichero TSV con las frecuencias de cada forma en el corpus de origen.

Es relevante como recurso lingüístico ligero (0,2 GB) para el tártaro, una lengua túrquica con recursos computacionales escasos, y como ejemplo de pipeline reproducible de embeddings estáticos (PPMI + SVD) sin dependencia de modelos neuronales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos por PPMI + SVD truncada (sin red neuronal) |
| Parametros totales | 100 000 vectores x 200 dimensiones (20 millones de valores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de contexto) |
| Tipos de cuantizacion | no disponible (vectores en texto plano, sin cuantización) |
| Idiomas soportados | tt (tártaro) |
| Licencia | no disponible |
| Formato de pesos | texto word2vec (`.vec`, binario=false) y TSV de frecuencias |

## Arquitectura y entrenamiento

El recurso no emplea una arquitectura neuronal. Para cada forma de palabra se calculó una matriz de coocurrencia contando qué formas aparecen a una distancia de hasta cinco palabras a izquierda y derecha, sin considerar la posición. El vocabulario de vecinos se restringió a las 10 000 formas más frecuentes.

Los recuentos se transformaron en PPMI con suavizado de contexto de 0,75 (context smoothing), y la matriz resultante se comprimió mediante SVD truncada a 200 dimensiones, usando la factorización U·√S. El resultado son 100 000 vectores de 200 componentes para las formas más frecuentes del corpus tártaro. No se aplicó lematización: las formas superficiales se tratan como entradas independientes. La similitud entre palabras se mide por coseno.

## Capacidades

- Representación vectorial estática de 100 000 formas de palabra tártaras en 200 dimensiones.
- Cálculo de similitud semántica y sintáctica mediante distancia coseno (`most_similar` en gensim).
- Agrupación y visualización de palabras por vecindad en el espacio vectorial.
- Fichero auxiliar de frecuencias (`tat_ppmi_svd200_100k_frequencies.tsv`) para ponderar o filtrar vocabulario.
- Carga directa con `gensim.models.KeyedVectors.load_word2vec_format` en formato texto.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Procesamiento de lenguaje natural en tártaro: servir como capa de embeddings de entrada para clasificadores de texto, etiquetado de secuencias o análisis de sentimiento en una lengua con pocos recursos.
- Búsqueda semántica léxica: indexar documentos tártaros y recuperar por similitud coseno entre formas de palabra, útil en motores de búsqueda o sistemas de preguntas frecuentes.
- Análisis exploratorio de corpus: estudiar vecindades semánticas y relaciones entre formas (por ejemplo, familias morfológicas alrededor de una raíz) para investigación lingüística.
- Ponderación de vocabulario: combinar los vectores con el TSV de frecuencias para construir listas de palabras clave o filtrar términos raros en pipelines de preprocesado.
- Inicialización de modelos neuronales: usar los vectores como inicialización de la capa de embeddings en modelos pequeños de tártaro cuando no hay embeddings preentrenados disponibles.
- Detección de similitud y deduplicación de textos: comparar documentos agregando los vectores de sus formas para detectar duplicados o agrupar noticias en tártaro.
- Enriquecimiento de sistemas de recuperación de información: expansión de consultas con los vecinos más próximos de cada término.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; los 20 millones de valores en texto ocupan aproximadamente 0,2 GB en disco y una cantidad similar en memoria RAM al cargarse en gensim.
- GPU recomendadas: no es necesario GPU; la carga y las consultas de similitud se ejecutan en CPU.
- Cabe en cualquier equipo consumer: basta con RAM suficiente para cargar el fichero (del orden de varios cientos de MB) y Python con gensim.
- Opciones de despliegue: carga directa con gensim (`KeyedVectors.load_word2vec_format`) o conversión a otros formatos de vectores estáticos; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; al tratarse de búsquedas de vecinos sobre 100 000 vectores de 200 dimensiones, las consultas son rápidas en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones | Vocabulario | Idioma | Licencia |
|---|---|---|---|---|---|
| ilchats/tatar-ppmi-svd200-word2vec | PPMI + SVD estático | 200 | 100 000 formas | tt | no disponible |
| fastText (vectores para tártaro) | Skip-gram/CBOW con subpalabras | 300 (típico) | variable | multilingüe | MIT (código) / CC-BY-SA (vectores) |
| Word2Vec entrenado ad hoc | Skip-gram/CBOW | configurable | configurable | tt | según entrenamiento |

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada; la comparación anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no responde preguntas ni ejecuta herramientas.
- Sin lematización: las formas superficiales se tratan por separado, lo que limita la generalización morfológica en una lengua aglutinante como el tártaro.
- Ventana de coocurrencia fija de hasta cinco palabras y vecinos restringidos a las 10 000 formas más frecuentes: sesgo hacia vocabulario frecuente y pérdida de contexto largo.
- Cobertura limitada a las 100 000 formas más frecuentes; las palabras raras quedan fuera.
- Sesgos heredados del corpus de origen, cuya composición y tamaño no se detallan en la información disponible.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Al ser vectores estáticos, no capturan polisemia ni contexto dependiente de la frase.
- El repositorio no incluye pipeline ni código de entrenamiento, solo los ficheros resultantes.

## Enlaces

- Hugging Face: https://huggingface.co/ilchats/tatar-ppmi-svd200-word2vec
- gensim (carga de vectores word2vec): https://radimrehurek.com/gensim/models/keyedvectors.html
