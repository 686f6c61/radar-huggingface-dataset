# nasrellahkharroubi/DarijaDZ_skipgram_128

## Resumen

DarijaDZ_skipgram_128 es un conjunto de vectores de palabras (word embeddings) de 128 dimensiones entrenado con el algoritmo skip-gram de word2vec sobre el corpus DarijaDZ, compuesto por comentarios de YouTube y TikTok en dariya argelina. Lo desarrolla el usuario nasrellahkharroubi y su objetivo es proporcionar representaciones distribucionales densas para un idioma de bajos recursos como el arabe dialectal argelino (codigo ISO `arq`), que habitualmente carece de recursos lexicos abiertos.

El modelo cuenta con un vocabulario de 20.000 piezas subword generadas con SentencePiece (modelo unigram), de modo que la unidad real de representacion no es la palabra sino el fragmento subword: el vector de una palabra se obtiene promediando los vectores de sus piezas. El tensor de embeddings tiene forma 20.000 x 128 (2.560.000 parametros totales). El entrenamiento emplea skip-gram con muestreo negativo, y los datos de origen mezclan escritura arabica, arabizi (transliteracion con caracteres latinos) y textos con guiones mezclados.

Su relevancia radica en que ofrece una base reutilizable para tareas de procesamiento del lenguaje natural sobre dariya argelina sin necesidad de reentrenar desde cero, y en que cubre de forma explicita el arabizi y el frances incrustado, dos fenomenos muy presentes en el texto real de redes sociales de Argelia que los modelos generalistas suelen tratar peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | word2vec skip-gram con muestreo negativo (embeddings estaticos, no transformer) |
| Parametros totales | 2.560.000 (tensor de 20.000 x 128) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vectores estaticos, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (los embeddings se almacenan en precision de punto flotante, sin cuantizacion declarada) |
| Idiomas soportados | dariya argelina (`arq`), con arabizi y frances incrustado en el corpus |
| Licencia | no disponible |
| Formato de pesos | safetensors (tensor `embeddings`) mas tokenizador SentencePiece `unigram_20000.model` y `config.json` |

## Arquitectura y entrenamiento

No se trata de un transformer sino de un modelo de embeddings estaticos: una matriz de 20.000 filas por 128 dimensiones entrenada con el objetivo skip-gram de word2vec. El vocabulario se construye con un modelo SentencePiece unigram de 20.000 piezas, y el tokenizador se distribuye junto a los pesos en el repositorio, lo que garantiza coherencia entre la segmentacion de entrada y las filas del tensor.

El entrenamiento utiliza el corpus DarijaDZ, formado por comentarios de YouTube y TikTok en escritura arabica, arabizi y guiones mezclados. La configuracion documentada es skip-gram con 32 filas por lote, muestreo negativo con 5 negativos, tasa de aprendizaje de 0,002 y subsampling de tokens frecuentes. No se documenta el numero total de tokens procesados, la composicion exacta del dataset ni el uso de fases de ajuste con retroalimentacion humana.

## Capacidades

- Generacion de representaciones vectoriales de palabras y fragmentos subword en dariya argelina.
- Composicion de vectores de palabra por promedio de las piezas SentencePiece que la componen.
- Similitud semantica y busqueda por vecino mas cercano sobre vocabulario de dariya.
- Manejo de texto en escritura arabica, arabizi y textos con scripts mezclados, al proceder todos los datos del mismo corpus.
- Uso como capa de entrada para modelos posteriores (clasificacion de sentimiento, etiquetado de secuencias, agrupamiento tematico).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No dispone de tool calling, function calling ni comportamiento de agente.
- No dispone de modo de razonamiento ni capacidades de vision o audio.
- Capacidades multilingues limitadas al ambito del corpus (dariya argelina con frances y arabizi), sin cobertura declarada de arabe estandar ni de otros dialectos.

## Casos de uso

