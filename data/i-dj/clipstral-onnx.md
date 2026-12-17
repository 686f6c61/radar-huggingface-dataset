# i-dj/clipstral-onnx

## Resumen

Clipstral (ONNX) es una conversión no oficial a formato ONNX de los encoders de imagen y texto de Mistral Multimodal Embed 1B, también conocido como Clipstral, un modelo de embeddings multimodales desarrollado por Mistral AI. El modelo original combina un encoder visual y un encoder de texto que proyectan ambos modalidades a un espacio vectorial común de 1024 dimensiones, lo que permite tareas de búsqueda y clasificación de imágenes mediante descripciones en lenguaje natural.

La conversión, publicada por el usuario i-dj, tiene como objetivo ejecutar los encoders con onnxruntime sin dependencia de PyTorch, lo que facilita el despliegue en entornos ligeros y aplicaciones de búsqueda de imágenes. El encoder de texto se cuantiza a 8 bits mediante el operador MatMulNBits (tamaño de bloque 32), mientras que el encoder visual mantiene precisión completa. El repositorio ocupa 2,5 GB y se distribuye bajo licencia Apache 2.0, la misma que el modelo original.

El caso de uso principal es la búsqueda en bibliotecas de fotografías mediante descripciones en cualquier idioma, con soporte multilingüe verificado en chino, inglés, japonés, coreano, alemán, francés y árabe. La etiqueta de pipeline es clasificación de imágenes zero-shot, aunque el modelo está diseñado como modelo de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders separados de imagen (visual) y texto, tipo CLIP, basados en Mistral Multimodal Embed 1B |
| Parametros totales | No disponible (modelo base de 1B según el nombre del modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Texto en 8 bits (MatMulNBits, block size 32); imagen en precisión completa |
| Idiomas soportados | Multilingüe; verificado en chino, inglés, japonés, coreano, alemán, francés y árabe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`visual.onnx` + `.data`, `text.onnx` + `.data`), tokenizer.json, meta.json |

## Arquitectura y entrenamiento

El modelo base, Mistral Multimodal Embed 1B, es un modelo de embeddings multimodales con dos encoders independientes: uno visual y otro de texto, ambos proyectando a un espacio común de 1024 dimensiones. En esta conversión ONNX, el encoder visual recibe como entrada `pixel_values` con forma `[N, 3, 224, 224]` y produce un embedding `[N, 1024]`; el encoder de texto recibe `input_ids` con forma `[N, length]` en int64 sin padding y produce también un embedding `[N, 1024]`.

La conversión introduce cambios respecto al original: la imagen se redimensiona de forma fija a 224×224 sin recorte, se divide por 255 y se aplican los valores `mean` y `std` de `meta.json`. El encoder de texto se almacena en 8 bits mediante `MatMulNBits` con tamaño de bloque 32, lo que exige una versión de onnxruntime que soporte ese operador; sus embeddings presentan una similitud coseno de aproximadamente 0,995 con los del original. El encoder de vídeo del modelo original no está incluido en esta conversión. No se dispone de información sobre los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings de imagen y de texto en un espacio vectorial común de 1024 dimensiones.
- Clasificación de imágenes zero-shot mediante comparación de embeddings.
- Búsqueda de imágenes por descripción textual en lenguaje natural.
- Soporte multilingüe: búsqueda con consultas en chino, inglés, japonés, coreano, alemán, francés y árabe.
- Ejecución con onnxruntime sin PyTorch.
- No dispone de generación de texto, razonamiento, código, matemáticas ni tool calling, al ser un modelo de embeddings.
- No incluye encoder de vídeo.
- Las etiquetas think no aparecen en la información disponible.

## Casos de uso

- Búsqueda en bibliotecas de fotografías: el usuario describe una imagen en su idioma y el modelo calcula la similitud coseno entre el embedding de la consulta y los embeddings de las imágenes indexadas. El soporte multilingüe verificado (chino, inglés, japonés, coreano, alemán, francés y árabe) lo hace adecuado para colecciones con usuarios de distintos idiomas.
- Clasificación zero-shot de imágenes: se generan embeddings de las etiquetas de clase y se asigna a cada imagen la etiqueta más cercana, sin necesidad de entrenamiento específico.
- Etiquetado automático de catálogos de productos: se indexan las imágenes de un catálogo y se recuperan mediante descripciones textuales de los productos.
- Moderación y organización de contenido visual: agrupación y filtrado de imágenes por descripciones textuales en pipelines de gestión de contenido.
- Sistemas de recomendación visual: cálculo de similitud entre imágenes y entre imagen y texto para sugerir contenido relacionado.
- Despliegue en entornos ligeros: al ejecutarse con onnxruntime sin PyTorch, puede integrarse en servicios con requisitos reducidos de dependencias, como funciones serverless o aplicaciones de escritorio.
- Indexación de archivos personales: búsqueda de fotos por descripción en aplicaciones de gestión de archivos locales.

## Benchmarks y rendimiento

La model card incluye una prueba de recuperación sobre el conjunto público Crossmodal-3600: búsqueda de 100 imágenes por sus descripciones, midiendo la proporción de descripciones cuya propia imagen apareció en primer lugar.

| Idioma | Proporción en primer lugar |
|---|---|
| Chino | 94% |
| Inglés | 88% |
| Japonés | 97% |
| Coreano | 93% |
| Alemán | 99% |
| Francés | 95% |
| Árabe | 88% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es de embeddings y no de generación.

## Requisitos de hardware

- Tamaño del repositorio: 2,5 GB, que incluye ambos encoders y sus ficheros `.data`.
- VRAM estimada para inferencia: no disponible de forma explícita; el encoder visual en precisión completa y el de texto en 8 bits requieren un espacio proporcional al tamaño del modelo base de 1B parámetros.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el uso de onnxruntime permite ejecución en CPU.
- Opciones de despliegue: onnxruntime (requiere soporte del operador `MatMulNBits` para el encoder de texto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clipstral (ONNX) | Base de 1B (no detallado) | No disponible | Apache 2.0 | ONNX | Conversión no oficial, sin encoder de vídeo, texto en 8 bits |
| Mistral Multimodal Embed 1B (original) | 1B | No disponible | Apache 2.0 | Pesos originales (no detallados) | Modelo oficial de Mistral AI; incluye encoder de vídeo; texto en precisión completa |
| Otros modelos CLIP de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una conversión no oficial y no está afiliada a Mistral AI; el mantenimiento y la exactitud de la conversión dependen del autor.
- El encoder de texto está cuantizado a 8 bits, con una similitud coseno de aproximadamente 0,995 respecto al original; puede haber pequeñas pérdidas de precisión en recuperación.
- El encoder visual usa una entrada fija de 224×224 sin recorte, lo que puede afectar a imágenes con relaciones de aspecto muy distintas.
- El encoder de vídeo del modelo original no está incluido.
- El encoder de texto requiere una versión de onnxruntime con soporte del operador `MatMulNBits`; versiones antiguas fallarán.
- Se debe normalizar los embeddings antes de compararlos y codificar un texto cada vez, terminando la lista de tokens con el id `end_id` de `meta.json`.
- No se dispone de datos sobre sesgos, riesgo de alucinación (limitado al ser un modelo de embeddings) ni restricciones adicionales de licencia más allá de Apache 2.0.
- No se dispone de información sobre la longitud de contexto del encoder de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/i-dj/clipstral-onnx
- Modelo base: https://huggingface.co/mistralai/mistral-multimodal-embed-1B
- Paper original: https://arxiv.org/abs/2611.40240
