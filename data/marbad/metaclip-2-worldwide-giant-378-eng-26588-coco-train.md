# MarBad/metaclip-2-worldwide-giant-378-eng-26588-coco-train

## Resumen

MetaCLIP 2 Worldwide Giant 378 (variante con vocabulario recortado por MarBad) es un modelo de visión-lenguaje de tipo CLIP derivado de `facebook/metaclip-2-worldwide-giant-378`, desarrollado originalmente por Meta AI. Esta versión concreta no modifica la arquitectura ni los pesos visuales ni de texto: únicamente reduce el vocabulario del tokenizador de texto a los 26.588 tokens considerados relevantes sobre el conjunto COCO-train, manteniendo el resto del modelo idéntico al original. El objetivo es reducir el tamaño del embedding de tokens y acelerar ligeramente la inferencia en tareas de recuperación imagen-texto cuando el corpus objetivo está dominado por vocabulario tipo COCO.

El modelo resuelve tareas de alineamiento imagen-texto: clasificación zero-shot, recuperación cross-modal (image-to-text y text-to-image), y sirve como encoder visual o textual en pipelines multimodales. La relevancia de esta variante es práctica: al recortar el vocabulario se reduce el número de filas de la matriz de embeddings de texto, lo que disminuye el peso del checkpoint y puede mejorar la latencia en despliegues donde el vocabulario completo no aporta cobertura adicional. El precio es que los textos fuera del vocabulario recortado ya no producen los mismos vectores que el modelo base.

El checkpoint ocupa 10 GB en safetensors y contiene 2.511.144.576 parámetros totales (dato real del repo). La model card está redactada en francés y no documenta licencia, idiomas ni pipeline; esta ficha marca esos campos como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP (encoder visual + encoder de texto transformer), base MetaCLIP 2 Worldwide Giant 378 |
| Parametros totales | 2.511.144.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el encoder de texto CLIP opera con truncamiento fijo, habitualmente 77 tokens; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (la variante recorta vocabulario sobre coco-train en inglés; el modelo base es "worldwide", pero no se detalla cobertura) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MetaCLIP 2 Worldwide Giant 378: un par de encoders (visual y textual) entrenados con objetivo contrastivo para alinear representaciones imagen-texto. El sufijo "378" hace referencia a la resolución de entrada del encoder visual (378 píxeles), y "giant" al escalado del backbone. Esta variante concreta no reentrena el modelo: parte de los pesos de `facebook/metaclip-2-worldwide-giant-378` y aplica un recorte de vocabulario del tokenizador de texto, conservando 26.588 tokens seleccionados sobre coco-train (criterio de minería de tokens no detallado en la model card).

La innovación de esta ficha es exclusivamente de empaquetado: los textos íntegramente cubiertos por el vocabulario recortado generan exactamente los mismos vectores que el modelo base, según declara el autor. No se documentan datos de entrenamiento adicionales, número de tokens vistos, ni etapas de RLHF/DPO, porque no se ha reentrenado nada. Tampoco se especifican detalles del proceso de recorte (criterio exacto de selección, tratamiento de tokens especiales, remapeo de índices).

## Capacidades