- Analisis de sentimiento en comentarios de redes sociales: los vectores permiten entrenar clasificadores ligeros (regresion logistica, SVM) sobre texto de TikTok y YouTube y agrupar terminos por polaridad, algo util porque el modelo ya esta ajustado al registro informal del corpus.
- Deteccion de temas y agrupamiento de comentarios: calcular el vector medio de un comentario y aplicar k-means o UMAP para separar conversaciones sobre deporte, musica, politica o humor, aprovechando la dimensionalidad baja (128) que hace los algoritmos de agrupamiento computacionalmente baratos.
- Normalizacion y resolucion de variantes ortograficas en dariya: comparar la similitud coseno entre formas escritas en arabico y en arabizi para construir diccionarios de equivalencias y unificar vocabulario en pipelines de moderacion.
- Busqueda semantica en bases de comentarios: indexar los vectores y recuperar mensajes similares a una consulta sin depender de coincidencia exacta de cadenas, lo que funciona bien con las variantes ortograficas del dialecto.
- Expansion de consultas y aumento de datos etiquetados: usar los vecinos mas cercanos de cada palabra para generar sinonimos o parafrasis y ampliar conjuntos de entrenamiento pequenos en dariya argelina.
- Extraccion de palabras clave y modelado de topicos: emplear los embeddings como entrada de tecnicas de topic modeling o como base para embeddings de documento en tareas de periodismo computacional o monitorizacion social regional.
- Inicializacion de modelos neuronales pequenos: cargar la matriz como capa de embedding de una red recurrente o CNN para tareas de clasificacion de texto corto, reduciendo el coste de entrenamiento frente a inicializacion aleatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una visualizacion t-SNE de las palabras mas frecuentes del corpus y de un conjunto curado de evaluacion (con grupos de arabizi y frances), pero sin metricas numericas de precision, cobertura o comparacion frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: el tensor de embeddings ocupa aproximadamente 10 MB en precision de 32 bits (20.000 x 128 x 4 bytes), por lo que la inferencia cabe con holgura en CPU y en cualquier GPU.
- GPU recomendadas: no se requiere GPU; cualquier equipo de consumo es suficiente. Una RTX 3060 o superior solo aporta ventaja si se aplican operaciones vectoriales masivas sobre el vocabulario completo.
- Cabida en GPU de consumo: si, en cualquier GPU consumer e incluso en Raspberry Pi y telefonos, dado el tamano inferior a 15 MB de los pesos.
- Opciones de despliegue: carga directa con la libreria `safetensors.numpy` y SentencePiece, tal como muestra la model card; compatible con pipelines que usen NumPy, PyTorch o Faiss para indexacion vectorial. No aplica a servidores de inferencia de LLM como vLLM, TGI, llama.cpp u Ollama, que estan orientados a transformers generative.
- Latencia y throughput: no disponibles de forma oficial; al tratarse de una multiplicacion de matriz de 20.000 x 128, las operaciones de consulta de vectores se resuelven en microsegundos en CPU, y el cuello de botella real sera la tokenizacion SentencePiece.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DarijaDZ_skipgram_128 | word2vec skip-gram | 128 | 20.000 subwords | no aplica | no disponible | Hugging Face, 18 descargas |
| Modelos de embeddings de dariya marroqui o tunecino | word2vec o FastText | no disponible | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada |
| Embeddings multilingues generalistas (tipo fastText o modelos de frases) | embeddings preentrenados | no disponible | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos comparativos numericos con alternativas de la misma categoria en la informacion suministrada; no hay resultados de evaluacion propios ni de terceros que permitan establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con comentarios de YouTube y TikTok, los vectores reflejaran el sesgo de opinion, el tono informal y los topicos dominantes de esas plataformas, con probable sobrerrepresentacion de ciertos temas virales.
- Riesgo de alucinacion: no aplica en su sentido habitual porque el modelo no genera texto; el riesgo analogo es recuperar vecinos semantica o probabilisticamente incorrectos, especialmente en palabras poco frecuentes del vocabulario.
- Cobertura limitada: el vocabulario de 20.000 piezas cubre dariya argelina informal, pero no se documenta cobertura de arabe estandar formal, terminologia tecnica ni vocabulario de dominios especializados; las palabras fuera de vocabulario degradan la representacion al depender de subpalabras.
- Naturaleza estatica: cada pieza tiene un unico vector independiente del contexto, por lo que no desambigua palabras polisemicas ni captura sintaxis o dependencias de largo alcance.
- Trazabilidad del corpus: no se documenta el tamano en tokens, el mecanismo de filtrado ni el proceso de deduplicacion del corpus DarijaDz, lo que dificulta auditar la calidad de las representaciones.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, por lo que no puede asumirse uso comercial sin autorizacion explicita del autor.
- Advertencia de produccion: la popularidad del modelo es baja (18 descargas y 0 me gusta), con lo que no existe evidencia de validacion por terceros; conviene evaluarlo en un conjunto propio antes de integrarlo en un sistema en produccion.
- Etiquetas think: la model card no menciona etiquetas de razonamiento propias de modelos conversacionales; el modelo no admite ese tipo de control.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nasrellahkharroubi/DarijaDZ_skipgram_128
- Dataset asociado: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Perfil del autor: https://huggingface.co/nasrellahkharroubi
