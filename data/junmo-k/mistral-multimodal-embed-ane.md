# junmo-k/mistral-multimodal-embed-ane

## Resumen

Mistral-Multimodal-Embed-1B para Apple Neural Engine es una conversión a Core ML del modelo de embeddings multimodales `mistralai/Mistral-Multimodal-Embed-1B`, publicada por el desarrollador junmo-k. El paquete permite ejecutar el modelo sobre el Apple Neural Engine (ANE) de los chips Apple silicon mediante la herramienta ANERun, sin necesidad de GPU dedicada ni de frameworks de inferencia convencionales. El modelo proyecta textos, imágenes y vídeos en un espacio vectorial común de 1.024 dimensiones normalizadas, lo que habilita búsqueda semántica y recuperación cross-modal directamente en un Mac.

La relevancia de esta conversión es práctica: permite desplegar un modelo de embeddings multimodales de 1B parámetros en hardware de consumo (un Mac mini M4 de 16 GB) con latencias de decenas de milisegundos para consultas cortas y alta fidelidad numérica respecto al modelo original en FP32 (similitud coseno mínima de 0,99991 en imágenes y 0,9999943 en texto). El contexto de texto alcanza los 131.072 tokens, aunque por defecto el instalador configura 2.048.

Se trata de un artefacto de despliegue, no de un modelo nuevo: hereda la arquitectura y los pesos del modelo base de Mistral, empaquetados en formato Core ML con tablas de embeddings en bfloat16 y pesos de normalización y proyección en float32. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion causal y pooling en el primer token de fin de secuencia (heredada del modelo base) |
| Parametros totales | 1B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (2.048 por defecto en el instalador) |
| Tipos de cuantizacion | Pesos de embeddings en bfloat16; normalizacion y proyeccion en float32; paquetes Core ML compilados en destino |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (paquetes fuente compilados por ANERun en el Mac de destino); tabla de embeddings bfloat16, pesos float32 |

## Arquitectura y entrenamiento

El modelo subyacente es `Mistral-Multimodal-Embed-1B`, un encoder multimodal de Mistral que comparte un espacio de embedding de 1.024 valores normalizados para texto, imagen y vídeo. El texto se procesa con atención causal y pooling en el primer token `</s>`, lo que permite secuencias de hasta 131.072 tokens. Las imágenes se redimensionan manteniendo la relación de aspecto con el lado mayor a 448 píxeles, y los vídeos se representan como un vector agregado de 16 fotogramas equiespaciados a 224 píxeles.

Esta publicación concreta no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La conversión a Core ML incluye el tokenizador, la tabla de embeddings en bfloat16, los pesos de normalización y proyección en float32 y fixtures de autotest para ambos paquetes. ANERun compila el modelo en el Mac de destino y verifica los ficheros contra un `manifest.json`. La innovación técnica destacable es la ejecución sobre el Apple Neural Engine con verificación de integridad y autotest integrados, no un cambio en la arquitectura del modelo.

## Capacidades

- Generación de embeddings de texto con pooling en el primer token de fin de secuencia y contexto de hasta 131.072 tokens.
- Embeddings de imagen con preservación de relación de aspecto (lado mayor a 448 px) y soporte de orientación EXIF.
- Embeddings de vídeo agregando 16 fotogramas equiespaciados a 224 px en un único vector.
- Espacio de embedding compartido entre modalidades (texto, imagen, vídeo), apto para recuperación cross-modal.
- Salida de 1.024 valores normalizados por entrada.
- Procesamiento por lotes: 32 textos de 300 tokens en una sola petición.
- No es un modelo generativo: no produce texto, código ni razonamiento; su tarea es `feature-extraction`.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica local en un Mac: indexar documentos de hasta 131.072 tokens y recuperar por similitud coseno sin salir del equipo, aprovechando la latencia de 0,60 s para 2.048 tokens.
- Búsqueda de imágenes por texto: generar embeddings de una fototeca y consultar con descripciones en lenguaje natural, con latencias de 40 a 218 ms por imagen incluyendo decodificación.
- Recuperación de vídeo por contenido: representar clips como un vector de 16 fotogramas y buscar coincidencias semánticas en 0,80–0,87 s por clip.
- Clasificación y deduplicación de contenido: usar los vectores normalizados para agrupar documentos o imágenes similares en pipelines de curación de datos.
- RAG en aplicaciones de escritorio: integrar el modelo como encoder de recuperación en apps macOS nativas que ya usan Core ML, evitando dependencias de servidores externos.
- Prototipado de sistemas multimodales en hardware de consumo: validar arquitecturas de recuperación cross-modal en un Mac mini M4 de 16 GB antes de escalar a infraestructura mayor.
- Filtrado de contenido y moderación: comparar embeddings de entradas contra vectores de referencia para detectar material similar a patrones conocidos.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad respecto al modelo original en FP32 y de latencia en un Mac mini M4 de 16 GB con macOS 27.

