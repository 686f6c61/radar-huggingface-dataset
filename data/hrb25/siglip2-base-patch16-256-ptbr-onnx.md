# HRB25/siglip2-base-patch16-256-ptbr-onnx

## Resumen

SigLIP 2 Base 256 (ONNX para celular, PT-BR) es una conversión a formato ONNX del modelo `google/siglip2-base-patch16-256`, publicada por el usuario HRB25. No se trata de un modelo entrenado desde cero ni de un ajuste fino: los pesos son los originales de Google y lo que cambia es el empaquetado (grafos ONNX separados para imagen y texto), la normalización L2 de los embeddings dentro del grafo y la incorporación de variantes cuantizadas. El objetivo es permitir búsqueda y clasificación imagen-texto en dispositivos móviles con un consumo de memoria reducido.

El modelo resuelve tareas de recuperación multimodal (image-text retrieval) y clasificación zero-shot de imágenes, con soporte específico para portugués de Brasil. Los dos grafos producen vectores de 768 dimensiones ya normalizados, de modo que la similitud entre una imagen y un texto se calcula con un simple producto escalar. La ventana de texto es de 64 tokens y la imagen se procesa a 256x256 con un ViT-B/16 (256 tokens de imagen).

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en móvil para búsqueda semántica de imágenes en portugués, con cuantizaciones que preservan la calidad (q8 mantiene R@1 de 74,5% en texto-a-imagen) y con licencia Apache 2.0, lo que facilita su uso comercial. El repositorio ocupa 3,2 GB e incluye varias variantes de precisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (vision tower) + text encoder transformer con vocabulario Gemma de 256.000 tokens; modelo dual-encoder tipo CLIP/SigLIP |
| Parametros totales | no disponible (el desglose por grafo: vision_model fp32 372 MB, text_model fp32 1,13 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto; imagen 256x256 con 256 tokens de imagen |
| Tipos de cuantizacion | fp32, fp16, q8 (int8 por línea en embeddings), q4f16 (usa `com.microsoft.MatMulNBits`) |
| Idiomas soportados | multilingüe, con evaluación específica en portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 14; q8 y q4f16 usan también `com.microsoft.MatMulNBits`) |

## Arquitectura y entrenamiento

El modelo es un dual-encoder multimodal: un vision transformer ViT-B/16 que procesa imágenes de 256x256 píxeles y un encoder de texto que comparte un espacio de embedding de 768 dimensiones. Ambos grafos devuelven directamente `image_embeds` y `text_embeds` normalizados en L2 en float32, lo que simplifica la búsqueda a un producto escalar. La conversión a ONNX parte de `onnx-community/siglip2-base-patch16-256-ONNX`, verificada contra la implementación en PyTorch.

No hubo entrenamiento ni ajuste fino por parte del autor de esta conversión: los pesos son los de Google. Las modificaciones técnicas se limitan al formato (ONNX), a la normalización dentro del grafo (se eliminó la salida `last_hidden_state` y se normalizan los embeddings) y al tokenizador, que aplica la normalización de texto requerida (minúsculas, sin puntuación), inserta el token `<eos>` y rellena hasta 64 tokens. Se descartó la cuantización int8 dinámica de la conversión comunitaria porque degrada los vectores (coseno 0,79 y R@1 de 27,9%), y se ofrecen variantes q8 y q4f16 que preservan la calidad.

## Capacidades

