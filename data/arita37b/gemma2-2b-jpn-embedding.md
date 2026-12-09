# arita37b/gemma2-2B-JPN-Embedding

## Resumen

Gemma2-2B-JPN-Embedding es un modelo derivado de google/gemma-2-2b-it, adaptado por el desarrollador independiente arita37b para generar embeddings de frases en japones. El autor parte de la version japonesa del modelo Gemma 2 de 2B parametros publicada por Google en octubre de 2024, y lo ajusta ligeramente mediante fine-tuning sobre un dataset de tripletes en japones con funcion de perdida de tripletes (triplet loss). El resultado se distribuye cuantizado en formato GGUF de 4 bits para inferencia con llama.cpp.

La motivacion declarada es practica: los modelos japoneses de 7B parametros resultan demasiado costosos en inferencia para generar embeddings a gran volumen, mientras que un modelo de 2B permite un despliegue masivo con menor coste computacional. El modelo se presenta explicitamente como un trabajo en progreso ("Work In progress") y esta orientado a la investigacion y discusion, no a produccion estable.

Se trata de un modelo especializado en una unica tarea (embedding de frases), no de un modelo generativo de proposito general, aunque hereda la arquitectura y el tokenizador del Gemma 2 base. La informacion publicada es escasa: no hay ficha tecnica detallada, no se documentan los datos de entrenamiento ni se publican resultados de benchmarks en formato numerico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 2, adaptada a embedding) |
| Parametros totales | 2B (aproximado, segun modelo base gemma-2-2b-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits (unica version publicada) |
| Idiomas soportados | Japones (ja) |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-2b-it, un transformer decoder-only de aproximadamente 2.000 millones de parametros. Sobre esa base, el autor aplica un fine-tuning ligero ("lightly fine tuned") utilizando un dataset de tripletes en japones y triplet loss, una tecnica habitual para tareas de similitud semantica y recuperacion de informacion. El objetivo es que las representaciones vectoriales de frases semanticamente cercanas queden proximas en el espacio de embedding.

No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset de tripletes, ni si se aplicaron tecnicas adicionales como RLHF o DPO. Tampoco se documenta si se modifico la cabeza de salida o como se extrae el vector de embedding: el ejemplo de codigo de la model card toma el ultimo elemento del vector devuelto por llama.cpp (`embedding[-1]`), lo que sugiere un pooling simple sobre la salida del modelo. El resultado se cuantiza a 4 bits en formato GGUF para su uso con llama.cpp.

## Capacidades

- Generacion de embeddings de frases en japones para tareas de similitud semantica y recuperacion.
- Codificacion de texto japones en vectores densos utilizables en busqueda semantica y clustering.
- Inferencia mediante llama.cpp con el flag `embedding=True`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes en la informacion disponible.
- Capacidad multilingue limitada al japones segun la etiqueta de idioma declarada.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- Busqueda semantica en corpus japoneses: el modelo genera embeddings de documentos y consultas para un motor de recuperacion vectorial, aprovechando su tamano reducido para indexar grandes volumenes de texto japones a bajo coste.
- Deduplicacion y clustering de documentos: agrupando frases o articulos japoneses por similitud de embedding para detectar contenido duplicado o tematicamente proximo.
- Sistemas de recomendacion de contenido en japones: calculando la similitud entre descripciones de productos o articulos para sugerir items relacionados.
- Clasificacion de textos por similitud: asignando etiquetas comparando el embedding de un texto con embeddings de referencia de cada categoria, sin necesidad de reentrenar un clasificador.
- Moderacion y filtrado de contenido: detectando mensajes japoneses semanticamente proximos a patrones problematicos previamente vectorizados.
- Componente de recuperacion en pipelines RAG (generacion aumentada por recuperacion): el modelo actua como recuperador de fragmentos japoneses relevantes que luego se pasan a un LLM generativo de mayor tamano, reduciendo el coste frente a usar un modelo de 7B para la fase de embedding.
- Prototipado e investigacion: al ser un modelo de 2B cuantizado a 4 bits, permite experimentar con embeddings japoneses en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye dos imagenes de resultados parciales de evaluacion ("Sample bench (ie partial)"), pero no se proporcionan los valores numericos ni la metodologia en texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con cuantizacion GGUF de 4 bits para un modelo de 2B parametros.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- GPU recomendadas para alto volumen: cualquier GPU moderna con suficiente VRAM; para throughput elevado, A100, H100 o L40S permiten procesar lotes grandes.
- Despliegue: llama.cpp (unica opcion documentada en la model card, con `Llama(model_path=..., embedding=True)`). No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| gemma2-2B-JPN-Embedding | ~2B | no disponible | ja | AGPL-3.0 | GGUF 4 bits |
| google/gemma-2-2b-it (base) | ~2B | no disponible | multilingue | Gemma license | safetensors |
| Modelos de embedding japoneses de 7B | ~7B | no disponible | ja | variable | variable |

La informacion disponible no permite una comparacion cuantitativa de rendimiento con alternativas. La ventaja declarada por el autor frente a modelos japoneses de 7B es el menor coste de inferencia para generacion de embeddings a gran volumen.

## Limitaciones y advertencias

- Modelo declarado explicitamente como trabajo en progreso ("Work In progress"); no apto para produccion sin validacion adicional.
- Solo se publica una version cuantizada a 4 bits en GGUF; la cuantizacion puede degradar la calidad de los embeddings frente a los pesos originales en mayor precision.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el tamano y los posibles sesgos del corpus de tripletes japones utilizado.
- Riesgo de sesgos y de alucinacion en las representaciones: no se han publicado evaluaciones de sesgo ni de robustez.
- Idiomas: limitado al japones segun la etiqueta declarada; su uso con otros idiomas no esta validado.
- Longitud de contexto no documentada, lo que dificulta planificar el troceado de documentos largos.
- Licencia AGPL-3.0: impone obligaciones de liberacion del codigo fuente para servicios en red que utilicen el modelo, lo que puede ser restrictivo para uso comercial propietario.
- El autor indica que el modelo y el codigo completo estan accesibles "para propositos de discusion de investigacion" y que el modelo esta "disponible bajo peticion", lo que sugiere posibles restricciones adicionales de acceso.
- Sin descargas ni likes registrados en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arita37b/gemma2-2B-JPN-Embedding
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Imagen de benchmark parcial 1: https://cdn-uploads.huggingface.co/production/uploads/645506c8e4952d1c6cb466e9/mohcBXrSkXWicJam3ErbS.png
- Imagen de benchmark parcial 2: https://cdn-uploads.huggingface.co/production/uploads/645506c8e4952d1c6cb466e9/00zuyIYOKWWEnHXgdEGIc.png
