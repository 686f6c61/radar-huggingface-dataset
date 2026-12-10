# MichaaAI/embeddinggemma-2-740m-litert

## Resumen

EmbeddingGemma 2 740M for yamusicrs es una conversión al formato LiteRT-LM del modelo de embeddings multimodal EmbeddingGemma 2, desarrollado originalmente por Google DeepMind. El autor del repositorio, MichaaAI, distribuye una copia sin modificaciones de la conversión portable publicada por la comunidad LiteRT, junto con paquetes ZIP específicos para la aplicación yamusicrs orientados al acelerador Tensor G4 de Google. El modelo base es google/embeddinggemma-2 y la licencia declarada es Apache 2.0.

El modelo resuelve la tarea de extracción de características (feature-extraction) generando embeddings vectoriales a partir de texto, imágenes y audio, lo que permite búsquedas semánticas y recuperación multimodal. Su relevancia radica en que es una de las pocas conversiones de EmbeddingGemma 2 disponibles en formato LiteRT-LM, pensado para ejecución en dispositivos móviles, y en que incluye grafos separados para visión y audio además del codificador de texto compartido.

La información disponible es limitada: no se detallan parámetros totales, longitud de contexto ni composición del dataset de entrenamiento. El repositorio ocupa 2,5 GB e incluye los grafos de texto, visión y audio, así como paquetes opcionales con cadenas AOT de batch fijo para Tensor G4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings; grafo LiteRT-LM con codificador de texto compartido y adaptadores de visión y audio) |
| Parametros totales | no disponible (el nombre del modelo sugiere 740M, sin confirmación en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la firma portable configurada usa 128 tokens; las cadenas G4 soportan 128 y 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (grafos LiteRT); paquetes ZIP con cadenas AOT para Tensor G4 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base EmbeddingGemma 2 en la documentación proporcionada. La conversión LiteRT-LM incluye tres grafos: texto, visión y audio. El codificador compartido procesa las representaciones de las tres modalidades, con adaptadores específicos para imagen y audio. Los paquetes para Tensor G4 añaden cadenas AOT de batch fijo 2 para 128 y 256 tokens, con 13 grafos AOT cada una, la tabla de embeddings de tokens original y un vocabulario derivado del modelo portable. La tokenización y la búsqueda de tokens se ejecutan en CPU; las cadenas G4 funcionan sin fallback a CPU.

No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. El autor indica que el archivo portable es una copia sin cambios de la conversión upstream de litert-community, por lo que las características de entrenamiento corresponden al modelo original de Google DeepMind, no documentadas aquí.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información.
- Extracción de embeddings de imagen mediante el codificador de visión y su adaptador.
- Extracción de embeddings de audio mediante el codificador de audio en streaming y su adaptador.
- Codificador de texto compartido entre las tres modalidades, lo que permite comparar embeddings de texto, imagen y audio en un mismo espacio vectorial.
- Procesamiento por lotes fijo de 2 secuencias en las cadenas Tensor G4, con soporte para 128 y 256 tokens.
- Ejecución en dispositivos móviles con aceleración en Tensor G4 (visión, operaciones delegadas de audio y codificador compartido).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Búsqueda semántica de letras y títulos musicales: el codificador de texto compartido genera embeddings que permiten recuperar canciones por similitud semántica en lugar de coincidencia exacta, adecuado para la aplicación yamusicrs.
- Búsqueda de carátulas por similitud visual: el codificador de visión convierte imágenes en embeddings comparables con los de texto, lo que permite encontrar portadas parecidas o relacionadas con una consulta textual.
- Recuperación de audio por contenido: el codificador de audio en streaming genera embeddings que posibilitan búsquedas por similitud sobre fragmentos musicales, útil en catálogos de música.
- Recomendación multimodal: al compartir el codificador de texto entre modalidades, se pueden construir recomendaciones que combinen preferencias textuales, visuales y auditivas en un único espacio vectorial.
- Clasificación y agrupamiento de contenido musical: los embeddings sirven para agrupar canciones por estilo, estado de ánimo o temática a partir de letras, portadas o audio.
- Ejecución en dispositivo sin conexión: el formato LiteRT-LM y los paquetes Tensor G4 permiten inferencia local en móviles, útil para aplicaciones que requieren privacidad o funcionamiento offline.
- Deduplicación de catálogo: comparar embeddings de títulos, letras y carátulas para detectar entradas duplicadas o casi duplicadas en una biblioteca musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente comprobaciones de equivalencia numérica: en un Pixel 9 Pro, el codificador batch-2 de Tensor G4 devolvió similitudes coseno de 0,99969 y 0,99949 frente al motor CPU portable para dos entradas de texto cortas, y de 0,99962 y 0,99939 para dos entradas de 222 tokens en la cadena de 256 tokens. El relleno con ceros de la segunda lane preservó el primer resultado en ambas comprobaciones. El autor aclara que el batch fijo no implica una mejora de velocidad frente al backend GPU portable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está orientado a ejecución en dispositivo móvil, no a GPU de servidor.
- GPU recomendadas: no aplica para el formato LiteRT-LM; el despliegue objetivo es el acelerador Tensor G4 de Google (Pixel 9 Pro y dispositivos compatibles).
- Cabe en GPU de consumo: no disponible; el formato está pensado para CPU/GPU móvil, no para tarjetas de escritorio.
- Opciones de despliegue: LiteRT-LM con la integración de yamusicrs; el modelo portable puede ejecutarse en CPU y GPU según la configuración de la aplicación.
- Latencia y throughput: no disponibles; el autor no reporta cifras de velocidad, solo equivalencia numérica frente al motor CPU portable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MichaaAI/embeddinggemma-2-740m-litert | no disponible (nombre sugiere 740M) | 128 tokens en firma portable; 128 y 256 en cadenas G4 | Texto, visión, audio | Apache 2.0 | Hugging Face, formato LiteRT-LM |
| google/embeddinggemma-2 | no disponible | no disponible | no disponible | no disponible | Modelo base referenciado |
| litert-community/embeddinggemma-2-740m-litert-lm | no disponible | no disponible | Texto, visión, audio | no disponible | Conversión upstream en Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La información técnica es muy escasa: no se documentan parámetros, contexto, cuantización, idiomas ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- El modelo está empaquetado específicamente para la aplicación yamusicrs; los paquetes ZIP requieren la integración correspondiente y no son utilizables de forma genérica.
- Los paquetes Tensor G4 solo funcionan en dispositivos con ese acelerador; el modelo portable es la única opción para otras plataformas.
- La firma portable configurada usa 128 tokens; textos más largos recurren a la ruta de chunking existente, lo que puede afectar a la coherencia de los embeddings en documentos extensos.
- El batch fijo de 2 lanes no aporta velocidad frente al backend GPU portable según el autor; para una sola secuencia se desperdicia la segunda lane.
- Riesgo de sesgos y alucinaciones: no documentado en la información disponible; al ser un modelo de embeddings, el riesgo principal es la representación sesgada del espacio vectorial, no la generación de texto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales derivadas del modelo base de Google DeepMind.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria adicional a la del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MichaaAI/embeddinggemma-2-740m-litert
- Conversión upstream LiteRT: https://huggingface.co/litert-community/embeddinggemma-2-740m-litert-lm/tree/2a07a3036a2c4838825dfcb549020ff46163f04f
- Modelo base: google/embeddinggemma-2 (referenciado en la model card, sin URL directa en la información disponible)
