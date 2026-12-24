# kkalyfo/geopres-all-mpnet-base-v2-64

## Resumen

`kkalyfo/geopres-all-mpnet-base-v2-64` es un artefacto de reduccion de dimensionalidad publicado en Hugging Face por kkalyfo (Konstantinos Kalyfommatos, autor del paquete GeoPres). No es un modelo linguistico completo, sino un mapa lineal `W` de 64 x 768 entrenado para proyectar los embeddings de 768 dimensiones de `sentence-transformers/all-mpnet-base-v2` a un espacio de 64 dimensiones conservando las distancias euclideas por pares.

El artefacto surge del trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings", presentado en EACL 2027 (arXiv:2612.29450). Su relevancia practica es directa: reducir cuatro veces el tamano de los vectores almacenados en bases de datos vectoriales reduce tanto el almacenamiento como el coste de calculo en la busqueda por similitud, manteniendo la geometria relativa de los embeddings originales.

El backbone MPNet de 768 dimensiones no se incluye y permanece congelado; la inferencia del componente publicae es una unica multiplicacion matricial. Existe tambien la opcion de usar solo la matriz de proyeccion (`Projection`) para reducir embeddings ya calculados externamente, sin descargar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal / proyeccion lineal (64 x 768) sobre embeddings de `sentence-transformers/all-mpnet-base-v2` |
| Parametros totales | 49.152 pesos en la matriz de proyeccion; backbone no incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone, `all-mpnet-base-v2`, que tiene contexto limitado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo despliega libreria `geopres`, tamano 0.0 GB) |

## Arquitectura y entrenamiento

El modelo es una proyeccion lineal entrenada con GeoPres para conservar distancias euclideas por pares entre los embeddings de `sentence-transformers/all-mpnet-base-v2`. El backbone esta congelado y no se incluye en el paquete: la libreria `geopres` carga la matriz y, si se usa la clase `GeoPres`, encapsula el proceso de codificacion de texto y reduccion; si se usa `Projection`, solo aplica la matriz a embeddings precalculados.

La model card no detalla el numero de tokens, la composicion del dataset ni el proceso de entrenamiento. Los embeddings de entrada deben calcularse con el mismo pooling, normalizacion y prefijos empleados en los datos de entrenamiento, de modo que la proyeccion sea comsistente con los datos vistos durante el ajuste.

## Capacidades

- Reduccion de dimensionalidad de embeddings de texto, de 768 a 64 dimensiones, conservando distancias euclideas por pares.
- Proyeccion de embeddings ya existentes sin necesidad de descargar el backbone.
- Encapsulacion del pipeline de codificacion y proyeccion en una unica llamada (`GeoPres.embed`).
- Integracion con bases de datos vectoriales y pipelines donde los embeddings ya se han generado.
- No es un modelo de generacion de texto; no realiza razonamiento, codigo ni matematicas por si mismo.
- No tiene capacidades multilingues propias; estas dependen del modelo base MPNet.

## Casos de uso

- Almacenamiento comprimido en bases de datos vectoriales: reducir embeddings de 768 a 64 dimensiones multiplica por 12 la capacidad de vectores por GB, con impacto directo en coste de RAM y disco.
- Busqueda semantica a gran escala: la reduccion de dimensiones acelera el calculo de similitud y reduce el tiempo de consulta en indexado HNSW o IVF manteniendo la geometria relativa.
- Reindexado sin recomputar embeddings de texto: si ya se dispone de embeddings de `all-mpnet-base-v2` generados por TEI o un batch job, basta aplicar `Projection.project` para reducir sin volver a pasar por el modelo.
- Sistemas de recomendacion basados en contenido: representar ítems de texto en 64 dimensiones facilita el calculo de similitudes en tiempo real en entornos con memoria limitada.
- Clustering de documentos cortos: mantener distancias euclideas ayuda a que tecnicas como k-means sobre los vectores reducidos reproduzca agrupaciones cercanas a las del espacio original.
- Pipelines de deduplicacion: comparar documentos con similitud coseno sobre 64 dimensiones es mas rapido y barato que hacerlo sobre 768, manteniendo el orden relativo de distancias.
- Embeddings en dispositivos con poca memoria (movil, edge): vectores de 64 floats ocupan 256 bytes en float32, aptos para almacenamiento local en aplicaciones de recuperacion o filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La matriz de proyeccion tiene 49.152 pesos, por lo que ocupa unos 196 KB en float32 o 98 KB en float16; cabe en cualquier CPU y GPU.
- El backbone `sentence-transformers/all-mpnet-base-v2` no se incluye y, cuando se usa `GeoPres`, requiere su propio despliegue (modelo base de la familia MPNet, 12 capas, 768 de oculto).
- GPU recomendadas para el backbone: cualquier GPU consumer como RTX 3060/4090 es suficiente dado su tamano; para uso solo de `Projection`, CPU es adecuada.
- Opciones de despliegue: paquete `geopres` para integracion en Python; TEI u otros servidores pueden generar los embeddings de 768 que luego se reducen con `Projection`.
- Latencia y throughput: la proyeccion es una multiplicacion matricial de 768 x 64; en CPU es del orden de microsegundos por lote pequeño, aunque el cuello de botella real esta en el calculo de embeddings del backbone o en la generacion previa.

## Comparativa con modelos similares

| Modelo | Dimensiones de salida | Backbone de entrada | Tecnica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-all-mpnet-base-v2-64 | 64 | `all-mpnet-base-v2` (768) | Proyeccion lineal GeoPres | No disponible | Hugging Face, libreria geopres |
| PCA post-hoc sobre `all-mpnet-base-v2` | Configurable | `all-mpnet-base-v2` | Ajuste no supervisado PCA | N/A | Implementacion propia |
| `sentence-transformers/all-MiniLM-L6-v2` | 384 | MiniLM | Modelo dedicado | Apache 2.0 | Hugging Face |
| `sentence-transformers/all-mpnet-base-v2` (base) | 768 | MPNet | Sin reduccion | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo linguistico: no genera texto ni realiza tareas cognitivas; solo proyecta embeddings que deben provenir de `all-mpnet-base-v2`.
- La licencia no esta declarada explicitamente en la informacion disponible, lo que bloquea su uso comercial sin consultar al autor.
- Los embeddings de entrada deben calcularse con exactamente el mismo pooling, normalizacion y prefijos que en el entrenamiento; de lo contrario la proyeccion pierde fidelidad geometrica.
- La model card no reporta metricas cuantitativas de perdida de calidad (Spearman, MAP, recall) tras la reduccion a 64 dimensiones.
- No se detalla la composicion del dataset de entrenamiento ni los idiomas; aunque el backbone MPNet es principalmente ingles, la ficha no lo confirma.
- La reduccion a 64 dimensiones puede limitar la separacion de clases semanticamente proximas; conviene validar el impacto en tareas delicadas de recuperacion.
- El repo es de tamano 0.0 GB y tiene muy pocas descargas (34) y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-64
- Paper: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
