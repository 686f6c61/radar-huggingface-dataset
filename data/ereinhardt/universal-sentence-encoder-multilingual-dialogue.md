# ereinhardt/universal-sentence-encoder-multilingual-dialogue

## Resumen
`universal-sentence-encoder-multilingual-dialogue` es un modelo de recuperación de respuestas conversacionales desarrollado por el usuario ereinhardt, consistente en un ajuste fino del Universal Sentence Encoder Multilingual QA de Google. Su propósito es, dada una intervención del usuario en un chat, localizar la respuesta más adecuada dentro de un conjunto de candidatas, tanto en un mismo idioma como entre idiomas distintos.

Arquitectura dual-encoder: un `question_encoder` para el mensaje y un `response_encoder` para la respuesta, ambos produciendo embeddings de 512 dimensiones L2-normalizados, por lo que el producto escalar equivale a la similitud coseno. Se entrenó con Matryoshka Representation Learning, lo que permite truncar los embeddings a 256, 128 o 64 dimensiones y re-normalizar sin reentrenar.

Cubre 16 idiomas (árabe, chino simplificado y tradicional, neerlandés, inglés, francés, alemán, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés, turco) y se distribuye en múltiples formatos (SavedModel, ONNX fp32/int8, TFLite fp32/fp16/int8), lo que facilita su despliegue en servidores y dispositivos edge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dual-encoder (transformer, base Universal Sentence Encoder Multilingual QA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por turno; se documenta uso de historial de 4 a 9 mensajes concatenados) |
| Tipos de cuantización | fp32, fp16, int8 (ONNX y TFLite) |
| Idiomas soportados | 16: ar, zh (simplificado y tradicional), nl, en, fr, de, it, ja, ko, pl, pt, ru, es, th, tr |
| Licencia | MIT |
| Formato de pesos | TensorFlow SavedModel, ONNX, TFLite / LiteRT |

## Arquitectura y entrenamiento
El modelo parte del Universal Sentence Encoder Multilingual QA de Google y se ajusta para recuperación de respuestas en diálogo. La arquitectura es un dual-encoder con dos torres: `question_encoder` procesa el mensaje del usuario y `response_encoder` procesa la respuesta candidata junto con un campo `context` (el texto circundante a la respuesta). Ambos devuelven vectores de 512 dimensiones L2-normalizados. Los embeddings se entrenaron con Matryoshka Representation Learning, de modo que las primeras 256, 128 o 64 dimensiones son útiles tras re-normalizar.

