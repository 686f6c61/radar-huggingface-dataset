# kkalyfo/geopres-gte-multilingual-base-128

## Resumen

`kkalyfo/geopres-gte-multilingual-base-128` es un mapa lineal de proyeccion (matriz `W` de 128 x 768) entrenado con el metodo GeoPres para reducir la dimensionalidad de los embeddings de `Alibaba-NLP/gte-multilingual-base` de 768 a 128 dimensiones. Lo publica el autor kkalyfo (Konstantinos Kalyfommatos, segun los enlaces del repositorio) como artefacto complementario del articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

El problema que resuelve es el coste de almacenamiento y de computo en la busqueda vectorial: proyectar los embeddings a 128 dimensiones reduce seis veces el tamano de los indices y acelera las distancias, manteniendo la geometria pairwise del espacio original. La innovacion clave es que GeoPres entrena la matriz con el objetivo de preservar distancias euclideas por pares, no de aproximar directamente la matriz original.

El artefacto no incluye el backbone: `Alibaba-NLP/gte-multilingual-base` se descarga aparte y permanece congelado. La inferencia es una unica multiplicacion de matrices, lo que lo hace extremadamente ligero de desplegar. La libreria `geopres` soporta tanto el pipeline completo (encode + proyeccion) como la proyeccion de embeddings ya calculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal de proyeccion (128 x 768); backbone transformer congelado `Alibaba-NLP/gte-multilingual-base` |
| Parametros totales | 128 x 768 = 98.304 parametros en la proyeccion; backbone no incluido (no disponible en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone `gte-multilingual-base`) |
| Tipos de cuantizacion | No disponible (la proyeccion es una matriz densa de 98.304 pesos; la cuantizacion aplica al backbone, no documentada) |
| Idiomas soportados | No disponible (heredados del backbone `gte-multilingual-base`; la model card no los lista explicitamente) |
| Licencia | No disponible |
| Formato de pesos | No especificado en la model card; libreria `geopres` (tamano del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El artefacto es una matriz `W` de 128 x 768 que transforma embeddings de 768 dimensiones en vectores de 128. El backbone `Alibaba-NLP/gte-multilingual-base` esta congelado y no se incluye; la model card indica explicitamente que la inferencia es una sola multiplicacion de matrices. No se documenta en la informacion proporcionada si `W` es lineal sin sesgo ni si existe termino de bias; la model card solo lo describe como "linear map `W` (128 x 768)".

El entrenamiento sigue el metodo GeoPres descrito en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), cuyo objetivo declarado es preservar las distancias euclideas pairwise entre embeddings del backbone. La model card advierte que los embeddings de entrada deben calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO (no aplica a un mapa de proyeccion). No se documenta ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Reduccion de dimensionalidad post-hoc de embeddings de texto: transforma vectores de 768 a 128 dimensiones.
- Preservacion de distancias euclideas pairwise, orientada a tareas de similitud y busqueda vectorial.
- Proyeccion independiente de embeddings ya calculados (sin descargar el backbone) mediante `Projection.project`.
- Encoder completo integrado mediante `GeoPres.embed`, que encadena el backbone y la proyeccion.
- Compatible con embeddings generados por TEI, bases de datos vectoriales o trabajos por lotes, siempre que sigan el esquema de pooling, normalizacion y prefijos del backbone.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un bloque de proyeccion geometrica.
- Capacidades multilingues heredadas del backbone, no documentadas de forma especifica en esta model card.

## Casos de uso

- Busqueda semantica a gran escala: proyectar los embeddings de 768 a 128 dimensiones reduce seis veces el almacenamiento de los vectores y acelera los calculos de distancia en bases de datos vectoriales, manteniendo la preservacion de distancias euclideas pairwise entrenada con GeoPres.
- Reindexacion de colecciones existentes: si ya se dispone de embeddings de `gte-multilingual-base` generados por TEI o un trabajo batch, `Projection.project` permite comprimirlos sin volver a ejecutar el backbone, ahorrando coste de inferencia.
- Deteccion de duplicados y deduplicacion: la preservacion de distancias pairwise favorece que los umbrales de similitud calibrados en 768 dimensiones sigan funcionando tras la proyeccion a 128.
- Recomendacion de contenidos: similitud entre documentos o articulos calculada con embeddings proyectados, donde la reduccion de dimensionalidad abarata el scoring en tiempo real.
- Clustering y analisis exploratorio: los embeddings de 128 dimensiones son mas manejables para algoritmos de clustering y visualizacion que los de 768, sin perder la estructura geometrica del espacio original.
- Pipelines con memoria limitada: en despliegues donde el indice vectorial reside en RAM, la matriz de 98.304 parametros permite proyectar al vuelo con un coste de computo minimo (una multiplicacion de matrices).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyeccion en si (98.304 parametros) ocupa menos de 1 MB en precision completa; se ejecuta en CPU sin problemas.
- El backbone `Alibaba-NLP/gte-multilingual-base` no se incluye y debe ejecutarse por separado; en la informacion proporcionada no se detalla su huella de memoria.
- GPU recomendadas: no disponible en la informacion proporcionada para el backbone; la proyeccion no requiere GPU.
- Cabe en cualquier GPU consumer, e incluso en CPU, por parte de la proyeccion; el backbone requiere los recursos de un modelo base de embeddings multilingue (no cuantificado en esta ficha por falta de datos).
- Opciones de despliegue: `geopres` (libreria oficial); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros de la proyeccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geopres-gte-multilingual-base-128 | Proyeccion lineal post-hoc | 128 | 98.304 | No disponible | Hugging Face (36 descargas, 0 likes) |
| geopres-gte-multilingual-base-128 | Proyeccion lineal post-hoc | 128 | 98.304 | No disponible | PyPI (`geopres`) |
| Backbone `Alibaba-NLP/gte-multilingual-base` | Modelo de embeddings completo | 768 (no disponible en detalle) | N/A | No disponible en esta ficha | Hugging Face |

No se dispone en la informacion proporcionada de otros artefactos GeoPres comparables ni de modelos de reduccion de dimensionalidad alternativos con datos verificables, por lo que la comparativa se limita a los enlaces citados en la model card.

## Limitaciones y advertencias

- El artefacto no incluye el backbone: es obligatorio descargar y ejecutar `Alibaba-NLP/gte-multilingual-base` por separado para usar `GeoPres.embed`.
- Los embeddings de entrada deben calcularse con la misma configuracion de pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion degrada la preservacion de distancias.
- No se ha publicado informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica especifica de esta proyeccion.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- El modelo esta orientado exclusivamente a embeddings y similitud; no es apto para generacion de texto ni tareas generativas.
- El numero de descargas (36) y likes (0) es muy bajo, lo que sugiere poca validacion por parte de la comunidad; conviene verificar la calidad de la proyeccion con datos propios antes de usarla en produccion.
- El paper se cita como EACL 2027 y el identificador arXiv es 2612.29450; verificar la vigencia del articulo antes de citarlo en documentacion tecnica.

## Enlaces

- [Hugging Face: kkalyfo/geopres-gte-multilingual-base-128](https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-128)
- [Backbone: Alibaba-NLP/gte-multilingual-base](https://huggingface.co/Alibaba-NLP/gte-multilingual-base)
- [Paper: On Post-Hoc Dimensionality Reduction of Text Embeddings (arXiv:2612.29450)](https://arxiv.org/abs/2612.29450)
- [Codigo: github.com/konstantinoskalyfommatos/geopres](https://github.com/konstantinoskalyfommatos/geopres)
- [Paquete: pypi.org/project/geopres](https://pypi.org/project/geopres/)
