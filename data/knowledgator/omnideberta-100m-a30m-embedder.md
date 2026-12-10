# knowledgator/OmniDeBERTa-100M-A30M-Embedder

## Resumen

OmniDeBERTa-100M-A30M-Embedder es un modelo de embeddings multimodales desarrollado por Knowledgator Engineering que proyecta texto en ingles, imagenes y voz en un unico espacio vectorial de 768 dimensiones. A diferencia de los enfoques habituales que combinan una torre de texto con torres independientes de vision y audio, este modelo utiliza un unico codificador DeBERTa-v2 en el que los tokens de texto, los parches de imagen y las tramas de audio comparten todas las capas de atencion. Cada capa incorpora un experto feed-forward por modalidad con enrutamiento fijo, de modo que cada token atraviesa 30M parametros activos sobre un total de 102M.

Se trata de la variante mas pequena de la familia OmniDeBERTa: solo 4 capas, destilada del modelo Embedder-300M. Pese a su reducido coste computacional, conserva el 96,7% de la puntuacion MTEB(eng, v2) del profesor y el 96,4% en las tareas de voz en ingles de MAEB. Sus grafos ONNX en int8 ocupan 75 MB para texto y menos de 100 MB para imagen y voz, lo que lo hace apto para despliegues en CPU y entornos con recursos limitados.

