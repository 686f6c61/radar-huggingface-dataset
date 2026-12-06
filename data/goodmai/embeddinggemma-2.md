# goodmai/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal de código abierto desarrollado por Google DeepMind, publicado originalmente como `google/embeddinggemma-2` y redistribuido en el repositorio `goodmai/embeddinggemma-2`. Su funcion es proyectar texto (incluido codigo), imagenes, video y audio, asi como combinaciones de estas modalidades, en un unico espacio vectorial compartido de 768 dimensiones. El modelo suma 740M de parametros totales y esta pensado para ejecutarse en hardware de consumo, como moviles y portatiles, con latencia baja para busqueda semantica, RAG, clasificacion y clustering.

La arquitectura combina un backbone de texto de 270M de parametros (130M de transformer mas 140M de embedder) con encoders modulares de vision (170M) y audio (300M) que pueden cargarse de forma selectiva segun la modalidad necesaria. Incorpora Matryoshka Representation Learning (MRL) con dimensiones truncables de 128, 256, 512 y 768, lo que permite reducir hasta seis veces el coste de almacenamiento de vectores con un impacto minimo en calidad. La ventana de contexto es de 8.192 tokens, suficiente para procesar varios minutos de audio o video.

Es relevante ahora porque unifica cuatro modalidades en un solo modelo compacto bajo licencia Apache 2.0, con soporte para mas de 100 idiomas y una mejora de aproximadamente el 14% en tareas de codigo respecto a su predecesor. La redistribucion `goodmai/embeddinggemma-2` anade integracion con la herramienta Basalt para macOS en Apple Silicon (MLX, sin Python).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone de texto, embedder y encoders modulares de vision y audio; atencion GQA/MQA con ventana deslizante, pooling por media y capa de proyeccion 512 a 768 |
| Parametros totales | 740M (744.371.512 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | Multilingue, mas de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 24 capas, dimension de modelo 512, dimension oculta 2.048, ventana deslizante de 1.024 tokens, vocabulario de 262.144 tokens, 4 cabezas con 2/1 cabezas KV (local/global) y proporcion local:global de 5:1. La activacion es una FFN con gating y GELU. La dimension nativa de salida es 768, con truncamiento MRL a 128, 256 y 512.

## Arquitectura y entrenamiento

El modelo se basa en los avances de Gemma 4 y emplea un transformer con atencion de grupo de consultas (GQA) y atencion multi-consulta (MQA), combinando capas de atencion local con ventana deslizante de 1.024 tokens y capas globales en proporcion 5:1. El backbone de texto de 130M de parametros se complementa con un embedder de 140M y encoders de modalidad cargables por separado: vision (170M) y audio (300M). El pooling es por media y una capa de proyeccion transforma la representacion de 512 a 768 dimensiones.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se documenta el uso de prefijos de instruccion en texto para orientar las representaciones segun la tarea (busqueda, clasificacion, clustering, similitud semantica) y el soporte nativo de MRL para truncar embeddings. El informe tecnico asociado es arXiv:2610.37364.

## Capacidades

- Generacion de embeddings multimodales unificados para texto (incluido codigo), imagenes, video y audio en un espacio compartido de 768 dimensiones.
- Procesamiento de combinaciones de modalidades (por ejemplo, texto e imagen conjuntamente).
- Representaciones orientadas por tarea mediante prefijos de instruccion de texto.
- Soporte multilingue en mas de 100 idiomas.
- Embeddings truncables nativamente a 128, 256, 512 y 768 dimensiones mediante MRL.
- Procesamiento de varios minutos de audio o video gracias a la ventana de 8.192 tokens.
- Mejora de aproximadamente el 14% en tareas de codigo respecto a EmbeddingGemma 1.
- Carga selectiva de encoders de vision y audio para ajustar el consumo de recursos.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso por si mismo; su funcion es la extraccion de caracteristicas y la similitud semantica.

## Casos de uso

- Busqueda semantica en aplicaciones moviles: el backbone de 270M y la latencia baja permiten ejecutar la indexacion y la consulta en el dispositivo, sin enviar datos a servidores.
- RAG en el borde: el modelo genera embeddings de documentos y consultas con contexto de 8.192 tokens, adecuado para fragmentos largos y para escenarios con requisitos de privacidad.
- Busqueda multimodal en galerias de imagenes y video: el encoder de vision de 170M permite indexar fotos y fotogramas de video en el mismo espacio vectorial que las consultas de texto.
- Transcripcion y busqueda sobre audio: el encoder de audio de 300M posibilita recuperar fragmentos de audio por similitud semantica con texto, util en podcasts o reuniones.
- Clasificacion y clustering de documentos: con prefijos de tarea y dimensiones MRL reducidas (128 o 256), se abarata el almacenamiento en pipelines de clasificacion a gran escala.
- Deduplicacion y similitud de codigo: la mejora del 14% en tareas de codigo y el soporte de texto con codigo permiten detectar duplicados o recomendar fragmentos en repositorios.
- Sistemas de recomendacion y deteccion de duplicados multimodales: la unificacion de modalidades permite comparar directamente un video con una descripcion textual.
- Despliegue en Apple Silicon: la integracion con Basalt (MLX) permite servir el modelo como endpoint REST en macOS sin Python.

## Benchmarks y rendimiento

| Modalidad | Benchmark | Metrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB multilingue v2 | Mean(Task), Multiple | 61,36 | 61,15 |
| Texto (codigo) | MTEB code v1 | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB lite | Mean(TaskType), Multiple | 65,67 | No disponible |

La model card indica que se evaluo tambien en benchmarks de documentos visuales, video y audio, pero los resultados de esas categorias no aparecen completos en la informacion proporcionada. Todos los resultados corresponden al checkpoint en precision completa.

## Requisitos de hardware

- VRAM estimada: al tratarse de 740M de parametros, en precision completa (FP16) el peso ronda 1,5 GB; con cuantizacion de 8 bits se situa en torno a 0,75 GB y con 4 bits alrededor de 0,4 GB, aunque la model card no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; una RTX 4090 o una RTX 3060 pueden alojar el modelo completo con margen. En entornos de servidor, A100 o H100 permiten alto throughput con lotes grandes.
- Cabe en GPU de consumo: si, incluidas GPU integradas y dispositivos moviles segun el diseno del modelo.
- Opciones de despliegue: transformers (libreria declarada), sentence-transformers, y la herramienta Basalt para macOS en Apple Silicon (MLX, sin Python) mediante `basalt serve --embedding-model goodmai/embeddinggemma-2 --rest`. No se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica baja latencia y diseno para hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| EmbeddingGemma 2 | 740M | 8.192 tokens | Texto, imagen, video, audio | Apache 2.0 |
| EmbeddingGemma 1 | No disponible | No disponible | Texto | Apache 2.0 |
| Alternativas de embeddings de texto de tamano similar | No disponible | No disponible | Texto | No disponible |

La informacion disponible solo permite comparar de forma directa con EmbeddingGemma 1, del que se conocen los resultados de benchmarks de texto y codigo pero no las especificaciones completas. No se dispone de datos verificados de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser multilingue y entrenado con datos web, es probable que herede sesgos de esos corpus, aunque no se cuantifican.
- Como modelo de embeddings, no genera texto y no puede alucinar contenido generativo, pero la similitud semantica puede producir recuperaciones irrelevantes en dominios muy especializados.
- La ventana de contexto esta limitada a 8.192 tokens; documentos o medios mas largos deben fragmentarse.
- El truncamiento MRL a 128 o 256 dimensiones reduce la calidad de forma no cuantificada en la informacion disponible.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos de la licencia de Gemma 4 enlazada en la model card para usos comerciales concretos.
- El repositorio `goodmai/embeddinggemma-2` es una redistribucion con solo 88 descargas y 0 likes; para produccion conviene contrastar con el repositorio oficial `google/embeddinggemma-2`.
- No se publican cuantizaciones oficiales ni datos de latencia y throughput, lo que dificulta planificar el rendimiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/embeddinggemma-2
- Repositorio oficial: https://huggingface.co/google/embeddinggemma-2
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe tecnico: https://arxiv.org/abs/2610.37364
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta Basalt: https://bas-alt.vercel.app
- Release de Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
