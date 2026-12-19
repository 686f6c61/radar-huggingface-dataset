# furiosa-ai/bge-reranker-v2-m3

## Resumen

`furiosa-ai/bge-reranker-v2-m3` es un paquete de despliegue del modelo de reranking multilingue `BAAI/bge-reranker-v2-m3` de BAAI, publicado por FuriosaAI junto con un Furiosa Executable Bundle (FXB) para ejecutarlo sobre aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM. No se trata de un modelo nuevo: los pesos son los del checkpoint upstream en FP32, y el repositorio anade los artefactos compilados necesarios para la inferencia en hardware RNGD.

El modelo es un cross-encoder basado en XLM-RoBERTa (`XLMRobertaForSequenceClassification`) que recibe pares consulta-documento y devuelve una puntuacion de relevancia. Su funcion es reordenar los resultados de recuperacion en pipelines de RAG y busqueda, una etapa de reranking que mejora la precision del contexto entregado al generador. Con 567.755.777 parametros y licencia Apache 2.0, es relevante para equipos que despliegan RAG multilingue sobre infraestructura FuriosaAI y necesitan un endpoint compatible con las APIs de rerank de Cohere y Jina.

La ficha describe tanto el modelo subyacente como las particularidades del paquete Furiosa: cuantizacion BF16 en ejecucion, paralelismo tensorial de 8 PEs en una sola tarjeta RNGD y servidor compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder denso), `XLMRobertaForSequenceClassification` |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Sin cuantizacion de bajos bits; pesos upstream en FP32, convertidos a BF16 (W16A16) por el FXB en ejecucion |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint upstream) mas Furiosa Executable Bundle (FXB) |
| Entrada / salida | Texto (pares consulta-documento) / puntuacion de relevancia |
| Hardware soportado | FuriosaAI RNGD |
| Motor de inferencia | Furiosa-LLM (tambien FlagEmbedding, Sentence Transformers y Transformers con el checkpoint upstream) |
| Estrategia de paralelismo | Tensor-parallel de 8 PEs, equivalente a una tarjeta RNGD |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder denso sobre XLM-RoBERTa. A diferencia de los bi-encoders, que codifican consulta y documento por separado, el cross-encoder procesa el par completo de forma conjunta, lo que permite capturar interacciones termino a termino entre consulta y documento a costa de un mayor coste computacional por par evaluado. La salida es una puntuacion de relevancia que el servidor normaliza con sigmoide.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. El repositorio de FuriosaAI no reentrena el modelo: conserva los pesos FP32 del checkpoint `BAAI/bge-reranker-v2-m3` y anade un FXB compilado para RNGD. En ejecucion, Furiosa-LLM convierte los pesos a BF16 para computo W16A16, sin cuantizacion de bajos bits.

## Capacidades

- Reranking de documentos: puntua pares consulta-documento y devuelve resultados ordenados por `relevance_score` normalizado con sigmoide.
- Puntuacion directa de pares: endpoint `/v1/score` para obtener la puntuacion de relevancia sin reordenar.
- Filtrado por `top_n`: el endpoint `/v1/rerank` permite conservar solo los documentos mas relevantes.
- Multilingue: soporte de consultas y documentos en multiples idiomas gracias al encoder XLM-RoBERTa.
- Compatibilidad de API: endpoint `/v1/rerank` compatible con las APIs de Cohere y Jina.
- Servidor compatible con OpenAI: `furiosa-llm serve` expone la API en el puerto 8000 por defecto.
- Uso offline: API Python de Furiosa-LLM mediante el constructor `LLM` y el metodo `score`.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever bi-encoder o busqueda vectorial, el modelo reordena los candidatos y se seleccionan los `top_n` mas relevantes para alimentar al LLM generador, mejorando la precision del contexto.
- Busqueda empresarial multilingue: en un indice documental con contenido en varios idiomas, el cross-encoder puntua pares consulta-documento en el idioma de la consulta o del documento y ordena los resultados por relevancia.
- Atencion al cliente con base de conocimiento: el endpoint `/v1/rerank` se integra en el backend de un asistente para seleccionar los articulos de ayuda mas pertinentes antes de generar la respuesta.
- Filtrado de candidatos en sistemas de recomendacion de contenido: dado un texto de consulta o perfil, el modelo puntua y ordena documentos candidatos recuperados previamente.
- Evaluacion de calidad de recuperacion: el endpoint `/v1/score` permite calcular puntuaciones de relevancia para pares consulta-documento en conjuntos de evaluacion o en tareas de anotacion asistida.
- Despliegue en infraestructura FuriosaAI: equipos con tarjetas RNGD pueden servir el modelo con `furiosa-llm serve` y consumirlo mediante un cliente compatible con las APIs de Cohere o Jina, sin cambiar el codigo de la aplicacion.
- Deduplicacion y priorizacion de resultados en buscadores internos: el reranker reordena los resultados de una busqueda lexica o vectorial para priorizar los documentos mas relevantes antes de mostrarlos al usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo del paquete: FuriosaAI RNGD, con tensor-parallel de 8 PEs que se mapea a una sola tarjeta RNGD (8 PEs por tarjeta).
- VRAM estimada: no disponible. El modelo tiene 567.755.777 parametros y se ejecuta en BF16 (W16A16); el requisito concreto de memoria en RNGD no se detalla en la informacion proporcionada.
- GPU consumer: no disponible. El FXB esta compilado para RNGD; para ejecutar el checkpoint upstream en GPU consumer seria necesario usar FlagEmbedding, Sentence Transformers o Transformers con el repositorio `BAAI/bge-reranker-v2-m3`.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve` para servidor online o el constructor `LLM` para uso offline); alternativamente, FlagEmbedding, Sentence Transformers, Transformers y text-embeddings-inference con el checkpoint upstream.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/bge-reranker-v2-m3 | 567.755.777 | XLM-RoBERTa cross-encoder | no disponible | Apache 2.0 | Hugging Face, con FXB para RNGD |
| BAAI/bge-reranker-v2-m3 | 567.755.777 | XLM-RoBERTa cross-encoder | no disponible | Apache 2.0 | Hugging Face (checkpoint upstream) |
| Otros rerankers multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion proporcionada es con el checkpoint upstream `BAAI/bge-reranker-v2-m3`, del que este repositorio hereda pesos y comportamiento; la diferencia es el empaquetado FXB para FuriosaAI RNGD y el soporte de Furiosa-LLM.

## Limitaciones y advertencias

- Es un modelo de clasificacion de relevancia, no generativo: no produce respuestas ni texto libre.
- El coste computacional por par consulta-documento es mayor que el de un bi-encoder, ya que procesa el par de forma conjunta.
- No se dispone de datos sobre sesgos, tasas de alucinacion o comportamiento en dominios especificos en la informacion proporcionada.
- La longitud maxima de contexto del modelo no se detalla en la informacion proporcionada; conviene consultar la model card upstream antes de usarlo con documentos largos.
- El paquete FXB esta compilado exclusivamente para FuriosaAI RNGD; fuera de ese hardware hay que usar el checkpoint upstream con otros frameworks.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del checkpoint upstream y de las dependencias de Furiosa-LLM.
- El repositorio tiene 234 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria del paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/bge-reranker-v2-m3
- Modelo upstream: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Servidor Furiosa-LLM (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
