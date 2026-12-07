# kkalyfo/geopres-all-mpnet-base-v2-256

## Resumen

GeoPres projection es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) bajo el identificador `kkalyfo/geopres-all-mpnet-base-v2-256`. No es un modelo de lenguaje ni un encoder de frases completo: es un mapa lineal `W` de forma 256 x 768 entrenado con la libreria GeoPres para proyectar embeddings de 768 dimensiones generados por `sentence-transformers/all-mpnet-base-v2` a un espacio de 256 dimensiones, preservando las distancias euclideas por pares entre embeddings.

El problema que resuelve es el coste de almacenamiento y computo de vectores densos en sistemas de recuperacion semantica y bases de datos vectoriales: reducir 768 a 256 dimensiones supone un recorte del 66,7 % en el tamano de los vectores, con el objetivo de mantener la estructura geometrica del espacio original. El backbone esta congelado y no se incluye en el repositorio; la inferencia se reduce a una unica multiplicacion matricial.

El modelo esta asociado al paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y se distribuye como paquete Python `geopres`. Su relevancia es practica: permite abaratar indices vectoriales y pipelines de similitud sin reentrenar el encoder subyacente. El repositorio tiene un tamano de 0.0 GB y 60 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion matricial) de 256 x 768 sobre embeddings congelados de all-mpnet-base-v2 |
| Parametros totales | 196.608 (matriz 256 x 768); el backbone no esta incluido |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone all-mpnet-base-v2, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (cargado via `geopres`, presumiblemente safetensors u otro formato de la libreria) |

## Arquitectura y entrenamiento

La arquitectura es una proyeccion lineal post-hoc: una matriz `W` de 256 x 768 que transforma embeddings de 768 dimensiones en vectores de 256 dimensiones. El backbone `sentence-transformers/all-mpnet-base-v2` permanece congelado y no forma parte del repositorio; el artefacto publicado contiene unicamente el mapa lineal. La inferencia consiste en una multiplicacion matricial, sin capas adicionales ni no linealidades declaradas.

El entrenamiento se realizo con la libreria GeoPres, cuyo objetivo declarado es preservar las distancias euclideas por pares entre los embeddings originales. La model card no detalla el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de artefacto). La innovacion tecnica es el propio metodo GeoPres de reduccion de dimensionalidad post-hoc, descrito en el paper asociado a EACL 2027. Es requisito que los embeddings de entrada se calculen con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento.

## Capacidades

- Reduccion de dimensionalidad de embeddings: proyecta vectores de 768 a 256 dimensiones mediante una multiplicacion matricial.
- Preservacion de distancias: el entrenamiento optimiza la conservacion de distancias euclideas por pares.
- Encapsulado del backbone: el metodo `embed` codifica texto con all-mpnet-base-v2 y devuelve directamente el vector reducido.
- Proyeccion de embeddings existentes: el metodo `project` transforma matrices (n, 768) ya calculadas sin descargar ni ejecutar el backbone.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.
- No se declaran capacidades multilingues propias; dependen del backbone all-mpnet-base-v2, cuyos idiomas no se detallan en la model card.
- No se declara modo thinking ni ninguna capacidad especial adicional.

## Casos de uso

- Compresion de indices vectoriales: proyectar a 256 dimensiones los embeddings almacenados en una base de datos vectorial reduce el espacio ocupado aproximadamente un 66,7 % respecto a los 768 originales, manteniendo la geometria de distancias para busquedas por similitud.
- Busqueda semantica a gran escala: al reducir la dimension por vector, disminuye el coste de memoria y el tiempo de calculo de distancias en la busqueda de vecinos mas cercanos, adecuado para corpus con millones de fragmentos.
- Reutilizacion de embeddings ya calculados: con `Projection.project` se pueden transformar lotes de embeddings existentes (por ejemplo, generados por un servicio TEI o un job por lotes) sin volver a codificar el texto ni descargar el backbone.
- Deduplicacion y clustering de documentos: la preservacion de distancias euclideas por pares facilita agrupar textos similares en el espacio reducido con un coste de memoria menor.
- Sistemas de recomendacion basados en contenido: proyectar embeddings de items o descripciones a 256 dimensiones reduce el coste de similitud en linea manteniendo la estructura relativa entre items.
- Pipelines con restricciones de almacenamiento: en entornos con cuotas de disco o memoria limitadas, el mapa lineal permite mantener el mismo encoder de referencia con vectores de menor tamano.
- Cache de embeddings en produccion: almacenar representaciones de 256 dimensiones abarata la cache en memoria de un servicio de recuperacion que ya usa all-mpnet-base-v2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion, correlacion de distancias ni comparaciones cuantitativas con otras tecnicas de reduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable para el mapa lineal (matriz de 196.608 parametros); si se usa `embed`, hay que sumar la memoria del backbone all-mpnet-base-v2 (aproximadamente 420 MB en fp32 para unos 109 millones de parametros, estimacion orientativa).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el cuello de botella, si se usa el backbone, es el encoder, no la proyeccion.
- Cabe en GPU consumer: si, en cualquier GPU con suficiente memoria para el backbone (por ejemplo, RTX 3060 en adelante).
- Opciones de despliegue: paquete `geopres` (`pip install geopres`); la proyeccion es una multiplicacion matricial que puede integrarse en cualquier pipeline de NumPy/PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una sola multiplicacion matricial, el coste de la proyeccion es minimo frente al de codificar texto con el backbone.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de salida | Backbone | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kkalyfo/geopres-all-mpnet-base-v2-256 | Proyeccion lineal post-hoc | 256 | all-mpnet-base-v2 (congelado) | no disponible | Hugging Face, paquete geopres |
| all-mpnet-base-v2 (original) | Encoder de frases | 768 | MPNet | no disponible en la informacion | Hugging Face |
| Reduccion PCA post-hoc | Proyeccion lineal estadistica | configurable | cualquiera | segun implementacion | generica |
| sentence-transformers/all-MiniLM-L6-v2 | Encoder de frases | 384 | MiniLM | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo acepta embeddings generados por `sentence-transformers/all-mpnet-base-v2` con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; otras entradas producen proyecciones no validas.
- La preservacion de distancias es aproximada; la reduccion de 768 a 256 dimensiones introduce una perdida de informacion no cuantificada en la model card.
- No es un modelo generativo: no puede usarse para texto, codigo, razonamiento ni tareas de agente.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; dependen del backbone y de la distribucion de los datos de entrenamiento, no documentada.
- Sesgos y riesgo de alucinacion: no aplicables en sentido estricto al ser una proyeccion lineal, pero los sesgos del backbone all-mpnet-base-v2 se propagan al espacio reducido.
- Repositorio con 60 descargas y 0 likes: ecosistema de adopcion muy limitado, con menor soporte comunitario.
- No se documentan formatos de pesos ni opciones de cuantizacion, lo que limita la portabilidad fuera del paquete `geopres`.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-256
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Paper (EACL 2027): https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
