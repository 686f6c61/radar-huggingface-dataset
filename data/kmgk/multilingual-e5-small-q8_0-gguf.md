# kmgk/multilingual-e5-small-Q8_0-GGUF

## Resumen

`kmgk/multilingual-e5-small-Q8_0-GGUF` es una conversion no oficial a formato GGUF con cuantizacion Q8_0 del modelo de embeddings `intfloat/multilingual-e5-small`, preparada para su uso con llama.cpp y llama-server. El modelo transforma texto en vectores densos de 384 dimensiones y esta pensado para tareas de recuperacion de informacion, busqueda semantica y similitud entre textos en multiples idiomas.

La relevancia de esta version radica en que permite ejecutar un modelo de embeddings multilingue en entornos donde no se dispone de GPU ni del stack de Python de Hugging Face: al estar en GGUF, se puede servir directamente con llama-server y exponer una API compatible con `/v1/embeddings`. El fichero pesa 132 MB, lo que facilita su despliegue en maquinas modestas, contenedores o equipos de desarrollo.

No se trata de un modelo generativo: es un codificador tipo BERT con 117.505.920 parametros que produce representaciones vectoriales. La cuantizacion Q8_0 reduce el peso del fichero manteniendo algunos tensores en F32 o F16, segun indica la model card. La licencia es MIT y el autor atribuye todo el credito del modelo original a sus creadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel con tokenizer de XLM-RoBERTa (codificador Transformer) |
| Parametros totales | 117.505.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por texto, incluyendo prefijo y 2 tokens especiales |
| Tipos de cuantizacion | Q8_0 (algunos tensores permanecen en F32 o F16) |
| Idiomas soportados | multilingue |
| Licencia | MIT |
| Formato de pesos | GGUF (`e5-small-q8_0.gguf`, 132 MB) |

## Arquitectura y entrenamiento

El modelo base es `intfloat/multilingual-e5-small`, un codificador Transformer tipo BERT que emplea el tokenizer de XLM-RoBERTa para procesar texto multilingue. Su salida es un embedding de 384 dimensiones por texto, generado habitualmente mediante pooling de la media de los estados ocultos. Esta conversion concreta no anade entrenamiento alguno: se limita a convertir los pesos originales (revision `614241f622f53c4eeff9890bdc4f31cfecc418b3`) a GGUF y cuantizarlos a Q8_0 con llama.cpp v1.2.0.

La model card del autor senala una particularidad tecnica de la conversion: como el modelo es un `BertModel` con tokenizer de XLM-RoBERTa, el script de conversion necesita indicar explicitamente el tokenizer a usar, parcheando `bert.BertModel.set_vocab` con `bert.BertModel._xlmroberta_set_vocab`. Los detalles de entrenamiento, composicion del dataset, uso de RLHF/DPO u otras innovaciones no se recogen en esta ficha, ya que la model card remite a la ficha del modelo original para esa informacion.

## Capacidades

