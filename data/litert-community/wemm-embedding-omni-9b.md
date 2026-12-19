# litert-community/WeMM-Embedding-Omni-9B

## Resumen

WeMM-Embedding-Omni-9B es un modelo de embeddings multimodales de 9.000 millones de parámetros desarrollado originalmente por Tencent, distribuido aquí por la comunidad litert-community como conversión cuantizada a int8 para el runtime LiteRT-LM de Google. Su función es transformar textos e imágenes fijas en vectores densos de 4.096 dimensiones que permiten búsqueda cruzada texto-imagen, recuperación semántica y otras tareas de feature extraction. El modelo original soporta también audio y vídeo, pero esta conversión no.

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia en CPU sin GPU, con pesos empaquetados en formato `.litertlm` y `.tflite`, pensada para entornos Linux x86-64 y, potencialmente, dispositivos Apple Silicon. La cuantización int8 reduce el peso del modelo a 8,10 GB (más 0,48 GB para el componente de visión), lo que lo hace desplegable en máquinas sin acelerador dedicado.

La conversión mantiene una similitud coseno media de 0,992 frente al original en textos y 0,985 en imágenes, según las mediciones publicadas por el autor de la conversión, lo que la hace adecuada para prototipos y despliegues donde la latencia y el coste de GPU no son viables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de Tencent; conversión LiteRT-LM con capas lineales int8) |
| Parámetros totales | 9.000 millones (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en esta conversión (2.041 tokens de texto útil); el original soporta 32.768 |
| Tipos de cuantización | int8 (tabla de tokens y mayoría de capas lineales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (8,10 GB) y `.tflite` (0,48 GB para visión) |
| Dimensión del embedding | 4.096 (fija en esta conversión; el original ofrece 64 a 2.048) |
| Librería | litert-lm (Python: `litert-lm==0.20.1`, `ai-edge-litert==2.4.1`) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base de Tencent más allá de que se trata de un modelo multimodal de embeddings de 9B parámetros. La conversión a LiteRT-LM mantiene la ruta de embedding del original y aplica cuantización int8 a la tabla de tokens y a la mayoría de las capas lineales, con cuantización de activaciones en tiempo de ejecución para las capas lineales del modelo de texto. El proceso de conversión se realizó con la herramienta `hf-to-litertlm` de john-rocky, extendida para soportar el modelo de 9B, partiendo de la revisión `933e6effc473c65757727bc549102b4d4a275a27` del repositorio original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de la conversión tampoco describe innovaciones técnicas específicas más allá del propio pipeline de cuantización y empaquetado para LiteRT-LM. El modelo original soporta modalidades de audio y vídeo que esta conversión no incluye: solo textos e imágenes fijas.

## Capacidades

- Generación de embeddings de texto: cada texto se convierte en un vector de 4.096 números, con norma L2 cercana a 1 (0,997 a 1,004 en las comprobaciones del autor).
- Generación de embeddings de imagen: cada imagen fija se convierte en un vector de 4.096 números comparable con los vectores de texto.
- Búsqueda cruzada texto-imagen y imagen-texto: los vectores de ambas modalidades son comparables entre sí mediante similitud coseno o producto escalar.
- Recuperación semántica: adecuado para tareas de feature extraction y ranking de documentos.
- Procesamiento en CPU: el runtime LiteRT-LM ejecuta la inferencia en CPU (probado en Linux x86-64; también se mencionan pruebas en Apple M4 Max con macOS 27.0).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de embeddings, no un modelo generativo conversacional.
- Sin soporte de audio ni vídeo en esta conversión (el original sí los soporta).
- Multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda de imágenes por descripción textual: indexar un catálogo de imágenes generando un embedding de 4.096 dimensiones por imagen y consultar con texto; el modelo permite comparar directamente vectores de texto e imagen con similitud coseno, como demuestra el ejemplo de la model card con la captura de la página de Llama 4 (similitud 0,562 frente a menos de 0,34 para textos no relacionados).
- Búsqueda semántica de documentos en CPU: desplegar un motor de recuperación sobre corpus de texto en servidores sin GPU, aprovechando que el modelo corre en CPU con un pico de memoria RSS de 8,0 GB para textos cortos.
- Clasificación y deduplicación de contenido multimodal: generar embeddings de un lote de imágenes y textos para agrupar elementos similares o detectar duplicados mediante distancias coseno, sin necesidad de un modelo generativo.
- Sistemas de recomendación basados en contenido: representar ítems (texto e imagen) en un espacio vectorial común para calcular afinidades y generar recomendaciones por vecino más cercano.
- Moderación y filtrado semántico: comparar embeddings de contenidos entrantes contra embeddings de referencia de contenido permitido o prohibido, con umbrales de similitud coseno.
- Prototipado de RAG multimodal en entornos de desarrollo: usar el modelo como recuperador en pipelines de generación aumentada sobre documentos que combinan texto e imágenes, aprovechando la licencia Apache 2.0 para uso comercial y la ausencia de requisitos de GPU.
- Evaluación de calidad de imagen en pipelines de datos: comparar embeddings de imágenes generadas o transformadas contra imágenes de referencia para medir deriva semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de la conversión frente al modelo original en PyTorch (bf16, CPU):

| Entrada | Similitud coseno media | Similitud mínima |
|---|---:|---:|
| 49 textos | 0,992 | 0,986 |
| 6 imágenes | 0,985 | 0,979 |

En una prueba de búsqueda sobre Flickr8k (20 captions contra 20 captions, 5 captions contra 5 fotos y 5 fotos contra 5 captions), tanto el original como la conversión colocaron en primer lugar el elemento correspondiente a la misma foto en todos los casos. Los rangos inferiores variaron en 18 de 20 búsquedas caption-caption y en 4 de 5 búsquedas caption-foto. En Apple M4 Max (macOS 27.0), cuatro textos y una imagen dieron similitudes coseno de 0,985 a 0,993 frente al original.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el runtime LiteRT-LM usa CPU. El pico de memoria RSS medido en Linux fue de 8,0 GB con cuatro textos cortos y 17,5 GB con una o dos imágenes.
- GPU recomendadas: no se requiere GPU; el modelo está diseñado para ejecución en CPU. No hay información sobre soporte de GPU en esta conversión.
- Cabe en consumer GPU: la información no lo confirma; el modelo está empaquetado para CPU.
- Opciones de despliegue: LiteRT-LM (`litert-lm==0.20.1`, `ai-edge-litert==2.4.1`), con script `wemm_embed.py` para textos e imágenes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento en disco: 8,10 GB del archivo `.litertlm` más 0,48 GB del `.tflite` de visión; en la primera ejecución se generan cachés de 6,95 GB (texto) y 15,05 GB (imagen).
- Latencia y throughput: no disponibles; la model card indica que la velocidad "se sigue ajustando".
- Limitaciones de hardware: no se ha probado en teléfonos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks para este modelo, por lo que no es posible realizar una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B (esta conversión) | 9B | 2.048 tokens (original 32.768) | Apache 2.0 | `.litertlm` int8, `.tflite` | Solo texto e imagen; ejecución en CPU |
| WeMM-Embedding-Omni-9B original (Tencent) | 9B | 32.768 tokens | Apache 2.0 | PyTorch (bf16) | Texto, imagen, audio y vídeo; embeddings de 64 a 2.048 dimensiones |
| mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM | 9B | No disponible | No disponible | LiteRT-LM | Mismos pesos empaquetados en los grafos; usada como referencia de fidelidad |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (embeddings multimodales de 9B en formato LiteRT-LM).

## Limitaciones y advertencias

- Textos largos: cualquier texto de más de 2.041 tokens se rechaza con error (límite de 2.048 con los 7 tokens que añade el archivo). El modelo original admite 32.768 tokens por defecto.
- Imágenes grandes: el script redondea la imagen a una rejilla de celdas de 32 × 32 píxeles y la rechaza si requiere más de 1.015 celdas (aproximadamente 1 millón de píxeles). También rechaza imágenes con un lado más de 200 veces mayor que el otro.
- Una sola imagen por embedding: no se admite texto junto a la imagen en una misma llamada.
- Tokens de control: el script rechaza textos vacíos y textos que contengan `<|` o ``.
- Embeddings de dimensión fija: esta conversión siempre devuelve 4.096 números; el original permite dimensiones de 64 a 2.048.
- Sin audio ni vídeo: pese al nombre "Omni", esta conversión solo procesa texto e imagen fija.
- Consumo de disco elevado en primera ejecución: cachés de 6,95 GB (texto) y 15,05 GB (imagen).
- Sin probar en teléfonos ni en plataformas distintas de Linux x86-64 y macOS 27.0 en Apple M4 Max.
- Velocidad de inferencia aún en ajuste según el autor de la conversión.
- Riesgo de alucinación: no aplica directamente al tratarse de un modelo de embeddings, pero la calidad de la recuperación depende de la similitud coseno y de los umbrales elegidos.
- Sesgos: no se ha publicado información sobre sesgos del modelo base ni de la conversión.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Tencent por si impone requisitos adicionales no reflejados en la model card de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/WeMM-Embedding-Omni-9B
- Modelo base original: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Conversión de referencia con los mismos pesos: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM
- Dataset de ejemplo (Flickr8k, referencia en la model card): https://doi.org/10.1613/jair.3994
- Imagen de ejemplo de la model card original: https://huggingface.co/datasets/sentence-transformers/example-documents/blob/main/llama4_hgf.png
