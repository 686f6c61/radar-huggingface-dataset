# MarBad/siglip2-so400m-patch16-512-eng-8192-coco-train

## Resumen

`siglip2-so400m-patch16-512-eng-8192-coco-train` es una variante del modelo de vision-lenguaje SigLIP 2 de Google, publicada por el usuario MarBad en Hugging Face. Se trata de un fine-tuning del checkpoint `google/siglip2-so400m-patch16-512` en el que se ha reducido el vocabulario del tokenizer de texto a 8.192 tokens, seleccionados por frecuencia sobre el split de entrenamiento de COCO. El resto de los pesos del modelo se mantiene idéntico al modelo base.

La motivación de esta variante es el "vocabulary trimming": al recortar el vocabulario a los tokens realmente frecuentes en el dominio objetivo (inglés, COCO), se reduce el tamaño de la matriz de embeddings de texto y, potencialmente, la latencia y el coste de memoria en inferencia para tareas de retrieval o clasificación imagen-texto en ese dominio concreto. El autor indica que los textos íntegramente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base.

El modelo conserva la arquitectura SigLIP 2 con encoder de visión de tipo SO400m y parches de 512x512, con aproximadamente 851 millones de parámetros totales según los pesos en safetensors. Es un modelo de relevancia acotada: útil para experimentos de compresión de vocabulario y para pipelines de retrieval en inglés sobre dominios similares a COCO, pero sin benchmarks publicados ni licencia declarada, lo que limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder de visión + encoder de texto tipo transformer) |
| Parametros totales | 851.080.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (vocabulario recortado sobre COCO; el resto no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/siglip2-so400m-patch16-512`, un checkpoint SigLIP 2 con encoder de visión de tamaño SO400m y resolución de parche de 512 píxeles. SigLIP 2 es la segunda generación de la familia SigLIP, que sustituye la pérdida contrastiva con softmax por una pérdida sigmoide por pares, lo que permite entrenar con lotes más grandes y sin necesidad de normalización global entre pares. El modelo base combina un encoder de imagen con un encoder de texto y se entrena de forma contrastiva imagen-texto.

La modificación introducida por MarBad consiste exclusivamente en el recorte del vocabulario del tokenizer de texto a 8.192 tokens, seleccionados por frecuencia sobre el split de entrenamiento de COCO ("tokens mines" en la model card, es decir, los más frecuentes). El resto de los pesos es idéntico al modelo base. El tokenizer pasa el texto a minúsculas, siguiendo el preprocesado original de SigLIP 2. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de COCO, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo contrastivo de este tipo).

## Capacidades

- Representaciones conjuntas imagen-texto para tareas de retrieval (búsqueda imagen-a-texto y texto-a-imagen).
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Similitud imagen-texto para filtrado, deduplicación y curación de datasets multimodales.
- Procesamiento de texto en inglés con tokenizer en minúsculas y vocabulario recortado a 8.192 tokens.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo generativo de instrucciones).
- Capacidades multilingües: no disponibles; el recorte de vocabulario se hizo sobre COCO en inglés.
- Capacidades especiales (modo thinking, visión, audio): visión sí (encoder de imagen); el resto no disponible.

## Casos de uso

- Búsqueda semántica de imágenes en inglés: indexar un catálogo de imágenes con embeddings del encoder visual y consultar con texto en inglés; el vocabulario recortado cubre el dominio COCO y reduce el coste del encoder de texto.
- Filtrado y curación de datasets multimodales: calcular similitud imagen-texto para descartar pares mal alineados antes del entrenamiento de modelos generativos.
- Clasificación zero-shot de imágenes en dominios próximos a COCO (escenas cotidianas, objetos comunes): construir clasificadores sin datos etiquetados usando prompts en inglés.
- Deduplicación semántica de imágenes: agrupar imágenes visualmente similares mediante embeddings del encoder de visión para limpiar repositorios.
- Prototipado de sistemas de retrieval en entornos con poca memoria: el vocabulario reducido disminuye el tamaño de la matriz de embeddings de texto, lo que facilita el despliegue en GPUs de gama media.
- Investigación sobre compresión de vocabularios: servir como punto de comparación frente al modelo base para medir la pérdida de calidad al recortar el vocabulario en tareas de retrieval en inglés.
- Moderación de contenido asistida por texto-imagen: puntuar la coherencia entre una imagen y su descripción en inglés para detectar desalineaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 851 millones de parámetros en fp16, aproximadamente 1,7 GB solo de pesos; en fp32, unos 3,4 GB. Añadir memoria para activaciones y el encoder de visión a resolución 512.
- GPU recomendadas: A100, H100 o L40S para lotes grandes; RTX 4090, RTX 3090 o RTX A6000 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en fp16 y lotes pequeños; el recorte de vocabulario reduce algo la memoria del encoder de texto.
- Opciones de despliegue: transformers (con `SiglipModel`), ONNX Runtime, TensorRT; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| siglip2-so400m-patch16-512-eng-8192-coco-train | 851 M | no disponible | no disponible | Hugging Face (MarBad) |
| google/siglip2-so400m-patch16-512 (base) | ~877 M (vocabulario completo) | no disponible | no disponible en la informacion | Hugging Face (Google) |
| SigLIP original (so400m-patch14-384) | ~877 M | no disponible | no disponible en la informacion | Hugging Face (Google) |
| CLIP ViT-L/14 | ~428 M | 77 tokens de texto | licencia MIT (según checkpoint) | Hugging Face (OpenAI) |

La comparación directa con el modelo base es la más relevante: misma arquitectura y mismos pesos salvo el recorte del vocabulario de texto, con lo que la diferencia esperada se concentra en los textos que contienen tokens fuera del vocabulario recortado.

## Limitaciones y advertencias

- El vocabulario recortado a 8.192 tokens puede no cubrir palabras poco frecuentes en COCO; los textos con tokens fuera del vocabulario se tokenizan de forma distinta y pueden producir embeddings diferentes a los del modelo base.
- El tokenizer pasa el texto a minúsculas, lo que puede degradar la discriminación de entidades con mayúsculas relevantes.
- El modelo está orientado a inglés y al dominio de COCO; su rendimiento en otros idiomas o dominios no está documentado.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; conviene consultar la licencia del modelo base de Google antes de cualquier despliegue.
- No hay benchmarks publicados ni métricas de calidad frente al modelo base, por lo que la pérdida de rendimiento por el recorte es desconocida.
- Riesgo de alucinación: al no ser un modelo generativo, el riesgo se traslada a falsos positivos en clasificación zero-shot y retrieval.
- Sesgos: heredados del dataset de entrenamiento del modelo base (COCO y datos web), no documentados en esta variante.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria; úsese con cautela en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-8192-coco-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Repositorio de SigLIP 2 (Google): no disponible en la informacion proporcionada
- Paper de SigLIP 2: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
