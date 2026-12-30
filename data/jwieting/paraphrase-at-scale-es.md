# jwieting/paraphrase-at-scale-es

## Resumen

`jwieting/paraphrase-at-scale-es` es un codificador de frases (sentence encoder) parafrástico para espanol publicado junto al articulo *Paraphrastic Representations at Scale* (Wieting, Gimpel, Neubig y Berg-Kirkpatrick, arXiv:2104.15114). Su objetivo es proyectar frases con el mismo significado a puntos cercanos en un espacio vectorial, de modo que la similitud coseno entre embeddings sirva como medida de similitud semantica.

La arquitectura es deliberadamente minimalista: una tabla de embeddings SentencePiece de 74.099 entradas y dimensión 1024, seguida de un pooling por media aritmetica. El estado completo del modelo es un único tensor (`embedding.weight`). Pese a esta simplicidad, el articulo reporta resultados competitivos frente a codificadores de tipo transformer en similitud semantica fuera de dominio, con un coste de inferencia muy bajo que permite codificar miles de frases por segundo en CPU.

El checkpoint se entreno sobre 6,75 millones de pares bilingues espanol-ingles (época 25) y se publica con licencia BSD-3-Clause. La relevancia practica del artefacto reside en su relación rendimiento/coste para tareas de recuperacion, duplicados y similitud semantica en espanol, asi como en la verificacion de que reproduce las cifras publicadas en el articulo (SemEval17 es-es, SemEval17 es-en y Tatoeba) con una desviacion inferior a 0,05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Media de embeddings de palabra (SentencePiece + mean pooling), sin capas transformer ni atencion |
| Parametros totales | No disponible de forma explicita; la tabla de embeddings tiene 74.099 x 1024 entradas (casi 76 millones de parametros) mas tokens especiales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo sin atencion; procesa la secuencia de tokens de la frase completa) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante; el articulo y la model card no documentan cuantizaciones) |
| Idiomas soportados | Espanol (`es`), entrenado con corpus bilingue espanol-ingles |
| Licencia | BSD-3-Clause |
| Formato de pesos | `state_dict` de Sentence Transformers (tensor `embedding.weight`); tokenizador SentencePiece |

## Arquitectura y entrenamiento

El modelo es un codificador parafrástico basado en media de embeddings de palabra. El texto se pasa a minusculas y se tokeniza con SentencePiece (`EncodeAsPieces`), sin tokenizacion Moses (`args.tokenize=0`). Los tokens fuera de vocabulario se descartan por completo y no cuentan en el denominador de la media (`zero_unk=1`); si la frase queda vacia, se devuelve la fila `UUUNKKK`. El pooling es exclusivamente media (`mean_pool`), y no hay capas de atencion, recurrencia ni transformaciones posteriores. La dimensión del embedding es 1024.

El entrenamiento se realizo sobre 6,75 millones de pares bilingues espanol-ingles, en la época 25. El articulo describe el entrenamiento con objetivos parafrásticos a escala; la model card no documenta el uso de RLHF ni DPO, ni detalla la composicion completa del corpus. La caracteristica destacable es la eficiencia computacional: al ser un lookup seguido de una media, la inferencia es extremadamente rapida en CPU. La model card verifica que el repositorio reconstruye el checkpoint original con desviacion maxima absoluta de 0,000e+00 y coseno minimo por vector de 1,000000000000 sobre 509 frases reales.

## Capacidades

- Generacion de embeddings de frase para similitud semantica y recuperacion (pipeline `sentence-similarity`).
- Deteccion de parafrasis: frases con el mismo significado se proximan en el espacio vectorial.
- Similitud semantica fuera de dominio, según el articulo, mejor que codificadores mas pesados.
- Recuperacion bilingue espanol-ingles (SemEval17 es-en, Tatoeba).
- Codificacion masiva de frases con coste muy bajo en CPU.
- Compatible con `sentence-transformers` mediante `trust_remote_code=True`.
- No tiene capacidades de generacion de texto, razonamiento generativo, codigo, matematicas ni vision.
- No documenta tool calling, function calling ni soporte de agentes.

## Casos de uso

