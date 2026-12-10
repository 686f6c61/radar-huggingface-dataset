# knowledgator/OmniDeBERTa-170M-A60M-Embedder

## Resumen

OmniDeBERTa-170M-A60M-Embedder es un modelo de embeddings multimodales desarrollado por Knowledgator Engineering que proyecta texto en ingles, imagenes y voz en un unico espacio vectorial de 768 dimensiones. A diferencia de los enfoques habituales que combinan torres separadas de vision y audio con un encoder de texto, este modelo utiliza un unico tronco DeBERTa-v2 en el que los tokens de texto, los parches de imagen y las tramas de audio comparten cada capa de atencion. Cada capa incorpora un experto feed-forward por modalidad con enrutamiento fijo, de modo que cada token atraviesa 58M parametros activos sobre un total de 168M.

Se trata de la variante de 8 capas de la familia OmniDeBERTa, destilada del modelo Embedder-300M, que a su vez se fine-tuneo desde el modelo Base de 16 capas. Con la mitad de capas que su profesor, alcanza 66,0 en MTEB(eng, v2), solo 0,3 puntos por debajo, y 51,6 en las tareas de voz en ingles de MAEB, a 1,3 puntos del profesor. Sus vectores viven en el espacio del profesor, EmbeddingGemma-2, lo que permite compararlos directamente con los de este y con los de otros modelos de la familia.

El modelo resulta relevante porque demuestra que es posible unificar recuperacion texto-imagen-audio en un encoder compacto y eficiente, sin torres dedicadas, con licencia Apache 2.0 y pesos en safetensors y ONNX. Esto lo hace atractivo para sistemas de busqueda multimodal y pipelines de recuperacion en produccion donde el coste computacional por input es critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 con un experto feed-forward por modalidad (texto, imagen, audio) y enrutamiento fijo |
| Parametros totales | 168.101.312 (168M) |
| Parametros activos | 58M por token (excluye la tabla de word embeddings de 32,8M) |
| Longitud de contexto | Hasta 8192 tokens (texto); imagenes 256x256 (256 parches de 16x16); audio hasta 60 s |
| Tipos de cuantizacion | No disponible (pesos almacenados en bf16; se recomienda float32 en CPU) |
| Idiomas soportados | Ingles (texto y voz) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) y ONNX |

## Arquitectura y entrenamiento

El modelo emplea un tronco DeBERTa-v2 de 8 capas con hidden de 768, FFN de 3072 por experto y 12 cabezas de atencion. La innovacion principal es la sustitucion de las torres de modalidad por un unico encoder: los tokens de texto, los 256 parches de imagen de 16x16 pixeles (con posiciones relativas 2-D) y las tramas de audio (log-mel de 128 bins, 16 kHz mono, un token cada 40 ms) comparten todas las capas de atencion. Cada capa dispone de un experto feed-forward especifico por modalidad con enrutamiento fijo, lo que permite procesar entradas mixtas (texto, imagenes y clips) en una sola secuencia.

El embedding se lee en el token `[EMBED]`, tiene 768 dimensiones y esta normalizado en L2. El tokenizador es el de DeBERTa-v3 con 128.100 tokens. El modelo se ha destilado del OmniDeBERTa-300M-A115M-Embedder (16 capas), que a su vez deriva del modelo Base de la familia. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo utiliza prompts de texto heredados de EmbeddingGemma-2 para distintas tareas (query, document, STS, Classification, Clustering), almacenados en el repositorio.

## Capacidades

- Generacion de embeddings de texto en ingles con hasta 8192 tokens de contexto.
- Embeddings de imagen a partir de imagenes redimensionadas a 256x256.
- Embeddings de voz en ingles (16 kHz mono, clips de hasta 60 s).
- Procesamiento de entradas mixtas (texto, imagen y audio) en una sola secuencia.
- Recuperacion texto-imagen (image-text-retrieval) y texto-audio (audio-text-retrieval).
- Similitud semantica de frases (sentence-similarity) y extraccion de caracteristicas.
- Soporte de prompts por tarea para retrieval, clasificacion, clustering y STS.
- Compatible con Sentence Transformers y con la API de Transformers mediante `trust_remote_code`.
- Vectores comparables directamente con los del profesor EmbeddingGemma-2 y con otros modelos OmniDeBERTa.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento multi-paso.

## Casos de uso

