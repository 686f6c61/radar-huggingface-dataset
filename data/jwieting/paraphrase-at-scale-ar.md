# jwieting/paraphrase-at-scale-ar

## Resumen

`jwieting/paraphrase-at-scale-ar` es un codificador de frases parafrásticas (paraphrastic sentence encoder) para arabe-ingles publicado por John Wieting y colaboradores junto al articulo *Paraphrastic Representations at Scale* (arXiv:2104.15114). Su objetivo es proyectar frases con el mismo significado a puntos cercanos del espacio de embeddings, de modo que la similitud semantica se pueda medir con una simple distancia coseno.

La arquitectura es deliberadamente minima: una tabla de embeddings SentencePiece de 53.539 piezas, dimension 1024, y un mean pooling sin encoder neuronal propiamente dicho. Segun la model card, esta sencillez le permite superar a codificadores mucho mas pesados en similitud semantica fuera de dominio y codificar miles de frases por segundo en CPU.

Es relevante ahora porque reproduce, dentro de 0,05 puntos, los resultados publicados en SemEval17 arabe-arabe, SemEval17 arabe-ingles y Tatoeba, y porque el artefacto original de descarga (`phontron.com`) ya no esta disponible: estas pesas provienen de una copia local del archivo del 12 de mayo de 2021. El repositorio pesa 0,2 GB y se distribuye con licencia BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Word averaging: embeddings SentencePiece + mean pooling |
| Parametros totales | No disponible de forma explicita; el unico tensor entrenable es `embedding.weight` de 53.539 x 1024 (unos 54,8 M parametros) |
| Parametros activos | No es MoE: no disponible |
| Longitud de contexto | No disponible (modelo sin atencion; cada frase se codifica de forma independiente) |
| Tipos de cuantizacion | No disponible (pesas float, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Arabe (etiqueta `ar`); entrenado con bitexto arabe-ingles |
| Licencia | BSD-3-Clause |
| Formato de pesos | `state_dict` en safetensors/checkpoint Sentence Transformers; tokenizador SentencePiece |

Datos adicionales de la model card: dimension 1024, vocabulario de 53.539 piezas SentencePiece (superconjunto del vocabulario entrenado de 50.000 piezas), tokenizador SentencePiece en minusculas, entrenamiento sobre 8,23 M pares de bitexto arabe-ingles, checkpoint en la epoca 25.

## Arquitectura y entrenamiento

El modelo es un "word averaging" puro: se tokeniza con SentencePiece, se busca cada pieza en una tabla de embeddings y se calcula la media de los vectores de los tokens supervivientes. No hay capas de atencion, ni transformador, ni RNN; la pasada hacia delante es una consulta a la tabla y un promedio. La dimension del embedding es 1024 y el vocabulario, de 53.539 entradas.

El entrenamiento se realizo sobre 8,23 millones de pares de bitexto arabe-ingles, con el checkpoint final en la epoca 25. Segun la model card, el preprocesado aplicado es: minusculas (`lower_case=1`, aplicado antes y despues de SentencePiece), tokenizacion con `EncodeAsPieces`, tokenizacion de Moses desactivada (`tokenize=0`) y descarte total de piezas fuera de vocabulario (`zero_unk=1`), sin mapearlas a un vector de "unknown". La media se calcula solo sobre los tokens supervivientes, de modo que las piezas descartadas no contribuyen al vector ni al denominador. Si la frase queda vacia, se usa la fila unica `UUUNKKK`. El unico tensor del `state_dict` es `embedding.weight`, y la model card indica que el repositorio se reconstruyo desde el checkpoint original con una desviacion absoluta maxima de 0,000e+00 frente al codificador original en 509 frases reales.

## Capacidades

- Codificacion de frases en arabe y representacion en un espacio vectorial de 1024 dimensiones.
- Similitud semantica y deteccion de parafrasis: frases equivalentes quedan proximas en el espacio.
- Recuperacion cross-lingue arabe-ingles (los resultados de SemEval17 ara-en y Tatoeba se apoyan en la alineacion entre ambos idiomas).
- Uso directo con `sentence-transformers` mediante `SentenceTransformer(..., trust_remote_code=True)`, que carga `paraphrase_sp.py` (un archivo de unas cien lineas, dependiente solo de `sentencepiece`).
- Alto rendimiento en CPU: la model card afirma que codifica miles de frases por segundo sin GPU.
- No soporta nivel de token: no es un modelo generativo, no tiene tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades de vision o audio.

## Casos de uso

- Busqueda semantica en arabe: indexar un corpus de documentos o articulos con los embeddings del modelo y recuperar por cercania coseno; el modelo es adecuado porque codifica miles de frases por segundo en CPU y no requiere GPU para un indice de tamano medio.
- Deduplicacion de corpus y deteccion de parafrasis: agrupar oraciones cuyo coseno supera un umbral; como el entrenamiento se hizo con pares de parafrasis, es la tarea natural del modelo.
- Recuperacion cross-lingue arabe-ingles: alinear consultas en arabe con documentos en ingles (o viceversa) usando los articulos de SemEval17 ara-en como referencia de rendimiento.
- Clasificacion de texto ligera: usar los embeddings como caracteristicas de entrada a un clasificador (por ejemplo, un modelo lineal) para tareas de filtrado o moderacion, aprovechando el bajo coste de codificacion.
- Agrupacion (clustering) de consultas o tickets: agrupar consultas de usuarios en arabe por significado para detectar temas recurrentes, sin necesidad de infraestructura de inferencia pesada.
- Evaluacion de calidad de traduccion: medir la similitud entre una traduccion arabe y su referencia mediante coseno, como metrica complementaria a BLEU, gracias a que el espacio alinea ambos idiomas.
- Sistemas de recomendacion basados en contenido: representar items descritos en arabe y recomendar los mas proximos semanticamente al perfil del usuario.

## Benchmarks y rendimiento

| Benchmark | Paper | Este artefacto | Diferencia |
|---|---|---|---|
| SemEval17 ar-ar (Pearson x 100) | 76,2 | 76,15 | -0,05 |
| SemEval17 ar-en (Pearson x 100) | 78,3 | 78,30 | +0,00 |
| Tatoeba (error rate x 100) | 8,8 | 8,75 | -0,05 |

Segun la model card, los valores de SemEval17 se calcularon con el codigo de evaluacion original (`evaluate_sts.py`, con las clases de tareas importadas sin modificar) y la cifra de Tatoeba corresponde a la media de las dos direcciones de recuperacion sobre el conjunto v1 de Artetxe y Schwenk (1.000 pares de frases). Tatoeba fue excluido del entrenamiento en el articulo original. No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos, lo que es coherente con que el modelo no sea generativo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con una tabla de embeddings de 53.539 x 1024 en precision simple, las pesas ocupan alrededor de 0,22 GB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no son necesarias; el modelo se diseño para inferencia en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) ejecutaria la inferencia sin cuello de botella.
- Cabe en GPU consumer: si, y tambien en tarjetas integradas o en CPU dedicada.
- Opciones de despliegue: `sentence-transformers` con `trust_remote_code=True` (imprescindible para cargar `paraphrase_sp.py`); tambien es compatible con la infraestructura de `sentence-transformers` (`endpoints_compatible`). No se documenta soporte de vLLM, Ollama ni TGI, y por la arquitectura (sin atencion) no es el uso previsto.
- Latencia y throughput: la model card afirma "thousands of sentences a second on CPU", sin cifras concretas de latencia ni de hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jwieting/paraphrase-at-scale-ar | ~54,8 M (embedding 53.539 x 1024) | No aplica (codificacion por frase) | Arabe / arabe-ingles | BSD-3-Clause | Hugging Face (repo 0,2 GB) |
| Antecedentes citados: Artetxe y Schwenk (modelo de embedding cross-lingue) | No disponible | No aplica | Multiples idiomas | No disponible en la informacion | No disponible |
| Codificadores neuronales densos del tipo sentence-transformers (transformers) | No disponible | No disponible | Variable | Variable | No disponible |

