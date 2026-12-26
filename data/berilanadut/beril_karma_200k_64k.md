# berilanadut/beril_karma_200k_64k

## Resumen

beril_karma_200k_64k es un tokenizer Byte-Level BPE entrenado sobre textos en turco, publicado por el usuario berilanadut en Hugging Face. No se trata de un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y sus metadatos de entrenamiento, sin pesos de red neuronal. Su funcion es convertir texto turco en secuencias de tokens para alimentar modelos posteriores.

El tokenizer se entreno con 200.000 documentos procedentes de cuatro fuentes: FineWeb-2 (100.000, configuracion `tur_Latn`), Wikipedia en turco (60.000), el corpus de noticias temporales `p0uy4/thd-temporal` (35.000) y resenas de peliculas `asparius/Turkish-Movie-Review` (5.000). El tamano objetivo de vocabulario es de 64.000 tokens y la frecuencia minima de fusion BPE es 2.

Su relevancia es practica: sirve como pieza base para proyectos de modelado de lenguaje en turco donde se busque un vocabulario de 64K ajustado al dominio y con una fertilidad declarada de 1,5238 tokens por palabra. Su publicacion es muy reciente (23 de diciembre de 2026) y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: componente tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer para la libreria `transformers` (vocabulario y merges de BPE); no hay pesos |

## Arquitectura y entrenamiento

El componente es un tokenizer Byte-Level BPE entrenado desde cero sobre el corpus indicado. Se usaron 200.000 documentos y un vocabulario objetivo de 64.000 tokens, con un umbral de frecuencia minima de fusion de 2. Durante el entrenamiento se excluyeron coincidencias exactas (tras normalizar espacios en blanco) con el conjunto de test, para reducir fugas de datos.

La evaluacion se realizo sobre un conjunto de test de 2.000 documentos y 770.088 palabras separadas por espacios, reservado en el primer experimento con FineWeb-2. Las metricas declaradas son fertilidad 1,5238 tokens por palabra, 1.524 tokens por cada 1.000 palabras y 5,02 caracteres por token. El autor advierte que este test procede de FineWeb-2 y no representa por si solo el comportamiento en otros generos textuales; tampoco se midio por separado la presencia de copias cercanas.

## Capacidades

- Tokenizacion y detokenizacion de texto en turco mediante Byte-Level BPE.
- Compatibilidad con la clase `AutoTokenizer` de la libreria `transformers`, con llamadas estandar `tokenize` y `encode` (con o sin tokens especiales).
- Cobertura de vocabulario basada en generos mezclados: texto web, enciclopedico, noticias y resenas.
- No genera texto, no razona y no ejecuta codigo: no incorpora pesos de modelo.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible (no aplica).
- Capacidades multilingues: restringidas al idioma declarado (turco).

## Casos de uso

- Preprocesado de corpus turcos para preentrenar o ajustar modelos de lenguaje: el tokenizer con 64.000 tokens y fertilidad 1,5238 reduce el numero de tokens respecto a vocabularios mas pequenos y puede integrarse en pipelines de tokenizacion offline con `AutoTokenizer`.
- Modelos especializados en noticias en turco: al incluir 35.000 documentos del corpus de noticias `p0uy4/thd-temporal`, el vocabulario cubre terminologia periodistica frecuente.
- Analisis de opinion y resenas: la presencia de 5.000 documentos de resenas de peliculas aporta vocabulario adecuado para clasificadores de sentimiento en turco.
- Tareas de recuperacion de informacion y busqueda semantica en turco: tokenizar consultas y documentos con un vocabulario ajustado mejora la consistencia entre consulta e indice en motores de vectorizacion.
- Limpieza y analisis de Wikipedia en turco: los 60.000 documentos de Wikipedia ajustan el vocabulario a entidades, nombres propios y construcciones enciclopedicas.
- Experimentacion comparativa de tokenizers: el repositorio asociado documenta comparativas entre 18 tokenizers, lo que permite usar este modelo como variante de referencia en estudios de fertilidad y coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos de lenguaje; el repositorio no contiene pesos. Las unicas metricas disponibles corresponden a la evaluacion del tokenizer:

| Metrica | Valor |
|---|---|
| Fertilidad (tokens por palabra) | 1,5238 |
| Tokens por 1.000 palabras | 1.524 |
| Caracteres por token | 5,02 |
| Documentos de test | 2.000 |
| Palabras de test | 770.088 |

No hay comparacion numerica publicada frente a otros tokenizers en el contenido disponible, aunque se referencia un repositorio con comparativas de 18 tokenizers cuyos resultados no se detallan aqui.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es una pieza de CPU sin pesos de red neuronal.
- GPU recomendadas: no aplica. El proceso de tokenizacion es ligero y se ejecuta en CPU en cualquier equipo.
- Consumo en GPU consumer: no aplica.
- Opciones de despliegue: carga directa con `transformers.AutoTokenizer`; los ficheros del tokenizer tambien suelen poder consumirse con librerias equivalentes de tokenizacion (por ejemplo, `tokenizers` de Hugging Face), no documentado en la model card.
- Latencia y throughput: no disponible de forma medida; dependen del hardware y del texto, con coste despreciable frente a la inferencia de un modelo de lenguaje.

## Comparativa con modelos similares

| Criterio | beril_karma_200k_64k | Tokenizers BPE de turco de uso comun | Otros tokenizers de 18 experimentos del autor |
|---|---|---|---|
| Tipo | Byte-Level BPE, 64K objetivo | no disponible | no disponible |
| Idiomas | Turco | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Descargas | 0 | no disponible | no disponible |
| Evaluacion publicada | Fertilidad 1,5238; 5,02 caracteres/token | no disponible | no disponible |

No dispongo de datos verificados de tokenizers comparables concretos en la informacion proporcionada, por lo que la comparativa se limita a senalar la ausencia de cifras de homologueables.

## Limitaciones y advertencias

- No contiene pesos: no puede usarse para tareas de generacion, clasificacion ni razonamiento por si solo.
- La licencia no esta indicada, por lo que el uso comercial queda sin garantia legal hasta que el autor la defina.
- La evaluacion procede unicamente de documentos de FineWeb-2; no cubre noticias, resenas u otros generos del corpus de entrenamiento.
- La fertilidad de 1,5238 tokens por palabra implicaria mayor coste por token que tokenizers con vocabularios mas grandes; se desconoce el punto de equilibrio coste-calidad en modelos completos.
- Se excluyeron coincidencias exactas con el test, pero no se han medido copias cercanas ni contaminacion semantica.
- El idioma esta restringido al turco; el comportamiento en otros idiomas o en codigo no esta documentado y puede ser ineficiente.
- El repositorio no incluye notas sobre sesgos del corpus fuente ni sobre distribucion de dominios, mas alla de los recuentos de documentos.
- Fiabilidad de uso en produccion: al ser una publicacion nueva sin descargas ni validacion externa, conviene verificar el vocabulario y los merges antes de integrarlo.

## Enlaces

- Repositorio del tokenizer: https://huggingface.co/berilanadut/beril_karma_200k_64k
- Notebook final de experimentos (Karma 200K y comparativa de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Repositorio con los resultados comparativos: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de entrenamiento: `metadata.json` (en el propio repositorio)
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset p0uy4/thd-temporal: https://huggingface.co/datasets/p0uy4/thd-temporal
- Dataset asparius/Turkish-Movie-Review: https://huggingface.co/datasets/asparius/Turkish-Movie-Review
