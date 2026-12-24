# kkalyfo/geopres-all-mpnet-base-v2-32

## Resumen

GeoPres projection es un mapa lineal `W` de 32 x 768 entrenado con la metodologia GeoPres para reducir a 32 dimensiones los embeddings de 768 dimensiones generados por `sentence-transformers/all-mpnet-base-v2`, preservando las distancias euclideas por pares entre embeddings originales. Lo desarrolla Konstantinos Kalyfommatos (usuario `kkalyfo`) y se distribuye como repositorio independiente que no incluye el backbone congelado.

No es un modelo de lenguaje generativo, sino una capa de post-procesado para pipelines de recuperacion semantica y busqueda vectorial: permite pasar de vectores de 768 dimensiones a vectores de 32, reduciendo el almacenamiento y el coste de comparacion en bases de datos vectoriales, sin necesidad de reentrenar un encoder. El repositorio pesa 0,0 GB porque solo contiene la matriz de proyeccion, y el metodo esta respaldado por el articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). La inferencia consiste en una unica multiplicacion matricial sobre el backbone congelado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (matriz `W` de 32 x 768) aplicado sobre embeddings de all-mpnet-base-v2; no es un transformer generativo |
| Parametros totales | 24.576 parametros en la matriz de proyeccion (32 x 768); backbone no incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone all-mpnet-base-v2, 512 tokens, segun la documentacion publica del backbone; no indicada en la model card) |
| Tipos de cuantizacion | No disponible (la proyeccion es una matriz lineal en precision estandar) |
| Idiomas soportados | No disponibles (los hereda del backbone all-mpnet-base-v2, principalmente ingles) |
| Licencia | No disponible |
| Formato de pesos | No disponible en la informacion proporcionada; se carga con la libreria `geopres` (`GeoPres.from_pretrained` / `Projection.from_pretrained`) |

## Arquitectura y entrenamiento

La pieza entrenada es una matriz de proyeccion lineal de dimensiones 32 x 768. Se entrena para preservar las distancias euclideas por pares entre los embeddings de 768 dimensiones producidos por `sentence-transformers/all-mpnet-base-v2`. El backbone permanece congelado y no forma parte de este repositorio: el usuario debe disponer de los embeddings originales, ya sea encodificandolos con el backbone o proyectando vectores previamente calculados (por ejemplo, desde TEI o una base de datos vectorial).

La inferencia sobre vectores existentes es unicamente una multiplicacion matricial `(n, 768) -> (n, 32)`. La model card advierte que la entrada debe ser embeddings de all-mpnet-base-v2 calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento. No se proporcionan en la informacion disponible datos sobre el numero de tokens, la composicion del conjunto de entrenamiento ni si se empleo RLHF o DPO, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto: de 768 a 32 dimensiones mediante una proyeccion lineal.
- Preservacion de distancias euclideas por pares entre embeddings originales.
- Proyeccion de embeddings ya calculados sin descargar ni ejecutar el backbone (`Projection.from_pretrained`).
- Encodificacion de texto y reduccion en un solo paso mediante la API `GeoPres.embed`, que combina el backbone con la proyeccion.
- Integracion en pipelines de busqueda semantica: busqueda por similitud, recuperacion densa y clustering sobre vectores comprimidos.
- No genera texto, no razona, no ejecuta codigo y no tiene tool calling, agentes, vision ni modos think: no es un modelo generativo.

## Casos de uso

- Busqueda vectorial a gran escala: proyectando los embeddings de 768 a 32 dimensiones se reduce 24 veces el espacio de almacenamiento por vector, lo que permite indexar colecciones enormes en bases de datos vectoriales o en memoria con un coste de comparacion mucho menor, manteniendo la estructura de distancias aprendida por la proyeccion.
- Applicaciones con presupuesto de RAM limitado: equipos que ya usan all-mpnet-base-v2 pueden aplicar `Projection.project` sobre los embeddings almacenados sin reindexar con un modelo distinto, ya que la proyeccion es lineal y reversible en coste de calculo (una multiplicacion matricial).
- Busqueda semantica en dispositivos perifericos: el vector reducido de 32 floats ocupa aproximadamente 128 bytes en float32, lo que facilita mantener indices de miles de documentos en memoria en entornos embebidos o moviles.
- Deduplicacion y clustering de documentos: las distancias euclideas preservadas permiten agrupar documentos similares con tecnicas de clustering sobre vectores de 32 dimensiones, reduciendo el coste de las comparaciones frente a 768 dimensiones.
- Sistemas de recomendacion por similitud de texto: comparar descripciones, articulos o perfiles de usuario mediante similitud coseno o distancia euclidea sobre vectores de baja dimension, mas rapido que con embeddings completos.
- Evaluacion de pipelines de recuperacion: usar la proyeccion como paso de compresion en experimentos de recuperacion densa para medir el impacto de la reduccion dimensional en la precision, siempre que los embeddings de entrada se hayan generado con el pooling, la normalizacion y los prefijos de all-mpnet-base-v2.
- Reduccion de costes de almacenamiento en bases de datos vectoriales existentes: proyectar los vectores ya almacenados con `Projection.from_pretrained` sin volver a encodificar los textos, siempre que se sigan usando all-mpnet-base-v2 para las consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyeccion en si mesma requiere recursos minimos: una matriz de 32 x 768 se ejecuta en CPU y no necesita GPU dedicada.
- Si se usa `GeoPres.from_pretrained` para encodificar texto, el coste dominante es el backbone all-mpnet-base-v2 (no incluido en este repositorio); este backbone se ejecuta en CPU y en GPU consumer (RTX 4090, RTX 3090, etc.), aunque no se especifican requisitos exactos en la informacion disponible.
- Con `Projection.from_pretrained` no se descarga el backbone; la proyeccion de embeddings existentes puede hacerse en lotes en CPU.
- Despliegue: la libreria `geopres` (instalable con `pip install geopres`) es el mecanismo de carga; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un mapa lineal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (por ejemplo, otras proyecciones PCA/UMAP o tecnicas de reduccion dimensional sobre embeddings de texto), ya que no se publican metricas ni caracteristicas de modelos comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no resuelve tareas de lenguaje natural como generacion, razonamiento o codigo; solo reduce la dimensionalidad de embeddings.
- La entrada debe ser embeddings de `sentence-transformers/all-mpnet-base-v2` calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; usar embeddings de otro modelo o con otro preprocesado invalida la preservacion de distancias.
- El backbone no esta incluido en el repositorio: es necesario obtenerlo por separado o proporcionar embeddings ya calculados.
- La licencia no esta indicada en la informacion disponible, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original.
- Los idiomas no estan indicados; la calidad de la proyeccion depende del backbone subyacente y de la distribucion de los datos de entrenamiento, no disponible.
- El repositorio tiene 34 descargas y 0 likes en el momento de la consulta y un tamano de repositorio de 0,0 GB; es un proyecto muy reciente y poco validado por terceros.
- La proyeccion es lineal: si la estructura de los embeddings originales no se preserva bien en un espacio de 32 dimensiones, la recuperacion empeorara; no se publican metricas de recuperacion en la informacion disponible.
- No se mencionan sesgos ni riesgos de alucinacion, dado que no es un modelo de lenguaje; cualquier sesgo derivaria del backbone y de los datos de entrenamiento de la proyeccion, no descritos.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-32
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Paper: https://arxiv.org/abs/2612.29450 (On Post-Hoc Dimensionality Reduction of Text Embeddings, EACL 2027)
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
