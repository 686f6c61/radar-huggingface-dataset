# nasrellahkharroubi/DarijaDZ_cbow_128

## Resumen

DarijaDZ_cbow_128 es un conjunto de embeddings de palabras de 128 dimensiones entrenado con el algoritmo word2vec CBOW sobre el corpus DarijaDZ, un conjunto de comentarios de YouTube y TikTok en darija argelina en escritura árabe, arabizi y escritura mixta. Lo desarrolla el usuario Nasrellah Kharroubi y se publica en Hugging Face como pesos safetensors acompañados de un tokenizador SentencePiece de 20.000 piezas unigram.

A diferencia de un modelo generativo, se trata de una matriz de embeddings subword de 20.000 x 128 (2,56 millones de parámetros totales según los metadatos del Hub) pensada como representación léxica reutilizable: la recuperación de un vector consiste en tokenizar la palabra en piezas SentencePiece y promediar sus vectores. Es relevante porque cubre una variedad dialectal con muy pocos recursos publicados, la darija argelina, incluyendo mezcla de escrituras y préstamos del francés, un escenario habitual en redes sociales del Magreb.

El modelo tiene un uso muy especializado: análisis léxico, clasificación de textos cortos, búsqueda por similitud y como inicialización o capa de entrada en modelos posteriores que procesen darija.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | word2vec CBOW (bag of continuous words) sobre piezas subword SentencePiece unigram |
| Parámetros totales | 2.560.000 (matriz 20.000 x 128 de embeddings) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (embeddings de palabra, no generativo) |
| Tipos de cuantización | no disponible (pesos safetensors en punto flotante) |
| Idiomas soportados | arq (darija argelina), con arabizi y préstamos del francés en el corpus |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), más tokenizador `unigram_20000.model` y `config.json` |

## Arquitectura y entrenamiento

Se trata de un word2vec con arquitectura CBOW entrenado con lotes de 256 filas, muestreo negativo con 5 negativos, tasa de aprendizaje 0,002 y subsampling de tokens frecuentes. La unidad no es la palabra completa, sino una pieza subword de un modelo SentencePiece unigram de 20.000 unidades: el vector de una palabra se obtiene promediando los vectores de las piezas que la componen, lo que permite obtener representaciones para formas no vistas exactamente en el vocabulario.

Los datos de entrenamiento proceden del corpus DarijaDZ (comentarios de YouTube y TikTok de argelina en escritura árabe, arabizi y scripts mixtos), tokenizado con el modelo SentencePiece que se distribuye en el propio repositorio. No se documenta el número total de tokens del corpus, la composición exacta del dataset ni la existencia de ajuste posterior con RLHF o DPO (no aplica en un modelo de embeddings).

## Capacidades

- Generación de texto: no (no es un modelo generativo).
- Representación de palabras y piezas subword en darija argelina en 128 dimensiones.
- Similitud semántica por coseno y recuperación léxica mediante vecinos más cercanos.
- Manejo de palabras fuera de vocabulario a nivel de pieza gracias al tokenizador SentencePiece.
- Cobertura de distintas escrituras presentes en el corpus: árabe, arabizi y mezcla de scripts.
- Capacidades multilingües: limitadas al ámbito arq documentado en el repositorio.
- Tool calling, agentes, razonamiento multi-paso o modo de "thinking": no disponibles.

## Casos de uso

- Clasificación de comentarios: promediar los vectores de las piezas de cada comentario y entrenar un clasificador simple (regresión logística, SVM o MLP pequeño) para detectar sentimiento o toxicidad en comentarios argelinos.
- Moderación de contenido en redes sociales: los embeddings permiten construir detectores de similitud léxica sobre comentarios en árabe, arabizi y escritura mixta sin depender de modelos multilingües pesados.
- Búsqueda semántica de palabras o frases cortas: indexar vectores en una librería vectorial para devolver términos relacionados a partir de una consulta en darija.
- Normalización y expansión de consultas: agrupar variantes ortográficas y préstamos del francés mediante similitud de vectores en un pipeline de preprocesado.
- Inicialización de capas de entrada: usar la matriz de 20.000 x 128 como embeddings iniciales congelados o ajustables en modelos supervisados pequeños para tareas de PNL en darija.
- Análisis de tópicos y agrupamiento: aplicar t-SNE, UMAP o k-means sobre los vectores para explorar el vocabulario de un corpus determinado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 20 MB para la matriz completa de 20.000 x 128 en punto flotante; cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: ninguna específica; el modelo puede ejecutarse en CPU sin problemas.
- Cabe en cualquier GPU consumer (GTX, RTX, integradas) y en entornos sin GPU.
- Opciones de despliegue: carga directa con `safetensors.numpy` y SentencePiece en Python; no es aplicable un servidor de inferencia generativa como vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles; la recuperación de un vector implica una llamada a SentencePiece y una media de filas de la matriz, operación de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Dimensión | Vocabulario / unidad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarijaDZ_cbow_128 | 128 | 20.000 piezas SentencePiece unigram | arq (darija argelina) | no disponible | Hugging Face |
| FastText embeddings para árabe | variable (habitualmente 300) | n-gramas de caracteres | árabe estándar | licencia de FastText (MIT) | disponibilidad pública |
| Representaciones multilingües tipo LaBSE o XLM-R | 768 a 1024 | subword multilingüe | decenas de idiomas | licencias públicas (MIT / otras según el modelo) | Hugging Face |

No se dispone de resultados cuantitativos comparativos en la información proporcionada; los modelos de la tabla se incluyen por su categoría y no por una evaluación directa frente a DarijaDZ_cbow_128.

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentación al respecto; el corpus procede de comentarios en redes sociales, lo que puede introducir sesgos de registro, de género o de temas virales en los vectores.
- Riesgo de alucinación: no aplica en sentido generativo, pero la similitud de vectores puede devolver asociaciones engañosas sin datos de validación.
- Limitaciones de idioma y cobertura: el modelo cubre arq y mezcla de scripts del corpus; su comportamiento en árabe estándar, bereber u otros dialectos no está documentado.
- Restricciones de licencia para uso comercial: la licencia no está disponible en el repositorio; no se debe usar comercialmente sin aclararla con el autor.
- Caveats para producción: el repositorio tiene 23 descargas y ningún "like", lo que indica una validación externa mínima; el número de tokens del corpus no está publicado; la operación de recuperar vectores requiere replicar exactamente el tokenizador `unigram_20000.model`; el proceso de ve.cuidados de las piezas SentencePiece no está documentado para contextos fuera de los datos originales.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nasrellahkharroubi/DarijaDZ_cbow_128
- Dataset de entrenamiento: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Perfil del autor: https://huggingface.co/nasrellahkharroubi
- Paper o blog adicional: no disponible.
