# jwieting/paraphrase-at-scale-en

## Resumen

Paraphrase-at-Scale English es un codificador de frases parafrástico publicado por John Wieting (jwieting) junto al artículo *Paraphrastic Representations at Scale* (arXiv:2104.15114). Su objetivo es proyectar frases en un espacio vectorial de 1024 dimensiones donde las que comparten significado quedan próximas entre sí, de modo que una similitud coseno entre vectores sirva como medida de equivalencia semántica. El modelo está entrenado con 25,85 millones de pares de paráfrasis en inglés procedentes de ParaNMT.

Su rasgo principal es la simplicidad deliberada de la arquitectura: no hay transformer ni pila de atención, sino una tabla de embeddings sobre vocabulario SentencePiece (82.983 piezas) y un pooling por media. Con ese diseño, el codificador iguala o supera a encoders mucho más pesados en similitud semántica fuera de dominio y codifica miles de frases por segundo en CPU, lo que lo hace adecuado para etapas de recuperación, deduplicación y filtrado a gran escala donde el coste computacional y la latencia dominan.

El artefacto subido a Hugging Face reproduce fielmente el checkpoint original: las evaluaciones en los conjuntos STS 2012-2016 quedan dentro de 0,03 puntos de las cifras publicadas (media 74,57 frente a 74,6) y la conversión mantiene vectores idénticos (desviación máxima 0,0) respecto al encoder original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | media de embeddings de palabras (tabla de embeddings SentencePiece + mean pooling) |
| Parametros totales | una sola matriz `embedding.weight` de 82.983 x 1024 (no se publica el recuento total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de media de tokens, sin ventana de atención) |
| Tipos de cuantizacion | no disponible; al ser una tabla de una sola matriz admite cuantizacion a FP16/BF16/INT8/INT32 sin cambios de arquitectura |
| Idiomas soportados | ingles (en) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors / checkpoint de sentence-transformers (repo de 0,3 GB); tokenizador SentencePiece |
| Dimension de embeddings | 1024 |
| Vocabulario | 82.983 piezas SentencePiece (minusculas) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de bolsa de palabras: cada token de la frase, tokenizado con SentencePiece en minusculas, se busca en una tabla `embedding.weight` de 1024 dimensiones y los vectores resultantes se promedian. No existe codificador contextual ni capa de atención; la pasada hacia delante se reduce a una búsqueda y una media. El vocabulario del artefacto (82.983 entradas) es un superconjunto del vocabulario SentencePiece real (50.000 piezas), por lo que una parte importante de las filas no es accesible con el tokenizador, aunque se mantienen para conservar los pesos byte a byte.

El entrenamiento se realiza sobre ParaNMT, un corpus de 25,85 millones de pares de paráfrasis en inglés. El checkpoint considerado es el de la epoca 25. El artículo describe un objetivo de similitud parafrástica entrenado con pares, con una innovación central en el uso de vocabulario compartido y pooling por media, y el artefacto de este repositorio es el que respalda la Tabla 2 del articulo. El codigo de entrenamiento esta en `jwieting/paraphrastic-representations-at-scale`.

El preprocesado replicado fielmente es el siguiente: minusculas antes y despues de SentencePiece, tokenizacion SentencePiece `EncodeAsPieces`, tokenizacion de Moses desactivada (`args.tokenize=0`), descarte completo de piezas fuera de vocabulario (`zero_unk=1`) sin asignarlas a un vector desconocido, media sobre los tokens supervivientes y fallback a la fila `UUUNKKK` si no queda ningun token. Esta regla de descarte es importante: mapear los desconocidos a un vector `unk` cambia la funcion calculada, por lo que la implementacion de este repo descarta las piezas de forma explicita. Para cargarlo es necesario `trust_remote_code=True` porque el modulo `paraphrase_sp.py` implementa un tokenizador SentencePiece con comportamiento drop-on-unknown que `sentence-transformers` no ofrece de serie.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y busqueda de parafrasis (similaridad coseno).
- Recuperacion semantica a gran escala por su coste de codificacion muy bajo (miles de frases por segundo en CPU).
- Deteccion de parafrasis y duplicados textuales.
- Agrupacion y clustering semantico de frases o documentos cortos.
- Clasificacion por vecino mas cercano una vez calculados los embeddings.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo agente.
- No es un modelo generativo: no produce texto, solo representaciones.
- No soporta vision ni audio.
- Capacidad multilingue limitada al ingles; no se documentan capacidades en otros idiomas.

## Casos de uso

