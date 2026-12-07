# kkalyfo/geopres-qwen3-embedding-0.6b-2

## Resumen

GeoPres projection es un artefacto de reduccion de dimensionalidad publicado por el usuario kkalyfo (Konstantinos Kalyfommatos) que proyecta los embeddings de 1024 dimensiones del modelo Qwen/Qwen3-Embedding-0.6B a solo 2 dimensiones mediante un mapa lineal aprendido. No es un modelo de lenguaje ni un modelo de embeddings autonomo: es una matriz de proyeccion W de forma 2 x 1024 entrenada con la libreria GeoPres para preservar las distancias euclideas por pares entre los embeddings originales. El backbone Qwen3-Embedding-0.6B permanece congelado y no se incluye en el repositorio.

El interes de este artefacto es metodologico: forma parte del trabajo "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027) y representa el caso extremo de reduccion, util para visualizacion en 2D de espacios de embeddings. El repositorio tiene un tamano practicamente nulo (0.0 GB) porque solo contiene la matriz de proyeccion y metadatos, no pesos de red neuronal. La inferencia consiste en una unica multiplicacion de matrices.

Es relevante para desarrolladores e investigadores que quieran explorar tecnicas de reduccion post-hoc de embeddings con preservacion geometrica, o que necesiten visualizar colecciones de documentos proyectando sus embeddings Qwen3 en un plano. No debe confundirse con un modelo generativo ni con un sustituto del modelo de embeddings base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal (matriz de proyeccion 2 x 1024) sobre embeddings congelados |
| Parametros totales | 2048 valores en la matriz de proyeccion (no disponible el recuento exacto en parametros de red) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone Qwen3-Embedding-0.6B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el paquete se carga via `geopres`; no se detalla el formato de serializacion) |

## Arquitectura y entrenamiento

El artefacto consiste en un mapa lineal W de dimensiones 2 x 1024 entrenado con la libreria GeoPres para preservar las distancias euclideas por pares entre los embeddings de Qwen/Qwen3-Embedding-0.6B. El backbone esta congelado y no se incluye en el repositorio; la proyeccion se aplica sobre embeddings ya calculados. El entrenamiento busca que la geometria relativa del espacio original de 1024 dimensiones se mantenga en el espacio reducido de 2 dimensiones, segun la metodologia descrita en el paper "On Post-Hoc Dimensionality Reduction of Text Embeddings" (EACL 2027).

La inferencia es una sola multiplicacion de matrices: `(n, 1024) -> (n, 2)`. El autor advierte que la entrada debe ser embeddings de Qwen/Qwen3-Embedding-0.6B calculados con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de regularizacion adicionales.

## Capacidades

- Reduccion de dimensionalidad de embeddings de 1024 a 2 dimensiones mediante un mapa lineal entrenado.
- Preservacion de distancias euclideas por pares en la proyeccion (objetivo declarado del entrenamiento GeoPres).
- Proyeccion de embeddings ya calculados sin necesidad de descargar ni ejecutar el backbone (`Projection.from_pretrained`).
- Codificacion y reduccion en un solo paso si se usa la clase `GeoPres` (descarga y ejecuta el backbone Qwen3-Embedding-0.6B).
- Utilidad para visualizacion 2D de colecciones de texto y analisis exploratorio de espacios de embeddings.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Visualizacion de clusters documentales: proyectar los embeddings de una coleccion de documentos a 2D y representarlos en un scatter plot para identificar agrupaciones tematicas, usando la matriz sola con `Projection.project` sobre embeddings precalculados.
- Analisis exploratorio de espacios de embeddings: estudiar como se distribuyen las representaciones de Qwen3-Embedding-0.6B en un plano y comparar la geometria con la del espacio original de 1024 dimensiones.
- Demostraciones docentes sobre reduccion de dimensionalidad: ilustrar en clase o en un tutorial el efecto de preservar distancias euclideas al pasar de 1024 a 2 dimensiones, con una API minima de dos lineas.
- Pipeline de inspeccion de calidad de datos: proyectar embeddings de un lote de textos para detectar outliers o duplicados visualmente antes de indexarlos en una base vectorial, sin cargar el backbone si los embeddings ya existen.
- Investigacion en recuperacion de informacion: evaluar experimentalmente la perdida de rendimiento en MTEB al reducir a 2 dimensiones, como caso extremo de referencia frente a reducciones menos agresivas (por ejemplo, 256 o 128 dimensiones).
- Integracion en herramientas de anotacion: generar coordenadas 2D para una interfaz de etiquetado humano que muestre la similitud semantica entre ejemplos de un dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que, en este tamano de 2 dimensiones, la retencion en MTEB cae al ~35-38 % del modelo completo (seccion 6 del paper), pero no se proporcionan cifras detalladas por tarea.

## Requisitos de hardware

- VRAM para la matriz de proyeccion: practicamente nula (2048 valores); cabe en CPU y en cualquier GPU.
- VRAM para el flujo completo con backbone: depende de Qwen/Qwen3-Embedding-0.6B (0.6B parametros), no especificada en la informacion proporcionada.
- GPU recomendadas: no disponible; para la proyeccion sola no se requiere GPU.
- Cabe en cualquier GPU consumer si se usa solo la matriz; para el backbone habria que consultar los requisitos de Qwen3-Embedding-0.6B.
- Opciones de despliegue: paquete `geopres` (`pip install geopres`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una multiplicacion de matrices, la latencia de la proyeccion es despreciable frente al coste de calcular los embeddings.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GeoPres projection (este) | Matriz 2 x 1024 | 2 | no disponible | no disponible | Hugging Face, 58 descargas |
| Qwen/Qwen3-Embedding-0.6B (backbone) | 0.6B | 1024 | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Reducciones GeoPres de mayor dimension | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otras proyecciones GeoPres ni sobre alternativas comparables de reduccion post-hoc con preservacion de distancias en la informacion proporcionada.

## Limitaciones y advertencias

- La proyeccion a 2 dimensiones es un caso extremo: la retencion en MTEB cae al ~35-38 % del modelo completo, por lo que no es adecuada para tareas de recuperacion o similitud en produccion.
- La entrada debe ser exactamente embeddings de Qwen/Qwen3-Embedding-0.6B con el mismo pooling, normalizacion y prefijos que los datos de entrenamiento; embeddings de otro modelo o con otro preprocesado produciran resultados invalidos.
- El backbone no se incluye en el repositorio; para el flujo completo hay que descargarlo por separado.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Idiomas soportados no disponibles; dependen del backbone.
- Riesgo de interpretacion erronea: una proyeccion lineal a 2D puede sugerir vecindades visuales que no se corresponden con la similitud semantica real en el espacio original.
- Sesgos y alucinacion: no aplica generacion de texto, pero los sesgos del backbone Qwen3-Embedding-0.6B se heredan en la geometria proyectada.
- Modelo con muy poca adopcion (0 likes, 58 descargas) y actualizacion reciente; no hay validacion independiente disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kkalyfo/geopres-qwen3-embedding-0.6b-2
- Paper: https://openreview.net/forum?id=vAWo3CIzqp
- Codigo: https://github.com/konstantinoskalyfommatos/geopres
- Paquete PyPI: https://pypi.org/project/geopres/
- Backbone: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
