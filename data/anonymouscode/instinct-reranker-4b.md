# anonymouscode/instinct-reranker-4b

## Resumen

Instinct-Reranker-4B es un modelo de reranking pointwise obtenido mediante un ajuste fino con LoRA (fusionado en los pesos) sobre Qwen/Qwen3.5-4B. Lo publica el usuario anonymouscode como copia anonima para revision, con el pipeline `text-ranking` y una licencia Apache-2.0 heredada del modelo base. Su funcion es puntuar pares consulta-documento: para cada candidato devuelve la probabilidad P(yes) de que el documento satisfaga la consulta bajo una instruccion de tarea, de modo que basta ordenar por esa probabilidad o aplicar un umbral (por ejemplo 0,5) para seleccionar pasajes relevantes.

El modelo arrastra 4.659.865.088 parametros (aproximadamente 4,66 mil millones) en formato safetensors, con un repositorio de 9,3 GB, y se distribuye a traves de la libreria transformers. La relevancia practica radica en que convierte un modelo de lenguaje generativo de 4B en un clasificador binario yes/no reutilizable para busqueda, RAG y filtrado de documentos, con la posibilidad de redefinir la nocion de relevancia cambiando la instruccion del prompt en lugar de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-4B), ajuste fino con LoRA fusionado |
| Parametros totales | 4.659.865.088 (aprox. 4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; en entrenamiento y evaluacion se truncan los documentos a 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-ranking (reranker pointwise) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y se ajusta con LoRA para una tarea de ranking pointwise. Los adaptadores LoRA se fusionan en los pesos finales, de modo que la inferencia se realiza con un unico checkpoint estandar de transformers (`AutoModelForCausalLM`). El prompt sigue una plantilla de chat con un mensaje de sistema que instruye al modelo a responder unicamente "yes" o "no", y un mensaje de usuario con los campos `<Instruct>`, `<Query>` y `<Document>`. La puntuacion se obtiene de los logits del ultimo token: se calcula la log-probabilidad agregada de los tokens "yes"/"Yes" y "no"/"No" y se aplica una sigmoide sobre la diferencia, lo que produce P(yes | yes o no).

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La model card indica que la longitud de documento usada en entrenamiento y evaluacion es de 2048 tokens, y que el modo de pensamiento se desactiva en la plantilla de chat (`enable_thinking=False`). Aunque el checkpoint base es multimodal (etiquetado como image-text-to-text), el reranker es solo de texto.

## Capacidades

- Reranking pointwise de documentos: devuelve P(yes) por candidato para ordenar o filtrar resultados.
- Clasificacion binaria de relevancia con umbral configurable (por ejemplo, P(yes) >= 0,5).
- Definicion de la tarea mediante instruccion en lenguaje natural: cambiar `INSTRUCTION` permite adaptar el criterio de relevancia (por ejemplo, "Given a claim, find documents that refute the claim").
- Procesamiento por lotes: el ejemplo oficial tokeniza varios documentos en un batch con padding a la izquierda.
- Truncado controlado de documentos a 2048 tokens.
- No soporta vision, audio ni tool calling en esta version (es un reranker de texto).
- Capacidades multilingues: no disponibles de forma declarada en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines de busqueda web: dado un conjunto de pasajes recuperados por un retriever (BM25 o denso), el modelo puntua cada par consulta-documento con P(yes) y reordena los resultados antes de mostrarlos al usuario, mejorando la precision en el top-k con un coste de inferencia acotado a 4,66B parametros.
- Segunda etapa en sistemas RAG: tras la recuperacion inicial, se filtran los fragmentos con P(yes) < 0,5 para reducir el ruido que se envia al modelo generador, lo que disminuye alucinaciones y ahorra tokens de contexto.
- Filtrado de documentos para curación de datasets: aplicar una instruccion especifica (por ejemplo, "Given a claim, find documents that refute the claim") permite seleccionar pasajes que cumplen un criterio arbitrario sin reentrenar el modelo.
- Verificacion de evidencia en tareas de fact-checking: el modelo puntua si un pasaje respalda o refuta una afirmacion, util como componente de un pipeline de verificacion automatica.
- Deduplicacion y seleccion de respuestas en atencion al cliente: ante varias respuestas candidatas a una consulta, el reranker elige la mas relevante segun la instruccion definida por el equipo.
- Evaluacion de relevancia en busqueda empresarial: sobre un indice interno de documentos, el modelo actua como juez de relevancia para construir conjuntos de evaluacion o para monitorizar la calidad de un motor de busqueda.
- Clasificacion de tickets o incidencias: con una instruccion adecuada, se puede usar P(yes) como puntuacion de pertenencia de un texto a una categoria descrita en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos, mas memoria para activaciones y KV cache; en la practica se recomienda al menos 16 GB de VRAM para lotes pequenos con documentos de hasta 2048 tokens.
- En cuantizacion de 8 bits: en torno a 5 GB de pesos; en 4 bits: en torno a 2,5-3 GB de pesos, mas overhead de activaciones (los formatos de cuantizacion no estan documentados en la informacion disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en produccion; tambien cabe en GPUs de consumo como RTX 4090 (24 GB) en bfloat16 y en RTX 3090/4080 en cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `torch.bfloat16`); vLLM y TGI son compatibles en principio al ser un checkpoint estandar de transformers, aunque no se documentan en la model card; llama.cpp/Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Instinct-Reranker-4B | 4,66B | Documentos truncados a 2048 tokens (contexto total no disponible) | Reranker pointwise yes/no | Apache-2.0 | Hugging Face (copia anonima) |
| Qwen3.5-4B (base) | 4,66B aprox. | No disponible | Generacion multimodal (image-text-to-text) | Apache-2.0 | Hugging Face |
| Rerankers basados en BERT cross-encoder (familia generica) | 100M-500M | 512 tokens tipicamente | Reranking cross-encoder | Variable | Hugging Face |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; los datos de la fila generica de cross-encoders BERT son orientativos de la categoria y no provienen de la busqueda.

## Limitaciones y advertencias

- Es una copia anonima publicada para revision: el autor real no esta identificado y el modelo tiene 37 descargas y 0 likes, por lo que no hay validacion comunitaria ni evaluaciones independientes.
- No se han publicado benchmarks; el rendimiento real frente a otros rerankers es desconocido.
- Los documentos de mas de 2048 tokens se truncan, lo que puede perder informacion relevante en pasajes largos.
- El modelo es solo de texto aunque el checkpoint base sea multimodal: no procesa imagenes.
- La puntuacion depende de la instruccion y del prompt exacto; cambios en la plantilla de chat o en la lista de tokens yes/no pueden alterar los resultados.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre sesgos evaluados ni sobre tasas de error; al ser un ajuste fino de un LLM, hereda los sesgos del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero al ser una copia anonima conviene verificar la procedencia y los terminos del modelo base antes de desplegarlo en produccion.
- Idiomas soportados no declarados: el comportamiento multilingue no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/anonymouscode/instinct-reranker-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
