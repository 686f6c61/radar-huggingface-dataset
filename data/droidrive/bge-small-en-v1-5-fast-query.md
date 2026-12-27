# Droidrive/bge-small-en-v1.5-fast-query

## Resumen

`Droidrive/bge-small-en-v1.5-fast-query` es un encoder de consultas en inglés derivado de `BAAI/bge-small-en-v1.5`, destilado a seis capas y exportado a ONNX para acelerar la fase de codificación de preguntas en pipelines de búsqueda semántica y RAG. Lo publica Droidrive y se distribuye con licencia MIT. No es un modelo generativo: produce embeddings de 384 dimensiones, normalizados en L2, a partir del token CLS, diseñados para ser compatibles con índices de documentos ya construidos con el modelo original de doce capas.

La propuesta es intercambiable solo en el lado de la consulta: el índice documental debe seguir generándose con `BAAI/bge-small-en-v1.5`. Según la model card, en un host de CPU con un único hilo el tiempo mediano desde la pregunta en bruto hasta el ranking de pasajes cayó de 15,974 ms a 8,506 ms (ratio de medianas 1,878; intervalo de confianza del 95 % emparejado de 1,842 a 1,900), con una caída media de nDCG@10 de 0,808552 a 0,806657 sobre 798 preguntas inglesas de MIRACL.

