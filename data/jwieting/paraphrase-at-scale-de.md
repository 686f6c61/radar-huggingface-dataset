# jwieting/paraphrase-at-scale-de

## Resumen

`jwieting/paraphrase-at-scale-de` es un codificador de frases parafrástico para alemán publicado junto al artículo *Paraphrastic Representations at Scale* (Wieting et al., EMNLP 2022, arXiv:2104.15114) y redistribuido por el autor original en Hugging Face. Su objetivo es mapear frases con el mismo significado a puntos cercanos en un espacio vectorial de 1024 dimensiones, de modo que la similitud semántica se reduzca a un producto escalar o a una búsqueda por vecino más cercano.

La arquitectura es deliberadamente mínima: una tabla de embeddings de 67.204 entradas entrenada con SentencePiece y un *mean pooling* sobre los tokens supervivientes. No hay capas de atención ni codificador transformer; el pase hacia delante es una consulta a la tabla y una media. Según el artículo, este esquema supera a codificadores mucho más pesados en similitud semántica fuera de dominio y permite codificar miles de frases por segundo en CPU.

Su relevancia actual es doble: por un lado, es un artefacto de referencia para evaluar técnicas de recuperación y parafraseo multilingüe con coste computacional casi nulo; por otro, sirve como línea base reproducible frente a los codificadores neuronales densos modernos. El repositorio ocupa 0,3 GB e incluye una equivalencia numérica verificada frente al checkpoint original (desviación máxima absoluta 0,000e+00 en 2.009 frases).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Media de embeddings de palabras (SentencePiece + mean pooling), sin transformer |
| Parámetros totales | no disponible (una única matriz `embedding.weight` de 67.204 × 1024) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (sin ventana de atención; la media se aplica sobre todos los tokens de la frase) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | alemán (de); entrenado con bitexto alemán-inglés |
| Licencia | BSD-3-Clause |
| Formato de pesos | pesos de sentence-transformers (state_dict con un tensor `embedding.weight`, cargado desde el repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un codificador por media de embeddings: se tokeniza la frase con SentencePiece en minúsculas, se consulta la fila correspondiente de la tabla de 67.204 entradas y se promedia el vector resultante. El vocabulario es un superconjunto del vocabulario SentencePiece de 50.000 piezas, por lo que parte de las filas no son alcanzables con el tokenizador distribuido; se conservan para que los pesos sean idénticos byte a byte a la publicación original. El preprocesado reproduce exactamente las condiciones de entrenamiento: minúsculas antes y después de SentencePiece, tokenización de Moses desactivada, los tokens fuera de vocabulario se descartan por completo (no se mapean a un vector desconocido y no cuentan en el denominador de la media) y, si no sobrevive ningún token, se usa la fila única `UUUNKKK`.

El entrenamiento se realizó sobre 6,47 millones de pares de texto paralelo alemán-inglés, y el checkpoint distribuido corresponde a la época 25. El artículo no detalla la composición completa del conjunto de datos ni si hubo etapas de ajuste con RLHF o DPO; sí indica que Tatoeba se excluyó del entrenamiento, lo que permite usarlo como dominio de evaluación realmente reservado. El modelo se publica como soporte de los resultados del artículo y viene acompañado en el repositorio por el fichero `paraphrase_sp.py`, de aproximadamente cien líneas y con `sentencepiece` como única dependencia, necesario porque el comportamiento de descarte de desconocidos no está implementado en los módulos estándar de sentence-transformers.

## Capacidades

- Codificación de frases en vectores densos de 1024 dimensiones para similitud semántica.
- Detección de paráfrasis y duplicados semánticos a nivel de frase.
- Recuperación por similitud vectorial (búsqueda semántica, vecino más cercano) en alemán.
- Similitud semántica entre alemán e inglés al proceder de bitexto alemán-inglés, aunque el tokenizador y la etiqueta de idioma oficial son solo `de`.
- Inferencia extremadamente rápida en CPU (miles de frases por segundo) y determinista.
- Sin soporte de tool calling ni function calling: es un modelo de embeddings, no generativo.
- Sin modo de razonamiento, sin visión, sin audio y sin ejecución de agentes.

## Casos de uso

- Deduplicación de corpus alemanes: codificar títulos, artículos o reseñas y agrupar vectores con un umbral de similitud para eliminar contenido redundante a coste prácticamente nulo.
- Búsqueda semántica en catálogos de documentación: indexar cada documento como un vector de 1024 dimensiones y resolver consultas por producto escalar con latencia de microsegundos.
- Detección de paráfrasis en conjuntos de evaluación: comparar pares de frases con la métrica Tatoeba (error rate × 100) y verificar resultados reproducibles frente al artículo, dado que el artefacto coincide con el número publicado.
- Clasificación de texto por vecino más cercano: construir el índice con los embeddings del modelo y etiquetar nuevas frases mediante prototipos, sin necesidad de entrenar un clasificador.
- Análisis de cobertura de traducciones: al estar entrenado con bitexto alemán-inglés, se puede usar para comprobar si una frase alemana y su traducción candidata al inglés quedan próximas en el espacio común.
- Línea base en experimentos de sentence embeddings: comparar cualquier codificador neuronal nuevo con este modelo trivial en similitud fuera de dominio y medir el coste de la caja negra frente a una media de palabras.
- Extracción de consultas frecuentes: agrupar logotipos o consultas de usuario mediante clustering sobre los embeddings para detectar intenciones repetidas.

## Benchmarks y rendimiento

| Benchmark | Artículo | Este artefacto | Diferencia |
|---|---|---|---|
| Tatoeba (error rate × 100, 1.000 pares, media de ambas direcciones) | 1,5 | 1,50 | +0,00 |

SemEval 2017 no tiene pista para alemán, por lo que Tatoeba es el único número publicado contra el que puede verificarse. En la comprobación de equivalencia de empaquetado sobre 2.009 frases reales, la desviación máxima absoluta es 0,000e+00, la desviación media absoluta es 0,000e+00 y la similitud coseno mínima por vector es 1,000000000000. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria necesaria: aproximadamente 0,3 GB para el repositorio; la matriz de embeddings es la práctica totalidad del peso, por lo que el modelo cabe en cualquier CPU y en cualquier GPU con más de 1 GB de VRAM.
- GPU recomendadas: no se requiere GPU; funciona en CPU sin problemas. En caso de usar GPU, cualquier modelo consumer (GTX 1060, RTX 3060, RTX 4090) resulta sobradamente suficiente.
- Cabe en GPU consumer: sí, en todas, incluidos dispositivos con 1-2 GB de memoria.
- Opciones de despliegue: `sentence-transformers`, PyTorch estándar, exportación a formatos de tracking de vectores (FAISS, hnswlib) o transformación del tensor `embedding.weight` a NumPy para inferencia sin framework. No hay formato GGUF ni opciones de cuantización documentadas.
- Latencia y throughput: el artículo destaca que es capaz de codificar miles de frases por segundo en CPU, gracias a que el pase hacia delante es una consulta a la tabla y una media; no se proporcionan cifras exactas de latencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jwieting/paraphrase-at-scale-de | Matriz 67.204 × 1024 | no disponible | Tatoeba 1,50 (error × 100) | BSD-3-Clause | Hugging Face, 0 descargas |
| Artetxe y Schwenk (2019), mencionado en la model card | no disponible | no disponible | Tatoeba (referencia comparativa) | no disponible | no disponible |
| LaBSE (Feng et al., 2022) | no disponible | 512 en el original | no disponible | Apache-2.0 | Hugging Face, ampliamente usado |
| mUSE / Reimers et al. (2020) | tens of millions | 128 | no disponible | Apache-2.0 | Hugging Face, ampliamente usado |
| multilingual-MiniLM / paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 128 | no disponible | Apache-2.0 | Hugging Face |

La comparativa debe leerse con cautela: los datos de Artetxe y Schwenk, LaBSE y modelos tipo MiniLM no proceden de la información proporcionada, salvo la mención a Artetxe y Schwenk como trabajo previo que no excluyó Tatoeba del entrenamiento. No se han publicado en la información disponible comparativas numéricas de este artefacto frente a codificadores transformer modernos.

## Limitaciones y advertencias

- El modelo solo se distribuye con la etiqueta de idioma `de`; aunque se entrenó con bitexto alemán-inglés, no está garantizado su comportamiento en otros idiomas.
- La media de embeddings no captura el orden de las palabras, la negación ni la estructura sintáctica; puede confundir frases con alto solapamiento léxico pero significado contrario.
- Los tokens fuera de vocabulario se descartan y no cuentan en la media, de modo que una frase compuesta mayoritariamente por desconocidos acaba en la fila `UUUNKKK` y produce un vector poco informativo; una implementación estándar de mean pooling daría resultados distintos.
- Es necesario cargar el modelo con `trust_remote_code=True`, lo que ejecuta el fichero `paraphrase_sp.py` del repositorio; conviene revisar ese código en entornos de producción.
- Las etiquetas descriptivas son limitadas: no hay tool calling ni razonamiento multi-paso, y el contexto está implícitamente limitado por la longitud de la frase, no por una ventana de atención.
- El repositorio tiene 0 descargas y 0 *likes*, y la descarga principal original (`phontron.com/data/paraphrase-at-scale.zip`) devuelve una página HTML de error; los pesos proceden de una copia local del archivo del 12 de mayo de 2021, por lo que la trazabilidad depende de esa copia.
- La licencia BSD-3-Clause permite uso comercial con obligación de mantener el aviso de copyright, sin garantía.
- No se han documentado análisis de sesgos; el corpus de entrenamiento procede de bitexto paralelo y heredará los sesgos de las fuentes originales.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-de
- Artículo: https://arxiv.org/abs/2104.15114
- Código de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
