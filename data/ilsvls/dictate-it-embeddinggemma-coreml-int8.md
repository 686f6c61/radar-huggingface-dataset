# ilsvls/dictate-it-embeddinggemma-coreml-int8

## Resumen

`ilsvls/dictate-it-embeddinggemma-coreml-int8` es un paquete Core ML para macOS derivado de `google/embeddinggemma-300m`, el modelo de embeddings de Google basado en la familia Gemma. El autor, ilsvls, lo publica como parte del proyecto "Dictate it" con el objetivo de ejecutar recuperacion de texto multilingue completamente en local sobre Apple Silicon, sin depender de servicios en la nube. El resultado es un modelo de extraccion de caracteristicas (feature-extraction) que produce embeddings de 768 dimensiones.

La relevancia de esta publicacion esta en su formato: no se distribuye como safetensors ni GGUF, sino como un paquete Core ML optimizado para macOS, con pesos cuantizados a int8 y funciones especificas (s64/s256) que permiten elegir entre distintas longitudes de secuencia. Esto lo hace directamente desplegable en aplicaciones nativas de Apple con aceleracion por Neural Engine y GPU integrada. El repositorio ocupa 0,3 GB, coherente con un modelo de 300M de parametros en int8.

Conviene subrayar que se trata de una modificacion, no de un export oficial: el autor indica que parte de un export Core ML cuantizado ya existente ("pinned upstream quantized Core ML export") y aplica cambios propios, documentados en un archivo `MODIFICATIONS.md` que no se incluye en la informacion disponible. La licencia es la Gemma Terms of Use, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings, base google/embeddinggemma-300m); empaquetado Core ML |
| Parametros totales | 300M (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el paquete expone funciones s64 y s256 (secuencias de 64 y 256 tokens) |
| Tipos de cuantizacion | int8 (pesos y tablas de lookup del tokenizador alojadas por el host) |
| Idiomas soportados | no disponible en la informacion proporcionada; la model card lo describe como "multilingual text retrieval" |
| Licencia | Gemma Terms of Use (incluye Gemma Prohibited Use Policy) |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc); no se distribuyen safetensors ni GGUF |
| Dimension del embedding | 768 |
| Libreria | coreml |
| Tamano del repositorio | 0,3 GB |
| Plataforma | macOS / Apple Silicon; no probado en otros sistemas operativos |

## Arquitectura y entrenamiento

El modelo subyacente es `google/embeddinggemma-300m`, un encoder transformer de 300M de parametros disenado para generar embeddings de texto para recuperacion (retrieval). Esta publicacion no reentrena ni afina el modelo: se limita a reempaquetar un export Core ML cuantizado a int8 para su ejecucion en Apple Silicon. El autor menciona explicitamente que ha deduplicado pesos, ha compartido las filas de lookup int8 del tokenizador con el host y ha definido funciones s64 y s256, presumiblemente para longitudes de secuencia de 64 y 256 tokens respectivamente.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base utilizo RLHF, DPO u otras tecnicas de alineacion; esos detalles pertenecen a la model card de Google, que no se incluye aqui. La innovacion tecnica de este paquete es de despliegue, no de modelado: cuantizacion int8, integracion con Core ML y separacion del tokenizador hacia el codigo anfitrion, lo que reduce el peso del paquete y traslada la gestion de la mascara de atencion y del padding al desarrollador.

