# knowledgator/OmniDeBERTa-300M-A115M-Embedder

## Resumen

OmniDeBERTa-300M-A115M-Embedder es un modelo de embeddings multimodales desarrollado por Knowledgator Engineering que proyecta texto en inglés, imágenes y voz en un único espacio vectorial de 768 dimensiones. A diferencia de los enfoques habituales que combinan torres separadas para visión y audio con un encoder de texto, este modelo utiliza un único encoder DeBERTa-v2 en el que los tokens de texto, los parches de imagen y las tramas de audio comparten todas las capas de atención, con un experto feed-forward distinto por modalidad.

El modelo es la variante fine-tuneada de mayor tamano de la familia OmniDeBERTa: 300M de parámetros totales y 115M activos por token, distribuidos en 16 capas con hidden de 768 y FFN de 3072 por experto. Se entrenó por destilación del modelo profesor EmbeddingGemma-2, de modo que sus vectores habitan el mismo espacio que los del profesor y pueden compararse directamente con ellos y con los del resto de modelos de la familia.

Su relevancia radica en la eficiencia: alcanza 66,3 en MTEB(eng, v2) —1,2 puntos por debajo del profesor—, el 91,5% del profesor en las tareas inglesas no OCR de MIEB con 2,7 veces menos parámetros activos por imagen, y se queda a 1,2 puntos en las tareas de voz de MAEB. Todo ello con licencia Apache 2.0, lo que lo hace atractivo para sistemas de recuperación multimodal en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 con un experto feed-forward por modalidad (texto, imagen, audio), enrutamiento fijo |
| Parametros totales | 300.387.776 (≈300M) |
| Parametros activos | 115M por token (excluye la tabla de word embeddings de 32,8M) |
| Longitud de contexto | Hasta 8192 tokens de texto; imágenes de 256×256 (256 parches); audio de hasta 60 s |
| Tipos de cuantizacion | no disponible (pesos almacenados y cargados en bf16; se indica conversión a float32 en CPU) |
| Idiomas soportados | Inglés (texto y voz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX; bf16 |
| Capas / hidden / FFN / cabezas | 16 / 768 / 3072 por experto / 12 |
| Dimension del embedding | 768, normalizado L2, leído en el token `[EMBED]` |
| Tokenizador de texto | DeBERTa-v3, 128.100 tokens |
| Procesamiento de imagen | Redimensionado a 256×256, 256 parches de 16×16 con posiciones relativas 2D |
| Procesamiento de audio | Voz inglesa, 16 kHz mono, log-mel de 128 bins, un token cada 40 ms |
| Entradas mixtas | Texto, imágenes y clips en una misma secuencia |

## Arquitectura y entrenamiento

El modelo parte del tronco DeBERTa-v2 de 16 capas y sustituye el enfoque de torres separadas por un encoder unico con mezcla de expertos a nivel de feed-forward: cada capa contiene un experto FFN por modalidad y el enrutamiento es fijo según el tipo de token, de modo que un token de texto, un parche de imagen y una trama de audio atraviesan los mismos mecanismos de atención y posiciones relativas, pero solo su experto correspondiente. Esto reduce los parámetros activos a 115M por token frente a los 300M totales. El modelo emplea kernels GPU fusionados (FlashDeBERTa) para acelerar la inferencia.

El entrenamiento se basa en destilación desde EmbeddingGemma-2 como profesor, lo que explica que los vectores del alumno sean directamente comparables con los del profesor y con los de otras variantes de la familia. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, ni menciona fases de RLHF o DPO (no aplicables a un modelo de embeddings). Los prompts de texto heredados del profesor (query, document, STS, Classification, Clustering) están almacenados en el repositorio y se aplican mediante `prompt_name` en Sentence Transformers.

## Capacidades

- Generación de embeddings multimodales unificados para texto, imágenes y voz en un espacio de 768 dimensiones.
- Recuperación texto-imagen (image-text-retrieval) y texto-audio (audio-text-retrieval).
- Similitud semántica de frases (sentence-similarity) y clasificación de pares.
- Extracción de características de texto, imagen y audio (feature-extraction).
- Procesamiento de entradas mixtas: texto, imágenes y clips en una misma secuencia.
- Soporte de prompts específicos por tarea para consultas, documentos, STS, clasificación y clustering.
- Capacidad de comparar directamente sus vectores con los del profesor EmbeddingGemma-2 y con otras variantes OmniDeBERTa.
- No dispone de tool calling, agentes ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda multimodal en catálogos: indexar imágenes de producto y descripciones textuales en el mismo espacio vectorial para que una consulta en lenguaje natural recupere tanto fotos como fichas de texto, aprovechando la recuperación texto-imagen del modelo.
- Búsqueda por voz en archivos de audio: transcribir o indexar clips de hasta 60 s (16 kHz mono) y recuperarlos mediante consultas textuales gracias a la recuperación texto-audio, útil en archivos de podcasts o centros de llamadas.
- Deduplicación y clustering de contenido: agrupar documentos, imágenes o clips similares usando los embeddings normalizados L2 y los prompts de clustering, por ejemplo para organizar un repositorio multimedia.
- Sistemas de recomendación híbridos: combinar señales de texto, imagen y audio de un mismo ítem en un único vector para calcular similitud entre usuarios e ítems con una sola infraestructura.
- Moderación de contenido multimodal: clasificar pares imagen-texto o audio-texto con el prompt de clasificación para detectar contenido inconsistente o inapropiado en plataformas.
- Verificación de coincidencia entre modalidades: comprobar si una imagen y su pie de foto, o un clip y su transcripción, son coherentes, usando la similitud entre embeddings calculados en una misma secuencia mixta.
- Búsqueda semántica en documentación técnica en inglés: indexar textos de hasta 8192 tokens con el prompt de documento y consultar con el prompt de query para recuperación precisa en bases de conocimiento.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| MTEB(eng, v2) | 66,3 | 1,2 puntos por debajo del profesor (EmbeddingGemma-2) |
| MIEB (tareas inglesas no OCR) | 91,5% del profesor | Con 2,7× menos parámetros activos por imagen |
| MAEB (tareas inglesas de voz) | A 1,2 puntos del profesor | — |

No se han publicado en la información disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K u otros) ni cifras absolutas de MIEB y MAEB.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 0,6 GB (300M parámetros); el repositorio completo pesa 6,9 GB por incluir múltiples formatos (safetensors, ONNX).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bf16; A100, H100 o RTX 4090 sobredimensionadas para este tamano, útiles para lotes grandes.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, entre otras.
- En CPU funciona pasando `model_kwargs={"dtype": torch.float32}` a Sentence Transformers o `dtype=torch.float32` a `from_pretrained`.
- Opciones de despliegue: Sentence Transformers (con `trust_remote_code=True`), Transformers (`AutoModel`/`AutoProcessor`), ONNX para inferencia optimizada; los kernels FlashDeBERTa aceleran la ejecución en GPU.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDeBERTa-300M-A115M-Embedder | 300M totales / 115M activos | 8192 tokens de texto; imagen 256×256; audio 60 s | MTEB(eng, v2) 66,3 | Apache 2.0 | Hugging Face |
| EmbeddingGemma-2 (profesor) | No disponible | No disponible | 1,2 puntos por encima en MTEB(eng, v2) | No disponible | No disponible |
| OmniDeBERTa-170M-A60M-Embedder | 168M totales / 58M activos, 8 capas | Igual que la familia | Destilado del 300M | Apache 2.0 | Hugging Face |
| OmniDeBERTa-100M-A30M-Embedder | 102M totales / 30M activos, 4 capas | Igual que la familia | Destilado del 300M | Apache 2.0 | Hugging Face |

