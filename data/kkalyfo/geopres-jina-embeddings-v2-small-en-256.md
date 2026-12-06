# kkalyfo/geopres-jina-embeddings-v2-small-en-256

## Resumen

GeoPres projection: jina-embeddings-v2-small-en -> 256 dimensiones es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo en Hugging Face. No es un modelo de lenguaje ni un encoder de texto completo, sino una matriz lineal `W` de 256 x 512 entrenada con la libreria GeoPres para proyectar embeddings de 512 dimensiones generados por el backbone `jinaai/jina-embeddings-v2-small-en` a un espacio de 256 dimensiones, preservando las distancias euclideas por pares entre los vectores originales.

El problema que resuelve es el coste de almacenamiento y computo asociado a mantener embeddings de alta dimension en indices vectoriales: reducir de 512 a 256 dimensiones permite aproximadamente la mitad de memoria por vector y busquedas mas rapidas en bases de datos vectoriales, con el objetivo explicito de mantener la estructura geometrica del espacio original. El backbone no se incluye en el repositorio (esta congelado y debe descargarse por separado), y la inferencia consiste en una unica multiplicacion de matrices.

El artefacto se asocia al paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y a la libreria `geopres` disponible en PyPI. Su relevancia es acotada: es una utilidad post-hoc para pipelines que ya usan el encoder de Jina, no un modelo autonomo. El repositorio tiene un tamano declarado de 0.0 GB y 78 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal post-hoc (matriz W de 256 x 512); backbone transformer congelado no incluido |
| Parametros totales | 131.072 pesos en la matriz de proyeccion (256 x 512); backbone no incluido |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del backbone `jina-embeddings-v2-small-en`, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de la libreria `geopres` (carga via `GeoPres.from_pretrained` o `Projection.from_pretrained`); no se declara safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una proyeccion lineal pura: una matriz `W` de 256 x 512 entrenada con GeoPres para preservar las distancias euclideas por pares entre los embeddings de `jinaai/jina-embeddings-v2-small-en`. El backbone queda congelado y no forma parte del repositorio; solo se distribuye el mapa lineal. La inferencia es una unica multiplicacion de matrices, sin capas adicionales ni no linealidades declaradas.

El entrenamiento se realizo sobre embeddings calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento, segun advierte la model card. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a una proyeccion de este tipo). La innovacion tecnica declarada es la preservacion de estructura geometrica (distancias por pares) frente a alternativas como PCA, y la separacion entre codificacion y proyeccion: la matriz puede aplicarse a embeddings ya existentes sin descargar el backbone.

## Capacidades

- Reduccion de dimensionalidad de embeddings de 512 a 256 dimensiones mediante una matriz lineal entrenada.
- Preservacion de distancias euclideas por pares entre vectores del espacio original.
- Codificacion y reduccion en un solo paso mediante `GeoPres.embed`, que descarga y usa el backbone.
- Proyeccion de embeddings preexistentes mediante `Projection.project`, sin descargar el backbone ni codificar texto.
- Integracion con embeddings almacenados en bases de datos vectoriales, TEI o trabajos por lotes.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Reduccion de costes de almacenamiento en bases de datos vectoriales: aplicar la proyeccion a embeddings de Jina ya indexados para pasar de 512 a 256 dimensiones y aproximadamente la mitad de memoria por vector, manteniendo la estructura de distancias.
- Aceleracion de busquedas por similitud: indices con vectores de 256 dimensiones reducen el coste de calculo de distancias en busquedas k-NN, adecuado cuando el corpus es grande y la latencia importa.
- Migracion progresiva de pipelines existentes: si el sistema ya genera embeddings con `jina-embeddings-v2-small-en` via TEI o por lotes, `Projection.project` permite reducir sin reindexar desde cero ni descargar el backbone.
- Experimentacion en recuperacion de informacion: comparar calidad de recuperacion con 512 frente a 256 dimensiones usando la misma base de embeddings, para decidir si la reduccion es aceptable en un dominio concreto.
- Despliegue en entornos con memoria limitada: pipelines que almacenan millones de vectores en RAM o en disco pueden beneficiarse de la proyeccion sin cambiar el encoder.
- Prototipado de sistemas RAG: reducir la huella del indice vectorial en entornos de desarrollo o pruebas donde los recursos son escasos, manteniendo el encoder original para la codificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La proyeccion en si requiere recursos minimos: una multiplicacion de matrices de 256 x 512 por vector, ejecutable en CPU sin GPU dedicada.
- El uso via `GeoPres.embed` requiere ademas ejecutar el backbone `jinaai/jina-embeddings-v2-small-en`, cuyos requisitos de VRAM no se detallan en la informacion disponible.
- GPU recomendadas para el backbone: no disponible en la informacion proporcionada.
- No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el artefacto se usa a traves de la libreria `geopres`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| geopres-jina-embeddings-v2-small-en-256 | Proyeccion lineal post-hoc | 256 | 131.072 (matriz) | no disponible | no disponible | Hugging Face |
| jinaai/jina-embeddings-v2-small-en | Encoder de texto | 512 | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| PCA / reduccion clasica | Metodo estadistico | configurable | no aplica | no aplica | no aplica | Ampliamente disponible |

La comparativa con alternativas de la misma categoria (otras proyecciones GeoPres u otros metodos de reduccion) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el backbone `jinaai/jina-embeddings-v2-small-en` para codificar texto, o embeddings ya calculados con ese mismo modelo.
- La entrada debe haberse calculado con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; embeddings de otro encoder o con otro preprocesado produciran proyecciones invalidas.
- La reduccion de 512 a 256 dimensiones es con perdida: la preservacion de distancias es aproximada, no exacta.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no declarados; dependen del backbone de Jina.
- Sesgos y riesgo de alucinacion: no aplicables directamente a la proyeccion, pero heredados del backbone en la codificacion.
- Repositorio con 0.0 GB declarados y 78 descargas: ecosistema muy reducido, sin senales de mantenimiento o validacion externa.
- Fecha de creacion declarada en 2026, posterior a la fecha habitual de referencia; conviene verificar la vigencia del artefacto antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-jina-embeddings-v2-small-en-256
- Backbone: https://huggingface.co/jinaai/jina-embeddings-v2-small-en
- Paper (EACL 2027): https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
