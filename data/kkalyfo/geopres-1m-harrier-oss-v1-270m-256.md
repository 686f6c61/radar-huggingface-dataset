# kkalyfo/geopres-1m-harrier-oss-v1-270m-256

## Resumen

GeoPres projection: microsoft/harrier-oss-v1-270m -> 256 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo en Hugging Face. No es un modelo de lenguaje, sino una matriz de proyeccion lineal `W` de 256 x 640 entrenada con la libreria GeoPres para proyectar los embeddings de 640 dimensiones de `microsoft/harrier-oss-v1-270m` a un espacio de 256 dimensiones preservando las distancias euclideas por pares.

El artefacto resuelve el coste de almacenamiento y de busqueda vectorial asociado a embeddings de gran dimension: al reducir de 640 a 256 dimensiones se recorta la huella en memoria de los indices y el numero de operaciones por consulta, manteniendo la geometria relativa de los vectores. El backbone `microsoft/harrier-oss-v1-270m` es una pieza externa que no se distribuye en este repositorio y permanece congelado.

Es relevante ahora porque la reduccion se hace a posteriori, sin reentrenar el encoder: el calculo en inferencia se reduce a una unica multiplicacion matricial, y la proyeccion puede aplicarse tambien a embeddings ya calculados por otros sistemas (TEI, bases de datos vectoriales o trabajos por lotes). El repositorio aparece el 24 de diciembre de 2026 con 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 256 x 640) sobre embeddings congelados de microsoft/harrier-oss-v1-270m |
| Parametros totales | No disponible (no es un modelo neuronal; el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; depende del backbone microsoft/harrier-oss-v1-270m |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (depende del backbone) |
| Licencia | No disponible |
| Formato de pesos | Formato gestionado por la libreria geopres (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto contiene exclusivamente una matriz de proyeccion lineal `W` de 256 x 640 entrenada con la herramienta GeoPres para preservar distancias euclideas por pares entre los embeddings producidos por `microsoft/harrier-oss-v1-270m`. El backbone no se distribuye: se mantiene congelado y se usa solo para generar los vectores de entrada de 640 dimensiones. La transformacion consiste en multiplicar cada embedding (n, 640) por la matriz para obtener (n, 256). No hay capas adicionales no lineales ni mecanismos de atencion propios.

Segun la model card, esta proyeccion se entreno con 1 millon de puntos de datos en lugar de los 10 millones empleados en el metodo publicado en el articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). No se detalla en la informacion disponible la composicion del conjunto de entrenamiento, el esquema de adherencia (pooling, normalizacion y prefijos) ni si hubo fases de optimizacion adicionales. La proyeccion asume que la entrada se ha calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; en caso contrario, la preservacion geometrica no esta garantizada.

## Capacidades

- No genera texto ni realiza tareas de razonamiento, matematicas o codigo: es una transformacion geometrica sobre vectores.
- Reduce dimensionalidad de embeddings de texto de 640 a 256 dimensiones en una sola multiplicacion matricial.
- Preserva distancias euclideas por pares, lo que mantiene la estructura relativa util para busqueda por similitud y clustering.
- Dos modos de uso: `GeoPres` (encode del texto con el backbone y reduccion) y `Projection` (reduccion de embeddings ya calculados sin descargar el backbone).
- Independiente del sistema que genere los embeddings: puede aplicarse a lotes producidos por TEI, bases de datos vectoriales u otros procesos.
- No soporta tool calling, agentes, vision, audio ni modo de pensamiento.

## Casos de uso

- Reduccion de indices vectoriales en produccion: proyectar los embeddings de 640 a 256 dimensiones reduce la memoria del indice y el coste por consulta; la matriz se aplica en un paso unico sobre cada vector antes de la indexacion.
- Busqueda semantica de bajo latencia: al acortar la dimension tambien se acelera el calculo de similitud en motores como bases vectoriales, manteniendo las distancias relativas necesarias para ordenar resultados.
- Reindexado economico de corpus existentes: con la clase `Projection` se transforman embeddings ya generados por TEI o por lotes sin volver a ejecutar el backbone sobre el texto original.
- Sistemas de recuperacion con restricciones de memoria en hardware modesto: un espacio de 256 dimensiones permite almacenar mas vectores en RAM o VRAM que un espacio de 640, util para entornos con recursos limitados.
- Agrupamiento y deduplicacion a gran escala: la preservacion de distancias euclideas hace que los resultados de clustering sobre embeddings reducidos se aproximen a los del espacio original, con menor coste computacional.
- Prototipado de pipelines de RAG: se puede evaluar rapida la degradacion de calidad frente a la parte completa del backbone antes de fijar la dimension de indice en un sistema de recuperacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de fidelidad de la proyeccion (como correlacion de distancias o recall@k) para el modelo entrenado con 1 millon de puntos; el articulo citado describe el metodo general y no contienen en la informacion proporcionada numeros específicos de este artefacto.

## Requisitos de hardware

- No aplica VRAM para el backbone en el modo `Projection`: solo se carga una matriz de 256 x 640, del orden de 164.000 elementos, que cabe sobradamente en cualquier dispositivo.
- El modo `GeoPres` completo requiere cargar `microsoft/harrier-oss-v1-270m`; la VRAM depende de ese backbone, no disponible en la informacion proporcionada.
- Cabe en cualquier GPU de consumo e incluso puede ejecutarse en CPU por la magnitud de la multiplicacion.
- Despliegue: libreria geopres (`pip install geopres`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste adicional sobre el encoder es una multiplicacion matricial (n x 640) x (640 x 256), despreciable frente al coste de codificar texto con el backbone.
- No se especifica cuantizacion; tampoco se indica requisito de aceleradores especializados.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con esta informacion para hacer una comparativa cuantitativa.

| Aspecto | Este artefacto | Alternativa | Comentario |
|---|---|---|---|
| Tipo | Proyeccion lineal 256 x 640 sobre embeddings | No disponible | No se han identificado proyecciones GeoPres publicadas para el mismo backbone en la informacion disponible |
| Dimension de salida | 256 | No disponible | El metodo del articulo cita 10M de datos de entrenamiento; este usa 1M |
| Licencia | No disponible | No disponible | La licencia del backbone tambien queda fuera de la informacion proporcionada |

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio; no se puede asumir uso comercial libre sin verificarla directamente en la pagina del modelo y en la del backbone.
- La proyeccion es lineal: la preservacion de distancias es una aproximacion y puede degradarse en subespacios concretos; no se han publicado metricas de calidad.
- Entrenada con 1 millon de puntos en lugar de los 10 millones del articulo original, lo que puede reducir la fidelidad frente a la configuracion publicada.
- Requiere que los embeddings de entrada se hayan calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; entradas con otra normalizacion producen resultados no garantizados.
- No es un modelo generativo: no debe usarse para generacion de texto, razonamiento ni tareas de QA directas.
- No hay informacion sobre idiomas, sesgos ni cobertura multilingue; hereda las limitaciones del backbone `microsoft/harrier-oss-v1-270m`.
- El repositorio registra 0 descargas y 0 likes en el momento consultado; conviene validar el artefacto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-270m-256
- Backbone congelado: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Articulo (EACL 2027): https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete en PyPI: https://pypi.org/project/geopres/
