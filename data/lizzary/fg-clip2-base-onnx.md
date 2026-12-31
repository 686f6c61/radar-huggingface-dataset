# lizzary/fg-clip2-base-ONNX

## Resumen

FG-CLIP 2 Base ONNX es una exportación independiente a formato ONNX del modelo qihoo360/fg-clip2-base, un modelo de visión-lenguaje de tipo CLIP orientado a recuperación imagen-texto y emparejamiento de grano fino. Lo publica el usuario lizzary y no procede del equipo autor del modelo original; se trata de una conversión de pesos para inferencia con ONNX Runtime, sin reentrenamiento. El modelo original lo desarrolla Qihoo 360 y se describe en el artículo arXiv 2510.10921 de Chunyu Xie y colaboradores.

La relevancia de esta ficha radica en que ofrece el modelo en un formato portable (ONNX, opset 20, IR 9) con todos los grafos y pesos en FP32, lo que permite ejecutarlo en CPU o en entornos donde no se dispone de PyTorch. La dimensión de embedding es de 768 y el modelo es bilingüe inglés-chino. El repositorio ocupa 1,6 GB e incluye seis grafos: conjunto, texto, visión, texto para cajas, visión densa y visión por regiones.

Al estar disponible bajo licencia Apache 2.0 y con pesos en FP32 sin cuantizar, resulta útil para prototipos de búsqueda multimodal, clasificación zero-shot y localización de regiones, aunque su tamaño y la ausencia de cuantizaciones publicadas limitan su despliegue en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje tipo CLIP (encoder de texto y encoder de visión con emparejamiento por similitud coseno); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | Texto: 64 tokens (cabecera corta) o 196 tokens (cabecera larga); imagen: entre 128 y 1024 parches de 16x16 |
| Tipos de cuantizacion | No disponible; la exportación es FP32 en todos los grafos |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 20, IR 9) con ficheros de datos externos `.onnx_data`; dimensión de embedding 768 |

## Arquitectura y entrenamiento

La información disponible describe una arquitectura de doble encoder (texto y visión) con emparejamiento mediante similitud coseno, coherente con la familia CLIP. El grafo conjunto aplica una calibración aprendida sobre la similitud coseno: `logits = cosine * exp(4.75) + (-16.75)`. El encoder de texto dispone de dos cabeceras, una corta (secuencias de 64 tokens) y otra larga (196 tokens), y el pooling se realiza sobre la última posición con relleno. El encoder de visión procesa parches de 16x16 píxeles RGB aplanados y admite presupuestos de parches de 128, 256, 576, 784 y 1024, con máscara de atención por parche y formas espaciales explícitas. Existe además un modo denso que devuelve características por parche y un modo por regiones que acepta cajas delimitadoras en coordenadas de la imagen original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo original. La model card de esta exportación indica que la conversión reempaqueta los pesos originales para inferencia, implementa redimensionado posicional dinámico y batching con operadores ONNX, y omite las instrucciones de carga automática de PyTorch. La validación numérica frente a la referencia en PyTorch 2.8.0 y Transformers 4.57.3 reporta una diferencia máxima absoluta de logits de 5,72205e-05 sobre entradas de muestra.

## Capacidades

- Recuperación imagen-texto bilingüe (inglés y chino) mediante embeddings normalizados de dimensión 768.
- Clasificación zero-shot de imágenes comparando la imagen con etiquetas textuales.
- Emparejamiento de grano fino entre descripciones y regiones de la imagen.
- Localización por regiones: el grafo `vision_model_region.onnx` acepta cajas delimitadoras y devuelve características por región en el orden de las cajas suministradas.
- Características densas por parche mediante `vision_model_dense.onnx`, útiles para tareas de segmentación o matching local.
- Dos cabeceras de texto (corta y larga) para captions breves o descripciones extensas.
- Presupuestos de parches configurables (128, 256, 576, 784, 1024) que permiten ajustar coste y resolución.
- Ejecución en ONNX Runtime (CPU verificada en la validación); no se documenta soporte de tool calling, agentes ni modo de razonamiento, ya que no son capacidades propias de un modelo CLIP.

## Casos de uso