- Deteccion de duplicados y parafrasis en corpus documentales en espanol: codificar todas las frases o titulos con el modelo y buscar pares con coseno alto para deduplicar. Es adecuado porque codifica miles de frases por segundo en CPU y la comparacion por similitud coseno es directa.
- Recuperacion semantica bilingue espanol-ingles: indexar un corpus de documentos en espanol y consultar en ingles, usando los embeddings como representacion densa para busqueda por similitud. El entrenamiento con 6,75 millones de pares bilingues lo respalda en esta tarea.
- Busqueda en bases de knowledge internas o FAQs: indexar preguntas y respuestas y devolver las mas similares a la consulta del usuario por distancia coseno, con coste practical muy bajo en produccion.
- Preprocesado y clustering de corpus para investigacion: agrupar frases semanticamente largas con K-means o UMAP sobre los embeddings, gracias a la velocidad de codificacion en CPU.
- Moderacion y clasificacion por similitud: comparar mensajes recibidos con frases de referencia de politicas o de ejemplo para detectar contenido proximo semanticamente.
- Generacion de candidatos en pipelines de traduccion o parafraseo: usar la similitud del modelo como filtro de recuperacion en memoria de traducciones (translation memory) o de parafraseo para re-ranking barato.
- Evaluacion de sistemas de traduccion automatica: usar el modelo como metrica de similitud entre la traduccion generada y referencias, especialmente en direcciones es-en y es-es.

## Benchmarks y rendimiento

| Benchmark | Articulo | Este artefacto | Diferencia |
|---|---|---|---|
| SemEval17 es-es (Pearson x 100) | 85,8 | 85,76 | -0,04 |
| SemEval17 es-en (Pearson x 100) | 78,4 | 78,42 | +0,02 |
| Tatoeba (tasa de error x 100) | 2,4 | 2,40 | +0,00 |

Las cifras de Pearson corresponden al codigo de evaluacion original del release (`evaluate_sts.py` y sus clases de tarea importadas sin modificar). La tasa de error de Tatoeba se calcula sobre los 1.000 pares de frases del conjunto de Artetxe y Schwenk v1, con la media de ambas direcciones de recuperacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 74.099 x 1024 parametros en punto flotante de 32 bits, el tensor de embeddings ocupa del orden de 300 MB (el repositorio mide 0,3 GB), por lo que cabe ampliamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU a miles de frases por segundo según el articulo. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es suficiente y sobrada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `sentence-transformers` con `trust_remote_code=True` (requiere el archivo `paraphrase_sp.py`, sin dependencias mas alla de `sentencepiece`). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, y no serian el vehiculo natural al no ser un modelo generativo.
- Latencia y throughput: el articulo afirma codificar miles de frases por segundo en CPU; no hay cifras de latencia o throughput concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwieting/paraphrase-at-scale-es` | ~76M (embedding 74.099 x 1024) | No aplica (mean pooling) | SemEval17 es-es 85,76; es-en 78,42; Tatoeba 2,40 | BSD-3-Clause | Hugging Face |
| Artetxe y Schwenk (vecinos mas cercanos bilingues) | No disponible | No aplica | No disponible | No disponible | Referenciado en el articulo |
| Codificadores transformer de similitud de frases (tipo sentence-transformers) | No disponible | No disponible | No disponible en la informacion proporcionada | Variable | No disponible |

No se dispone de comparativas con modelos concretos de la misma categoria en la informacion proporcionada. El articulo si menciona a Artetxe y Schwenk como referencia metodologica (exclusion de Tatoeba del entrenamiento) sin datos numericos de comparacion en la model card.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, generar texto, codigo ni realizar razonamiento; solo produce embeddings de similitud.
- El modelo se apoya en SentencePiece con descarte total de tokens fuera de vocabulario: piezas desconocidas no contribuyen vector y no cuentan en la media, lo que puede degradar representaciones de texto con vocabulario no cubierto (tecnicismos, errores ortograficos, jerga).
- El vocabulario de 74.099 entradas es un superconjunto del vocabulario SentencePiece de 50.000 piezas; muchas filas no son alcanzables con el tokenizador distribuido y se conservan por fidelidad de pesos, no por utilidad adicional.
- La model card no detalla sesgos conocidos del modelo ni del corpus de 6,75 millones de pares bilingues.
- No se documentan capacidades multilingues mas alla del espanol y el entrenamiento espanol-ingles; el uso en otros idiomas es incierto.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero si la similitud coseno puede producir falsos positivos en pares con solapamiento lexical.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y conservacion del aviso de copyright.
- Requiere `trust_remote_code=True`: el codigo cargado es `paraphrase_sp.py` del repositorio, lo que implica ejecutar codigo de terceros; conviene auditar ese archivo antes de desplegarlo en produccion.
- El artefacto proviene de una copia local del archivo del 2021-05-12, porque la descarga principal original devolvia una pagina de error HTML.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwieting/paraphrase-at-scale-es
- Articulo: https://arxiv.org/abs/2104.15114
- Repositorio de entrenamiento: https://github.com/jwieting/paraphrastic-representations-at-scale
- Bibliografía (EMNLP 2022, System Demonstrations): https://arxiv.org/abs/2104.15114
- Codigo del tokenizador personalizado: `paraphrase_sp.py` dentro del repositorio de Hugging Face del modelo
