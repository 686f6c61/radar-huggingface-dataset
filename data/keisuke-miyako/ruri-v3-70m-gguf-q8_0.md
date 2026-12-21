# keisuke-miyako/ruri-v3-70m-gguf-q8_0

## Resumen

ruri-v3-70m-gguf-q8_0 es una conversión al formato GGUF del modelo de embeddings de frases cl-nagoya/ruri-v3-70m, realizada por el usuario keisuke-miyako. Se trata de un modelo de extracción de características (feature-extraction) orientado a generar embeddings de texto, con 70.002.816 parámetros y una arquitectura ModernBERT según las etiquetas del repositorio. Su propósito es producir representaciones vectoriales densas de fragmentos de texto para tareas de búsqueda semántica, recuperación de información y similitud entre documentos.

La relevancia de esta conversión concreta radica en que corrige un problema de tokenización: las revisiones anteriores del repositorio usaban la ruta WordPiece (tokenizer.ggml.model = "bert"), que tokeniza el japonés de forma incorrecta. Esta versión emplea un tokenizador SentencePiece (Unigram) con tokenizer.ggml.model = "llama" y tokenizer.ggml.scores presentes, lo que permite a llama.cpp utilizar las piezas SentencePiece con las que se entrenó el modelo original. La verificación frente a los pesos originales de Hugging Face reporta una similitud coseno media de 0,9873 con embeddings con mean-pooling y normalización L2.

El modelo está cuantizado en Q8_0, ocupa aproximadamente 0,2 GB en el repositorio y se distribuye bajo la librería sentence-transformers con compatibilidad con endpoints. No se dispone de información sobre licencia, idiomas soportados ni pipeline en los metadatos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (según etiquetas del repositorio) |
| Parametros totales | 70.002.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base cl-nagoya/ruri-v3-70m emplea una arquitectura ModernBERT, según las etiquetas declaradas en el repositorio. Se trata de un modelo encoder de 70 millones de parámetros diseñado para extracción de características y generación de embeddings de texto. La conversión a GGUF mantiene la arquitectura original y añade el tokenizador SentencePiece (Unigram) con tokenizer.ggml.model = "llama" y tokenizer.ggml.scores, lo que garantiza que llama.cpp use las piezas SentencePiece originales en lugar de la ruta WordPiece.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la corrección del tokenizador en la conversión GGUF. La verificación reportada por el autor indica una similitud coseno media de 0,9873 frente a los pesos originales de Hugging Face usando embeddings con mean-pooling y normalización L2.

## Capacidades

- Generación de embeddings de texto densos para similitud semántica y recuperación de información.
- Extracción de características (feature-extraction) mediante mean-pooling y normalización L2, según la verificación del autor.
- Tokenización correcta de japonés gracias al tokenizador SentencePiece (Unigram) con tokenizer.ggml.model = "llama".
- Compatibilidad con llama.cpp mediante llama-embedding y llama-server con la opción --embedding.
- Compatibilidad con endpoints según las etiquetas del repositorio.
- Soporte de la librería sentence-transformers.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.

## Casos de uso

- Búsqueda semántica en corpus japoneses: el modelo genera embeddings con mean-pooling y normalización L2, y la corrección del tokenizador SentencePiece evita la tokenización incorrecta del japonés que afectaba a revisiones anteriores, lo que lo hace adecuado para indexar y recuperar documentos en ese idioma.
- Motor de recuperación en RAG: al ejecutarse con llama-server --embedding, puede servir embeddings vía API HTTP para alimentar pipelines de generación aumentada por recuperación con una huella de memoria de aproximadamente 0,2 GB.
- Deduplicación y clustering de documentos: la similitud coseno entre embeddings permite agrupar textos semánticamente cercanos en tareas de limpieza de corpus.
- Sistemas de recomendación basados en contenido: los vectores de 70 millones de parámetros permiten calcular similitud entre ítems textuales para sugerir contenidos relacionados.
- Clasificación zero-shot por prototipos: comparando el embedding de un texto con embeddings de etiquetas descriptivas se pueden construir clasificadores ligeros sin entrenamiento adicional.
- Despliegue en entornos con recursos limitados: el formato GGUF Q8_0 y el tamaño de 0,2 GB permiten ejecutar el modelo en CPU o en GPU de gama baja mediante llama.cpp, sin necesidad de infraestructura de servidor dedicada.
- Verificación de calidad de conversiones: la similitud coseno media de 0,9873 frente a los pesos originales permite usar esta conversión como referencia para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado por el autor es la verificación de fidelidad frente a los pesos originales de Hugging Face: similitud coseno media de 0,9873 con embeddings con mean-pooling y normalización L2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB para los pesos en Q8_0, según el tamaño del repositorio; el consumo real añade overhead de contexto y runtime no disponible.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, por el tamaño de 0,2 GB en Q8_0, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (llama-embedding y llama-server con --embedding), y compatibilidad declarada con sentence-transformers y endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keisuke-miyako/ruri-v3-70m-gguf-q8_0 | 70.002.816 | no disponible | similitud coseno 0,9873 frente al original | no disponible | GGUF en Hugging Face |
| cl-nagoya/ruri-v3-70m | 70M (según nombre) | no disponible | referencia original | no disponible | Hugging Face |
| Revisiones anteriores del mismo repo (WordPiece) | 70.002.816 | no disponible | tokenización japonesa incorrecta | no disponible | GGUF en Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está disponible en los metadatos, por lo que no se puede confirmar si el uso comercial está permitido; debe verificarse en el repositorio del modelo base cl-nagoya/ruri-v3-70m antes de usarlo en producción.
- Los idiomas soportados no están declarados; la corrección del tokenizador sugiere orientación al japonés, pero no hay confirmación oficial.
- La longitud de contexto no está disponible, lo que impide planificar el tamaño máximo de fragmento en pipelines de indexación.
- La cuantización Q8_0 introduce una pérdida de fidelidad respecto a los pesos originales, cuantificada en una similitud coseno media de 0,9873; para aplicaciones que requieran máxima precisión conviene evaluar los pesos originales.
- Las revisiones anteriores del repositorio usaban la ruta WordPiece y tokenizaban el japonés incorrectamente; debe verificarse que se descarga la revisión con tokenizer.ggml.model = "llama".
- No se documentan sesgos conocidos ni riesgo de alucinación, aunque al ser un modelo de embeddings no genera texto y el riesgo de alucinación no aplica de la misma forma.
- El número de descargas (52) y likes (0) es bajo, lo que indica poca validación comunitaria de esta conversión concreta.

## Enlaces

- https://huggingface.co/keisuke-miyako/ruri-v3-70m-gguf-q8_0
- https://huggingface.co/cl-nagoya/ruri-v3-70m