- Recuperacion de documentos y busqueda semantica: codificar un corpus de frases o parrafos con el modelo e indexar los vectores en FAISS o Qdrant. La ausencia de encoder y el bajo coste de inferencia permiten procesar millones de fragmentos en CPU y mantener la latencia de consulta en el orden de milisegundos.
- Deduplicacion de datasets: detectar variantes parafrasticas en corpus de texto a traves de umbrales de similitud coseno; el modelo esta entrenado con ParaNMT, por lo que las parafrasis reales de corpus masivos quedan agrupadas.
- Filtrado de datos para entrenamiento de modelos generativos: usar los embeddings para eliminar casi-duplicados y equilibrar la distribucion de temas antes de entrenar un LLM, reduciendo memorizacion y leakage entre particiones.
- Clustering de titulares o comentarios: agrupar frases cortas en clusters semanticos sin tener que levantar una GPU; la codificacion por media mantiene un coste por token trivial incluso en volumenes de millones de entradas.
- Reranking de resultados de un buscador lexico (BM25): codificar la consulta y los candidatos top-k para reordenarlos por similitud semantica; el coste por consulta es despreciable comparado con un cross-encoder.
- Clasificacion zero-shot de frases: calcular embeddings de frases de referencia por clase y asignar la nueva frase a la clase de mayor similitud coseno; util para moderacion o etiquetado rapido cuando no hay datos supervisados.
- Deteccion de pregunta duplicada en foros o bases de conocimiento: el modelo asocia formulaciones diferentes de la misma pregunta, lo que permite agrupar antes de recuperar la respuesta.

## Benchmarks y rendimiento

Resultados de similitud semantica (Pearson r x 100) reportados en la model card frente a las cifras publicadas en el articulo:

| Dataset | Paper | Este artefacto | Diferencia |
|---|---|---|---|
| STS 2012 | 68.7 | 68.73 | +0.03 |
| STS 2013 | 64.7 | 64.69 | -0.01 |
| STS 2014 | 78.1 | 78.07 | -0.03 |
| STS 2015 | 81.4 | 81.40 | +0.00 |
| STS 2016 | 80.0 | 79.97 | -0.03 |
| Media STS | 74.6 | 74.57 | -0.03 |
| SemEval17 en-en | no disponible en tabla | 85.29 | — |

Control de equivalencia del empaquetado: desviacion absoluta maxima 0,0, desviacion absoluta media 0,0, coseno minimo por vector 1,000000000000, vocabulario tras recarga 82.983 y pooling solo por media.

## Requisitos de hardware

- No requiere GPU para inferencia: la pasada hacia delante es una tabla de 82.983 x 1024 floats y una media, por lo que funciona en CPU a velocidad alta segun el autor (miles de frases por segundo).
- Huella en memoria en FP32: en el orden de 340 MB solo para la matriz de embeddings; el repo ocupa 0,3 GB.
- Huella posible en FP16 (no oficialmente publicada, pero trivial para una tabla de una sola matriz): aproximadamente la mitad.
- Cabe en cualquier GPU de consumo, incluidas integradas, y tambien en entornos sin GPU.
- Despliegue: `sentence-transformers` con `trust_remote_code=True` (modulo `paraphrase_sp.py` del repo, dependencia `sentencepiece`). No se documentan integraciones oficiales con vLLM, llama.cpp ni TGI, que son orientados a modelos generativos.
- Latencia y throughput: no se dan cifras concretas en la informacion disponible, solo la afirmacion de que codifica miles de frases por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | STS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paraphrase-at-scale-en (este) | tabla 82.983 x 1024 | media de tokens | 74,57 media STS 12-16 | BSD-3-Clause | Hugging Face y codigo en GitHub |
| otros encoders de frases tipo MiniLM/BERT | no disponible en esta informacion | 512 tokens habitual | no disponible en esta informacion | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo documenta este artefacto y el articulo que lo respalda; no se han aportado cifras de modelos comparables para construir una tabla mas completa, por lo que se indica "no disponible" en el resto de filas.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- El modelo es de bolsa de palabras y media: no captura ni orden de palabras ni sinonimos fuera de vocabulario; la informacion sintactica se pierde por diseno.
- Las piezas fuera de vocabulario se descartan y no cuentan en el denominador; implementaciones externas que las mapean a `unk` producen un vector distinto. Cualquier puerto debe replicar esa regla para ser compatible.
- Una parte importante de las filas de `embedding.weight` (82.983 frente a 50.000 piezas SentencePiece) es inaccesible mediante el tokenizador; podria confundir a quien inspeccione los pesos.
- Riesgo de falso positivo en similitud para frases con solapamiento lexico pero polaridad opuesta (p. ej. afirmaciones negativas); no hay encoder contextual que modere esta deriva.
- Riesgo de alucinacion: no aplica a generacion, pero si a la interpretacion de similitud; el vector no es una probabilidad ni una etiqueta.
- Sin capacitad de razonamiento ni de recuperacion multi-paso; su uso recomendado es como etapa de embeddings.
- Licencia BSD-3-Clause: permite uso comercial con atribucion; conservar el aviso de copyright.
- El artefacto se construyo a partir de una copia local del archivo de 2021-05-12, ya que la URL primaria original (`phontron.com/data/paraphrase-at-scale.zip`) devolvia un error HTML. Conviene documentar esa procedencia en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene fijar una revision concreta en pipelines productivos.

## Enlaces

- Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-en
- Articulo: https://arxiv.org/abs/2104.15114
- Codigo de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
- Archivo original usado para la conversion: phontron.com/data/paraphrase-at-scale.zip (devolvia error HTML; copia local de 2021-05-12)
- Modulo cargado por `trust_remote_code`: `paraphrase_sp.py` en el repositorio de Hugging Face
- Script de evaluacion citado: `evaluate_sts.py` (codigo de la release)