- Clasificación zero-shot de imágenes mediante prompts de texto.
- Recuperación cross-modal: búsqueda imagen-a-texto y texto-a-imagen en espacios vectoriales alineados.
- Generación de embeddings visuales y textuales para sistemas de búsqueda semántica y filtrado.
- Extracción de características visuales para modelos posteriores (VLM, clasificadores lineales, detección).
- Alineamiento imagen-texto con calidad del modelo base para textos dentro del vocabulario recortado.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso: es un modelo contrastivo, no un LLM.
- Capacidades multilingües: no confirmadas en la información proporcionada.
- No dispone de modo thinking, visión generativa, audio ni agentes.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar imágenes con embeddings del encoder visual y consultar con texto; el recorte de vocabulario encaja si el catálogo usa vocabulario tipo COCO (objetos, escenas, acciones comunes).
- Moderación de contenido asistida por texto: puntuar la similitud entre una imagen y una lista de descripciones de políticas mediante clasificación zero-shot.
- Etiquetado automático de datasets de imagen: generar etiquetas candidatas comparando cada imagen contra un vocabulario cerrado de conceptos, aprovechando que los textos cubiertos producen los mismos vectores que el modelo base.
- Filtrado de datasets multimodales: descartar pares imagen-texto con baja similitud coseno antes de entrenar otros modelos, con menor coste de almacenamiento de embeddings de texto tras el recorte.
- Recuperación en sistemas de documentación técnica con imágenes: indexar capturas y diagramas y recuperarlos por consulta textual, siempre que el vocabulario de consulta esté dentro del conjunto conservado.
- Baseline de investigación en visión-lenguaje: usar el checkpoint como referencia reproducible de MetaCLIP 2 con un tokenizador más pequeño, útil para experimentos de eficiencia de vocabulario.
- Preprocesado para pipelines de generación aumentada por recuperación multimodal: obtener embeddings de imagen para un índice vectorial y recuperar contexto visual en un RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación, zero-shot ni comparaciones numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 10 GB solo para pesos, más activaciones; en fp16/bf16, unos 5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX A6000 para lotes grandes y fp16; RTX 4090 (24 GB) suficiente para inferencia en fp16 con lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16; en GPUs de 8-12 GB requeriría cuantización, que no está documentada en el repo.
- Opciones de despliegue: al ser un CLIP estándar en safetensors, es compatible con `transformers`, `open_clip` (si la implementación de MetaCLIP 2 está disponible), ONNX Runtime y servidores de embeddings propios; no se documenta soporte en vLLM, llama.cpp ni Ollama (no aplicables a un modelo contrastivo).
- Latencia y throughput: no disponibles; el recorte de vocabulario reduce el tamaño de la matriz de embeddings de texto, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/metaclip-2-worldwide-giant-378-eng-26588-coco-train | 2.511 M | no disponible | no disponible | Hugging Face, safetensors |
| facebook/metaclip-2-worldwide-giant-378 (base) | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens | MIT (pesos) | Hugging Face, open_clip |
| SigLIP 2 So400m | ~877 M | 64 tokens (típico) | Apache 2.0 / Gemma según variante | Hugging Face |

La comparativa numérica de rendimiento no está disponible: no se han publicado métricas para esta variante ni para el modelo base en la información proporcionada. La diferencia principal frente al modelo base es el tamaño del vocabulario de texto (26.588 tokens), no la arquitectura.

## Limitaciones y advertencias

- El recorte de vocabulario implica que los textos con tokens fuera del conjunto conservado no producen los mismos vectores que el modelo base; el comportamiento en esos casos no está documentado.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido; hay que verificar la licencia del modelo base de Meta antes de desplegar.
- Riesgo de sesgos heredados del corpus de entrenamiento de MetaCLIP 2 (sesgos de género, etnia, geografía y cultura), no evaluados en esta variante.
- El modelo es contrastivo: no genera texto ni razona; usarlo para tareas generativas produciría resultados inválidos.
- No se documentan idiomas soportados; el recorte se hizo sobre coco-train en inglés, por lo que el rendimiento en otros idiomas es incierto.
- No hay benchmarks publicados que validen que el recorte no degrada la recuperación en dominios distintos de COCO.
- El repo tiene 0 descargas y 0 likes, sin validación comunitaria; tratar como checkpoint experimental.
- No se documenta el proceso de recorte (criterio de selección de tokens, tratamiento de tokens especiales), lo que dificulta reproducir la variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MarBad/metaclip-2-worldwide-giant-378-eng-26588-coco-train
- Modelo base: https://huggingface.co/facebook/metaclip-2-worldwide-giant-378
