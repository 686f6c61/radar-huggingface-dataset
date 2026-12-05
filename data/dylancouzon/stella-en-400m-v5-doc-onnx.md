# DylanCouzon/stella-en-400M-v5-doc-onnx

## Resumen

stella-en-400M-v5-doc-onnx es la conversion a ONNX del codificador de documentos del modelo de embeddings `NovaSearch/stella_en_400M_v5`, publicada por DylanCouzon como parte de la familia Constella de Qdrant. Su funcion es convertir documentos en ingles en vectores normalizados de 1024 dimensiones que se indexan en una base vectorial; las consultas se codifican despues con codificadores especificos (`constella-zero` o `constella-nano`) que comparten el mismo espacio vectorial. El artefacto no entrena ni ajusta pesos: replica en ONNX el camino de documentos del modelo original.

La relevancia practica esta en que elimina la dependencia de PyTorch y de `trust_remote_code` en el momento de la indexacion, incluye pooling y normalizacion dentro del grafo y esta pensado para ejecutarse con FastEmbed. El modelo base Stella deriva de `Alibaba-NLP/gte-large-en-v1.5` y conserva su licencia MIT.

Se trata de un research preview: el soporte nativo en FastEmbed requiere una rama de previsualizacion y la evaluacion publicada se limita a los resultados descritos en las model cards, con un benchmark BEIR completo aun en curso. La longitud maxima de entrada es de 512 tokens y el modelo es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Stella 400M (encoder, derivado de gte-large-en-v1.5) |
| Parametros totales | 400M (aproximado, segun denominacion del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantizacion | fp32 unicamente; no se incluye grafo fp16 (la conversion fp16 no alcanzo precision suficiente) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17, operadores estandar, sin initializers de datos externos) |
| Dimension de salida | 1024, vector normalizado L2 en fp32 |
| Tamano del grafo | aproximadamente 1,75 GB |
| Entradas | `input_ids` y `attention_mask` (int64); no soporta `token_type_ids` ni secuencias emparejadas |
| Pooling | media enmascarada sobre `last_hidden_state` seguida de `2_Dense_1024` y normalizacion L2 |
| Libreria | FastEmbed (rama de previsualizacion Constella) |
| SHA-256 del grafo | `fe31555e2b40767e17487885fb67dcdf0dcee11bef31f42478e55c1ec69a4ea9` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer denso de aproximadamente 400M parametros heredado de Stella, que a su vez desciende de `Alibaba-NLP/gte-large-en-v1.5`. El grafo ONNX implementa exclusivamente el camino de documentos: aplica media enmascarada sobre la ultima capa oculta, una proyeccion densa a 1024 dimensiones y normalizacion L2, devolviendo un array de forma `(batch, 1024)`. El tokenizador usa padding dinamico y trunca a 512 tokens.

No se realizo entrenamiento, fine-tuning ni destilacion durante la conversion; los pesos son los del checkpoint original fijado en la revision `ffeb2b7ee715c226d4ffe5e4619f7dbb48624c20`. La exportacion se hizo con `torch.onnx.export`, opset 17 y constant folding. La fidelidad de la conversion se valido sobre 259 pasajes de Natural Questions: la similitud coseno minima entre ONNX en CPU y PyTorch fue de 0,99999988 con un error absoluto maximo de 3,76e-07; entre ONNX en CUDA y ONNX en CPU fue de 1,000000 con error maximo de 9,07e-05. Las normas de salida quedaron entre 0,999999 y 1,000001, y la codificacion individual o en lote irregular produjo resultados identicos bit a bit.

## Capacidades

- Generacion de embeddings de documentos en ingles con 1024 dimensiones normalizadas, listas para indices de similitud coseno.
- Extraccion de caracteristicas (`feature-extraction`) sin dependencias de PyTorch ni ejecucion de codigo remoto.
- Pooling y normalizacion integrados en el grafo, lo que simplifica el pipeline de indexacion.
- Compatibilidad de espacio vectorial con los codificadores de consulta `constella-zero` y `constella-nano`, intercambiables sin reindexar.
- Inferencia en CPU y CUDA con resultados practicamente identicos.
- Soporte de lotes con padding dinamico.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo puramente de representacion vectorial.
- No soporta consultas: no aplica el prompt `s2p_query` del modelo Stella original.

## Casos de uso