- Busqueda multimodal unificada: indexar documentos, imagenes y transcripciones de audio en un mismo espacio vectorial de 768 dimensiones, permitiendo consultas de texto contra cualquiera de las tres modalidades sin mantener indices separados.
- Recuperacion texto-imagen en catalogos de producto: generar embeddings de imagenes de producto y de sus descripciones para busqueda visual y semantica combinada, aprovechando que ambos tipos comparten el mismo espacio.
- Busqueda de contenido audiovisual: indexar clips de voz en ingles de hasta 60 s y permitir consultas textuales sobre el contenido hablado, util en archivos de podcasts o mediatecas.
- Clasificacion y clustering de documentos: usar los prompts de tarea `Classification` y `Clustering` para agrupar o etiquetar grandes volumenes de texto en ingles con un modelo compacto de 58M parametros activos.
- Deteccion de similitud y deduplicacion: emplear el prompt `STS` para comparar pares de frases y detectar duplicados o contenido casi identico en pipelines de limpieza de datos.
- Sistemas RAG (retrieval-augmented generation): servir como embedder de recuperacion en ingles con contexto de hasta 8192 tokens, integrable en pipelines de generacion aumentada con bajo coste por consulta.
- Moderacion y analisis de contenido multimodal: comparar texto, imagenes y audio contra embeddings de referencia para detectar contenido similar a casos conocidos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MTEB(eng, v2) | 66,0 |
| MAEB (tareas de voz en ingles) | 51,6 |

Segun la model card, el modelo queda 0,3 puntos por debajo de Embedder-300M en MTEB(eng, v2) con la mitad de capas, y a 1,3 puntos del profesor en MAEB. No se han publicado en la informacion disponible resultados desglosados por tarea ni comparaciones numericas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 336 MB (168M parametros x 2 bytes); en float32, unos 672 MB. El repositorio completo ocupa 3,3 GB, lo que incluye pesos, ONNX y otros artefactos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100, H100 y GPUs de gama baja.
- Cabe holgadamente en GPU de consumo; tambien puede ejecutarse en CPU (con `dtype=torch.float32`).
- Opciones de despliegue: Sentence Transformers, Transformers con `trust_remote_code`, ONNX Runtime (hay pesos ONNX en el repositorio) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Capas | Parametros totales | Parametros activos | Contexto | MTEB(eng, v2) | Licencia |
|---|---|---|---|---|---|---|
| OmniDeBERTa-170M-A60M-Embedder | 8 | 168M | 58M | 8192 tokens | 66,0 | Apache 2.0 |
| OmniDeBERTa-300M-A115M-Embedder | 16 | 300M | 115M | 8192 tokens | 66,3 (0,3 mas) | Apache 2.0 |
| OmniDeBERTa-100M-A30M-Embedder | 4 | 102M | 30M | 8192 tokens | No disponible | Apache 2.0 |
| EmbeddingGemma-2 (profesor) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos de la propia familia OmniDeBERTa, ya que en la informacion disponible no se detallan resultados de modelos de terceros. El modelo de 300M supera ligeramente al de 170M en MTEB, mientras que el de 100M reduce aun mas el coste con 30M parametros activos.

## Limitaciones y advertencias

- Solo soporta ingles, tanto en texto como en voz; no hay capacidades multilingues documentadas.
- Las imagenes se redimensionan a 256x256, lo que puede degradar la calidad en imagenes de alta resolucion o con detalles finos.
- El audio se limita a voz en ingles, 16 kHz mono y clips de hasta 60 s.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- El modelo es un embedder, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura, lo que implica ejecutar codigo del autor.
- En CPU es necesario convertir a float32; los pesos se almacenan en bf16.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo profesor (EmbeddingGemma-2) si se reutilizan sus vectores en productos derivados.
- El modelo tiene pocas descargas y likes en el momento de la ficha, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/knowledgator/OmniDeBERTa-170M-A60M-Embedder
- Paper: https://arxiv.org/abs/2612.11176
- Coleccion OmniDeBERTa: https://huggingface.co/collections/knowledgator/omnideberta-6b16979f305fbb0d598921eb
- Modelo base (Embedder-300M): https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Embedder
- Modelo Base de la familia: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Base
- Modelo de 100M: https://huggingface.co/knowledgator/OmniDeBERTa-100M-A30M-Embedder
- Modelo Discriminator: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Discriminator
- Kernels GPU FlashDeBERTa: https://github.com/Knowledgator/FlashDeBERTa
- Web del desarrollador: https://knowledgator.com
