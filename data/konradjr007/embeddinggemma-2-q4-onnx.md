# konradjr007/embeddinggemma-2-q4-ONNX

## Resumen

EmbeddingGemma 2 es un modelo de embeddings de Google DeepMind que proyecta texto (incluido código), imágenes, vídeo y audio en un único espacio vectorial compartido de 768 dimensiones y más de 100 idiomas. Esta ficha cubre la conversión a ONNX y la cuantización a 4 bits realizada por onnx-community y redistribuida por konradjr007 en el repositorio `konradjr007/embeddinggemma-2-q4-ONNX`, que reduce el peso total a unos 0,8 GB frente a los pesos originales en precisión completa.

La relevancia práctica de esta variante está en su despliegue: los grafos ONNX en q4 permiten ejecutar búsqueda semántica multimodal en navegador con Transformers.js, en entornos Rust con rten 0.28 o en equipos sin GPU dedicada, gracias a la truncación Matryoshka (MRL) a 512, 256 y 128 dimensiones y a la modularidad de los tres codificadores (texto/fusión, visión y audio), de modo que solo se cargan las modalidades que la aplicación necesita.

El repositorio no es una publicación oficial de Google ni de onnx-community: replica sus ficheros q4 sin modificaciones y añade una carpeta `rten/` con grafos reconstruidos para rten. El modelo se publica bajo licencia Apache 2.0 y el repositorio registra 48 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores ONNX modulares (backbone de texto y fusión, codificador de visión y codificador de audio) derivados de google/embeddinggemma-2; la arquitectura interna del modelo base no se detalla en la información disponible |
| Parametros totales | No disponible (el repositorio pesa 0,8 GB en q4; sin cifra de parámetros) |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4 (cuantización de 4 bits) en text/fusion backbone, audio encoder y vision encoder |
| Idiomas soportados | Multilingüe (más de 100 idiomas según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX; ficheros `model_q4.onnx` + `model_q4.onnx_data`, `audio_encoder_q4.onnx` + `audio_encoder_q4.onnx_data`, `vision_encoder_q4.onnx` + `vision_encoder_q4.onnx_data`; tokenizer `tokenizer.json` (SentencePiece/BPE, 31 MB); grafos alternativos para Rust en `rten/memory-all.onnx`, `rten/see.onnx` y `rten/memory-words.bin` |

## Arquitectura y entrenamiento

El modelo base, google/embeddinggemma-2 de Google DeepMind, es un modelo de embeddings multimodales con tres encoders modulares: un backbone de texto y fusión, un encoder de visión y un encoder de audio. Todos los vectores convergen en un espacio compartido de 768 dimensiones, y la Matryoshka Representation Learning (MRL) permite truncar la salida a 512, 256 o 128 dimensiones sin reentrenar. En esta variante ONNX se conservan los grafos cuantizados a 4 bits de onnx-community: el backbone de texto y fusión ocupa 166 MB de pesos, el encoder de audio 180 MB y el encoder de visión 104 MB, con grafos de 0,2–0,5 MB que actúan como entrada de cada submodelo.

La reconstrucción en `rten/` mantiene los mismos pesos de 4 bits y sustituye los zero points —que rten no admite— por un término adicional exacto. Los ficheros `memory-all.onnx` (189 MB), `see.onnx` (119 MB) y `memory-words.bin` (4 MB) permiten ejecutar texto, imágenes, vídeo y audio en Rust. Según la model card, la similitud coseno frente al modelo original es de al menos 0,9999999 en 13 entradas para `memory-all.onnx` y de al menos 0,99997 en 4 imágenes para la salida final tras `see.onnx`, que procesa los parches en bloques de 3x3 (entrada `pixel_values` de forma `[1, 9t, 768]` y `pixel_position_ids` de forma `[1, 9t, 2]`). No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de embeddings de texto, incluido código, en más de 100 idiomas, con vectores de 768 dimensiones y truncación MRL a 512, 256 y 128.
- Embeddings multimodales de imágenes, vídeo y audio en el mismo espacio vectorial que el texto.
- Similitud semántica de frases y búsqueda semántica multimodal mediante coseno.
- Carga selectiva de modalidades: los tres encoders son módulos independientes.
- Ejecución con ONNX Runtime y con Transformers.js (`AutoProcessor`, `EmbeddingGemma2Model`, `dtype: "q4"`).
- Ejecución en dispositivo con rten 0.28 en Rust: `memory-all.onnx` acepta `input_ids [1, n]` y `features [m, 512]`, con filas codificadas por token especial (258880 para imagen, 258884 para vídeo, 258881 para audio) y devuelve `sentence_embedding [1, 768]`.
- El modelo es de extracción de características (feature-extraction): no genera texto ni usa tool calling, razonamiento multi-paso o modo pensamiento, que no están disponibles.

## Casos de uso

- Búsqueda semántica en navegador: con Transformers.js y los pesos q4, se puede indexar y consultar texto, imágenes y audio del lado del cliente sin enviar datos al servidor; el tamaño del backbone de texto y fusión (166 MB en pesos) hace viable la descarga inicial en aplicaciones web.
- Recuperación de código en herramientas de desarrollador: el modelo cubre código junto con lenguaje natural en el espacio de 768 dimensiones, por lo que sirve para búsqueda semántica de fragmentos de código y documentación técnica con truncación a 256 o 128 dimensiones para reducir el coste de almacenamiento del índice.
- Búsqueda local de fotos y recuerdos en aplicaciones de escritorio: el escenario que documenta el autor con rten en la app Sol consiste en localizar charlas y fotos anteriores por significado; se usan `rten/see.onnx` para la parte visual y `rten/memory-all.onnx` para fusionar la fila de imagen con el texto de la consulta.
- Clasificación y deduplicación de contenido multilingüe: embeddings normalizados de 128–512 dimensiones permiten agrupar documentos en más de 100 idiomas por similitud coseno en pipelines de filtrado, sin modelo generativo ni servicio externo.
- Indexación de audio para recuperación por consulta textual: el encoder de audio q4 (180 MB) proyecta audio en el mismo espacio que el texto, útil para buscar clips o transcripciones asociadas a descripciones escritas.
- Búsqueda de vídeo por lenguajes natural: la fila codificada con el token 258884 en `memory-all.onnx` integra la señal de vídeo en la representación de la consulta, apta para bibliotecas de clips pequeños con ejecución en CPU.
- Sistemas de recomendación y detección de similitud en tiempo real: la latencia de un grafo ONNX q4 de este tamaño permite calcular embeddings por petición en CPU, y la truncación MRL ajusta el coste del vector al presupuesto del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una prueba cualitativa del grafo para rten: en una evaluacion con 22 imágenes y 43 preguntas, la imagen correcta fue la primera en 39 casos y la segunda en los otros 4. El propio autor advierte de que son demasiadas pocas imágenes para prometer una tasa.

## Requisitos de hardware

- VRAM o RAM para inferencia: unos 0,47 GB de pesos si se cargan las tres modalidades q4 (166 MB texto/fusión + 180 MB audio + 104 MB visión), y significativamente menos si solo se usa el backbone de texto y fusión (166 MB de pesos más el tokenizer de 31 MB).
- Ejecución en CPU: el formato ONNX q4 está diseñado para inferencia en CPU con ONNX Runtime y Transformers.js; la model card menciona el uso en dispositivo con rten y la app Sol para búsqueda local de fotos y charlas.
- GPU recomendadas: no se indica ninguna; con este tamaño de pesos cualquier GPU consumer puede ejecutar los grafos, pero no hay datos de latencia ni de throughput publicados.
- Despliegue: ONNX Runtime, Transformers.js (`dtype: "q4"`) y rten 0.28; no se publican configuraciones para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo de feature-extraction).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| konradjr007/embeddinggemma-2-q4-ONNX (esta ficha) | No disponible (0,8 GB en q4) | No disponible | 768 (MRL a 512/256/128) | Texto, imagen, vídeo y audio | Apache 2.0 | Hugging Face, ONNX y rten |
| google/embeddinggemma-2 (base original) | No disponible | No disponible | 768 (MRL) | Texto, imagen, vídeo y audio | Apache 2.0 | Hugging Face |
| onnx-community/embeddinggemma-2-ONNX (conversión ONNX de origen) | No disponible | No disponible | 768 (MRL) | Texto, imagen, vídeo y audio | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas tres variantes en la información proporcionada; la única diferencia documentada es el formato y la cuantización, no el resultado de benchmarks.

