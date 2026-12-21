# keisuke-miyako/ruri-v3-130m-gguf-q8_0

## Resumen

ruri-v3-130m-gguf-q8_0 es una conversion a formato GGUF del modelo de embeddings de frases cl-nagoya/ruri-v3-130m, publicada por el usuario keisuke-miyako. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a generar representaciones vectoriales de texto, con especial atencion al idioma japones, ya que el modelo base emplea un tokenizador SentencePiece (Unigram) entrenado para ese idioma.

El modelo base ruri-v3-130m pertenece a la familia Ruri v3, basada en la arquitectura ModernBERT, y cuenta con 132.140.544 parametros. Esta conversion concreta aplica cuantizacion Q8_0 y un total de 0,3 GB en el repositorio, lo que facilita su despliegue en entornos con llama.cpp mediante llama-embedding o llama-server.

Su relevancia practica radica en que permite ejecutar un modelo de embeddings japones de calidad en infraestructura ligera y sin dependencias de Python, manteniendo una similitud coseno media de 0,9872 respecto a los pesos originales de Hugging Face. La conversion corrige un problema previo del repositorio: las revisiones anteriores usaban la ruta WordPiece (tokenizer.ggml.model = "bert"), que tokenizaba el japones de forma incorrecta; la version actual emplea la ruta SentencePiece con tokenizer.ggml.model = "llama".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 132.140.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible (modelo base orientado a japones) |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tokenizador | SentencePiece (Unigram), tokenizer.ggml.model = "llama" |
| Tamano del repositorio | 0,3 GB |
| Modelo base | cl-nagoya/ruri-v3-130m |

## Arquitectura y entrenamiento

El modelo base ruri-v3-130m se basa en ModernBERT, una arquitectura de encoder transformer con mejoras de eficiencia respecto a BERT clasico (atencion con rotary positional embeddings, capas normalizadas y kernels optimizados). Al ser un modelo de embeddings, no genera texto: produce vectores de representacion a partir de la salida del encoder. La model card de esta conversion indica que las embeddings de verificacion se obtuvieron con mean-pooling y normalizacion L2.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que la model card de esta conversion no los detalla y no se ha proporcionado la del modelo base. La innovacion tecnica destacable de esta publicacion es la conversion correcta del tokenizador: se preservan tokenizer.ggml.scores y se usa la ruta SentencePiece (tokenizer.ggml.model = "llama") para que llama.cpp utilice las piezas reales del modelo, en lugar de la ruta WordPiece que degradaba la tokenizacion japonesa. La verificacion reportada frente a los pesos originales es una similitud coseno media de 0,9872.

## Capacidades

- Generacion de embeddings de texto (feature-extraction) con mean-pooling y normalizacion L2.
- Busqueda semantica y recuperacion de informacion (retrieval) sobre corpus en japones.
- Similitud semantica entre frases y documentos.
- Agrupamiento (clustering) y clasificacion basada en embeddings.
- Tokenizacion correcta de texto japones gracias al tokenizador SentencePiece incluido.
- Ejecucion mediante llama.cpp (llama-embedding y llama-server con modo --embedding).
- Compatibilidad con endpoints (tag endpoints_compatible en el Hub).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en japones: indexar documentos con las embeddings Q8_0 y consultar por similitud coseno; el modelo es adecuado porque conserva la tokenizacion SentencePiece original y una fidelidad de 0,9872 frente a los pesos de referencia.
- Sistemas RAG para corpus japoneses: usar llama-server con --embedding para servir el modelo como endpoint HTTP y alimentar un pipeline de recuperacion previa a un LLM generador.
- Deduplicacion de contenidos: calcular embeddings de articulos o registros y detectar duplicados o casi duplicados mediante umbrales de similitud coseno.
- Clasificacion de tickets o correos: entrenar un clasificador ligero (regresion logistica, SVM) sobre las embeddings generadas para categorizar texto japones.
- Agrupamiento de opiniones o resenas: aplicar clustering sobre las representaciones para descubrir temas recurrentes en grandes volumenes de texto.
- Despliegue en entornos sin Python: integrar llama-embedding en scripts o servicios en C/C++ o contenedores minimos donde no se quiere arrastrar el stack de sentence-transformers.
- Filtrado y moderacion semantica: comparar mensajes entrantes contra embeddings de referencia de contenido permitido o prohibido en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la verificacion de fidelidad frente a los pesos originales: similitud coseno media de 0,9872 con mean-pooling y normalizacion L2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,3 GB en Q8_0, por lo que la huella en memoria es inferior a 1 GB incluyendo overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o mas (RTX 3060, RTX 4060, RTX 4090). En GPU de datacenter (A100, H100) el modelo queda muy infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual, e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-embedding, llama-server con --embedding), y cualquier runtime compatible con GGUF. No se menciona soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Al tratarse de un encoder de 132 M de parametros en Q8_0, la inferencia por lote pequeno es de baja latencia en GPU consumer, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ruri-v3-130m-gguf-q8_0 (este) | 132.140.544 | no disponible | GGUF Q8_0 | no disponible | Conversion comunitaria de ruri-v3-130m con tokenizador SentencePiece corregido |
| cl-nagoya/ruri-v3-130m | 132.140.544 | no disponible | safetensors (Hugging Face) | no disponible | Modelo base original; requiere sentence-transformers o similar |
| Otros modelos de embeddings japoneses (p. ej. familia Ruri anterior) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; antes de un uso comercial debe verificarse la licencia del modelo base cl-nagoya/ruri-v3-130m.
- Los idiomas soportados no estan declarados; el modelo esta orientado al japones y su rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- Al ser una cuantizacion Q8_0, existe una perdida de fidelidad respecto a los pesos originales (similitud coseno media de 0,9872); para tareas sensibles a pequenas diferencias de similitud conviene validar con el modelo base.
- Revisiones anteriores del repositorio usaban WordPiece y tokenizaban mal el japones; es imprescindible usar la revision actual con tokenizer.ggml.model = "llama".
- Es un modelo de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe usarse como LLM.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios especializados.
- El modelo es una conversion comunitaria no oficial; el mantenimiento y la actualizacion dependen del autor del repositorio.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/keisuke-miyako/ruri-v3-130m-gguf-q8_0
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-130m
