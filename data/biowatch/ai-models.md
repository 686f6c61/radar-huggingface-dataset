# BioWatch/ai-models

## Resumen

`BioWatch/ai-models` es un repositorio de artefactos que empaqueta EmbeddingGemma 300M, el modelo de embeddings de Google DeepMind, convertido a ONNX y cuantizado a Q4. El identificador de la release es `gemma-v1/` y el del modelo dentro del paquete es `embeddinggemma-300m-q4-5090578-bpe1`, derivado de la revision `5090578d9565bb06545b4552f76e6bc2c93e4a66` de `onnx-community/embeddinggemma-300m-ONNX`, a su vez basado en `google/embeddinggemma-300m`.

El modelo resuelve la tarea de extraccion de caracteristicas (feature-extraction), es decir, la generacion de representaciones vectoriales densas para busqueda semantica, recuperacion de informacion y clasificacion. Su relevancia practica es el despliegue en entornos con CPU o GPU de baja capacidad: la cuantizacion Q4 y el formato ONNX reducen el peso del repositorio a 0,2 GB, frente al modelo base de 300 millones de parametros.

Conviene subrayar que no es un paquete estandar de Transformers: el tokenizador se ha compactado en un fichero binario propio, `tokenizer.bin`, y la distribucion incluye los terminos de uso de Gemma. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/embeddinggemma-300m; optimizada para extraccion de caracteristicas) |
| Parametros totales | 300 millones (segun el modelo base google/embeddinggemma-300m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 (cuantizacion entera de 4 bits, formato ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX cuantizado; tokenizador binario compactado (`tokenizer.bin`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: solo se indica el pipeline `feature-extraction` y que deriva de `google/embeddinggemma-300m` con 300 millones de parametros. El repositorio es una redistribucion cuantizada, no un modelo entrenado por BioWatch, por lo que los datos de entrenamiento (numero de tokens, composicion del dataset, procesos de alineacion como RLHF o DPO) no estan disponibles en esta ficha.

El cambio tecnico destacable es la cadena de conversion: el modelo original se exporta a ONNX, se cuantiza a Q4 y se le aplica una compactacion sin perdida del tokenizador BPE original en un formato binario propio. Segun la cil-documentacion, esto reduce el tamano total del paquete a 0,2 GB, pero rompe la compatibilidad con cargadores que esperan un tokenizador de Transformers o de librerias de terceros. El paquete incluye `model-info.json`, `SHA-256SUMS.txt`, `NOTICE.txt` y los ficheros de licencia.

## Capacidades

- Generacion de embeddings densos a partir de texto, con etiqueta de pipeline `feature-extraction`.
- Recuperacion semantica y similitud entre textos mediante comparacion de vectores.
- Clasificacion y agrupamiento (clustering) sobre embeddings generados.
- Inferencia ONNX, ejecutable sin el stack completo de PyTorch en entornos con soporte de ONNX Runtime.
- Cuantizacion Q4 orientada a despliegue con memoria reducida.
- No se documentan en la informacion disponible capacidades de generacion de texto, razonamiento, codigo, vision, tool calling o agentes.

## Casos de uso

- Busqueda semantica de documentacion tecnica: el modelo genera vectores Q4 de 300M que se indexan en una base vectorial para recuperar fragmentos por similitud; su tamano reducido permite ejecutarlo en servidores sin GPU dedicada.
- Atencion al cliente automatizada: resolver preguntas frecuentes emparejando la consulta del usuario con la base de conocimiento; el entorno ONNX simplifica el despliegue junto a otros servicios en contenedor.
- Clasificacion de tickets: calcular embeddings de los textos y entrenar un clasificador ligero (regresion logistica o kNN) sobre ellos para enrutar incidencias.
- Deduplicacion de contenido en un pipeline de ingesta: comparar embeddings para detectar articulos, mensajes o registros repetidos en lotes.
- Sistemas de recomendacion de articulos: generar vectores de notas, fichas o descripciones y ordenar por proximidad al perfil del lector.
- Moderacion de contenido asistida: agrupar mensajes por tematica y detectar agrupaciones anomolas antes de pasar a revisores humanos; el modelo no clasifica directamente, pero reduce el volumen a revisar.
- Recuperacion aumentada en herramientas de desarrollo: indexar el codigo y la documentacion interna para un asistente que cite fragmentos relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,2 GB, por lo que la inferencia en Q4 cabe con holgura en menos de 1 GB de memoria.
- GPU: no se indica compatibilidad especifica; al ser un artefacto ONNX, puede ejecutarse con ONNX Runtime en CPU o en GPUs con soporte de ONNX Runtime (CUDA, DirectML, TensorRT).
- Consumer GPU: con un tamano de 0,2 GB y 300 millones de parametros, es esperable que quepa en practicamente cualquier GPU de consumo, aunque no se aportan mediciones.
- Despliegue: ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni que estas puedan cargar el tokenizador propietario sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioWatch/ai-models (EmbeddingGemma 300M Q4 ONNX) | 300M | no disponible | ONNX Q4, tokenizador binario propio | Gemma | Repositorio HF, 0 descargas |
| google/embeddinggemma-300m | 300M | no disponible | Safetensors / Transformers | Gemma | Modelo original de Google DeepMind |
| onnx-community/embeddinggemma-300m-ONNX | 300M | no disponible | ONNX | Gemma | Revision upstream `5090578d...` |
| Etiquetas de alternativas genericas de 300M | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia con las dos alternativas de la misma familia es el empaquetado: `BioWatch/ai-models` anade un tokenizador binario compactado y agrega los ficheros de licencia y checksums, pero no es un sustituto directo de un paquete Transformers. El modelo de Google y el de onnx-community se mantienen en sus repositorios originales con su formato convencional.

## Limitaciones y advertencias

- No es un paquete estandar de Transformers: usa `tokenizer.bin` con formato binario propio, por lo que los cargadores habituales requeriran adaptacion o uso del codigo del autor.
- Licencia Gemma: el uso y la redistribucion estan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy incluidas en el repositorio.
- La cuantizacion Q4 implica una perdida de precision en los embeddings respecto al modelo original; no se aportan mediciones de la degradacion.
- No se documentan los idiomas soportados; la calidad multilingue no puede confirmarse a partir de la informacion del repositorio.
- No se indica la longitud maxima de secuencia; la longitud de contexto aparece como no disponible.
- Es un modelo de embeddings, no de generacion: no debe esperarse produccion de texto ni razonamiento.
- El repositorio no registra descargas ni likes, y no se incluyen evaluaciones ni benchmarks del autor.
- En producción conviene verificar los checksums SHA-256 incluidos y fijar la revision `5090578d9565bb06545b4552f76e6bc2c93e4a66` del origen ONNX para garantizar reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/BioWatch/ai-models
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Conversion ONNX: https://huggingface.co/onnx-community/embeddinggemma-300m-ONNX/tree/5090578d9565bb06545b4552f76e6bc2c93e4a66
- Revision upstream: `5090578d9565bb06545b4552f76e6bc2c93e4a66`