- Recuperación imagen-texto bidireccional (texto a imagen e imagen a texto) mediante similitud de coseno sobre embeddings normalizados.
- Clasificación zero-shot de imágenes usando etiquetas de texto como prompts.
- Embeddings multimodales de 768 dimensiones compartidos entre imagen y texto.
- Soporte multilingüe con evaluación específica en portugués de Brasil.
- Procesamiento de imágenes a 256x256 con 256 tokens de imagen.
- Texto limitado a 64 tokens por consulta.
- Ejecución en dispositivos móviles mediante onnxruntime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda de imágenes por texto en portugués: el usuario escribe una consulta en pt-BR y el sistema compara el embedding de texto con los embeddings de imagen precalculados; la ventana de 64 tokens es suficiente para consultas cortas y la normalización L2 permite usar producto escalar en un índice vectorial.
- Etiquetado automático de imágenes: se generan embeddings de un conjunto de etiquetas y se clasifica cada imagen por similitud; la variante q8 (103 MB para visión) cabe en móvil y mantiene R@1 de 74,5% en texto-a-imagen.
- Moderación de contenido visual: se comparan imágenes contra descripciones textuales de contenido no permitido usando clasificación zero-shot, con la ventaja de que el modelo es multilingüe y no requiere entrenamiento adicional.
- Organización de galerías fotográficas en aplicaciones móviles: se indexan las fotos localmente con el grafo de visión cuantizado (q8, 103 MB) y se permite búsqueda por descripción en portugués sin conexión.
- Recuperación de productos en comercio electrónico: se indexan imágenes de catálogo y se permite búsqueda por texto en pt-BR; el modelo base es multilingüe y la licencia Apache 2.0 permite uso comercial.
- Accesibilidad: descripción de imágenes mediante recuperación de textos candidatos y selección del más similar, útil en aplicaciones de asistencia visual en dispositivos de gama media.
- Filtrado y deduplicación de datasets multimodales: se calculan embeddings de imagen y texto para detectar pares mal alineados o imágenes duplicadas en corpus en portugués.

## Benchmarks y rendimiento

Resultados de recuperación en Flickr30k PT-BR (1.000 imágenes y 5.000 leyendas en portugués, conjunto de test completo). t2i es texto a imagen; i2t es imagen a texto (cada imagen tiene 5 leyendas correctas y R@K cuenta el acierto si al menos una está en el top-K). MRR es la media de 1/posición del primer acierto.

| Imagen + texto | t2i R@1 | t2i R@5 | t2i R@10 | t2i MRR | i2t R@1 | i2t R@5 | i2t R@10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| fp32 + fp32 | 74,7 | 93,3 | 96,5 | 82,8 | 90,2 | 98,5 | 99,5 |
| fp16 + fp16 | 74,7 | 93,2 | 96,5 | 82,7 | 90,2 | 98,4 | 99,5 |
| q8 + q8 | 74,5 | 93,4 | 96,4 | 82,6 | 90,3 | 98,7 | 99,6 |
| fp16 + q8 | 74,7 | 93,3 | 96,5 | 82,8 | 90,2 | 98,7 | 99,4 |
| q4f16 + q4f16 | 72,0 | 92,1 | 95,4 | 80,7 | 88,7 | 98,9 | 99,8 |
| int8 dinámico de la comunidad (no incluido) | 27,9 | 50,6 | 60,9 | 38,8 | 41,1 | 65,7 | 74,6 |

Coseno contra PyTorch en float32 (1.000 imágenes y 5.000 leyendas del conjunto de test):

| Variante | Tamaño | Coseno medio / mínimo | Latencia 4 hilos | Latencia 1 hilo |
|---|---:|---:|---:|---:|
| vision_model fp32 | 372 MB | 1,0000 / 1,0000 | 92 ms | 282 ms |
| vision_model fp16 | 186 MB | 1,0000 / 1,0000 | 80 ms | 282 ms |
| vision_model q8 | 103 MB | 0,9995 / 0,9975 | 80 ms | 313 ms |
| vision_model q4f16 | 55 MB | 0,9671 / 0,8992 | 80 ms | 273 ms |
| text_model fp32 | 1,13 GB | 1,0000 / 1,0000 | 25 ms | 78 ms |
| text_model fp16 | 565 MB | 1,0000 / 1,0000 | 28 ms | 84 ms |
| text_model q8 | 291 MB | 0,9993 / 0,9930 | 23 ms | 71 ms |
| text_model q4f16 | 443 MB | 0,9924 / 0,9694 | 25 ms | 73 ms |