- Generacion de embeddings de 384 dimensiones para textos en multiples idiomas.
- Recuperacion de informacion y busqueda semantica mediante prefijos `query: ` y `passage: `.
- Calculo de similitud entre textos (coseno, producto escalar) para clustering, deduplicacion o recomendacion.
- Procesamiento multilingue dentro de una misma coleccion de vectores.
- Compatibilidad con la API `/v1/embeddings` de llama-server.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Busqueda semantica en documentacion interna: se indexan los fragmentos como `passage: ` y las consultas del usuario como `query: `, y se recuperan los vectores mas cercanos. El modelo es adecuado por su tamano reducido y su soporte multilingue, lo que permite indexar documentos en varios idiomas sin modelos separados.
- RAG (generacion aumentada por recuperacion) local: se usa como recuperador en pipelines donde el generador corre en otra maquina o proceso. Al servirse con llama-server, se integra mediante `curl` o cualquier cliente HTTP compatible con OpenAI en el endpoint `/v1/embeddings`.
- Clustering y etiquetado de tickets de soporte: se generan embeddings de cientos de miles de mensajes y se agrupan por similitud para detectar temas recurrentes. El formato GGUF permite ejecutar el proceso en CPU si no hay GPU disponible.
- Deduplicacion de contenidos: se calculan embeddings de noticias, articulos o fichas de producto y se eliminan duplicados por umbral de similitud coseno. Los 384 numeros por texto hacen las comparaciones rapidas y ligeras en memoria.
- Clasificacion zero-shot por vecinos cercanos: se embeddings de frases etiquetadas como conjunto de referencia y se asigna a cada texto nuevo la etiqueta de su vecino mas cercano. Es util cuando no hay datos suficientes para entrenar un clasificador supervisado.
- Deteccion de similitud entre consultas de usuarios en un chatbot: antes de responder, se compara la consulta con un catalogo de preguntas frecuentes para enrutarla a la respuesta adecuada o decidir que requiere atencion humana.
- Moderacion y agrupacion de comentarios: se agrupan comentarios de usuarios por tematica para revision manual, aprovechando que el modelo acepta textos de hasta 512 tokens en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un fichero Q8_0 de 132 MB, la huella es inferior a 1 GB, incluyendo buffers de contexto y el servidor. Puede ejecutarse completamente en CPU.
- GPU recomendadas: no disponible; el modelo es lo bastante ligero para correr en cualquier GPU consumer, e incluso en CPU, sin necesidad de GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM libre; tambien en iGPU y en CPU.
- Opciones de despliegue: llama-server con `--embeddings --pooling mean -np 1 -c 512 -b 512 -ub 512`; tambien cualquier runtime compatible con GGUF (llama.cpp, bindings de Python basados en llama-cpp, o servidores que carguen GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al limitarse a 512 tokens por texto y 132 MB de pesos, se espera una latencia baja, pero no hay cifras medidas en la ficha del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Licencia | Formato |
|---|---|---|---|---|---|
| kmgk/multilingual-e5-small-Q8_0-GGUF | 117.505.920 | 512 tokens | 384 | MIT | GGUF Q8_0 |
| intfloat/multilingual-e5-small (original) | 117.505.920 | 512 tokens | 384 | MIT | safetensors / PyTorch |
| intfloat/multilingual-e5-base | no disponible en la informacion proporcionada | no disponible | no disponible | MIT (segun el modelo base) | safetensors / PyTorch |
| intfloat/multilingual-e5-large | no disponible en la informacion proporcionada | no disponible | no disponible | MIT (segun el modelo base) | safetensors / PyTorch |

La diferencia principal entre esta conversion y el modelo original es el formato y tamano del fichero: esta version GGUF Q8_0 (132 MB) esta pensada para llama.cpp y no requiere Python ni GPU, mientras que el original se usa con transformers o sentence-transformers. Las variantes `base` y `large` de la familia no tienen datos detallados en la informacion disponible y se listan solo como referencia de categoria.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por los autores originales de `intfloat/multilingual-e5-small`.
- Ventana limitada a 512 tokens por texto, incluyendo el prefijo (`query: ` o `passage: `) y los 2 tokens especiales; los textos mas largos deben truncarse o dividirse en fragmentos.
- Es imprescindible anteponer `query: ` o `passage: ` (con el espacio en blanco) segun el uso; omitir los prefijos degrada la calidad de la recuperacion.
- No es un modelo generativo: no debe usarse para producir texto, razonar ni invocar herramientas.
- Riesgo de sesgos y de calidad limitada en idiomas de bajos recursos: la informacion disponible no detalla evaluaciones por idioma ni sesgos medidos.
- Licencia MIT, con credito a los autores originales; conviene revisar la ficha del modelo base por si incorpora condiciones adicionales.
- La cuantizacion Q8_0 introduce una pequena perdida de precision frente a los pesos F32; aunque algunos tensores permanecen en F32 o F16, no se han publicado metricas de la degradacion respecto al modelo original.
- El autor recomienda verificar la integridad del fichero con el SHA-256 `c2958e1789dab213249d07ce988cbf681334f01b81c84d889ec8cff2641bda00`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kmgk/multilingual-e5-small-Q8_0-GGUF
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- llama.cpp: https://github.com/ggml-org/llama.cpp
