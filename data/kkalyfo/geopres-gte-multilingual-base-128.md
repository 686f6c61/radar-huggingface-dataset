# kkalyfo/geopres-gte-multilingual-base-128

## Resumen

GeoPres projection: Alibaba-NLP/gte-multilingual-base -> 128 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo. No es un modelo de lenguaje ni un encoder entrenado desde cero, sino una matriz de proyeccion lineal `W` de 128 x 768 entrenada con la libreria GeoPres para preservar las distancias euclideas por pares entre los embeddings del backbone Alibaba-NLP/gte-multilingual-base. El backbone permanece congelado y no se incluye en el repositorio.

El problema que resuelve es el coste de almacenamiento y busqueda en sistemas de recuperacion vectorial: comprimir embeddings de 768 dimensiones a 128 reduce el espacio ocupado y acelera la busqueda aproximada, manteniendo la geometria relativa de los vectores. La inferencia consiste en una unica multiplicacion de matrices, por lo que el coste computacional anadido es despreciable frente al del encoder original.

La relevancia del artefacto es doble: por un lado, ofrece una via de compresion post-hoc compatible con un encoder multilingue ampliamente usado; por otro, esta respaldado por el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), lo que le da un marco metodologico verificable. El repositorio es muy pequeno (0,0 GB) y acumula 52 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz `W` de 128 x 768) sobre embeddings congelados de Alibaba-NLP/gte-multilingual-base |
| Parametros totales | 98.304 (128 x 768) en la matriz de proyeccion; el backbone no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados del backbone multilingue, no declarados) |
| Licencia | no disponible |
| Formato de pesos | pesos cargables mediante la libreria `geopres` (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es una transformacion lineal `W` de 768 a 128 dimensiones, entrenada con GeoPres para preservar distancias euclideas por pares entre los embeddings del backbone Alibaba-NLP/gte-multilingual-base. El backbone esta congelado y no forma parte del repositorio; la model card indica explicitamente que no se descarga al usar la clase `Projection`. La inferencia se reduce a una multiplicacion de matrices, sin capas no lineales ni atencion adicional.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de ajuste adicionales. La unica referencia metodologica es el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027), que describe el enfoque GeoPres. Es un requisito explicito que los embeddings de entrada se calculen con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; de lo contrario, la proyeccion no es valida.

## Capacidades

- Reduccion de dimensionalidad de embeddings: transforma vectores de 768 a 128 dimensiones preservando distancias euclideas por pares.
- Proyeccion de embeddings ya calculados: la clase `Projection` permite aplicar la matriz a lotes de vectores existentes sin volver a codificar texto.
- Codificacion y reduccion en un solo paso: la clase `GeoPres` encadena la codificacion del backbone y la proyeccion.
- Compatibilidad con pipelines de recuperacion vectorial que ya usan Alibaba-NLP/gte-multilingual-base.
- No realiza generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues propias; dependen del backbone.

## Casos de uso

- Compresion de indices vectoriales en produccion: si un sistema ya indexa embeddings de 768 dimensiones de gte-multilingual-base, aplicar la proyeccion reduce el almacenamiento por vector en un factor de 6 y acelera la busqueda aproximada, a cambio de una perdida de fidelidad geometrica que debe medirse con el conjunto de evaluacion propio.
- Busqueda semantica en entornos con memoria limitada: desplegar el indice de 128 dimensiones en instancias mas pequenas o en bases de datos vectoriales con limites de dimension por coleccion.
- Reindexacion por lotes de un corpus existente: usar `Projection.from_pretrained` sobre embeddings ya calculados por TEI o por un job batch, sin necesidad de volver a pasar el texto por el encoder.
- Prototipado rapido de sistemas RAG: reducir el coste de almacenamiento durante la fase de experimentacion manteniendo el mismo encoder de referencia.
- Deduplicacion y clustering de documentos a gran escala: las distancias euclideas preservadas permiten reutilizar umbrales de similitud calibrados sobre el espacio original, con verificacion previa.
- Evaluacion de tecnicas de reduccion post-hoc: servir como punto de comparacion frente a PCA, random projection u otros metodos en experimentos de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (nDCG, recall@k), de preservacion de distancias (correlacion de Pearson o Spearman entre distancias originales y proyectadas) ni comparaciones con otros metodos de reduccion.

## Requisitos de hardware

- VRAM estimada para la proyeccion: inferior a 1 MB para la matriz `W`; el coste real lo determina el backbone, no el artefacto.
- GPU recomendadas: cualquiera capaz de ejecutar Alibaba-NLP/gte-multilingual-base; para la proyeccion aislada basta CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU para la aplicacion de la matriz sobre lotes de embeddings.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; al ser una multiplicacion de matrices, el coste es despreciable frente a la codificacion del backbone.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del artefacto, por lo que la comparativa se limita a caracteristicas estructurales.

| Artefacto | Dimension de salida | Metodo | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-gte-multilingual-base-128 | 128 | Proyeccion lineal supervisada por distancias (GeoPres) | Alibaba-NLP/gte-multilingual-base (congelado) | no disponible | Hugging Face, 52 descargas |
| PCA post-hoc sobre el mismo backbone | configurable | Analisis de componentes principales | Alibaba-NLP/gte-multilingual-base | no aplica | Implementacion propia |
| Random projection (Johnson-Lindenstrauss) | configurable | Proyeccion aleatoria | Alibaba-NLP/gte-multilingual-base | no aplica | Implementacion propia |
| Matryoshka Representation Learning (modelos que lo soportan) | variable | Entrenamiento con truncamiento anidado | Depende del modelo | Depende del modelo | requiere modelo entrenado con MRL |

No se han encontrado en la informacion disponible modelos comparables directos publicados con la misma metodologia y el mismo backbone.

## Limitaciones y advertencias

- El artefacto solo es valido para embeddings de Alibaba-NLP/gte-multilingual-base calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion invalida la proyeccion.
- No es un modelo autonomo: sin el backbone no puede codificar texto.
- La reduccion de 768 a 128 dimensiones implica perdida de informacion; no se documenta la magnitud de esa perdida en tareas de recuperacion.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de integrarlo en produccion.
- No se declaran idiomas soportados ni sesgos conocidos.
- El repositorio tiene un tamano de 0,0 GB y 52 descargas, con 0 likes; la madurez y el mantenimiento del proyecto no estan contrastados.
- No se especifica el formato de pesos, lo que complica la integracion fuera del ecosistema `geopres`.
- Riesgo de alucinacion no aplicable: el artefacto no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkalyfo/geopres-gte-multilingual-base-128
- Backbone: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
