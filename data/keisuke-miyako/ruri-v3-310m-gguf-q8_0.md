# keisuke-miyako/ruri-v3-310m-gguf-q8_0

## Resumen

ruri-v3-310m-gguf-q8_0 es una cuantizacion en formato GGUF (Q8_0) del modelo de embeddings de frases cl-nagoya/ruri-v3-310m, publicado por el usuario keisuke-miyako en Hugging Face. El modelo original esta desarrollado por el grupo cl-nagoya y esta orientado a la generacion de embeddings de texto (feature-extraction), con especial atencion al idioma japones, ya que emplea un tokenizador SentencePiece (Unigram) en lugar del camino WordPiece que tokenizaba incorrectamente el japones en revisiones anteriores del repositorio.

Se trata de un modelo basado en la arquitectura ModernBERT con 314.611.968 parametros (aproximadamente 310 millones), lo que lo situa en la gama de modelos de embeddings compactos y eficientes. Su relevancia actual radica en que permite ejecutar inferencia de embeddings en llama.cpp y llama-server sin necesidad de GPU dedicada, facilitando despliegues locales de busqueda semantica y recuperacion de informacion (RAG) con soporte correcto para japones.

El repositorio ocupa 0,7 GB y se distribuye bajo la libreria sentence-transformers, siendo compatible con endpoints. La verificacion frente a los pesos originales de Hugging Face reporta una similitud coseno media de 0,9881, lo que indica una degradacion muy baja por la cuantizacion Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 314.611.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponibles (orientado a japones segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo base cl-nagoya/ruri-v3-310m emplea la arquitectura ModernBERT, un transformer encoder moderno disenado para tareas de comprension y representacion de texto. La version publicada en este repositorio es una conversion a GGUF realizada con un tokenizador SentencePiece (Unigram), configurado con `tokenizer.ggml.model = "llama"` y `tokenizer.ggml.scores`, lo que permite a llama.cpp utilizar las piezas SentencePiece originales con las que se entreno el modelo. Las revisiones anteriores del repositorio usaban el camino WordPiece (`tokenizer.ggml.model = "bert"`), que tokenizaba el japones de forma incorrecta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente documenta el proceso de conversion a GGUF y la verificacion de fidelidad: comparando los embeddings generados por la version GGUF frente a los pesos originales de Hugging Face (con mean-pooling y normalizacion L2), se obtiene una similitud coseno media de 0,9881.

## Capacidades

- Generacion de embeddings de texto (feature-extraction) para tareas de similitud semantica y recuperacion.
- Soporte correcto de tokenizacion en japones gracias al tokenizador SentencePiece (Unigram).
- Ejecucion mediante llama.cpp (`llama-embedding`) y llama-server (`--embedding`).
- Compatible con la libreria sentence-transformers y con endpoints.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo esta especializado exclusivamente en embeddings.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica local en japones: el modelo puede indexar documentos en japones y generar embeddings normalizados con L2 para calcular similitud coseno, aprovechando el tokenizador SentencePiece que evita la tokenizacion defectuosa del japones.
- Recuperacion aumentada por generacion (RAG) en entornos sin GPU: al ejecutarse en llama.cpp con cuantizacion Q8_0, permite generar embeddings de chunks de documentos en CPU y alimentar un pipeline RAG con un LLM separado.
- Clasificacion de texto por similitud: comparando el embedding de un texto con embeddings de referencia de cada clase, se puede construir un clasificador zero-shot o few-shot sin entrenamiento adicional.
- Deduplicacion de documentos: generando embeddings de un corpus y aplicando umbrales de similitud coseno, se detectan documentos o parrafos duplicados o casi duplicados.
- Sistemas de recomendacion basados en contenido: representar articulos, productos o noticias como vectores y recuperar los mas similares a un elemento dado.
- Servidor de embeddings autoalojado: desplegando `llama-server` con `--embedding` en un puerto local, se expone un endpoint HTTP para que aplicaciones internas soliciten embeddings sin depender de servicios en la nube.
- Agrupamiento (clustering) de textos: los embeddings normalizados sirven como entrada para algoritmos de clustering (k-means, HDBSCAN) sobre colecciones de documentos en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la fidelidad de la cuantizacion: similitud coseno media de 0,9881 frente a los pesos originales de Hugging Face con mean-pooling y normalizacion L2.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,7 GB en Q8_0, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria, tanto en GPU como en CPU.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente; tambien funciona en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-embedding`), llama-server (`--embedding`), y compatible con sentence-transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base cl-nagoya/ruri-v3-310m (pesos originales en Hugging Face, sin cuantizar) es la alternativa directa, con la misma arquitectura y parametros (314.611.968) pero en formato safetensors y sin la conversion a GGUF; la version GGUF Q8_0 ofrece un tamano de 0,7 GB y una fidelidad de 0,9881 en similitud coseno frente a esos pesos originales.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si se permite el uso comercial; debe verificarse en el repositorio del modelo base cl-nagoya/ruri-v3-310m antes de usarlo en produccion.
- Los idiomas soportados no estan documentados formalmente; la model card solo menciona que el tokenizador SentencePiece es necesario para tokenizar correctamente el japones, lo que sugiere un enfoque principal en japones.
- La longitud de contexto no esta disponible, lo que impide planificar el troceado de documentos con precision.
- La cuantizacion Q8_0 introduce una pequena perdida de fidelidad (similitud coseno media de 0,9881 frente a los pesos originales), aceptable para la mayoria de usos pero no identica al modelo sin cuantizar.
- El modelo esta especializado exclusivamente en embeddings; no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Al ser un modelo de embeddings, no aplica el riesgo de alucinacion de un LLM generativo, pero los embeddings pueden reflejar sesgos presentes en los datos de entrenamiento del modelo base, que no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keisuke-miyako/ruri-v3-310m-gguf-q8_0
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