El repositorio ocupa 0,1 GB e incluye el grafo ONNX, la configuración y el tokenizador (91.324.601 bytes en los ficheros de consulta, frente a 134.037.628 del ONNX oficial). Es relevante para despliegues con latencia sensible en CPU donde la codificación de la consulta es el cuello de botella, siempre que se acepte una pérdida mínima de calidad de ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), destilado a 6 capas; exportado a ONNX |
| Parametros totales | no disponible (modelo base de 33,4 M; el estudiante de 6 capas no declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluye instrucción y tokens especiales) |
| Tipos de cuantizacion | no disponible (grafo ONNX sin cuantizar; se mencionan alternativas Qdrant y qint8 dinámico como referencias externas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (Copyright (c) 2026 Droidrive Inc.; incluye aviso MIT de FlagEmbedding) |
| Formato de pesos | ONNX (`model.onnx`) con tokenizador BERT (`BertTokenizerFast`) |
| Dimension de embedding | 384 (CLS, normalizado L2) |
| Libreria | onnxruntime |
| Pipeline | feature-extraction / sentence-similarity |
| Tamano del repo | 0,1 GB |
| Revision base | `5c38ec7c405ec4b44b94cc5a9bb96e735b38267a` de `BAAI/bge-small-en-v1.5` |
| SHA-256 del grafo medido | `c04e36d31867d06ea19c52c7ac67cb891e90ab866ec9fd3c291ee725c0177d25` |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-small-en-v1.5` y conserva únicamente los bloques 0, 2, 4, 7, 9 y 11 del encoder original, es decir, seis de las doce capas. Sobre esa poda estructural se entrena al estudiante para reproducir los vectores de consulta del modelo original, manteniendo la salida en el mismo espacio de 384 dimensiones normalizado en L2. El tokenizador es el del BGE original, sin cambios.

Los datos de entrenamiento son 8.982 preguntas generadas y 105.706 extractos cortos procedentes del split de entrenamiento en inglés de `Shitao/MLDR`, cuyo origen declarado es Wikipedia en inglés. La época 14 se seleccionó sobre datos de desarrollo antes de la evaluación independiente. La model card no especifica función de pérdida, hiperparámetros de optimización ni si hubo etapas adicionales de ajuste.

La innovación destacable no es arquitectónica sino de despliegue: el grafo ONNX de seis capas se ejecuta con `CPUExecutionProvider` y un solo hilo, reduciendo el coste de codificar la consulta sin tocar el índice documental. El uso previsto exige mantener la instrucción `"Represent this sentence for searching relevant passages: "` y el espacio posterior antes de la pregunta, y usar como entrada del encoder documental el título, un espacio y el texto del pasaje, sin instrucción.

## Capacidades

- Generación de embeddings de texto en inglés para búsqueda semántica y recuperación de pasajes.
- Codificación de consultas compatible con índices construidos con `BAAI/bge-small-en-v1.5` (vectores CLS de 384 dimensiones, normalizados en L2).
- Similitud entre frases y preguntas mediante producto escalar sobre vectores normalizados.
- Ejecución en CPU con ONNX Runtime, con control explícito de hilos (`intra_op_num_threads`, `inter_op_num_threads`).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es multilingüe: solo inglés.
- Límite de 512 tokens por consulta, que incluye la instrucción y los tokens especiales.

## Casos de uso

- Búsqueda semántica sobre índices existentes de BGE Small: se mantiene el índice documental generado con `BAAI/bge-small-en-v1.5` y se sustituye solo el encoder de consultas por este grafo de seis capas, reduciendo el tiempo mediano de codificación de 15,974 ms a 8,506 ms en un hilo de CPU.
- RAG con latencia sensible en CPU: en servicios sin GPU donde la consulta del usuario es el paso crítico, el grafo ONNX de 91 MB permite servir la codificación de la pregunta en menos de 10 ms (percentil 95 de 10,688 ms en el banco de pruebas del autor) y recuperar pasajes antes de invocar al modelo generativo.
- Atención al cliente con FAQ indexadas: preguntas cortas en inglés se codifican con la instrucción de búsqueda y se comparan contra un índice de respuestas ya construido; el ranking se obtiene con `np.argsort(-(docs @ query), kind="stable")`.
- Despliegue en contenedores ligeros o dispositivos de borde: el repositorio de 0,1 GB y la dependencia exclusiva de `onnxruntime` y `numpy` permiten empaquetar el encoder en imágenes pequeñas sin stack de PyTorch.
- Evaluación de calidad de recuperación en pipelines de CI: al conservar el espacio de embeddings del modelo original, se pueden ejecutar tests de regresión de nDCG@10 sobre conjuntos etiquetados (como el usado por el autor con 798 preguntas de MIRACL) para detectar degradaciones antes de desplegar.
- Filtrado y deduplicación de pasajes en inglés: la similitud coseno entre vectores CLS permite agrupar o descartar extractos duplicados en corpus de Wikipedia o documentación técnica antes de indexarlos.

## Benchmarks y rendimiento

| Metrica | Modelo (6 capas ONNX) | BGE Small ONNX oficial (12 capas) | Diferencia |
|---|---|---|---|
| nDCG@10 medio (798 preguntas MIRACL en inglés) | 0,806657 | 0,808552 | −0,001896 (IC 95 %: −0,008035 a +0,004212) |
| Tiempo mediano de consulta a ranking (1 hilo CPU) | 8,506 ms | 15,974 ms | ratio de medianas 1,878 (IC 95 %: 1,842 a 1,900) |
| Percentil 95 del tiempo | 10,688 ms | 20,032 ms | −46,7 % |
| Tamano de ficheros de consulta | 91.324.601 bytes | 134.037.628 bytes | −31,9 % |
| Tiempo mediano de alternativas citadas | Qdrant: 46,780 ms; qint8 dinámico: 19,247 ms | no aplica | ambas con nDCG@10 medio ligeramente superior |

Protocolo declarado: un host de CPU, un hilo, tres calentamientos y cinco pasadas sobre 128 preguntas en inglés, con un conjunto pequeño de pasajes juzgados por pregunta. El tiempo excluye la carga del modelo, la construcción del índice y la búsqueda inicial de candidatos. La evaluación de calidad la realizó un evaluador independiente sobre 798 preguntas de MIRACL tras eliminar una solapación con MLDR; los límites registrados permitían una caída media de 0,010 y un extremo inferior de −0,025.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU con `CPUExecutionProvider`. En GPU requeriría el proveedor CUDA de ONNX Runtime, no evaluado por el autor.
- GPU recomendadas: no disponible; no se han publicado mediciones en GPU.
- Cabe en cualquier CPU moderna: el grafo mide 91.324.601 bytes junto con configuración y tokenizador, y el benchmark se ejecutó con un solo hilo.
- Opciones de despliegue: ONNX Runtime (probado), con integración posible en Qdrant (mencionado como alternativa comparada), y uso desde Python con `huggingface_hub`, `transformers` (`BertTokenizerFast`), `tokenizers` y `numpy`.
- Versiones fijadas en el ejemplo del autor: Python 3.12, `numpy==2.4.6`, `onnxruntime==1.19.2`, `transformers==4.45.2`, `tokenizers==0.20.3`, `huggingface-hub==0.36.2`.
- Latencia y throughput: mediana de 8,506 ms y percentil 95 de 10,688 ms por consulta con ranking sobre el conjunto juzgado, en un hilo de CPU. No hay mediciones de throughput ni de búsqueda sobre la colección completa.

## Comparativa con modelos similares

| Modelo | Capas | Dimension | Contexto | nDCG@10 (MIRACL EN) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Droidrive/bge-small-en-v1.5-fast-query | 6 | 384 | 512 | 0,806657 | MIT | ONNX |
| BAAI/bge-small-en-v1.5 (ONNX oficial) | 12 | 384 | 512 | 0,808552 | MIT | ONNX |
| Alternativa Qdrant citada | no disponible | no disponible | no disponible | ligeramente superior al estudiante | no disponible | no disponible |
| Alternativa qint8 dinámico citada | no disponible | no disponible | no disponible | ligeramente superior al estudiante | no disponible | ONNX cuantizado |

La comparativa se limita a las referencias incluidas en la model card. No se dispone de datos de otros modelos de la familia BGE ni de encoders alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo codifica consultas: no debe usarse para generar o actualizar el índice documental. Si se añaden o cambian documentos, hay que usar el modelo original de doce capas `BAAI/bge-small-en-v1.5`.
- Solo inglés: no hay mediciones de velocidad ni de calidad en otros idiomas.
- La ventana de 512 tokens incluye la instrucción `"Represent this sentence for searching relevant passages: "` y los tokens especiales, por lo que las preguntas largas se truncan.
- El ranking individual puede cambiar respecto al modelo original aunque la media de nDCG@10 caiga poco (−0,001896); en aplicaciones con umbrales estrictos de relevancia conviene validar sobre datos propios.
- Las mediciones de latencia corresponden a un único host de CPU, un hilo y un conjunto pequeño de pasajes juzgados por pregunta; no cubren el coste ni la calidad de buscar sobre una colección completa.
- Existe un modelo relacionado de diez capas probado sobre 800 preguntas distintas; los resultados no permiten decidir cuál de los dos estudiantes ordena mejor los mismos documentos.
- Riesgo de sesgo heredado de los datos de entrenamiento: preguntas generadas y extractos de Wikipedia en inglés vía MLDR, con la distribución y los sesgos de esa fuente.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperar pasajes poco relevantes cuando la consulta queda fuera de la distribución de entrenamiento.
- Licencia MIT con aviso de FlagEmbedding incluido; los conjuntos de datos citados (MLDR y BGE con MIT, MIRACL y corpus con Apache-2.0) tienen sus propias condiciones.
- El repositorio tiene 48 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droidrive/bge-small-en-v1.5-fast-query
- Codigo en GitHub: https://github.com/droidrive/research/tree/main/bge-small-en-v1.5-fast-query
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a
- Dataset MLDR: https://huggingface.co/datasets/Shitao/MLDR/tree/d67138e705d963e346253a80e59676ddb418810a