- Indexacion masiva de documentacion tecnica: el modelo convierte cada fragmento de hasta 512 tokens en un vector de 1024 dimensiones que se almacena en Qdrant u otra base vectorial, con la ventaja de ejecutarse en ONNX sin PyTorch en el servidor de indexacion.
- Busqueda semantica en corpus en ingles con arquitectura asimetrica: se indexan los documentos una sola vez con este artefacto y se experimenta con distintos codificadores de consulta sin reconstruir la coleccion, algo util para comparar calidad de recuperacion entre `constella-zero` y `constella-nano`.
- RAG sobre bases de conocimiento internas: los pasajes se codifican por lotes con padding dinamico y se almacenan en un indice coseno; en tiempo de consulta solo se ejecuta el codificador de consulta, mas ligero.
- Deduplicacion y agrupacion de documentos: la similitud coseno entre embeddings normalizados permite detectar pasajes casi identicos en corpus de soporte, articulos o tickets.
- Clasificacion y clustering no supervisado de textos: los vectores sirven como caracteristicas para k-means, SVM o regresion logistica en tareas de enrutamiento de contenido en ingles.
- Filtrado previo en pipelines de moderacion o curacion: comparar cada documento nuevo contra un conjunto de referencia de documentos problematicos mediante similitud vectorial.
- Recuperacion en entornos sin GPU dedicada para indexacion: al ser ONNX con operadores estandar, se puede ejecutar en CPU con FastEmbed en maquinas de indexacion convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion publicada se limita a los resultados descritos en las model cards de la familia Constella y que el benchmark BEIR completo esta en curso. Los unicos datos numericos publicados son las metricas de fidelidad de la conversion ONNX frente a PyTorch, recogidas en la seccion de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,75 GB para los pesos fp32 mas el overhead de activaciones; en la practica, entre 2 y 3 GB para lotes pequenos. No hay grafo fp16 disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria, como RTX 3060, RTX 4060 o superiores; A100 y H100 para indexacion de alto throughput por lotes.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 4 GB o mas.
- Despliegue: FastEmbed con la rama de previsualizacion Constella (`fastembed>=0.9.0`); al ser ONNX estandar, tambien es desplegable con ONNX Runtime directamente. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de embeddings de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| stella-en-400M-v5-doc-onnx | 400M | 512 | 1024 | ingles | MIT | ONNX |
| NovaSearch/stella_en_400M_v5 | 400M | 512 | 1024 | ingles | MIT | safetensors (PyTorch) |
| Alibaba-NLP/gte-large-en-v1.5 | 434M | 8192 | 1024 | ingles | Apache-2.0 | safetensors (PyTorch) |

La diferencia principal frente al modelo Stella original es el formato y la ausencia de dependencias de PyTorch; las capacidades de representacion son las mismas, ya que los pesos no se modificaron. Frente a gte-large-en-v1.5, el modelo Stella incorpora ajuste adicional para recuperacion, aunque la informacion disponible no detalla el proceso. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto codifica exclusivamente documentos; no aplica el prompt de consulta de Stella. Usarlo como codificador de consultas sin prompt produce resultados incorrectos.
- Modelo solo en ingles y con truncado a 512 tokens; los documentos mas largos pierden contenido.
- No se incluye grafo fp16 porque la conversion alcanzo una similitud coseno minima de 0,662 frente a la referencia fp32, insuficiente para su publicacion.
- El modelo de 400M parametros y 1,75 GB esta pensado para indexacion, no para servir consultas de baja latencia.
- La compatibilidad con los codificadores Constella implica compartir espacio vectorial, no igual calidad de recuperacion entre ellos.
- Es un research preview: el soporte nativo en FastEmbed requiere una rama de previsualizacion y el benchmark BEIR completo no esta publicado.
- Riesgo de alucinacion y sesgos: no aplica directamente al ser un modelo de embeddings, pero los sesgos del corpus de entrenamiento de Stella pueden reflejarse en la similitud semantica y en los resultados de recuperacion.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de gte-large-en-v1.5 (Apache-2.0) en la cadena de procedencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DylanCouzon/stella-en-400M-v5-doc-onnx
- Modelo base: https://huggingface.co/NovaSearch/stella_en_400M_v5
- Codificador de consulta constella-zero: https://huggingface.co/Qdrant/constella-zero
- Codificador de consulta constella-nano: https://huggingface.co/Qdrant/constella-nano
- Modelo origen de la arquitectura: https://huggingface.co/Alibaba-NLP/gte-large-en-v1.5