Las variantes de 170M y 100M ofrecen alternativas más ligeras dentro de la misma familia y espacio vectorial, útiles cuando la latencia o el presupuesto de cómputo son restrictivos.

## Limitaciones y advertencias

- Solo soporta inglés, tanto en texto como en voz; no se ha validado para otros idiomas.
- La modalidad de audio está restringida a voz inglesa, 16 kHz mono, log-mel de 128 bins y clips de hasta 60 s.
- Las imágenes se redimensionan a 256×256, lo que puede perder detalle en imágenes de alta resolución o con texto pequeno.
- Al ser un modelo de embeddings, puede heredar sesgos del corpus de destilación y del profesor EmbeddingGemma-2; no se documentan evaluaciones de sesgo en la información disponible.
- Riesgo de que las similitudes entre modalidades no capturen matices semánticos finos en dominios muy especializados, dado que el modelo es una destilación con 1,2 puntos de brecha en MTEB.
- Requiere `trust_remote_code=True` por el código personalizado (`custom_code`), lo que implica ejecutar código del autor; conviene revisarlo antes de desplegar en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento del profesor.
- No dispone de tool calling, agentes ni generación de texto; no debe usarse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Embedder
- Modelo base: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Base
- Colección OmniDeBERTa: https://huggingface.co/collections/knowledgator/omnideberta-6b16979f305fbb0d598921eb
- Paper (arXiv:2612.11176): https://arxiv.org/abs/2612.11176
- Repositorio FlashDeBERTa: https://github.com/Knowledgator/FlashDeBERTa
- Sitio del autor: https://knowledgator.com
- Variante 170M: https://huggingface.co/knowledgator/OmniDeBERTa-170M-A60M-Embedder
- Variante 100M: https://huggingface.co/knowledgator/OmniDeBERTa-100M-A30M-Embedder
- Variante Discriminator: https://huggingface.co/knowledgator/OmniDeBERTa-300M-A115M-Discriminator
