# klpeng/uce-gemma

## Resumen

UCE Gemma es un codificador de conceptos (Universal Concept Encoder) desarrollado por Kenny Peng, Jon Kleinberg y Nikhil Garg, construido sobre el modelo base google/embeddinggemma-2. A diferencia de un modelo generativo, su funcion es transformar texto en un vector binario sobre 62.312 conceptos con nombre, donde cada columna representa un concepto que puede estar activo o inactivo para un texto dado. El resultado es una representacion interpretable y directamente legible: en lugar de un embedding opaco de alta dimension, el modelo devuelve etiquetas semanticas concretas como "Tennis-related text" o "Fibonacci numbers and sequences".

El modelo se distribuye como un repositorio de 0,8 GB con pesos en safetensors, licencia Apache 2.0 y una API Python propia (clase `UCEGemma`) que devuelve matrices CSR booleanas o continuas. Esta pensado para tareas de interpretabilidad, analisis de corpus, recuperacion de conceptos y explicabilidad de clasificadores, no para generacion de texto. Su relevancia actual radica en que ofrece una via practica para auditar y describir contenido textual con vocabulario controlado y trazable.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de conceptos sobre google/embeddinggemma-2 (transformer, fine-tune) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (incluyendo el prompt de documento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

UCE Gemma parte de google/embeddinggemma-2 y se presenta como un fine-tune orientado a la extraccion de conceptos. La salida no es un embedding denso convencional, sino una matriz CSR de 62.312 columnas, una por concepto del diccionario. Para cada texto, el encoder puntua los conceptos y selecciona los 128 mejor clasificados; un concepto se marca como activo cuando su puntuacion supera estrictamente el umbral 0,92278, de modo que un texto puede tener menos de 128 conceptos activos. Las puntuaciones continuas son sigmoides no calibradas y se pueden obtener con `binary=False`.

El modelo incorpora un diccionario (`model.concept_dict`) que asocia cada ID de concepto con una etiqueta, una descripcion (`discussion`) y una puntuacion F1 que mide el ajuste de las activaciones frente a juicios automatizados sobre textos de un corpus general de validacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovacion principal es la naturaleza interpretable y discreta de la representacion: cada dimension tiene un nombre y un significado verificable, lo que facilita la auditoria frente a embeddings opacos.

## Capacidades

- Codificacion de texto a vector binario sobre 62.312 conceptos con nombre.
- Salida continua de puntuaciones sigmoides por concepto (top-128) para analisis de intensidad.
- Explicabilidad: `model.explain()` devuelve etiqueta y activacion de los conceptos mas relevantes de un texto.
- Procesamiento por lotes con `model.encode_iter(texts, batch_size=32)`.
- Entrada de hasta 8.192 tokens por documento, incluyendo el prompt de documento.
- Umbral de activacion configurable (`threshold`) para ajustar precision y cobertura.
- Diccionario con metadatos por concepto: etiqueta, discusion y F1.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Analisis de corpus periodisticos: codificar articulos y agregar conceptos activos para medir cobertura tematica (deportes, politica, economia) sin etiquetado manual, aprovechando la salida binaria interpretable.
- Auditoria de sesgos en datasets: comparar la frecuencia de conceptos demograficos o de genero activados entre subconjuntos de textos para detectar desequilibrios antes de entrenar otros modelos.
- Recuperacion semantica por conceptos: indexar documentos por sus conceptos activos y filtrar por etiquetas concretas, lo que permite busquedas explicables y auditables frente a embeddings densos.
- Moderacion y clasificacion asistida: usar conceptos como "Military and armed forces" o "Romantic love and relationships" como senales interpretables en pipelines de revision de contenido.
- Investigacion en interpretabilidad: analizar que conceptos se activan en textos de prueba para estudiar la representacion semantica del modelo base y validar hipotesis sobre el diccionario.
- Analisis literario y humanistico: codificar pasajes (por ejemplo, Shakespeare) y estudiar la presencia de conceptos tematicos de forma sistematica y reproducible.
- Construccion de features para modelos downstream: emplear el vector binario de 62.312 dimensiones como entrada dispersa para clasificadores o modelos de ranking con explicabilidad inherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona puntuaciones F1 por concepto en el diccionario, pero no se proporcionan valores agregados ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB, por lo que el modelo cabe con holgura en GPUs de consumo, aunque la cifra exacta depende de la precision y del tamano real de los pesos.
- GPU recomendadas: no disponibles de forma explicita; la API usa CUDA por defecto y la model card confirma ejecucion en CPU.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio (0,8 GB), aunque no se documenta una lista de GPUs verificadas.
- Opciones de despliegue: paquete Python propio `uce_gemma` con `UCEGemma.from_pretrained`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que hardware, precision numerica y tamano de lote pueden afectar a resultados cercanos al umbral de activacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Salida | Licencia |
|---|---|---|---|---|---|
| UCE Gemma | Codificador de conceptos | no disponible | 8.192 tokens | Vector binario de 62.312 conceptos | Apache 2.0 |
| google/embeddinggemma-2 | Modelo de embeddings | no disponible | no disponible | Embedding denso | no disponible |
| Sparse autoencoders (SAE) sobre LLM | Interpretabilidad | variable | depende del LLM | Features latentes sin nombre fijo | variable |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada. La diferencia principal de UCE Gemma frente a un embedding denso es la interpretabilidad directa de cada dimension; frente a un SAE, la ventaja es que los conceptos tienen etiqueta y descripcion predefinidas.

## Limitaciones y advertencias

- Las puntuaciones continuas son sigmoides no calibradas; no deben interpretarse como probabilidades.
- El umbral binario (0,92278) y la seleccion top-128 implican que un texto puede tener menos de 128 conceptos activos; resultados cercanos al umbral pueden variar con hardware, precision y tamano de lote.
- El diccionario es fijo (62.312 conceptos); textos con temas fuera de esa taxonomia pueden quedar mal representados.
- No se documentan sesgos conocidos, pero al derivar de un modelo base no se garantiza neutralidad en la seleccion de conceptos ni en las etiquetas del diccionario.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de activaciones espurias o de falsos positivos/negativos en la deteccion de conceptos.
- No se declara lista de idiomas soportados; el comportamiento multilingue no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base google/embeddinggemma-2, que no se detalla en la informacion disponible.
- El modelo no genera texto ni soporta tool calling ni agentes; no debe emplearse para tareas generativas.
- El repositorio tiene pocas descargas (31) y ningun like, lo que sugiere escasa validacion comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/klpeng/uce-gemma
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Model card detallada (referenciada en el repo): MODEL_CARD.md
- Ejemplos de salida medidos: example_outputs.json (en el repositorio)
- Repositorio de pesos: descarga via `hf download klpeng/uce-gemma --local-dir uce-gemma`
