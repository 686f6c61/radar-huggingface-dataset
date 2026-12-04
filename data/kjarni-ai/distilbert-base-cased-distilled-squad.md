# kjarni-ai/distilbert-base-cased-distilled-squad

## Resumen

`kjarni-ai/distilbert-base-cased-distilled-squad` es un reempaquetado del modelo original de Hugging Face `distilbert/distilbert-base-cased-distilled-squad`, publicado por kjarni-ai para su uso dentro de Kjarni, una libreria nativa de embeddings que funciona sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor. No se ha modificado ningun peso: los ficheros `safetensors`, la configuracion y el tokenizer son identicos byte a byte a los del modelo original en la revision `564e9b582944a57a3e586bbb98fd6f0a4118db7f`. El autor elimina las copias de pesos en PyTorch, ONNX y OpenVINO presentes en el repositorio original.

El modelo subyacente es DistilBERT, un transformer encoder de 6 capas con 66 millones de parametros (65.192.450 segun los safetensors), destilado de BERT-base y afinado por Hugging Face para question answering extractivo sobre SQuAD. Kjarni lo emplea como generador de embeddings de frases: toma los estados ocultos con mean pooling y produce vectores de 768 dimensiones normalizados, con una ventana maxima de 512 tokens.

Es relevante por su perfil de despliegue: un modelo de embeddings pequeno (unos 260 MB), con licencia Apache 2.0, que se ejecuta de forma totalmente local y offline desde una unica libreria nativa con bindings en Python, Rust, C#, C++ y Go. Conviene subrayar que el propio autor advierte de que no fue entrenado como sentence embedder y de que para busqueda semantica son mejores opciones `all-MiniLM-L6-v2` o `all-mpnet-base-v2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 65.192.450 (aproximadamente 66 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo incluye safetensors sin cuantizar) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Tamano del repositorio | 0,7 GB |
| Libreria de inferencia | kjarni |
| Pipeline declarado | sentence-similarity |
| Modelo base | distilbert/distilbert-base-cased-distilled-squad |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT: un transformer encoder de 6 capas y 768 dimensiones de estado oculto, obtenido mediante destilacion por conocimiento a partir de BERT-base (12 capas). El modelo original fue afinado por Hugging Face para question answering extractivo sobre el dataset SQuAD, con vocabulario cased (sensible a mayusculas y minusculas). Los detalles completos de datos de entrenamiento, numero de tokens, composicion del corpus y cualquier fase de RLHF o DPO no se recogen en la informacion disponible y remiten a la model card original de Hugging Face.

