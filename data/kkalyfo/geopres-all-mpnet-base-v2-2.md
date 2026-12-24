# kkalyfo/geopres-all-mpnet-base-v2-2

## Resumen

`kkalyfo/geopres-all-mpnet-base-v2-2` no es un modelo de lenguaje, sino un artefacto de reduccion de dimensionalidad: una proyeccion lineal `W` de 2 x 768 entrenada con la libreria GeoPres para comprimir los embeddings de `sentence-transformers/all-mpnet-base-v2` (768 dimensiones) a solo 2 dimensiones preservando las distancias euclideas por pares. Lo publica el autor kkalyfo y se distribuye como objeto de la libreria `geopres` en Hugging Face, con un tamano de repositorio practicamente nulo (0.0 GB) porque solo contiene la matriz de proyeccion, no el backbone.

Su relevancia es metodologica: el trabajo asociado (paper "On Post-Hoc Dimensionality Reduction of Text Embeddings", EACL 2027) propone reduccion post-hoc de embeddings de texto y usa el caso 2D como extremo para visualizacion. Al ser un caso extremo, el propio autor advierte que la retencion en MTEB cae al 35-38 % respecto al modelo completo. La utilidad practica esta en inspeccion visual de espacios de embeddings, no en recuperacion semantica.

El modelo base subyacente (all-mpnet-base-v2) es un transformer MPNet de 109 millones de parametros con 768 dimensiones de salida; el backbone se mantiene congelado y no se incluye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (2 x 768) sobre embeddings congelados de MPNet (sentence-transformers/all-mpnet-base-v2) |
| Parametros totales | Matriz de 2 x 768 (1536 valores); backbone MPNet de ~109 M parametros no incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del backbone no incluido; no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos de la libreria `geopres` (no se indica GGUF ni safetensors); tamano de repo 0.0 GB |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal de rango bajo: un mapa `W` de 2 x 768 entrenado con GeoPres para conservar distancias euclideas por pares entre los embeddings de `all-mpnet-base-v2`. El backbone se mantiene congelado y no se descarga cuando se usa solo la matriz (`Projection.from_pretrained`); la inferencia se reduce a una unica multiplicacion de matrices.

Dado que la proyeccion opera sobre embeddings ya calculados, el requisito critico es que la entrada proceda de `sentence-transformers/all-mpnet-base-v2` con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento. No se detallan en la informacion disponible el volumen de datos de entrenamiento, su composicion ni si se empleo algun esquema de optimizacion especifico mas alla de la preservacion de distancias.

## Capacidades

- Generacion de texto: no, es un proyector de embeddings, no un modelo generativo.
- Reduccion de dimensionalidad post-hoc: mapea embeddings de 768 dimensiones a 2 dimensiones.
- Preservacion de distancias euclideas por pares (objetivo de entrenamiento).
- Uso en dos modalidades: extremo a extremo (`GeoPres.from_pretrained` + `embed`) o solo proyeccion (`Projection.from_pretrained` + `project`).
- Acepta lotes (`(n, 768) -> (n, 2)`), por lo que sirve para lotes de embeddings ya calculados en una base de datos vectorial o en un job por lotes.
- Visualizacion de espacios de embeddings en 2D.
- Tool calling, agentes, razonamiento multilingue o modo thinking: no aplica.

## Casos de uso

- Visualizacion de un corpus de embeddings en un scatter plot 2D: proyectar las representaciones de `all-mpnet-base-v2` de un conjunto de documentos o consultas para inspeccionar clusters tematicos sin ejecutar t-SNE ni UMAP.
- Comprobacion rapida de separabilidad de clases: proyectar embeddings etiquetados a 2D y ver si las clases se agrupan, como diagnostico previo a un entrenamiento supervisado.
- Generacion de graficos en informes tecnicos: obtener coordenadas 2D de ejemplos representativos para ilustrar articulos o demos sobre espacios semanticos.
- Analisis de deriva en colecciones de documentos: proyectar embeddings antiguos y nuevos con la misma matriz y comparar la posicion de los grupos a lo largo del tiempo.
- Integracion en pipelines que ya calculan embeddings en una base vectorial: usar `Projection` sobre matrices `(n, 768)` sin volver a cargar el backbone, lo que evita el coste de re-encoder.
- Prototipado docente o de investigacion: mostrar de forma tangible que una proyeccion lineal a 2 dimensiones destruye gran parte de la informacion semantica, con la cifra de retencion MTEB (~35-38 %) como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo aportado por el autor es que, al reducir a 2 dimensiones, la retencion en MTEB cae al ~35-38 % del modelo completo (seccion 6 del paper), lo que cuantifica el coste de esta configuracion extrema generada para visualizacion.

## Requisitos de hardware

- La proyeccion en si es una multiplicacion de matrices 2 x 768: se ejecuta en CPU y el coste es despreciable frente a cualquier encoder.
- El backbone `all-mpnet-base-v2` (~109 M parametros) no se incluye en el repositorio; si se usa la modalidad `GeoPres.embed`, hay que descargarlo aparte y reservar unos cientos de MB de memoria (estimacion orientativa, no aportada por el autor).
- Cabe en cualquier GPU de consumo; tambien en CPU para volumentes moderados.
- Opciones de despliegue: paquete `geopres` de PyPI (`pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Coste de inferencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-all-mpnet-base-v2-2 | Proyeccion lineal post-hoc (GeoPres) | 2 | Una multiplicacion de matrices | No disponible | Hugging Face + PyPI |
| sentence-transformers/all-mpnet-base-v2 | Embeddings densos (backbone) | 768 | Encoder MPNet (~109 M) | No disponible en esta ficha | Hugging Face |
| PCA / UMAP / t-SNE | Reduccion no lineal o clasica | Variable (2D en visualizacion) | Ajuste por dataset | Librerias estandar | Comunidad |

No se conocen otros artefactos GeoPres publicados para esta combinacion que permitan una comparativa numerica; los datos de rendimiento relativo frente al backbone completo no estan disponibles salvo la referencia de retencion MTEB mencionada.

## Limitaciones y advertencias

- Es un caso extremo de reduccion a 2 dimensiones: el autor documenta una retencion en MTEB del ~35-38 %, por lo que no debe usarse para recuperacion, busqueda semantica ni clasificacion.
- Dependencia estricta del backbone: la entrada debe ser `all-mpnet-base-v2` con el mismo pooling, normalizacion y prefijos que en entrenamiento; cualquier otra fuente invalida la proyeccion.
- El backbone no esta incluido en el repositorio, de modo que `Projection.from_pretrained` solo aplica a embeddings ya calculados.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas y contexto no documentados; hereda lo que ofrezca el backbone, no especificado aqui.
- Riesgo de alucinacion: no aplica al no ser un modelo generativo, pero la interpretacion visual de clusters 2D puede inducir conclusiones erroneas por la perdida de informacion.
- Repositorio con 43 descargas y 0 likes; no hay evidencia de validacion en produccion por terceros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-2
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Paper: https://arxiv.org/abs/2612.29450