| Entrada | Similitud coseno a FP32 | Latencia en caliente |
|---|---:|---:|
| Texto, 7–2.048 tokens | 0,9999943 mínimo | 19 ms (consulta), 48 ms (256), 98 ms (512), 0,60 s (2.048) |
| 32 textos de 300 tokens en una petición | 0,9999914 mínimo | 2,6 s |
| Texto, 4.000–16.000 tokens | 0,9999967 mínimo | 2,1–2,4 s (4.000), 4,6–4,9 s (8.000), 13,3–13,7 s (16.000) |
| Texto, 32.768 y 131.072 tokens | 0,9999990 y 0,9999993 | 44,5 s y 558 s |
| 20 imágenes, 64–1.024 parches | 0,99991 mínimo, 0,999989 mediana | 40–218 ms incluyendo decodificación |
| 7 vídeos, 16 fotogramas | 0,9973 mínimo extremo a extremo, 0,99993 en fotogramas idénticos | 0,80–0,87 s incluyendo decodificación |

Las imágenes de un solo color están mal condicionadas en el modelo (coseno 0,987 y 0,999 en dos de ellas; el original en bfloat16 da 0,941 y 0,989). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Apple silicon con Neural Engine; probado en un Mac mini M4 de 16 GB.
- VRAM: no aplica; el modelo se ejecuta sobre memoria unificada y el ANE. El instalador descarga aproximadamente 2,4 GB y el repositorio ocupa 2,5 GB.
- Sistema operativo: los paquetes apuntan a macOS 15; las mediciones se tomaron en macOS 27.
- Instalación: 335 s en el Mac de prueba, incluyendo descarga, compilación en destino y autotests.
- Despliegue: exclusivamente mediante ANERun 0.3.5 o posterior (`anerun models install --model mistral-multimodal-embed`).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato Core ML específico.
- Latencia y throughput: ver tabla de benchmarks; consultas cortas en decenas de milisegundos y lotes de 32 textos de 300 tokens en 2,6 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar ni de información sobre modelos comparables en la documentación proporcionada. La comparación más directa es con el propio modelo base:

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| junmo-k/mistral-multimodal-embed-ane | 1B | 131.072 tokens | Core ML | Apache 2.0 | Apple silicon (ANE) |
| mistralai/Mistral-Multimodal-Embed-1B | 1B | 131.072 tokens | safetensors (original) | Apache 2.0 | GPU/CPU genéricos |

Otros modelos de embeddings multimodales de tamaño similar: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto.
- Las imágenes de un solo color están mal condicionadas y producen similitudes degradadas (0,987 frente a 0,999 en casos normales).
- El contexto completo de 131.072 tokens requiere pasar `--max-tokens 131072` en instalación y ejecución; por defecto se limita a 2.048.
- La latencia crece de forma marcada con la longitud: 558 s para 131.072 tokens en el hardware de prueba.
- Dependencia exclusiva de ANERun y de macOS 15 o superior; no hay ruta de despliegue en Linux, Windows ni GPU NVIDIA.
- Los idiomas soportados no están documentados; no se puede garantizar cobertura multilingüe.
- No se documentan sesgos conocidos ni tasas de alucinación del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el aviso de conversión (NOTICE) por posibles condiciones adicionales del modelo base.
- El repositorio tiene 52 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junmo-k/mistral-multimodal-embed-ane
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Revisión del modelo base usada en la conversión: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/tree/4d0e936674cff0439f1727058fcf98fc15066090
- ANERun: https://github.com/junmo-kim/ANERun
- Licencia: https://huggingface.co/junmo-k/mistral-multimodal-embed-ane/blob/main/LICENSE
- Aviso de conversión: https://huggingface.co/junmo-k/mistral-multimodal-embed-ane/blob/main/NOTICE