La model card solo menciona a Artetxe y Schwenk como trabajo relacionado (en la comparacion del conjunto Tatoeba y de la exclusion de ese corpus del entrenamiento). No se dispone de cifras comparativas con otros codificadores de frases en arabe, por lo que el resto de la comparativa se marca como no disponible.

## Limitaciones y advertencias

- El preprocesado no es el habitual: las piezas fuera de vocabulario se descartan por completo y no se mapean a un vector de "unknown". Implementaciones que si las mapean calculan una funcion distinta, por lo que hay que usar el codigo del repositorio (`trust_remote_code=True`) para reproducir los resultados.
- El vocabulario tiene 53.539 entradas pero el tokenizador SentencePiece solo expone 50.000 piezas: una parte sustancial de filas es inalcanzable con el tokenizador distribuido. Se conservan para mantener las pesas identicas a la release.
- La arquitectura de media de embeddings no modela orden de palabras ni dependencias sintacticas; es previsible que pierda matices que un transformador captura (inferido de la arquitectura descrita, no documentado como limitacion explicita).
- El modelo esta especializado en arabe e ingles: la etiqueta de idioma es `ar`, no hay soporte documentado para otros idiomas.
- Riesgo de alucinacion: no aplica como modelo generativo; no produce texto.
- Riesgo de sesgos: no se documentan analisis de sesgo en la informacion disponible, aunque el entrenamiento con bitexto arabe-ingles puede heredar sesgos de esa fuente.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endosos; no se han identificado restricciones adicionales en la informacion disponible.
- El enlace principal de descarga original (`phontron.com/data/paraphrase-at-scale.zip`) devuelve una pagina de error HTML y no fue archivado por Internet Archive; las pesas de este repositorio proceden de una copia local del 12 de mayo de 2021, lo que conviene tener en cuenta para trazabilidad.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`paraphrase_sp.py`); conviene revisarlo antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-ar
- Articulo: https://arxiv.org/abs/2104.15114
- Codigo de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
- Descarga original (no operativa segun la model card): http://phontron.com/data/paraphrase-at-scale.zip
- Cita (BibTeX): Wieting, J., Gimpel, K., Neubig, G. y Berg-Kirkpatrick, T. (2022). *Paraphrastic Representations at Scale*. Proceedings of EMNLP: System Demonstrations.
