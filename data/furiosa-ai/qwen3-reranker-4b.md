# furiosa-ai/Qwen3-Reranker-4B

## Resumen

furiosa-ai/Qwen3-Reranker-4B es un paquete de despliegue publicado por FuriosaAI que empaqueta el modelo Qwen/Qwen3-Reranker-4B junto con un Furiosa Executable Bundle (FXB) para ejecutarlo en aceleradores FuriosaAI RNGD mediante la libreria Furiosa-LLM. No es un modelo nuevo: es una distribucion optimizada del reranker de 4B de la familia Qwen3, orientada a reordenar resultados de recuperacion en pipelines de RAG y busqueda.

El modelo subyacente es un transformer denso de Qwen3 con 4.021.784.576 parametros (aproximadamente 4,02 mil millones), entrenado para recibir pares consulta-documento y devolver una puntuacion de relevancia. Su pipeline en el Hub es text-classification y el unico idioma declarado es ingles. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia practica radica en que permite ejecutar un reranker de 4B en precision nativa BF16 sobre una sola tarjeta RNGD (8 PEs por tarjeta, con tensor-parallel de 8 PEs), exponiendo endpoints compatibles con la API de Cohere/Jina (`/v1/rerank` y `/v1/score`) a traves de un servidor compatible con OpenAI. El repositorio ocupa 9,2 GB y acumula 609 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso) |
| Parametros totales | 4.021.784.576 (aprox. 4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | sin cuantizacion; ejecucion en BF16 nativo |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca furiosa-llm; incluye Furiosa Executable Bundle) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone denso de Qwen3, la familia de transformers de Qwen. La tarea es de reranking: dado un par consulta-documento, el modelo produce una puntuacion de relevancia que se usa para reordenar una lista de candidatos recuperados en una primera fase. Es, por tanto, una segunda etapa tipica de un sistema RAG o de busqueda.

La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponderia a la model card upstream de Qwen/Qwen3-Reranker-4B, que no se incluye en la informacion disponible. Como innovacion de despliegue, el paquete incorpora un FXB (Furiosa Executable Bundle) que permite ejecutar el modelo en hardware RNGD con tensor-parallel de 8 PEs sobre una sola tarjeta, sin cuantizacion, manteniendo BF16 nativo.

## Capacidades

- Reranking de documentos: puntua pares consulta-documento y devuelve una puntuacion de relevancia para reordenar resultados.
- Scoring directo de pares consulta-documento mediante el endpoint `/v1/score`.
- Endpoint `/v1/rerank` compatible con la API de Cohere/Jina, tambien usada por vLLM, con soporte de parametro `top_n`.
- Servidor compatible con OpenAI (`furiosa-llm serve`) para uso online.
- API Python offline (`LLM` de Furiosa-LLM) con metodo `score`.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se declaran capacidades de generacion de texto libre, tool calling, agentes, vision, audio ni modo de razonamiento extendido; el pipeline es text-classification.

## Casos de uso

- Segunda etapa de RAG: tras una recuperacion inicial (por ejemplo, busqueda vectorial o BM25), el modelo reordena los candidatos por relevancia antes de pasarlos al generador, mejorando la precision del contexto entregado al LLM.
- Busqueda empresarial: reordenar resultados de un buscador interno sobre documentacion tecnica en ingles, usando `/v1/rerank` con `top_n` para quedarse con los documentos mas relevantes.
- Filtrado de contexto para agentes: reducir el numero de fragmentos que se inyectan en el prompt de un agente, disminuyendo tokens consumidos y ruido en el contexto.
- Evaluacion de calidad de recuperacion: usar `/v1/score` para obtener puntuaciones de relevancia y construir metricas offline de un sistema de recuperacion.
- Sistemas de recomendacion de contenido textual: puntuar candidatos (articulos, fichas, descripciones) frente a una consulta o perfil de usuario en ingles.
- Clasificacion de relevancia en pipelines de moderacion o triaje: asignar puntuaciones de relevancia a pares consulta-documento para priorizar revisiones.
- Despliegue en hardware FuriosaAI RNGD: servir el reranker en una sola tarjeta con BF16 nativo cuando se dispone de aceleradores RNGD y se quiere evitar cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo tiene 4.021.784.576 parametros en BF16, lo que supone aproximadamente 8 GB solo de pesos (4 bytes por parametro), mas overhead de activaciones y KV cache. El repositorio ocupa 9,2 GB.
- Hardware objetivo declarado: FuriosaAI RNGD, con tensor-parallel de 8 PEs que mapea a una sola tarjeta (8 PEs por tarjeta).
- GPU consumer: no se proporcionan datos especificos de consumo de VRAM en GPU consumer; por tamano de pesos en BF16 (aprox. 8 GB) cabria en GPUs con 16 GB o mas, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: Furiosa-LLM (`furiosa-llm serve` para servidor compatible con OpenAI, o API Python `LLM`); la model card indica que el mismo modelo tambien funciona con Sentence Transformers, vLLM y Transformers, remitiendo a la model card upstream para esos casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| furiosa-ai/Qwen3-Reranker-4B | 4,02B | no disponible | Apache 2.0 | Hub de Hugging Face, con FXB para RNGD |
| Qwen/Qwen3-Reranker-4B (upstream) | 4,02B | no disponible | Apache 2.0 | Hub de Hugging Face |
| Otros rerankers de la misma categoria | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado en la informacion disponible es el modelo upstream Qwen/Qwen3-Reranker-4B, del que este repositorio es un empaquetado con FXB para Furiosa-LLM. No se dispone de datos de benchmarks ni de otros rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: los metadatos declaran unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Tarea acotada: es un reranker/clasificador de relevancia, no un modelo generativo; no debe usarse para generar texto, codigo ni respuestas.
- Longitud de contexto: no disponible en la informacion proporcionada; conviene verificar en la model card upstream antes de usarlo con documentos largos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones de relevancia pueden ser erroneas en dominios especializados o con consultas ambiguas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Dependencia de hardware: el FXB incluido esta orientado a FuriosaAI RNGD; para otros entornos hay que usar el modelo upstream con Sentence Transformers, vLLM o Transformers.
- Sin cuantizacion incluida: el paquete se ejecuta en BF16 nativo, lo que implica mayor huella de memoria que variantes cuantizadas.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/Qwen3-Reranker-4B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Furiosa-LLM Server (`furiosa-llm serve`): https://developer.furiosa.ai/latest/en/furiosa_llm/furiosa-llm-serve.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
- FuriosaAI: https://furiosa.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
