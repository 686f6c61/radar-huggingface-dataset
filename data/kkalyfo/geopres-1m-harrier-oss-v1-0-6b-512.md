# kkalyfo/geopres-1m-harrier-oss-v1-0.6b-512

## Resumen

GeoPres projection (harrier-oss-v1-0.6b → 512) es un mapa lineal `W` de dimensiones 512 × 1024 publicado por el usuario kkalyfo dentro del ecosistema GeoPres, una libreria de reduccion de dimensionalidad para embeddings de texto. No es un modelo de lenguaje: es una proyeccion post-hoc entrenada para preservar las distancias euclideas por pares entre los embeddings de 1024 dimensiones del modelo backbone `microsoft/harrier-oss-v1-0.6b` y su version comprimida a 512 dimensiones.

El artefacto resuelve un problema practico de coste en pipelines de recuperacion y busqueda semantica: almacenar y comparar vectores de 1024 dimensiones duplica el coste de memoria y de calculo frente a 512 dimensiones. La proyeccion permite reducir el espacio sin reentrenar el backbone, que permanece congelado y no se incluye en el repositorio.

Es relevante porque la inferencia se reduce a una unica multiplicacion de matrices y el metodo esta respaldado por un articulo aceptado en EACL 2027. Conviene senalar que esta version concreta se entreno con 1 millon de puntos de datos en lugar de los 10 millones empleados en el articulo, y que el repositorio no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (proyeccion) de 512 x 1024 sobre embeddings congelados de microsoft/harrier-oss-v1-0.6b |
| Parametros totales | 524.288 (matriz W de 512 x 1024); el backbone no esta incluido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (artefacto de proyeccion; depende del backbone) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 0.0 GB; se carga con geopres, sin especificar safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura es un mapa lineal `W` de 512 x 1024 aplicado sobre los embeddings de salida del backbone `microsoft/harrier-oss-v1-0.6b`, que se mantiene congelado. La perdida de entrenamiento esta orientada a preservar las distancias euclideas por pares entre los vectores originales de 1024 dimensiones y los proyectados de 512, lo que la distingue de metodos como PCA o truncado aleatorio, que no optimizan directamente la estructura de distancias.

El entrenamiento se realizo con la libreria GeoPres sobre 1 millon de puntos de datos, frente a los 10 millones utilizados en el articulo de referencia. El metodo esta descrito en "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027). No se dispone de informacion sobre la composicion del dataset, el proceso de optimizacion, hiperparametros ni si hubo etapas de ajuste adicionales. La documentacion advierte que los embeddings de entrada deben calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; de lo contrario, la proyeccion no garantiza la preservacion de distancias.

## Capacidades

- Proyeccion de embeddings de 1024 a 512 dimensiones mediante una sola multiplicacion de matrices.
- Preservacion de distancias euclideas por pares en el espacio proyectado.
- Modo `GeoPres.from_pretrained(...)`: encoda texto con el backbone y devuelve el vector reducido (n, 512).
- Modo `Projection.from_pretrained(...)`: proyecta embeddings ya calculados (n, 1024) -> (n, 512) sin descargar el backbone.
- No realiza generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, agentes ni capacidades multimodales.
- Capacidades multilingues: no disponibles (dependen del backbone y de los datos de entrenamiento, no declarados).
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Busqueda semantica en produccion: se proyectan los embeddings de 1024 dimensiones a 512 antes de indexarlos en una base vectorial, lo que reduce aproximadamente a la mitad el almacenamiento y el coste de las comparaciones por distancia coseno o euclidea.
- Ahorro de memoria en indices a gran escala: para corpus de decenas de millones de documentos, el ahorro de 512 floats por vector por documento es directo en RAM y en disco.
- Aceleracion de consultas: la comparacion de vectores de 512 dimensiones frente a 1024 reduce el numero de operaciones por consulta, manteniendo la estructura de distancias del espacio original.
- Reutilizacion de embeddings existentes: con `Projection`, se reproyectan vectores ya almacenados (por ejemplo, generados con TEI o un job batch) sin reencodar el corpus ni descargar el backbone.
- Integracion en pipelines de deduplicacion y clustering: los vectores reducidos mantienen las distancias relativas, por lo que siguen siendo utilizables para agrupamiento y deteccion de duplicados cercanos.
- Evaluacion rapida de modelos de embeddings: permite comparar el rendimiento de recuperacion del backbone harrier-oss-v1-0.6b en 512 dimensiones frente al espacio completo, con una sobrecarga minima de inferencia.
- Despliegue en entornos con VRAM o ancho de banda limitados: al ser una matriz de 512 x 1024, el artefacto de proyeccion cabe en cualquier GPU consumer y en CPU, aunque el coste principal sigue estando en el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (por ejemplo, nDCG o recall@k) ni comparaciones cuantitativas con otros metodos de reduccion de dimensionalidad.

