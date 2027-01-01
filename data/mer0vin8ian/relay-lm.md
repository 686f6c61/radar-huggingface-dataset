# Mer0vin8ian/relay-lm

## Resumen
ReLay-LM es un checkpoint de inferencia conjunto para el sistema Retrieval Layers, un mecanismo de recuperacion de informacion integrado en la propia arquitectura del modelo. Lo publica el usuario Mer0vin8ian en Hugging Face, aunque el codigo y los datasets asociados pertenecen al proyecto Retrieval Layers de rohunagrawal. El modelo parte de dos bases de Qwen: Qwen3-4B como reader (modelo lector) y Qwen3-Embedding-0.6B como document encoder.

El checkpoint se obtiene tras 100.000 pasos de SFT (supervised fine-tuning) y 300 pasos de RL, e incorpora adaptadores de RL fusionados tanto en el reader como en el encoder de documentos. La innovacion clave es la inclusion de una capa de recuperacion en el indice de capa 34 del reader, que permite integrar la recuperacion de documentos dentro del propio pasaje de inferencia en lugar de depender de un pipeline RAG externo.

El repositorio ocupa 9,3 GB e incluye el directorio `model/` con reader y tokenizer, ademas de `encoder.safetensors` y `meta.json` en la raiz. Requiere el plugin de vLLM del proyecto para ejecutarse correctamente, y no funcionara como un modelo Transformers estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capa de recuperacion integrada (Retrieval Layers); reader basado en Qwen3-4B y encoder basado en Qwen3-Embedding-0.6B |
| Parametros totales | No disponible de forma explicita; el modelo base reader tiene 4B y el encoder 0,6B |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision nativa) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (requiere `encoder.safetensors` y `meta.json` adicionales) |

## Arquitectura y entrenamiento
ReLay-LM es un sistema de dos torres: un reader basado en Qwen3-4B que genera la respuesta y un document encoder basado en Qwen3-Embedding-0.6B que codifica los documentos candidatos. La particularidad arquitectonica es la "retrieval layer" insertada en el indice de capa 34 del reader, que permite al modelo realizar la recuperacion de forma nativa durante la generacion y no como un paso previo separado.

