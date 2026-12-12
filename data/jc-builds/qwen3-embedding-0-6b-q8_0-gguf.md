# jc-builds/Qwen3-Embedding-0.6B-Q8_0-GGUF

## Resumen

Qwen3-Embedding-0.6B-Q8_0-GGUF es una cuantización en formato GGUF del modelo de embeddings Qwen3-Embedding-0.6B desarrollado por Alibaba Qwen, empaquetada por el usuario jc-builds para su uso en dispositivos móviles, concretamente en iPhone a través de la aplicación Haplo. El modelo original es un transformer encoder de 595.776.512 parámetros (aproximadamente 0,6 mil millones) especializado en generación de embeddings de texto para tareas de recuperación semántica, búsqueda y similitud entre documentos.

El propósito de este paquete no es otro que facilitar la búsqueda semántica local en el dispositivo: encontrar conversaciones por significado, incluso cuando la consulta está en un idioma distinto al del documento. Los pesos son copias byte a byte de la distribución GGUF oficial de Qwen, sin reentrenamiento, y el paquete añade únicamente una configuración móvil (haplo.json), pruebas de compatibilidad y documentación.

La relevancia de esta ficha radica en que ejemplifica el despliegue de modelos de embeddings en entornos con recursos muy limitados (4 GB de memoria de dispositivo sugeridos), con un preset móvil que limita el contexto a 512 tokens y lotes de hasta 256 tokens, sin alterar el contexto entrenado del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (modelo de embeddings, base Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | contexto entrenado del modelo base: no disponible; preset móvil: 512 tokens (hasta 192 tokens por fragmento embebido) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base dispone de otras cuantizaciones en la distribución oficial |
| Idiomas soportados | no disponible (la model card menciona consultas en español y japonés en sus pruebas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3-Embedding-0.6B-Q8_0.gguf, 639.150.592 bytes) |
| Dimension de embedding | 1.024 |
| Pooling | last-token pooling con normalización L2 |
| Metrica de similitud | similitud coseno |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El paquete se basa en Qwen3-Embedding-0.6B, un modelo de la familia Qwen3 orientado a feature-extraction (generación de embeddings). La arquitectura concreta del modelo base no se detalla en la información proporcionada; los datos disponibles confirman que se trata de un modelo de 595.776.512 parámetros cuyos pesos se distribuyen en formato GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica de este paquete no reside en el modelo, sino en el empaquetado para móvil: se incluye un preset (haplo.json) que adapta el runtime a las restricciones de un iPhone, con contexto limitado a 512 tokens, lotes de hasta 256 tokens, pooling de último token y normalización L2. El autor indica que la aplicación puede reducir el contexto de trabajo y el tamaño de lote según el margen de memoria disponible, las condiciones térmicas y la configuración de energía. Los pesos no han sido reentrenados; son copias byte a byte de la distribución GGUF oficial de Qwen.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Búsqueda por significado entre conversaciones, incluyendo consultas en un idioma distinto al del documento (la model card cita consultas en español y japonés).
- Producción de vectores de 1.024 dimensiones comparables mediante similitud coseno.
- Soporte de instrucciones de consulta mediante prefijo (`Instruct: Retrieve past conversations relevant to this question.\nQuery: `), mientras que los documentos se embeben como texto plano.
- Ejecución local en dispositivo (on-device) mediante llama.cpp y runtimes compatibles con GGUF.
- Compatibilidad con la aplicación Haplo (Kuzco 1.3.0 o posterior) y con otros runtimes GGUF aplicando la configuración manualmente.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su única salida es un vector.

## Casos de uso

- Búsqueda semántica de conversaciones en el iPhone: la aplicación embebe un fragmento acotado de cada conversación reciente y descarta los vectores al terminar la búsqueda; el usuario puede localizar un tema por significado en lugar de por palabra exacta.
- Recuperación multilingüe en local: una consulta en español puede recuperar un documento escrito en japonés, gracias a la representación vectorial compartida entre idiomas que el autor verificó en sus pruebas.
- Asistente personal con memoria: integrar los embeddings en una app de notas o chat para indexar el historial del usuario y recuperar contexto relevante antes de responder, sin enviar datos a la nube.
- Clasificación y agrupamiento de textos cortos: usar los vectores de 1.024 dimensiones para agrupar mensajes, correos o notas por similitud temática en un pipeline local.
- Detección de duplicados y near-duplicates: comparar embeddings con similitud coseno para identificar conversaciones o documentos repetidos en un corpus pequeño.
- Filtrado previo en sistemas RAG móviles: emplear el modelo como recuperador ligero en el dispositivo para seleccionar fragmentos candidatos antes de una fase de generación, reduciendo el coste de red.
- Prototipado y pruebas de compatibilidad: validar el comportamiento de un runtime GGUF en simulador de iPhone o en un Apple M2 antes de desplegar en dispositivos físicos, tal como hizo el autor con sus comprobaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible. El autor únicamente reporta pruebas de compatibilidad cualitativas: Kuzco clasificó primero la conversación sintética relevante en seis de seis búsquedas sobre un Apple M2, incluyendo consultas en español y japonés, y una comprobación de recuperación con dos documentos pasó en un simulador de iPhone. Estas pruebas miden compatibilidad bajo las condiciones indicadas, no rendimiento comparativo.

| Prueba | Entorno | Resultado |
|---|---|---|
| Recuperación de conversación relevante (6 búsquedas, incluye consultas en español y japonés) | Apple M2 con Kuzco | 6 de 6, posición 1 |
| Recuperación con dos documentos | Simulador de iPhone | superada |
| Benchmarks estándar (MTEB, etc.) | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria estimada: el paquete ocupa 639 MB en disco; el autor sugiere un mínimo de 4 GB de memoria de dispositivo para cargarlo junto con la aplicación.
- GPU recomendadas: no aplica en el escenario objetivo; el modelo está pensado para CPU/GPU integrada de iPhone mediante llama.cpp. En escritorio puede ejecutarse en CPU sin problema dado su tamaño.
- Cabe en GPU de consumo: sí, con holgura; 639 MB en Q8_0 caben en cualquier GPU con más de 1 GB de VRAM, incluidas GTX 1650, RTX 3060 y superiores.
- Opciones de despliegue: llama.cpp, aplicación Haplo (Kuzco 1.3.0 o posterior) y otros runtimes compatibles con GGUF. vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que la velocidad, la memoria disponible y la batería varían en teléfonos físicos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-Q8_0-GGUF (este) | 595.776.512 | preset móvil 512 tokens; entrenado no disponible | GGUF Q8_0 | Apache 2.0 | Empaquetado para iPhone con preset Haplo |
| Qwen3-Embedding-0.6B (original) | 595.776.512 | no disponible | safetensors | Apache 2.0 | Modelo base sin cuantizar |
| Qwen3-Embedding-0.6B-GGUF (distribución oficial) | 595.776.512 | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Mismos pesos byte a byte, sin preset móvil |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas de la misma categoría (por ejemplo, otros modelos de embeddings de tamaño similar). La comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es exclusivamente para búsqueda: devuelve un vector por texto; no genera respuestas ni razona.
- El preset móvil limita el contexto a 512 tokens y usa fragmentos de hasta 192 tokens; estos límites son de la configuración de la aplicación y no del modelo entrenado, pero condicionan el uso real en iPhone.
- El autor advierte que la velocidad, la memoria disponible y la duración de la batería varían en teléfonos físicos y recomienda verificar de forma independiente los resultados importantes.
- Las pruebas reportadas son muy reducidas (seis búsquedas y una comprobación con dos documentos); no constituyen una evaluación de calidad de recuperación a escala.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un modelo de embeddings, pero sí a los sistemas que lo usen) ni cobertura idiomática oficial.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de atribución (véase NOTICE).
- El archivo haplo.json solo lo interpreta la aplicación Haplo; otros runtimes deben aplicar la configuración (pooling de último token, normalización L2, prefijo de instrucción) manualmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jc-builds/Qwen3-Embedding-0.6B-Q8_0-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Distribución GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/tree/370f27d7550e0def9b39c1f16d3fbaa13aa67728
- Licencia Apache 2.0: https://huggingface.co/jc-builds/Qwen3-Embedding-0.6B-Q8_0-GGUF/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/jc-builds/Qwen3-Embedding-0.6B-Q8_0-GGUF/blob/main/NOTICE
- Configuración móvil: https://huggingface.co/jc-builds/Qwen3-Embedding-0.6B-Q8_0-GGUF/blob/main/haplo.json