Las latencias se midieron en una CPU x86 con onnxruntime 1.32 (4 hilos y 1 hilo); la máquina era un servidor compartido, por lo que los tiempos tienen ruido. No se realizaron mediciones en un teléfono móvil.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser ONNX y ejecutarse en CPU o móvil, no requiere VRAM de GPU; en memoria RAM, la variante q8 suma aproximadamente 394 MB (103 MB visión + 291 MB texto), y la fp32 unos 1,5 GB.
- GPU recomendadas: no es necesario GPU; puede ejecutarse en CPU x86 con onnxruntime. En GPU, las variantes fp16 y q8 son las más adecuadas.
- Cabe en GPU consumer: sí, cualquier GPU consumer moderna puede ejecutarlo, aunque el diseño está orientado a CPU y móvil.
- Opciones de despliegue: onnxruntime (principal), con soporte de ejecución en Android/iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: por imagen, 80 ms con 4 hilos en q8; por consulta de texto, 23 ms con 4 hilos en q8. En un solo hilo, 313 ms por imagen y 71 ms por texto en q8. No hay mediciones en móvil.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | R@1 t2i (PT-BR) | Licencia | Formato |
|---|---|---|---|---|---|
| SigLIP 2 Base 256 PT-BR ONNX (este) | no disponible (ViT-B/16 + text encoder) | 64 tokens texto; 256x256 imagen | 74,5 (q8) | Apache 2.0 | ONNX |
| google/siglip2-base-patch16-256 | mismo modelo base | 64 tokens texto; 256x256 imagen | no disponible en la información | Apache 2.0 | safetensors / PyTorch |
| onnx-community/siglip2-base-patch16-256-ONNX | mismo modelo base | 64 tokens texto; 256x256 imagen | no disponible (su int8 dinámico da 27,9) | Apache 2.0 | ONNX |
| EmbeddingGemma 2 (mencionado por el autor) | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor afirma que la variante de imagen es 12 veces más rápida que EmbeddingGemma 2, pero no se aportan cifras detalladas de ese modelo en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo embeddings; no sirve para chat, razonamiento ni generación de código.
- Ventana de texto muy corta (64 tokens), lo que limita consultas largas o descripciones detalladas.
- Resolución de imagen fija a 256x256, lo que puede perder detalle en imágenes de alta resolución.
- La cuantización q4f16 degrada la calidad (coseno mínimo 0,8992 en visión y R@1 t2i de 72,0 frente a 74,7 en fp32); no se recomienda para producción si la precisión es crítica.
- La cuantización int8 dinámica de la conversión comunitaria destruye los vectores (R@1 de 27,9%) y no se incluye; no debe usarse.
- No se han realizado mediciones en dispositivos móviles reales; las latencias son de CPU x86 y pueden no reflejar el rendimiento en un teléfono.
- El modelo es multilingüe, pero la evaluación se centra en portugués de Brasil; el rendimiento en otras lenguas no está documentado en la información disponible.
- Riesgo de sesgos inherentes al dataset de entrenamiento original de Google, no evaluados en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datos de evaluación (Flickr30k PT-BR) para usos concretos.
- El repositorio tiene pocas descargas (22) y ningún like, por lo que no hay validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HRB25/siglip2-base-patch16-256-ptbr-onnx
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-256
- Conversión de partida: https://huggingface.co/onnx-community/siglip2-base-patch16-256-ONNX
- Dataset de evaluación: https://huggingface.co/datasets/laicsiifes/flickr30k-pt-br-human-generated
- Paper de referencia (arxiv:2502.14786): https://arxiv.org/abs/2502.14786
- Repositorio similar del mismo autor: https://huggingface.co/HRB25/embeddinggemma-2-sem-audio-onnx
