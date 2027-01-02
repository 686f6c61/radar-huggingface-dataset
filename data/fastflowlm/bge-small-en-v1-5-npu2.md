# FastFlowLM/BGE-Small-EN-v1.5-NPU2

## Resumen

BGE-Small-EN-v1.5-NPU2 es una conversión previa del modelo de embeddings `BAAI/bge-small-en-v1.5` empaquetada como encoder BERT fusionado en INT8 para las NPU2 de AMD Ryzen AI (arquitectura `aie2p`), dentro del ecosistema FastFlowLM. Lo publica la organización FastFlowLM el 1 de enero de 2027 y su propósito es ejecutar extracción de características (generación de embeddings) directamente en la unidad de procesamiento neuronal integrada en los procesadores Ryzen AI, sin depender de la GPU o de la CPU.

El modelo mantiene la arquitectura original: un encoder BERT de 12 capas con embeddings de 384 dimensiones, pooling por token CLS, normalización L2 y una longitud máxima de 512 tokens. La conversión aplica cuantización INT8 por filas con escalas en BF16 y mantiene LayerNorm y sesgos en FP32, con un encoder AIE2P fusionado de despacho único que conserva una similitud coseno de al menos 0,9998 frente a la referencia FP32 de Hugging Face.

Su relevancia radica en que permite desplegar búsqueda semántica, RAG y sistemas de recomendación en portátiles y equipos de sobremesa con NPU AMD sin cargar la GPU, con la API de FastFlowLM (`flm pull` y `flm serve`) y un único endpoint compatible con `/v1/embeddings`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder BERT de 12 capas, 384 dimensiones, pooling CLS, normalizacion L2 |
| Parametros totales | No disponible en la informacion proporcionada (modelo base BAAI/bge-small-en-v1.5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos |
| Tipos de cuantizacion | INT8 por filas con escalas BF16; LayerNorm y sesgos en FP32 |
| Idiomas soportados | No disponible explicitamente; el nombre del modelo base indica ingles |
| Licencia | MIT |
| Formato de pesos | Paquete preconvertido para FastFlowLM (encoder AIE2P fusionado `bert_384_256` / `bert_384_512`), tamano de repositorio 0,1 GB |

## Arquitectura y entrenamiento

Es un encoder transformer tipo BERT de 12 capas heredado de `BAAI/bge-small-en-v1.5`, orientado a extraccion de caracteristicas y no a generacion de texto. La salida es un vector denso de 384 dimensiones obtenido mediante pooling sobre el token CLS y normalizado con L2. El paquete no reinentrena el modelo: parte del checkpoint original y aplica una conversion especifica para la NPU2 de AMD.

La parte tecnica diferenciadora esta en la conversion: los pesos se cuantizan a INT8 por filas con escalas en BF16, mientras que las capas de LayerNorm y los sesgos se mantienen en FP32. El encoder se compila como una unica unidad fusionada para el motor AIE2P del bloque neuronal de Ryzen AI, con dos variantes segun la longitud de secuencia (`bert_384_256` y `bert_384_512`). Segun la model card, la precision frente a la referencia FP32 de Hugging Face es de al menos 0,9998 de similitud coseno en entradas cortas, medias y largas. No se proporcionan detalles sobre los datos de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion.
- Extraccion de caracteristicas (pipeline `feature-extraction`), con vectores de 384 dimensiones normalizados con L2.
- Procesamiento de entradas de hasta 512 tokens.
- Inferencia en la NPU2 (Ryzen AI, `aie2p`) mediante FastFlowLM, con servicio HTTP compatible con el endpoint `/v1/embeddings`.
- No dispone de generacion de texto, razonamiento conversacional, codigo ni vision.
- No soporta tool calling ni flujos de agentes (es un encoder, no un modelo generativo).
- Multilinguismo: la model card no lo declara; el modelo base esta orientado a ingles.

## Casos de uso

- Busqueda semantica local: indexar documentacion propia y calcular embeddings de consultas con `/v1/embeddings` sobre la NPU, sin usar la GPU ni servicios en la nube.
- RAG en portatiles con Ryzen AI: generar embeddings de fragmentos de documentos y de la pregunta del usuario para recuperar contexto y pasarlo a un LLM generativo que se ejecute en paralelo en otra unidad.
- Deduplicacion y agrupamiento de documentos: calcular vectores de miles de entradas cortas (512 tokens maximos) y agrupar por similitud coseno para detectar duplicados o clasificar tickets.
- Moderacion y clasificacion de texto: usar la similitud frente a prototipos etiquetados para categorizar correos, incidencias o comentarios en tiempo real en aplicaciones de escritorio.
- Sistemas de recomendacion basados en contenido: generar embeddings de titulos y descripciones de articulos para similitud entre items sin coste de API externa.
- Asistentes de notas y correo en escritorio: indexar notas, correos y documentos del usuario y ofrecer busqueda semantica offline aprovechando la NPU (requiere FLM >= v1.0.19).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la cuantizacion: similitud coseno de al menos 0,9998 frente a la referencia FP32 de Hugging Face en entradas cortas, medias y largas.

## Requisitos de hardware

- Hardware objetivo: NPU2 (Ryzen AI, arquitectura `aie2p`) de procesadores AMD Ryzen con bloque neuronal compatible.
- VRAM de GPU: el modelo no esta destinado a GPU; el repositorio ocupa 0,1 GB y los pesos estan cuantizados a INT8.
- GPU recomendadas: no aplica; el despliegue se hace sobre la NPU integrada de Ryzen AI.
- Consumer GPU: no aplica, no es el modo de ejecucion previsto.
- Despliegue: FastFlowLM version 1.0.19 o superior, con `flm pull bge-small:en-v1.5` y `flm serve bge-small:en-v1.5`; expone un servidor HTTP en `127.0.0.1:52625` con API compatible con `/v1/embeddings`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Ejecucion |
|---|---|---|---|---|---|
| BGE-Small-EN-v1.5-NPU2 (esta ficha) | No disponible | 512 tokens | INT8 por filas, escalas BF16 | MIT | NPU2 AMD Ryzen AI via FastFlowLM |
| BAAI/bge-small-en-v1.5 (original) | No disponible | 512 tokens | FP32/FP16/BF16 segun runtime | MIT | GPU, CPU (PyTorch, ONNX, etc.) |
| Modelos de embeddings de otros proveedores | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas adicionales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no puede responder preguntas ni generar texto.
- Ventana maxima de 512 tokens, insuficiente para documentos largos sin troceado previo.
- La model card no declara idiomas soportados; el modelo base esta orientado a ingles y el rendimiento en castellano no esta verificado.
- Latencia y throughput en la NPU no estan documentados, por lo que no hay cifras de produccion.
- Requiere hardware AMD Ryzen AI con NPU2 (`aie2p`) y FastFlowLM >= v1.0.19; no funciona en equipos sin esta NPU ni en GPUs NVIDIA.
- Riesgo tipico de alucinacion no aplica, pero si el riesgo de recuperacion erronea por embeddings con similaridad alta en textos ambiguos; conviene umbral de similitud y revision de resultados.
- La cuantizacion INT8 introduce una desviacion minima (similitud coseno >= 0,9998), que puede ser relevante en tareas de ordenacion muy fina.
- Licencia MIT en origen y en el paquete; la model card no documenta restricciones adicionales para uso comercial, aunque conviene revisar los terminos de FastFlowLM y del software AMD asociado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario minimo y documentacion limitada a la model card.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/BGE-Small-EN-v1.5-NPU2
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