Parte de los datos de entrenamiento utiliza el historial de conversación como entrada del `question_encoder`: los últimos 4–9 mensajes de ambos hablantes unidos por saltos de línea y terminando en el mensaje a responder. La model card advierte que codificar solo el historial tiende a responder a mensajes antiguos, y que una respuesta incorrecta del bot en el historial arrastra las respuestas siguientes; recomienda combinar el embedding del último mensaje con el del historial, dando más peso al último. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de embeddings de frase para similitud semántica y recuperación de respuestas (response retrieval) en diálogo.
- Recuperación cross-lingual: mensaje y respuesta pueden estar en idiomas distintos entre los 16 soportados.
- Soporte de contexto conversacional mediante el campo `context` del `response_encoder` y el historial concatenado en el `question_encoder`.
- Embeddings truncables (Matryoshka) a 512, 256, 128 y 64 dimensiones con re-normalización.
- Tokenización integrada en el SavedModel; en ONNX y TFLite se usa el `spm.model` (SentencePiece) con BOS y EOS e IDs int32.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Atención al cliente automatizada: ante cada mensaje del usuario, el modelo puntúa un catálogo de respuestas predefinidas o plantillas y selecciona la de mayor similitud coseno, manteniendo la conversación en el idioma del cliente gracias a la cobertura multilingüe.
- Enrutamiento de tickets en soporte: se embebe el mensaje entrante y se compara contra embeddings de categorías o departamentos; con embeddings truncados a 128 dimensiones se reduce el coste de almacenamiento del índice.
- Sistemas de FAQ multilingües: indexar todas las preguntas frecuentes una sola vez y responder consultas en cualquiera de los 16 idiomas sin traducción intermedia.
- Búsqueda semántica en bases de conocimiento: usar los embeddings de 512 dimensiones como índice vectorial para recuperar pasajes relevantes antes de pasar la consulta a un LLM generativo (patrón RAG).
- Despliegue en dispositivos edge: la variante TFLite int8 (88 MB) permite ejecutar la recuperación de respuestas en móviles o dispositivos embebidos sin conexión a servidor.
- Moderación y detección de duplicados en foros: comparar mensajes entre sí para agrupar conversaciones similares o detectar spam reutilizando el mismo texto en varios idiomas.
- Evaluación de chatbots: puntuar la adecuación de respuestas generadas frente a un conjunto de referencia midiendo la similitud coseno con el `response_encoder`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el SavedModel fp32 ocupa aproximadamente 346 MB de pesos; la variante ONNX int8, 87 MB; TFLite int8, 88 MB. La VRAM necesaria es del orden de unos cientos de MB en fp32 y menos de 100 MB en int8, más el overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). En la práctica es un modelo pequeño que funciona bien en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU.
- Opciones de despliegue: TensorFlow SavedModel, ONNX Runtime, TFLite / LiteRT (ai-edge-litert). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de embedding | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| universal-sentence-encoder-multilingual-dialogue | Dual-encoder ajustado para diálogo | 512 (truncable a 256/128/64) | 16 | MIT | SavedModel, ONNX, TFLite |
| Universal Sentence Encoder Multilingual QA (Google, base) | Dual-encoder QA | 512 | 16 | no disponible en la información | SavedModel |
| LaBSE (Language-agnostic BERT Sentence Embedding) | Bi-encoder | 768 | ~109 | Apache 2.0 | PyTorch, TF |
| paraphrase-multilingual-MiniLM-L12-v2 | Bi-encoder | 384 | ~50 | Apache 2.0 | PyTorch, ONNX |

El modelo destaca frente a los bi-encoders genéricos por estar ajustado específicamente a recuperación de respuestas en diálogo y por incluir el campo `context` en el `response_encoder`, además de soportar embeddings truncables. LaBSE y MiniLM ofrecen mayor cobertura de idiomas pero no están especializados en diálogo.

## Limitaciones y advertencias
- No es un modelo generativo: solo produce embeddings; cualquier respuesta debe provenir de un catálogo o generador externo.
- Riesgo de alucinación no aplica directamente, pero sí de recuperación errónea: si el catálogo de respuestas no contiene una adecuada, el modelo devolverá la más similar aunque sea irrelevante.
- En conversaciones multi-turno, codificar solo el historial tiende a responder a mensajes antiguos; se recomienda combinar embedding del último mensaje con el del historial y ponderar más el último.
- Una respuesta incorrecta del bot en el historial puede arrastrar las respuestas posteriores hacia la misma dirección semántica.
- Cobertura limitada a 16 idiomas; fuera de esa lista el rendimiento no está garantizado.
- La longitud máxima de entrada no está documentada explícitamente; entradas muy largas pueden truncarse en la tokenización SentencePiece.
- Los formatos ONNX y TFLite requieren tokenización externa con `spm.model` (BOS y EOS, IDs int32); un error en la tokenización degrada la calidad de los embeddings.
- En ONNX, los ficheros `*.onnx` cargan pesos desde `encoders_<variant>.onnx_data`, que debe mantenerse en la misma carpeta.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene conservar el aviso de copyright.
- El repositorio ocupa 20,2 GB por incluir todas las variantes; descargar solo los ficheros necesarios con `allow_patterns`.

## Enlaces
- Hugging Face: https://huggingface.co/ereinhardt/universal-sentence-encoder-multilingual-dialogue
- Modelo base (Google Universal Sentence Encoder Multilingual QA): https://www.kaggle.com/models/google/universal-sentence-encoder/tensorFlow2/multilingual-qa