- Búsqueda multimodal en catálogos: indexar las imágenes de un catálogo con `vision_model.onnx` y las consultas con `text_model.onnx`, y recuperar los resultados por similitud coseno. El soporte bilingüe permite consultas en inglés y chino sobre el mismo índice.
- Clasificación zero-shot de imágenes: definir una lista de etiquetas textuales y asignar a cada imagen la etiqueta con mayor logit. Adecuado cuando no hay datos etiquetados para entrenar un clasificador específico.
- Moderación o filtrado de contenido por descripción: comparar imágenes con descripciones textuales de políticas y marcar coincidencias por encima de un umbral de logit.
- Localización de objetos por región: usar `vision_model_region.onnx` con cajas candidatas y `text_model_box.onnx` para puntuar cada región frente a una descripción, por ejemplo para anotación asistida o verificación de detecciones.
- Análisis de documentos con imágenes: emparejar captions o pies de figura con sus imágenes en informes o artículos, aprovechando la cabecera de texto larga (196 tokens).
- Despliegue en entornos sin PyTorch: al estar en ONNX, el modelo puede integrarse en servicios con ONNX Runtime en CPU, útil en entornos con restricciones de dependencias o sin GPU.
- Prototipado de sistemas de recomendación visual: generar embeddings de imágenes y de descripciones de producto y calcular vecinos más cercanos para sugerencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta validaciones numéricas de conversión (diferencia máxima absoluta de logits de 5,72205e-05 frente a la referencia en PyTorch), no métricas de calidad como Recall@K, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,6 GB en FP32, por lo que el modelo completo requiere del orden de esa cifra de memoria en FP32; no se publican cuantizaciones que reduzcan el consumo.
- GPU recomendadas: no disponibles en la información proporcionada. La validación se realizó en CPU con ONNX Runtime 1.32.0.
- Cabe en GPU de consumo: no confirmado; el tamaño de 1,6 GB en FP32 sugiere que podría caber en GPUs con 4 GB o más de VRAM, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime (verificado en CPU). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FG-CLIP 2 Base ONNX (esta ficha) | No disponible | Texto 64/196 tokens; imagen 128-1024 parches | Apache 2.0 | Hugging Face, formato ONNX |
| qihoo360/fg-clip2-base | No disponible | No disponible | Apache 2.0 | Hugging Face, formato original |
| CLIP ViT-B/32 de OpenAI | No disponible en esta ficha | 77 tokens de texto | Licencia no verificada aquí | Hugging Face y otros |

No se dispone de datos suficientes en la información proporcionada para comparar rendimiento, parámetros o contexto con alternativas de forma rigurosa. La comparativa con CLIP ViT-B/32 se incluye solo como referencia de categoría y sus datos no están verificados en esta ficha.

## Limitaciones y advertencias

- Es una exportación de terceros (usuario lizzary), no una publicación oficial de Qihoo 360; la responsabilidad de la conversión y de su validación recae en el autor de la exportación.
- Solo se han validado comprobaciones numéricas sobre entradas de muestra; no hay evaluación de calidad en benchmarks públicos.
- Todos los pesos están en FP32 y no se ofrecen cuantizaciones, lo que limita el despliegue en hardware con poca memoria.
- Los grafos dependen de rutas relativas: es obligatorio conservar el directorio `onnx/` completo y los ficheros `.onnx_data`; mover o renombrar ficheros rompe la carga.
- El soporte de idiomas se limita a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de texto está acotada a 64 o 196 tokens según la cabecera elegida, lo que limita descripciones muy extensas.
- Los embeddings de los grafos individuales y de región no están normalizados; es necesario aplicar normalización L2 antes de calcular similitud coseno.
- Riesgo de sesgos y de alucinación no evaluado en la información disponible; al ser un modelo de emparejamiento, los errores se manifiestan como puntuaciones de similitud incorrectas más que como texto generado.
- La licencia Apache 2.0 permite uso comercial, pero los datasets y checkpoints originales conservan sus propios términos, que deben revisarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lizzary/fg-clip2-base-ONNX
- Modelo base: https://huggingface.co/qihoo360/fg-clip2-base
- Revisión del modelo base: https://huggingface.co/qihoo360/fg-clip2-base/tree/430fbc8a912c86fd4de601381b6245a0edab22f0
- Artículo FG-CLIP 2: https://arxiv.org/abs/2510.10921