El entrenamiento consta de 100.000 pasos de SFT distribuidos sobre cinco datasets publicados por ragrawal36: `relay-lm-sft-scienceqa`, `relay-lm-sft-diverseqa`, `relay-lm-sft-misc-qa`, `relay-lm-sft-synthetic-multihop` y, para la fase posterior, `relay-lm-rl`. Tras el SFT se aplicaron 300 pasos de RL, cuyos adaptadores estan fusionados (merged) tanto en el reader como en el encoder en este checkpoint. El numero total de tokens de entrenamiento, la composicion exacta de los datasets y los metodos concretos de RL (tipo de recompensa, algoritmo) no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto condicionada a recuperacion de documentos, con la recuperacion integrada en el propio pase de inferencia del reader.
- Recuperacion multi-paso y multi-hop, segun indica el dataset `relay-lm-sft-synthetic-multihop` utilizado en el entrenamiento.
- Preguntas y respuestas sobre documentos suministrados en formato JSONL, como demuestra el ejemplo de la model card (`documents.jsonl` y la pregunta sobre River Archive).
- Modo de conversacion continua mediante el comando `relay_harness` del repositorio del proyecto.
- Soporte de tensor parallelism (`--tp 2`) para distribuir la inferencia en dos GPUs.
- Capacidad multilingue: no disponible de forma explicita; heredada potencialmente de Qwen3-4B pero no confirmada.
- Tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Preguntas y respuestas sobre corpus documental: el modelo recupera los fragmentos relevantes de la coleccion de documentos durante la generacion y responde directamente, evitando montar un pipeline RAG externo con un retriever independiente.
- Asistentes conversacionales con base de conocimiento: mediante `relay_harness` se puede mantener una conversacion continua en la que el modelo consulta documentos en cada turno.
- Razonamiento multi-hop sobre documentos: el entrenamiento incluye `synthetic-multihop`, por lo que es adecuado para preguntas que requieren encadenar informacion de varios documentos.
- Dominio cientifico (ScienceQA): el checkpoint se ha afinado sobre el dataset ScienceQA, adecuado para preguntas y respuestas tecnicas del ambito cientifico.
- Prototipado de investigacion sobre recuperacion integrada: como referencia reproducible del proyecto Retrieval Layers para comparar arquitecturas RAG clasicas frente a recuperacion en capa intermedia.
- Despliegue en entornos con requisitos de latencia: al integrar la recuperacion en el propio modelo, se reduce la orquestacion entre retriever y generador, simplificando el stack y la latencia de extremo a extremo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa 9,3 GB en disco; el reader de 4B en safetensors sin cuantizar requiere del orden de 8 GB de VRAM en fp16 o bf16, y el encoder de 0,6B anade ~1,2 GB en la misma precision (estimacion orientativa, no dato del autor).
- GPU recomendadas: el autor indica que se ejecute en una GPU CUDA; con `--tp 2` se puede repartir en dos GPUs.
- Cabida en GPU consumer: probablemente si en GPUs de 16-24 GB (p. ej. RTX 4090) siempre que se disponga suficiente memoria para reader y encoder conjuntamente; no confirmado por el autor.
- Opciones de despliegue: vLLM con el plugin del proyecto Retrieval Layers; no se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion integrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReLay-LM (este) | reader 4B + encoder 0,6B | no disponible | Si (capa 34 del reader) | no disponible | Hugging Face + plugin vLLM |
| Qwen3-4B | 4B | no disponible en esta ficha | No (requiere RAG externo) | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6B | no disponible en esta ficha | No (solo encoder) | no disponible | Hugging Face |
| Pipeline RAG generico (retriever + lector) | variable | variable | No integrada | depende del componente | amplia |

## Limitaciones y advertencias
- Requiere el plugin de vLLM del proyecto Retrieval Layers; no funciona como un modelo Transformers convencional.
- Necesita los ficheros `encoder.safetensors` y `meta.json` en la raiz del repositorio junto al directorio `model/`; omitirlos impide la carga.
- Para reentrenamiento por RL, la model card remite al checkpoint SFT nativo (`ragrawal36/relay-lm-sft`), no a este checkpoint fusionado.
- Licencia no especificada: no se conocen las condiciones de uso comercial.
- Idiomas soportados no declarados: no hay garantia explicita de rendimiento en castellano.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, sin validacion comunitaria ni benchmarks publicados.
- Riesgo de alucinacion: no se han publicado evaluaciones que acoten este riesgo; los modelos de RAG integrado pueden generar contenido no respaldado por los documentos.
- Riesgo de sobreafinado a los datasets de entrenamiento (ScienceQA, diverseqa, misc-qa, multihop) con posible sesgo hacia dominios de preguntas y respuestas.

## Enlaces
- Hugging Face: https://huggingface.co/Mer0vin8ian/relay-lm
- Repositorio GitHub de Retrieval Layers: https://github.com/rohunagrawal/retrieval-layers
- Coleccion Retrieval Layers: https://huggingface.co/collections/ragrawal36/retrieval-layers-6b31f5552edbba71149e3e41
- Checkpoint SFT nativo: https://huggingface.co/ragrawal36/relay-lm-sft
- Dataset SFT ScienceQA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-scienceqa
- Dataset SFT DiverseQA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-diverseqa
- Dataset SFT Misc QA: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-misc-qa
- Dataset SFT Synthetic Multihop: https://huggingface.co/datasets/ragrawal36/relay-lm-sft-synthetic-multihop
- Dataset RL: https://huggingface.co/datasets/ragrawal36/relay-lm-rl
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