## Limitaciones y advertencias

- Este repositorio no es una publicación oficial de Google ni de onnx-community: replica sus ficheros q4 y añade la carpeta `rten/` reconstruida. La trazabilidad debe basarse en los SHA-256 listados en la model card.
- Es un modelo de extracción de características: no genera texto, no hace tool calling y no mantiene conversaciones.
- La arquitectura interna, el número de parámetros y la longitud de contexto del modelo base no se detallan en la información disponible, lo que limita la evaluación de su comportamiento en entradas largas.
- La cuantización a 4 bits introduce una pérdida de precisión frente a los pesos originales; el autor reporta similitud coseno ≥0,9999999 en 13 entradas para el grafo de rten, pero se trata de una muestra reducida.
- Los grafos `rten/see.onnx` y `rten/memory-all.onnx` tienen restricciones de interfaz: la imagen entra sin padding, los parches se procesan en bloques de 3x3 y las posiciones van con `pixel_position_ids`; un uso distinto invalida la comparación con el modelo original.
- La prueba de recuperación de imágenes es de 22 imágenes y 43 preguntas: no es una evaluación de tasa de acierto fiable y no cubre audio ni vídeo.
- No hay información sobre sesgos, idiomas con menor cobertura dentro de los "100+", ni sobre el efecto de la truncación MRL en la calidad de la recuperación en cada dimensión.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base google/embeddinggemma-2 a la hora de redistribuir masivamente esta copia cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konradjr007/embeddinggemma-2-q4-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Conversión ONNX original: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Proyecto rten (Rust): https://github.com/robertknight/rten
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
