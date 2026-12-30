# jwieting/paraphrase-at-scale-ru

## Resumen

`jwieting/paraphrase-at-scale-ru` es un codificador de frases parafrásticas ruso-inglés publicado como artefacto reproducible del trabajo *Paraphrastic Representations at Scale* (Wieting et al., EMNLP 2022, arXiv:2104.15114). El modelo convierte una frase en un vector de 1024 dimensiones de forma que las frases con el mismo significado quedan próximas en el espacio de embeddings, lo que permite tareas de similitud semántica y recuperación de paráfrasis.

La arquitectura es deliberadamente mínima: una tabla de embeddings de SentencePiece y un promedio (mean pooling) sobre los tokens supervivientes. Todo el `state_dict` es un único tensor, `embedding.weight`, con vocabulario de 55.489 piezas SentencePiece. Se entrenó sobre 9,09 millones de pares bilingües ruso-inglés, con el checkpoint de la época 25.

Su relevancia práctica está en el coste: al ser una búsqueda en tabla más una media, codifica miles de frases por segundo en CPU y, según el artículo, supera en similitud semántica fuera de dominio a codificadores mucho más pesados. Este repositorio reconstruye los pesos originales (el enlace principal de descarga del artículo está caído) y verifica que la salida coincide con el codificador original con desviación absoluta máxima de 0,000e+00 sobre 2.009 frases reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Promedio de palabras: embeddings SentencePiece + mean pooling |
| Parametros totales | No disponible (la model card no lo indica; el único tensor es `embedding.weight` de 55.489 x 1024, aproximadamente 56,8 M de entradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay ventana de contexto: se promedia sobre todos los tokens de la frase) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ruso (entrenado con pares ruso-inglés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | Checkpoint de sentence-transformers con un único tensor `embedding.weight`; tokenizador SentencePiece |
| Dimension de los embeddings | 1024 |
| Vocabulario | 55.489 piezas SentencePiece (superconjunto del vocabulario SentencePiece de 50.000) |
| Tokenizador | SentencePiece con minusculización y descarte de tokens desconocidos |
| Tamano del repositorio | 0,2 GB |
| Datos de entrenamiento | 9,09 millones de pares ruso-inglés; checkpoint de la época 25 |

## Arquitectura y entrenamiento

El modelo es un codificador de bolsa de palabras sin contexto. Cada token se busca en la tabla `embedding.weight`, los tokens fuera del vocabulario se descartan por completo y el vector final es la media sobre los tokens restantes. No hay capas de atención, transformer ni RNN: el paso hacia delante es una consulta a tabla y una media. El artículo argumenta que esta simplicidad es una ventaja, no una limitación, porque reduce el coste de inferencia y generaliza mejor fuera de dominio en tareas de similitud semántica.

El entrenamiento usa 9,09 millones de pares ruso-inglés y el artefacto publicado corresponde a la época 25. El preprocesado aplicado es el exacto del código fuente: minusculización antes y después de SentencePiece (`args.lower_case=1`), tokenización con `EncodeAsPieces`, tokenización de Moses desactivada (`args.tokenize=0`) y, de forma destacada, descarte total de tokens desconocidos (`zero_unk=1`), que no contribuyen ni al vector ni al denominador de la media. Si todos los tokens se descartan, se recurre a la fila única `UUUNKKK`. Este detalle es importante porque la mayoría de implementaciones de promedio mapean desconocidos a un vector unk, lo que calcula una función distinta. La evaluación publicada usa el corpus Tatoeba, excluido explícitamente del entrenamiento según el artículo.

## Capacidades

- Generación de embeddings de frases de 1024 dimensiones para similitud semántica y detección de paráfrasis.
- Búsqueda por similitud y recuperación de frases cercanas mediante producto escalar o coseno.
- Extracción de características de frases para clasificación aguas abajo y clustering.
- Procesamiento rápido en CPU: al ser una consulta en tabla y una media, codifica miles de frases por segundo según la model card.
- Soporte multilingüe limitado al ruso como idioma del lado de entrada; el entrenamiento usa pares ruso-inglés, pero la model card declara solo `ru`.
- No soporta tool calling, function calling, uso agéntico, razonamiento multi-paso ni modo de pensamiento.
- Sin capacidades de visión ni audio.

## Casos de uso

- Deduplicación de corpus en ruso: codificar todos los documentos o frases de un corpus y agrupar por similitud coseno para eliminar duplicados casi exactos, con coste muy bajo al ejecutarse en CPU.
- Recuperación de paráfrasis en sistemas de búsqueda: construir un índice vectorial de 1024 dimensiones de las entradas de una base de conocimiento y devolver variantes semánticamente equivalentes de una consulta del usuario.
- Clustering temático de reseñas o incidencias en ruso: generar embeddings de miles de mensajes y aplicar k-means o HDBSCAN para agruparlos sin etiquetas.
- Filtrado de datos para entrenar modelos de traducción ruso-inglés: detectar pares de frases redundantes o casi idénticos en corpus bilingües antes del entrenamiento.
- Enrutamiento de consultas en un asistente: comparar la consulta contra una lista de intenciones codificadas previamente para asignarla a un flujo, como paso previo a un modelo generativo más caro.
- Detección de plagio o reutilización de textos: comparar fragmentos de un documento contra un archivo de referencia mediante similitud coseno, con una latencia de fracción de milisegundo por frase.

## Benchmarks y rendimiento

| Benchmark | Articulo | Este artefacto | Diferencia |
|---|---|---|---|
| Tatoeba (tasa de error x100) | 5,6 | 5,50 | -0,10 |

La model card indica que SemEval 2017 no tiene pista para este idioma, por lo que Tatoeba es la única cifra publicada contra la que se puede comparar el artefacto. La evaluación se hizo sobre los datos v1 de Artetxe y Schwenk, con 1.000 pares de frases, y el valor es la media de ambas direcciones de recuperación. Según la model card, a 1.000 pares una diferencia de 0,1 corresponde a una o dos frases de 2.000 decisiones de recuperación.

Comprobaciones de equivalencia del empaquetado frente al codificador original sobre 2.009 frases reales:

| Comprobacion | Resultado |
|---|---|
| Desviacion absoluta maxima | 0,000e+00 |
| Desviacion absoluta media | 0,000e+00 |
| Coseno minimo por vector | 1,000000000000 |
| Vocabulario tras recarga | 55.489 |
| Pooling | solo media |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,2 GB; la tabla de embeddings de 55.489 x 1024 en precisión de 32 bits pesa aproximadamente 227 MB, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU; con GPU, cualquier tarjeta con 1 GB o más de memoria es suficiente (por ejemplo GTX 1050, RTX 3060, RTX 4090, A100, H100).
- Despliegue: se carga como `SentenceTransformer` con `trust_remote_code=True` (el código auxiliar es `paraphrase_sp.py`, un único archivo de unas cien líneas cuya única dependencia es `sentencepiece`). No se indican soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma que codifica miles de frases por segundo en CPU, sin dar cifras concretas de latencia ni de throughput medido.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros codificadores de frases en ruso en la informacion proporcionada. La model card únicamente cita a Artetxe y Schwenk como referencia de evaluación y de conjunto de datos (Tatoeba v1), indicando que su modelo incluía Tatoeba en el entrenamiento a diferencia de este trabajo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jwieting/paraphrase-at-scale-ru | No disponible (tabla de 55.489 x 1024, aproximadamente 56,8 M de entradas) | No disponible (sin ventana; media sobre todos los tokens) | Tatoeba: 5,50 (error x100) | BSD-3-Clause | Hugging Face |
| Artetxe y Schwenk (referencia citada) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- No hay atención ni contexto posicional: el orden de las palabras no se modela, por lo que frases con las mismas palabras en orden distinto producen el mismo vector.
- Los tokens fuera del vocabulario se descartan por completo y no cuentan en el denominador; una frase con muchos tokens fuera de vocabulario produce un embedding poco fiable, y si se descartan todos se usa la fila `UUUNKKK`.
- El vocabulario de 55.489 filas es un superconjunto del vocabulario SentencePiece de 50.000; una parte sustancial de filas no es alcanzable con el tokenizador empaquetado y se conservó para que los pesos coincidan byte a byte con la publicación.
- Riesgo de alucinación: no aplica directamente al no ser un modelo generativo, pero sí existe el riesgo de falsos positivos en similitud cuando dos frases comparten vocabulario sin ser paráfrasis.
- Sesgos: no se documentan sesgos conocidos en la model card; el entrenamiento con pares ruso-inglés puede arrastrar sesgos de esos corpus.
- Idioma: solo se declara ruso como idioma soportado; el uso con inglés para el que se entrenó en pares no está confirmado como capacidad del artefacto.
- Licencia BSD-3-Clause: permite uso comercial, pero obliga a conservar aviso de copyright, condiciones y cláusula de exención de responsabilidad, y prohíbe usar los nombres de los autores para promoción sin permiso.
- Requiere `trust_remote_code=True` para cargar el tokenizador, lo que implica ejecutar código del repositorio.
- Origen de los pesos: la descarga principal del artículo (`phontron.com/data/paraphrase-at-scale.zip`) devuelve una página HTML de error y el Internet Archive no la capturó; los pesos proceden de una copia local del archivo del 2021-05-12.
- En la información disponible no se indican requisitos de cuantización ni soporte de formatos GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-ru
- Articulo: https://arxiv.org/abs/2104.15114
- Codigo de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
- Descarga citada en la model card (no operativa): phontron.com/data/paraphrase-at-scale.zip