Su relevancia actual radica en la eficiencia: ofrece busqueda y similitud cross-modal (texto-imagen, texto-audio) con un unico encoder compacto, y sus vectores viven en el mismo espacio que EmbeddingGemma-2, por lo que pueden compararse directamente con los del profesor y con los de otros modelos de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 con un experto feed-forward por modalidad (texto, imagen, audio), enrutamiento fijo |
| Parametros totales | 101.958.080 (102M) |
| Parametros activos | 30M por token (excluye la tabla de embeddings de palabras de 32,8M) |
| Longitud de contexto | Hasta 8192 tokens de texto; imagenes de 256 x 256 (256 parches de 16 x 16); audio de hasta 60 s |
| Tipos de cuantizacion | ONNX int8 (grafos de 75 MB para texto, <100 MB para imagen y voz); pesos en bf16 |
| Idiomas soportados | Ingles (texto y voz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Capas / hidden / FFN / cabezas | 4 / 768 / 3072 por experto / 12 |
| Dimension del embedding | 768, normalizado L2, leido en el token `[EMBED]` |
| Tokenizer | DeBERTa-v3 (128.100 tokens) |
| Audio | Voz en ingles, 16 kHz mono, log-mel de 128 bins, un token cada 40 ms |
| Modelo base | knowledgator/OmniDeBERTa-170M-A60M-Embedder (finetune) |

## Arquitectura y entrenamiento

La arquitectura parte del tronco DeBERTa-v2 con atencion desacoplada y posiciones relativas, pero sustituye las torres especificas de cada modalidad por un unico encoder compartido. Cada capa contiene tres expertos feed-forward (texto, imagen y audio) y el enrutamiento es fijo: cada token se dirige al experto de su modalidad. Los parches de imagen usan posiciones relativas 2-D y el audio se tokeniza como log-mel de 128 bins a razon de un token cada 40 ms. El modelo acepta secuencias mixtas que combinan texto, imagenes y clips en una sola entrada. El embedding final se extrae del token `[EMBED]` y se normaliza en L2.

Este modelo concreto es una destilacion de 4 capas del OmniDeBERTa-300M-A115M-Embedder (16 capas), y hereda el espacio vectorial del profesor EmbeddingGemma-2. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, pero indica que se usaron los prompts de EmbeddingGemma-2 para las entradas de texto (retrieval, similitud, clasificacion y clustering). No se especifica si hubo RLHF o DPO, algo poco habitual en modelos de embeddings.

## Capacidades

- Generacion de embeddings de texto en ingles con hasta 8192 tokens de entrada.
- Embeddings de imagen: redimensionado a 256 x 256, 256 parches de 16 x 16 con posiciones relativas 2-D.
- Embeddings de voz en ingles: clips de hasta 60 s, 16 kHz mono.
- Entradas mixtas: texto, imagenes y audio en una misma secuencia (por ejemplo, imagen mas pregunta de texto).
- Similitud cross-modal: texto-imagen, texto-audio y texto-texto en un espacio comun de 768 dimensiones.
- Recuperacion imagen-texto y audio-texto (image-text-retrieval, audio-text-retrieval).
- Similitud semantica de frases (sentence-similarity) y clasificacion/clustering mediante prompts especificos.
- Extraccion de caracteristicas de texto, imagen y audio (feature-extraction).
- Compatibilidad con la libreria sentence-transformers y con Transformers via `trust_remote_code`.
- Vectores directamente comparables con los de EmbeddingGemma-2 y con el resto de la familia OmniDeBERTa.

## Casos de uso

- Busqueda semantica multimodal en catalogo: indexar imagenes de producto y descripciones textuales en un mismo espacio vectorial para que una consulta de texto recupere tanto fichas como fotos, aprovechando la similitud cross-modal del modelo.
- Moderacion de contenido con audio: transcribir o comparar clips de voz contra descripciones textuales de politicas, usando los embeddings de audio de hasta 60 s y su alineacion con el espacio de texto.
- Clustering y deduplicacion de imagenes y textos: agrupar lotes mixtos de documentos y fotografias con prompts de clustering, util en pipelines de limpieza de datos.
- Sistemas de recomendacion visual: calcular similitud entre la imagen que sube un usuario y un corpus de articulos descritos en texto, con un unico encoder compacto que cabe en CPU.
- Busqueda en archivos audiovisuales: indexar fragmentos de audio en ingles junto a sus metadatos textuales y permitir consultas por lenguaje natural.
- Clasificacion zero-shot ligera: usar los embeddings como caracteristicas de entrada para clasificadores posteriores en tareas de texto, imagen o audio con pocos recursos.
- Despliegue en el borde o en CPU: servir busqueda semantica con los grafos ONNX int8 (75 MB para texto) en entornos sin GPU.

## Benchmarks y rendimiento

La model card no publica tablas numericas de benchmarks por tarea. Solo se indican dos cifras relativas al profesor:

| Metrica | Resultado |
|---|---|
| MTEB(eng, v2) respecto al profesor | 96,7% de la puntuacion |
| Tareas de voz en ingles de MAEB respecto al profesor | 96,4% de la puntuacion |

No se han publicado resultados absolutos de MMLU, HumanEval, GSM8K ni de tareas individuales de MTEB/MAEB en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo en bf16 ocupa aproximadamente 204 MB de pesos (102M parametros), por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- Grafos ONNX int8: 75 MB para texto y menos de 100 MB para imagen y voz, aptos para CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada moderna son suficientes.
- Cabe en GPU consumer: si, en cualquier modelo actual (RTX 3060 en adelante, e incluso anteriores).
- Opciones de despliegue: sentence-transformers, Transformers con `trust_remote_code`, ONNX Runtime (grafos int8), y kernels fusionados FlashDeBERTa para GPU.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; el bajo numero de capas (4) y de parametros activos (30M) sugiere latencias muy bajas, pero no se aportan numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto | Modalidades | Licencia |
|---|---|---|---|---|---|
| OmniDeBERTa-100M-A30M-Embedder | 102M total, 30M activos | 4 | 8192 tokens de texto | Texto, imagen, audio | Apache 2.0 |
| OmniDeBERTa-170M-A60M-Embedder | 168M total, 58M activos | 8 | 8192 tokens de texto | Texto, imagen, audio | Apache 2.0 |
| OmniDeBERTa-300M-A115M-Embedder | 300M total, 115M activos | 16 | 8192 tokens de texto | Texto, imagen, audio | Apache 2.0 |
| EmbeddingGemma-2 (profesor) | no disponible | no disponible | no disponible | Texto, vision, audio (segun la card) | no disponible |

La comparativa se limita a la propia familia OmniDeBERTa, ya que la informacion proporcionada no incluye datos de modelos externos comparables en tamano, contexto o rendimiento. No se dispone de cifras absolutas de MTEB para ninguno de ellos.

## Limitaciones y advertencias

- Solo soporta ingles, tanto en texto como en voz; no se garantiza un buen comportamiento en otros idiomas.
- El audio debe ser voz en ingles, 16 kHz mono; clips superiores a 60 s no estan soportados.
- Las imagenes se redimensionan a 256 x 256, lo que puede perder detalle en escenas complejas o texto pequeno dentro de la imagen.
- Al ser un modelo destilado de 4 capas, conserva aproximadamente el 96,7% del rendimiento del profesor, pero no lo iguala; puede degradarse en tareas de retrieval especialmente dificiles.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero los embeddings pueden producir similitudes enganosas en dominios muy alejados de los datos de entrenamiento.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se pueden evaluar sesgos especificos de dominio, genero o etnia.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo del autor; conviene revisarlo antes de usarlo en produccion.
- En CPU es necesario forzar `dtype=torch.float32`; los pesos se almacenan y cargan en bf16 por defecto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo profesor (EmbeddingGemma-2) si se reutilizan sus vectores o se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knowledgator/OmniDeBERTa-100M-A30M-Embedder
- Coleccion OmniDeBERTa: https://huggingface.co/collections/knowledgator/omnideberta-6b16979f305fbb0d598921eb
- Paper: https://arxiv.org/abs/2612.11176
- Kernels fusionados FlashDeBERTa: https://github.com/Knowledgator/FlashDeBERTa
- Sitio del autor: https://knowledgator.com
- Modelo base (profesor intermedio): https://huggingface.co/knowledgator/OmniDeBERTa-170M-A60M-Embedder
- Modelo profesor de origen: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Embedder
- Modelo base de la familia: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Base
- Discriminador de la familia: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Discriminator
