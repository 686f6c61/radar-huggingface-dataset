# DayRecall/multilingual-e5-small-coreml

## Resumen

DayRecall/multilingual-e5-small-coreml es una conversion a Core ML del modelo de embeddings de frases intfloat/multilingual-e5-small, publicada por el desarrollador DayRecall para su aplicacion de busqueda en dispositivo. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales de E5-small se han convertido al formato Core ML y cuantizado a 8 bits para ejecutarse de forma eficiente en hardware Apple (CPU, GPU o Neural Engine) sin depender de la nube.

El modelo base, multilingual-e5-small, es un transformer encoder de la familia E5 de Microsoft (intfloat), disenado para generar embeddings de frases y parrafos multilingues de alta calidad para tareas de recuperacion y similitud semantica. Con 384 dimensiones de salida y una ventana fija de 128 tokens en esta conversion, esta pensado para busqueda semantica ligera, no para generacion de texto.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamano de 0,1 GB y una model card muy breve. Es util como referencia para quien quiera replicar el pipeline de conversion a Core ML de un modelo de embeddings, pero no aporta informacion sobre rendimiento, benchmarks ni composicion del entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) del modelo base multilingual-e5-small, convertido a Core ML |
| Parametros totales | no disponible (el modelo base E5-small tiene aproximadamente 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (forma de entrada fija (1, 128)) |
| Tipos de cuantizacion | Pesos en 8 bits, cuantizacion lineal simetrica, aplicada solo a pesos con mas de 20000 elementos |
| Idiomas soportados | no disponible en la model card (el modelo base E5 es multilingue, pero no se detalla la lista) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage/.mlmodel); incluye vocab.tsv con piezas y puntuaciones del tokenizador |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo intfloat/multilingual-e5-small, un transformer encoder tipo BERT entrenado con objetivos de embeddings de frases (contrastivo, con prefijos "query: " y "passage: "). Esta publicacion no entrena nada: es una conversion de esos pesos a Core ML con cuantizacion de 8 bits, preservando la semantica del modelo original. La entrada es fija: input_ids y attention_mask de tipo int32 con forma (1, 128), con pad id 1. La salida es un vector embedding de forma (1, 384), obtenido mediante mean-pooling sobre la mascara de atencion y normalizacion L2.

El detalle tecnico mas relevante es la cuantizacion: solo se cuantizan a 8 bits (lineal simetrica) los tensores con mas de 20000 elementos, lo que reduce el tamano del artefacto (0,1 GB) manteniendo en mayor precision los tensores pequenos. La conversion se realizo con el script tools/search-model/make_package.py del propio autor. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO, ya que corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Generacion de embeddings de frases y parrafos: produce vectores de 384 dimensiones, normalizados L2, aptos para similitud coseno.
- Busqueda semantica y recuperacion: uso previsto segun la model card ("on-device search in the DayRecall app"), con prefijos "query: " para consultas y "passage: " para textos almacenados.
- Multilingue: heredado del modelo base E5, aunque la lista concreta de idiomas no se detalla en la informacion disponible.
- Ejecucion en dispositivo: compatible con Core ML en plataformas Apple, sin necesidad de servidor.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un encoder de embeddings.
- No dispone de modo de razonamiento (thinking mode) ni de decodificacion especulativa.

## Casos de uso

- Busqueda semantica local en aplicaciones iOS/macOS: indexar notas o documentos del usuario como "passage: " y consultar con "query: " para recuperar resultados por significado, todo en el dispositivo y sin enviar datos a la nube.
- Clasificacion y agrupamiento de textos en el borde: calcular embeddings de mensajes o registros y aplicar clustering o clasificacion por vecino mas cercano sin infraestructura de servidor.
- Deduplicacion y deteccion de near-duplicates: comparar embeddings de entradas de una base de datos local para eliminar contenido repetido, aprovechando la normalizacion L2 de la salida.
- Filtrado de contenido y moderacion ligera: medir similitud contra un conjunto de referencia de textos prohibidos o etiquetas para priorizar revision.
- Recomendacion de contenido offline: construir un indice vectorial pequeno en el dispositivo y recomendar elementos similares al historial del usuario.
- Prototipado rapido de RAG en Apple Silicon: usar el modelo como recuperador en un pipeline local de preguntas y respuestas sobre documentos, con la ventana de 128 tokens como limite por fragmento.
- Evaluacion de pipelines de conversion Core ML: servir de ejemplo reproducible para convertir y cuantizar otros encoders de la familia E5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@k, nDCG), latencia ni throughput, ni comparaciones con el modelo original en FP32.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,1 GB; la inferencia en Core ML opera sobre memoria unificada del dispositivo, por lo que la huella es del orden de decenas a pocos cientos de MB segun el runtime.
- GPU recomendadas: no aplica en el sentido de GPU de servidor; el destino son chips Apple (series M y A) con soporte de Core ML y Neural Engine.
- Cabe en hardware de consumo: si, en iPhone, iPad y Mac con Apple Silicon; no esta pensado para CUDA.
- Opciones de despliegue: Core ML (coremltools), Vision/Core ML en apps nativas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DayRecall/multilingual-e5-small-coreml | no disponible (base ~118 M) | 128 tokens | Core ML, 8 bits | MIT | Conversion para dispositivo Apple |
| intfloat/multilingual-e5-small | ~118 M (no confirmado) | 512 tokens en el original (no confirmado) | safetensors/PyTorch | MIT | Modelo base, entrenado para embeddings multilingues |
| Otros encoders de embeddings multilingues (p. ej. paraphrase-multilingual-MiniLM) | no disponible | no disponible | PyTorch/ONNX | no disponible | Alternativas de la misma categoria; datos no verificados en esta consulta |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados en la informacion proporcionada para esta conversion ni para el modelo base en este repositorio.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 128 tokens fijos por entrada; textos mas largos deben truncarse o dividirse, lo que puede degradar la recuperacion.
- Solo embeddings: no genera texto ni razona; no debe usarse para tareas generativas.
- Sesgos: no documentados en la model card; hereda los del modelo base E5, no evaluados aqui.
- Riesgo de alucinacion: no aplica a generacion, pero la similitud semantica puede producir recuperaciones irrelevantes si los fragmentos superan la ventana o el dominio difiere del entrenamiento.
- Idiomas: la model card no enumera los idiomas soportados; conviene validar el comportamiento en el idioma objetivo antes de produccion.
- Licencia MIT: permite uso comercial, pero se recomienda revisar la licencia del modelo base y las dependencias de Core ML.
- Madurez: 0 descargas y 0 likes; sin benchmarks ni validacion externa, es un artefacto de uso interno del autor y no un modelo recomendado para produccion sin evaluacion propia.
- Dependencia de plataforma: el formato Core ML limita el despliegue a ecosistema Apple.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DayRecall/multilingual-e5-small-coreml
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Script de conversion citado en la model card: tools/search-model/make_package.py (ruta interna del autor, sin URL publica en la informacion disponible)
- Paper o blog del modelo base: no disponible en la informacion proporcionada