La innovacion relevante de este reempaquetado no esta en el modelo sino en la capa de ejecucion: Kjarni carga los pesos safetensors desde una libreria nativa y expone codificacion y similitud coseno en varios lenguajes sin dependencias de Python ni de frameworks de deep learning. El uso como embedder es una adaptacion a posteriori: se aplica mean pooling sobre los estados ocultos para generar vectores de 768 dimensiones normalizados. El autor deja claro que el modelo no fue entrenado con objetivos de sentence embedding (contrastivos o de similitud), lo que limita la calidad de los vectores para busqueda semantica frente a modelos dedicados.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones mediante mean pooling de los estados ocultos.
- Calculo de similitud coseno entre textos, con API directa en Python, Rust, C#, C++ y Go.
- Codificacion de hasta 512 tokens por texto.
- Construccion de indices de busqueda con los componentes `Indexer` y `Searcher` de Kjarni, con busqueda por palabra clave, por significado e hibrida.
- Ejecucion totalmente local y offline, sin servidor ni runtime de Python.
- Base subyacente afinada para question answering extractivo sobre SQuAD (capacidad heredada del modelo original, no expuesta como pipeline en este repositorio).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue: no, solo ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica en ingles: indexar un corpus de documentos con `Indexer` y recuperar fragmentos por similitud coseno contra una consulta, aprovechando la ventana de 512 tokens para parrafos y secciones completas.
- Deduplicacion de entradas en un corpus: comparar embeddings de registros y marcar pares por encima de un umbral de similitud para eliminar contenido repetido antes de ingerirlo en una base de datos.
- Clasificacion ligera por prototipos: calcular el embedding medio de cada categoria y asignar textos nuevos a la clase mas cercana, sin entrenar un clasificador adicional.
- Enrutamiento de tickets de soporte en ingles: comparar el texto del ticket con descripciones de colas o equipos y derivar al grupo correspondiente por similitud, con el ejemplo de similitudes por encima de 0,88 que muestra el autor en la model card.
- Busqueda hibrida en aplicaciones de escritorio o moviles: al ejecutarse sin Python ni servidor, encaja en clientes nativos que necesitan busqueda local sobre el contenido del usuario sin enviar datos a la nube.
- Filtrado previo en pipelines RAG: usar la similitud para descartar fragmentos poco relevantes antes de pasarlos a un modelo generativo, reduciendo coste y latencia en la fase de generacion.
- Deteccion de similitud entre pares de frases en herramientas de calidad de traduccion o de comparacion de respuestas, dentro de flujos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye metricas propias y remite a la model card original para datos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 260 MB en pesos (modelo de aproximadamente 66 M de parametros en FP32), mas el overhead de activaciones y tokenizer; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; tambien funciona en CPU, que es el escenario habitual para este tamano de modelo.
- Cabe en GPU consumer: si, en todas las gamas actuales (GTX 1050 en adelante, RTX 3050, RTX 4090, etc.), asi como en dispositivos de borde.
- Opciones de despliegue: libreria Kjarni (con bindings en Python, Rust, C#, C++ y Go) y, al ser pesos identicos al original, tambien transformers, ONNX Runtime o cualquier stack compatible con DistilBERT si se usa el repositorio de Hugging Face original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| kjarni-ai/distilbert-base-cased-distilled-squad | 65,2 M | 512 tokens | 768 | en | Apache 2.0 | Reempaquetado para Kjarni; no entrenado como sentence embedder |
| sentence-transformers/all-MiniLM-L6-v2 | no disponible | no disponible | no disponible | en | Apache 2.0 | Recomendado por el propio autor como mejor opcion para busqueda |
| sentence-transformers/all-mpnet-base-v2 | no disponible | no disponible | no disponible | en | Apache 2.0 | Recomendado por el propio autor como mejor opcion para busqueda |
| distilbert/distilbert-base-cased-distilled-squad (original) | 66 M | 512 tokens | no aplica (QA extractivo) | en | Apache 2.0 | Repositorio de origen, con pesos identicos y copias ONNX y OpenVINO |

## Limitaciones y advertencias

- El modelo no fue entrenado como sentence embedder; los vectores por mean pooling son una adaptacion y ofrecen peor calidad de recuperacion que modelos contrastivos dedicados. El propio autor recomienda `all-MiniLM-L6-v2` o `all-mpnet-base-v2` para busqueda.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Ventana de contexto limitada a 512 tokens: los textos mas largos deben truncarse o dividirse, con perdida de informacion.
- Riesgo de alucinacion y de similitudes enganosas: en el ejemplo de la model card, una pregunta sobre contrasenas obtiene 0,863 de similitud con una frase sobre el horario de una tienda, lo que ilustra que la similitud coseno con este modelo no discrimina bien entre temas distintos.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de BERT entrenado con corpus web en ingles, es previsible que herede sesgos de genero, raza y dominio.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; el autor aclara que Kjarni y este alojamiento no estan afiliados ni respaldados por Hugging Face.
- Para produccion, conviene validar la calidad de recuperacion con un conjunto de evaluacion propio antes de sustituir un embedder dedicado, y no asumir que los pesos cuantizados estan disponibles en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/distilbert-base-cased-distilled-squad
- Modelo original: https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad
- Documentacion de Kjarni: https://kjarni.ai
- Script de instalacion de Kjarni (Linux/macOS): https://kjarni.ai/install.sh
- Script de instalacion de Kjarni (Windows): https://kjarni.ai/install.ps1
- Repositorio de la libreria Go: https://github.com/kjarni-ai/kjarni-go
