# kjarni-ai/nomic-embed-text-v1.5

## Resumen

`kjarni-ai/nomic-embed-text-v1.5` es un rehosting del modelo de embeddings `nomic-ai/nomic-embed-text-v1.5` de Nomic AI, publicado por kjarni-ai para su uso dentro de la libreria nativa Kjarni. No introduce ningun cambio en los pesos: los ficheros safetensors, la configuracion y el tokenizer son identicos byte a byte a los del repositorio original en la revision `e9b6763023c676ca8431644204f50c2b100d9aab`. Su proposito es permitir la generacion de embeddings de texto de forma local sin runtime de Python, PyTorch, ONNX Runtime ni servidor, a traves de una unica libreria nativa con bindings en varios lenguajes.

El modelo subyacente es un encoder de 137 millones de parametros (136.731.648 segun safetensors) de la familia nomic_bert, entrenado para similitud semantica y busqueda semantica en ingles. Produce vectores de 768 dimensiones y admite hasta 8192 tokens de contexto, lo que lo hace adecuado tanto para frases cortas como para documentos extensos. Incorpora entrenamiento Matryoshka, de modo que la dimensionalidad del embedding puede reducirse con perdida limitada de calidad.

Es relevante para desarrolladores que necesitan anadir busqueda semantica o similitud de frases a aplicaciones en Rust, C#, C++, Go o Python sin desplegar infraestructura de inferencia pesada. El repositorio ocupa aproximadamente 0,5 GB y el modelo se descarga en el primer uso. La licencia es Apache 2.0, igual que la del modelo original, y kjarni-ai declara no estar afiliado ni respaldado por Nomic AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nomic_bert (encoder transformer tipo BERT) |
| Parametros totales | 136.731.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (se excluyen las copias PyTorch, ONNX y OpenVINO) |
| Dimension del embedding | 768 (reducible por Matryoshka) |
| Tamano del repositorio | ~0,5 GB |
| Libreria | kjarni |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT (nomic_bert) con 137 millones de parametros, disenado para producir embeddings de frases y documentos. La salida es un vector de 768 dimensiones que puede truncarse a dimensiones menores gracias al entrenamiento Matryoshka, lo que permite ajustar el coste de almacenamiento y busqueda en funcion de la precision requerida. El contexto maximo es de 8192 tokens, muy superior al de la mayoria de encoders BERT clasicos.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se incluyen en la informacion disponible de este rehosting; la model card remite a la model card original de Nomic AI para datos de entrenamiento, benchmarks y uso previsto. Una convencion importante del modelo es el uso de prefijos de tarea: `search_query: ` para consultas y `search_document: ` para los textos indexados, tal como muestran los ejemplos del autor.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y busqueda semantica.
- Soporte de contexto largo de hasta 8192 tokens por texto.
- Embeddings Matryoshka: la dimensionalidad de 768 puede reducirse con perdida limitada de calidad.
- Prefijos de tarea (`search_query:` y `search_document:`) para separar consultas de documentos.
- Vectores normalizados listos para indexacion y calculo de similitud coseno.
- Uso local sin Python, PyTorch, ONNX Runtime ni servidor, a traves de la libreria Kjarni.
- Bindings en Python, Rust, C#, C++ (C++23) y Go.
- Integracion con los componentes `Indexer` y `Searcher` de Kjarni para busqueda por palabra clave, por significado e hibrida.
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Busqueda semantica en documentacion interna: indexar manuales y articulos con `search_document:` y consultar con `search_query:`, aprovechando los 8192 tokens para fragmentos largos sin trocear en exceso.
- Atencion al cliente automatizada: recuperar respuestas relevantes de una base de conocimiento comparando la pregunta del usuario con entradas indexadas, como en el ejemplo de restablecimiento de contrasena del autor.
- Deduplicacion y agrupacion de textos: calcular similitud entre registros para detectar duplicados o agrupar tickets, correos o incidencias por significado.
- Sistemas de recomendacion de contenido: generar embeddings de articulos o productos y recomendar elementos con vectores cercanos al historial del usuario.
- Clasificacion y enrutamiento: usar los embeddings como caracteristicas de entrada para clasificadores ligeros que enruten consultas al departamento o flujo adecuado.
- Busqueda hibrida en aplicaciones de escritorio o moviles: desplegar Kjarni de forma local en Rust, C# o Go para ofrecer busqueda por significado sin conexion a un servidor.
- Integracion en pipelines RAG: generar embeddings normalizados para un indice vectorial y recuperar contexto relevante antes de pasarlo a un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 137 millones de parametros el modelo es ligero y, en precision FP32, los pesos ocupan en torno a 0,55 GB.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna deberia poder alojarlo, aunque la informacion no confirma requisitos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo, aunque no se detalla en la informacion disponible.
- Opciones de despliegue: libreria Kjarni (Python, Rust, C#, C++, Go); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este rehosting.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/nomic-embed-text-v1.5 | 136.731.648 | 8192 | 768 (Matryoshka) | Apache 2.0 | Hugging Face (Kjarni) |
| nomic-ai/nomic-embed-text-v1.5 | 137 M | 8192 | 768 (Matryoshka) | Apache 2.0 | Hugging Face (original) |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni de otros modelos alternativos que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Es un modelo de embeddings, no generativo: no produce texto, razonamiento ni codigo.
- Requiere el uso correcto de los prefijos `search_query:` y `search_document:`; omitirlos puede degradar la calidad de la similitud.
- Los sesgos conocidos del modelo no se detallan en la informacion disponible; al ser un derivado de nomic-embed-text-v1.5, hereda los del original.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la similitud semantica puede devolver resultados poco relevantes si los documentos no estan bien representados.
- Licencia Apache 2.0, que permite uso comercial; kjarni-ai declara no estar afiliado ni respaldado por Nomic AI.
- El comando `similarity` de la CLI requiere Kjarni 0.8.8 o superior; la version 0.8.7 lo rechaza (aunque las librerias de esa version si lo ejecutan).
- El repositorio excluye las copias PyTorch, ONNX y OpenVINO de los pesos, por lo que no es apto para pipelines que dependan de esos formatos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/nomic-embed-text-v1.5
- Modelo original: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Documentacion de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Instalador para Windows: https://kjarni.ai/install.ps1
- Paquete Python: `pip install kjarni`
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