## Requisitos de hardware

- VRAM estimada para la proyeccion: menos de 1 MB para la matriz de 512 x 1024; irrelevante frente al backbone.
- VRAM estimada para el backbone harrier-oss-v1-0.6b (no incluido): en torno a 1,2 GB en FP16 para los 0,6B parametros, mas el coste de activaciones y del contexto, no disponible.
- GPU recomendadas: la proyeccion se ejecuta en cualquier GPU consumer (RTX 4090, RTX 3090, incluso integradas) o en CPU; el backbone requiere una GPU con al menos 2-4 GB de VRAM para cargar el modelo en FP16.
- Cabe en GPU consumer: si, siempre que se trate de la proyeccion; el backbone depende del presupuesto de memoria disponible.
- Opciones de despliegue: la proyeccion se carga con la libreria `geopres` (`pip install geopres`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la proyeccion en si es una unica multiplicacion de matrices de 512 x 1024.

## Comparativa con modelos similares

| Aspecto | GeoPres projection (harrier-oss-v1-0.6b, 512) | PCA post-hoc | Truncado aleatorio | Modelos de embeddings nativos de 512 dim |
|---|---|---|---|---|
| Tipo | Mapa lineal entrenado | Reduccion lineal no supervisada | Proyeccion aleatoria | Backbone completo |
| Objetivo | Preservar distancias euclideas por pares | Maximizar varianza explicada | Preservar estructura en expectativa | Embeddings de 512 dim nativos |
| Backbone incluido | No | No | No | Si |
| Coste de inferencia | Una multiplicacion de matrices | Una multiplicacion de matrices | Una multiplicacion de matrices | Coste completo del modelo |
| Entrenamiento | 1M puntos de datos | Cero | Cero | Preentrenamiento completo |
| Licencia | No disponible | Depende de la implementacion | No aplica | No disponible |

No se dispone de datos comparativos de rendimiento entre GeoPres y estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: el repositorio no declara condiciones de uso, por lo que no se puede confirmar la viabilidad de uso comercial ni las obligaciones de atribucion.
- El backbone `microsoft/harrier-oss-v1-0.6b` no se incluye en el repositorio; es necesario descargarlo aparte y puede tener su propia licencia.
- Entrenado con 1M de puntos de datos en lugar de los 10M del articulo: el rendimiento de la proyeccion puede diferir del reportado en el paper.
- Sensibilidad a la preprocesacion: los embeddings de entrada deben calcularse con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; cualquier desviacion degrada la preservacion de distancias.
- No es un modelo generativo: no soporta texto, vision, audio, razonamiento ni tool calling.
- Idiomas soportados no declarados: la cobertura linguistica depende del backbone y de los datos de entrenamiento, sin informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de perdida de calidad de recuperacion tras la proyeccion.
- Repositorio de 0.0 GB y sin pipeline declarado: la verificacion del contenido y la carga del artefacto dependen de la libreria geopres.
- No se han documentado sesgos ni riesgos de alucinacion por parte del autor; al no ser un modelo generativo, no aplica el riesgo de alucinacion, pero si los sesgos heredados de los embeddings del backbone.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kkalyfo/geopres-1m-harrier-oss-v1-0.6b-512
- Backbone: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Paper: https://arxiv.org/abs/2612.29450
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
