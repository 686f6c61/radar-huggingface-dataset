# kkalyfo/geopres-all-mpnet-base-v2-128

## Resumen

GeoPres projection es un artefacto de reduccion dimensional publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) que contiene una matriz lineal `W` de 128 x 768. No es un modelo de lenguaje autonomo: es una capa de proyeccion entrenada para comprimir los embeddings de 768 dimensiones de `sentence-transformers/all-mpnet-base-v2` a 128 dimensiones preservando las distancias euclideas por pares entre ellos.

El metodo, denominado GeoPres, se describe en el articulo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (arXiv:2612.29450, aceptado en EACL 2027). La propuesta es reducir el coste de almacenamiento y de busqueda en bases de datos vectoriales aplicando una transformacion lineal a posteriori sobre embeddings ya calculados, sin reentrenar el backbone.

Su relevancia practica radica en que el backbone queda congelado y no se incluye en el repositorio (tamano del repo: 0,0 GB). La inferencia se reduce a una unica multiplicacion de matrices, y el artefacto puede aplicarse tanto a texto nuevo como a embeddings ya almacenados, lo que permite migrar indices vectoriales existentes sin recalcular las representaciones originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyeccion lineal (matriz W de 128 x 768) sobre embeddings de un transformer encoder congelado (`all-mpnet-base-v2`) |
| Parametros totales | No disponible de forma explicita; la matriz de proyeccion contiene 98.304 elementos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma directa; heredada del backbone `all-mpnet-base-v2` (512 tokens en la practica) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (heredados del backbone, no declarados en el repo) |
| Licencia | No disponible |
| Formato de pesos | No especificado en la informacion disponible; el repo ocupa 0,0 GB y se carga con la libreria `geopres` |

## Arquitectura y entrenamiento

El componente entrenado es exclusivamente un mapa lineal `W` de 128 x 768 que proyecta los embeddings de 768 dimensiones de `sentence-transformers/all-mpnet-base-v2` a un espacio de 128 dimensiones. El objetivo de entrenamiento declarado es preservar las distancias euclideas por pares entre los embeddings originales, es decir, una reduccion dimensional post-hoc de tipo aproximacion isometrica, no una destilacion ni un reentrenamiento del encoder.

El backbone esta congelado y no forma parte del repositorio. La model card indica que los embeddings de entrada deben calcularse con el mismo pooling, la misma normalizacion y los mismos prefijos que los datos de entrenamiento, condicion necesaria para que la proyeccion mantenga sus garantias geometricas. No se aportan datos sobre el corpus de entrenamiento, el numero de pares utilizados, la funcion de perdida concreta ni si hubo ajuste fino adicional del encoder.

## Capacidades

- Reduccion dimensional de embeddings de texto de 768 a 128 dimensiones mediante una multiplicacion de matrices.
- Preservacion de distancias euclideas por pares, orientada a mantener la calidad de recuperacion en busqueda vectorial.
- Modo de codificacion de texto nuevo: `GeoPres.from_pretrained(...).embed([...])`, que codifica la entrada con el backbone y aplica la proyeccion.
- Modo de proyeccion pura: `Projection.from_pretrained(...).project(embeddings)`, que transforma matrices de forma (n, 768) a (n, 128) sin descargar ni ejecutar el backbone.
- Compatibilidad con embeddings generados externamente (TEI, bases de datos vectoriales, trabajos por lotes) siempre que coincidan con la configuracion de `all-mpnet-base-v2`.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento: el artefacto no es un modelo generativo.

## Casos de uso

- Migracion de indices vectoriales existentes: si ya se dispone de embeddings de `all-mpnet-base-v2` almacenados en 768 dimensiones, `Projection.project` los transforma a 128 dimensiones sin volver a codificar el corpus, reduciendo el espacio ocupado aproximadamente en un factor de 6 (768/128) y abaratando el coste de memoria.
- Busqueda semantica a gran escala: menos dimensiones implican menos operaciones por comparacion en la busqueda por similitud, adecuado para motores ANN que buscan minimizar huella de memoria y latencia por consulta.
- Sistemas RAG con presupuesto de memoria limitado: en despliegues sobre GPU de consumo o servidores con RAM acotada, almacenar los pasajes en 128 dimensiones permite mantener un indice mas grande en el mismo hardware.
- Deduplicacion y agrupamiento de documentos: al preservar distancias euclideas por pares, la proyeccion mantiene la estructura de vecindad necesaria para clustering y deteccion de duplicados cercanos sobre corpus masivos.
- Cache o capa intermedia en arquitecturas de embeddings: aplicar la proyeccion tras un servicio de embeddings (TEI, por ejemplo) permite servir representaciones compactas a los consumidores sin desplegar el encoder adicionalmente.
- Evaluacion y prototipado rapido de representaciones: al ser una unica multiplicacion de matrices, permite comparar en experimentos la perdida de calidad al reducir dimensiones antes de comprometerse con un reentrenamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en modo proyeccion pura (`Projection.project`): solo requiere calcular una matriz de (n, 768) por (768, 128); puede ejecutarse en CPU sin GPU dedicada y con uso de memoria proporcional al lote.
- Inferencia en modo `GeoPres.embed`: requiere cargar el backbone `all-mpnet-base-v2` (un transformer encoder de unos 109 millones de parametros) ademas de la proyeccion, por lo que el consumo de VRAM o RAM viene dominado por el backbone, no por la matriz.
- Cabe en GPU de consumo: el backbone de 109 millones de parametros cabe con holgura en tarjetas de 8 GB (RTX 3060, RTX 4060), y previsiblemente en configuraciones inferiores en modo proyeccion pura.
- Opciones de despliegue: el artefacto se carga con la libreria `geopres` (PyPI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un mapa lineal de proyeccion; el backbone server se desplegaria con TEI u otra solucion compatible con sentence-transformers.
- Latencia y throughput: no disponibles. La model card solo indica que la inferencia de la proyeccion es una unica multiplicacion de matrices.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no identifica alternativas comparables a este artefacto de reduccion dimensional.

## Limitaciones y advertencias

- Dependencia estricta del backbone: la entrada debe ser `sentence-transformers/all-mpnet-base-v2` con el mismo pooling, la normalizacion y los prefijos usados en entrenamiento. Embeddings de cualquier otro modelo produciran representaciones invalidas.
- La licencia del artefacto no esta declarada, por lo que no puede asumirse su uso comercial sin consultar al autor.
- No se documentan sesgos ni datos de entrenamiento, lo que impide evaluar riesgos de sesgo en el espacio proyectado.
- Al ser una reduccion a 128 dimensiones, es esperable cierta perdida de fidelidad en las distancias mas alla de la que el metodo garantice; no se aportan cifras de degradacion.
- El backbone no se incluye en el repo: es obligatorio obtenerlo por separado para el modo de codificacion de texto.
- La implementacion depende de la libreria `geopres`, de terceros y con adopcion limitada (39 descargas en el momento de la consulta), lo que supone un riesgo de mantenimiento para produccion.
- No es un modelo de lenguaje: no genera texto ni ofrece capacidades conversacionales, de vision o de uso de herramientas.
- Ada, la licencia MIT de scikit-learn no esta declarada; no debe confundirse la licencia del codigo de GeoPres con la de este artefacto de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-all-mpnet-base-v2-128
- Backbone: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Articulo: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Instalacion: `pip install geopres`
