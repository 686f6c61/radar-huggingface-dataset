# arhiocy/bge-m3-coreml

## Resumen

bge-m3-coreml es una conversión a Core ML del modelo de embeddings BAAI/bge-m3, publicada por el usuario arhiocy y utilizada por la aplicación Arhio para búsqueda semántica en local en macOS e iOS. El modelo original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es un encoder multilingüe basado en XLM-RoBERTa que genera representaciones densas de 1024 dimensiones para frases y documentos. Esta versión conserva únicamente la cabeza de embeddings densos, descartando las capacidades de retrieval disperso (sparse) y multi-vector del original.

La conversión está cuantizada a int8 en los pesos lineales, ocupa aproximadamente 568 MB y se ejecuta sobre CPU y el Neural Engine de Apple. La ventana de entrada está fijada en 128 tokens XLM-R, con truncado y padding, lo que la aleja del contexto de 8192 tokens que ofrece el modelo de referencia. El tokenizador se distribuye como un vocabulario SentencePiece en formato binario compacto (`xlmr-vocab.bin`) que lee el tokenizador propio de Arhio.

Su relevancia es acotada pero concreta: permite ejecutar un encoder multilingüe de calidad reconocida completamente en dispositivo, sin conexión de red ni servidores, con una latencia de unos 9 ms por consulta en un iPhone 17 Pro Max. Es una pieza de infraestructura para aplicaciones Apple más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) convertido a Core ML; solo cabeza de embeddings densos |
| Parametros totales | no disponible (modelo base BAAI/bge-m3; el repo pesa 0,6 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (entrada fija [1, 128], con padding y truncado) |
| Tipos de cuantizacion | int8 (cuantización lineal de pesos) |
| Idiomas soportados | multilingüe; etiquetado explícitamente en, ru, el |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage/.mlmodel); vocabulario en binario compacto `xlmr-vocab.bin` |

## Arquitectura y entrenamiento

El modelo subyacente, BAAI/bge-m3, es un encoder XLM-RoBERTa entrenado por BAAI para retrieval multilingüe, con capacidad de producir embeddings densos, dispersos y multi-vector. Esta conversión conserva exclusivamente la salida densa: un vector CLS de 1024 dimensiones que debe normalizarse antes de calcular similitud coseno. No se ha reentrenado ni ajustado el modelo; se trata de una conversión de formato con cuantización int8 de los pesos lineales, configurada para ejecutarse en CPU y Neural Engine mediante Core ML.

La entrada se limita a `input_ids` y `attention_mask` en Int32 con forma [1, 128], tokenizados con el vocabulario XLM-R SentencePiece. No hay información disponible sobre el proceso de entrenamiento del modelo original en la documentación proporcionada, más allá de su procedencia de BAAI y de que esta conversión no introduce cambios en los datos de entrenamiento.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para frases, pasajes y documentos cortos.
- Búsqueda semántica y recuperación de similitud mediante coseno sobre vectores normalizados.
- Procesamiento multilingüe heredado de XLM-R; la model card destaca inglés, ruso y griego.
- Ejecución en dispositivo en macOS e iOS mediante Core ML, con aceleración por Neural Engine.
- Extracción de características (`feature-extraction`) como tarea de pipeline.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento.
- No soporta retrieval disperso ni multi-vector del bge-m3 original.

## Casos de uso

- Búsqueda semántica local en aplicaciones iOS y macOS: indexar documentos o notas del usuario y recuperar los más relevantes calculando similitud coseno entre embeddings, sin enviar datos a la nube.
- Clasificación y agrupamiento de textos cortos en dispositivo: usar los vectores de 1024 dimensiones como características para clustering (k-means) o clasificadores ligeros en apps de notas, correo o lectura.
- Deduplicación y detección de near-duplicates: comparar embeddings de fragmentos de 128 tokens para identificar contenido repetido en bases documentales locales.
- Enrutamiento de consultas en asistentes locales: decidir a qué índice o módulo dirigir una consulta breve según su similitud con ejemplos precalculados.
- Filtrado previo en pipelines RAG híbridos: primera etapa de recuperación en dispositivo con latencia de milisegundos, seguida de un reranker mayor en servidor cuando se requiera más precisión.
- Funciones de accesibilidad y organización automática: agrupar capturas, mensajes o entradas por temática usando embeddings generados en el propio dispositivo.
- Aplicaciones con requisitos de privacidad o modo offline: al ejecutarse íntegramente en local, encaja en escenarios donde no se permite enviar texto a servicios externos.

## Benchmarks y rendimiento

La model card solo reporta una comparación de calidad interna sobre un conjunto sintético de pruebas, con top-1 sobre 400 elementos:

| Metrica | bge-m3-coreml (int8) | BAAI/bge-m3 original (FP32) |
|---|---|---|
| Top-1 sobre 400 (test sintético) | 60,0 | 60,8 |
| Latencia por consulta (iPhone 17 Pro Max) | ~9 ms | no aplica (no ejecutable en dispositivo) |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: aproximadamente 568 MB de pesos int8 más el vocabulario; el repo completo ocupa 0,6 GB.
- VRAM/RAM estimada: no disponible de forma explícita; por el tamaño de pesos, el modelo requiere del orden de 0,6-1 GB de memoria en ejecución.
- Hardware objetivo: Apple Silicon (CPU + Neural Engine). Latencia medida de ~9 ms por consulta en iPhone 17 Pro Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato Core ML está pensado para el ecosistema Apple.
- Despliegue: Core ML en macOS e iOS; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput agregado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arhiocy/bge-m3-coreml | no disponible (base bge-m3) | 128 tokens | Core ML int8 | MIT | Hugging Face, 0 descargas |
| BAAI/bge-m3 | no disponible | 8192 tokens | safetensors (PyTorch) | MIT | Hugging Face, ampliamente usado |
| Otros encoders multilingües (p. ej. paraphrase-multilingual) | no disponible | 512 tokens típicamente | safetensors, GGUF | variable | Hugging Face |

La diferencia clave frente al original es la ventana de contexto (128 frente a 8192 tokens) y la pérdida de las salidas sparse y multi-vector, compensadas por la ejecución en dispositivo y la latencia de milisegundos. No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Ventana de 128 tokens: textos más largos se truncan, lo que degrada la calidad en documentos extensos.
- Solo embeddings densos: no reproduce el retrieval disperso ni multi-vector del bge-m3 original.
- Conversión no oficial: publicada por un tercero (arhiocy), con 0 descargas y 0 likes; no hay validación externa de la calidad más allá del test sintético del autor.
- Dependencia de un tokenizador propio: el vocabulario `xlmr-vocab.bin` está pensado para el tokenizador de la app Arhio, lo que complica su reutilización directa.
- Exclusivo del ecosistema Apple: no ejecutable en GPUs NVIDIA ni en servidores convencionales.
- Riesgo de sesgos heredados del modelo base y de los datos de XLM-R; no documentados en la model card.
- La cuantización int8 introduce una pérdida de calidad medible (60,0 frente a 60,8 en el test del autor).
- Licencia MIT, sin restricciones conocidas para uso comercial; conviene verificar los términos del modelo base BAAI/bge-m3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arhiocy/bge-m3-coreml
- Modelo base: https://huggingface.co/BAAI/bge-m3