Un detalle operativo relevante: la tokenizacion no aplica padding ni truncamiento automatico. El host debe proporcionar las filas de lookup int8 y la mascara de atencion, y debe anteponer los prefijos documentados: `task: search result | query: ` para consultas y `title: none | text: ` para documentos.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para recuperacion semantica y busqueda.
- Recuperacion multilingue (segun la descripcion del autor), aunque la lista concreta de idiomas no esta disponible.
- Extraccion de caracteristicas (pipeline `feature-extraction`), no generacion de texto.
- Ejecucion on-device en Apple Silicon mediante Core ML, con posible uso de Neural Engine y GPU integrada.
- Dos modos de longitud de secuencia (s64 y s256) para equilibrar latencia y contexto.
- Tokenizacion con prefijos especificos para consulta y documento, orientada a tareas de retrieval.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de embeddings.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica local en aplicaciones macOS: indexar documentos del usuario y recuperar fragmentos relevantes sin enviar datos a la nube, aprovechando la ejecucion on-device y la ventana de 256 tokens para pasajes cortos.
- Dictado y transcripcion con recuperacion asociada: en el contexto del proyecto "Dictate it", generar embeddings de las transcripciones para permitir busquedas posteriores por significado en el historial de dictados.
- Clasificacion y agrupamiento de textos: calcular embeddings de correos, notas o tickets y aplicar clustering o clasificacion por similitud coseno en local, con coste de inferencia bajo gracias a int8.
- Deduplicacion de contenido: comparar embeddings de articulos o entradas de una base de conocimiento para detectar duplicados o near-duplicates sin salir del dispositivo.
- Sistemas RAG de escritorio: como recuperador en una pipeline RAG que alimente a un LLM local (por ejemplo, via Ollama o llama.cpp) en una aplicacion macOS, manteniendo toda la cadena en el equipo.
- Filtrado y enrutado de consultas: usar la similitud entre la consulta y un conjunto de ejemplos etiquetados para enrutar peticiones a distintos flujos o modelos, con latencia baja al usar la funcion s64.
- Prototipado de investigacion en NLP: evaluar recuperacion multilingue en entornos Apple sin infraestructura GPU dedicada, con un paquete de solo 0,3 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recuperacion (Recall@k, nDCG, MTEB) ni datos de latencia o throughput para este paquete Core ML.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el paquete ocupa 0,3 GB en disco y se ejecuta en memoria unificada de Apple Silicon. La huella en memoria durante la inferencia no esta documentada.
- GPU recomendadas: no hay GPU discretas compatibles por diseno; el destino son los chips Apple M1, M2, M3 y M4 (y variantes Pro, Max, Ultra) mediante Core ML.
- Cabe en cualquier Mac con Apple Silicon; no esta probado en otros sistemas operativos ni en Macs Intel.
- Opciones de despliegue: Core ML de forma nativa (integracion en apps macOS/iOS mediante el framework Core ML). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan formatos distintos.
- Latencia y throughput: no disponibles. La existencia de funciones s64 y s256 sugiere que el autor prioriza secuencias cortas para reducir coste computacional, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ilsvls/dictate-it-embeddinggemma-coreml-int8 | 300M | s64/s256 (funciones) | Core ML int8 | Gemma Terms of Use | Solo macOS/Apple Silicon; modificacion de un export Core ML |
| google/embeddinggemma-300m | 300M | no disponible | safetensors (upstream) | Gemma Terms of Use | Modelo original de Google; ejecutable en multiples plataformas |
| BGE-M3 (BAAI) | ~568M | hasta 8192 tokens | safetensors, ONNX | MIT | Multilingue, denso y disperso; no disponible en Core ML oficial |
| all-MiniLM-L6-v2 (sentence-transformers) | ~22M | 256 tokens | safetensors, ONNX | Apache 2.0 | Mucho mas pequeno y rapido, menor calidad en retrieval multilingue |

La comparacion con BGE-M3 y all-MiniLM-L6-v2 se ofrece como referencia de categoria; no se dispone de resultados de benchmarks de este paquete que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, codigo ni respuestas.
- No se han publicado evaluaciones de sesgo ni de robustez para esta modificacion concreta.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver pasajes irrelevantes si los prefijos de consulta y documento no se aplican correctamente.
- La tokenizacion no hace padding ni truncamiento automatico: el host debe gestionar la mascara de atencion y las filas de lookup int8; un error aqui degrada silenciosamente la calidad de los embeddings.
- Solo probado en macOS con Apple Silicon; el autor advierte que no se ha probado en otros sistemas operativos.
- Licencia Gemma Terms of Use: el uso comercial y la redistribucion estan sujetos a la Gemma Prohibited Use Policy y a las restricciones de la seccion 3.2; no implica endoso por parte de Google.
- El paquete es una modificacion de un export de terceros; la procedencia exacta y los archivos modificados se remiten a `MODIFICATIONS.md`, no incluido en la informacion disponible.
- Con 10 descargas y 0 likes, la validacion por parte de la comunidad es practicamente nula.
- No hay informacion sobre la lista de idiomas soportados ni sobre el rendimiento en lenguas distintas del ingles.

## Enlaces

- Hugging Face: https://huggingface.co/ilsvls/dictate-it-embeddinggemma-coreml-int8
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Gemma Terms of Use (referenciado en el repo como LICENSE.md): https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy (referenciado como PROHIBITED_USE.md): https://ai.google.dev/gemma/prohibited_use_policy
- Documentacion de Core ML: https://developer.apple.com/documentation/coreml
