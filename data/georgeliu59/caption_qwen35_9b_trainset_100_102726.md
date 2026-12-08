# georgeliu59/caption_qwen35_9b_trainset_100_102726

## Resumen

caption_qwen35_9b_trainset_100_102726 es un ajuste fino (fine-tuning) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario georgeliu59 en Hugging Face. El modelo está especializado en la generación de subtítulos (captions) de vídeo, con un enfoque particular en describir sujeto, escena, movimiento, relaciones espaciales y cámara de cada clip. Se entrenó mediante la librería LLaMA-Factory sobre un conjunto de 4.081 clips revisados, que generaron 20.405 ejemplos de caption, durante cinco épocas completas.

El modelo parte de la arquitectura de Qwen3.5-9B (aproximadamente 9.400 millones de parámetros), mantiene la torre de visión y el proyector multimodal congelados y actualiza únicamente el modelo de lenguaje. Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino multimodal orientado a una tarea concreta (captioning de vídeo) sobre un modelo base reciente, con detalles de entrenamiento documentados (batch efectivo, tasa de aprendizaje, resolución de frames y presupuesto de tokens).

Se trata de un artefacto de investigación con un número muy reducido de descargas (20) y sin métricas de evaluación sobre datos retenidos, por lo que debe considerarse un experimento de ajuste fino más que un modelo listo para producción. La licencia no está declarada en el repositorio, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de visión + proyector + modelo de lenguaje), basado en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó 8.192 tokens totales por ejemplo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 94,1 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura multimodal de Qwen3.5-9B: una torre de visión, un proyector multimodal que alinea las representaciones visuales con el espacio del modelo de lenguaje y un transformer de lenguaje de unos 9.400 millones de parámetros. El ajuste fino congela la torre de visión y el proyector, y actualiza únicamente los pesos del modelo de lenguaje, lo que reduce el coste de entrenamiento y preserva las capacidades de percepción visual del modelo original.

El entrenamiento se realizó con LLaMA-Factory durante cinco épocas completas sobre 4.081 clips revisados y 20.405 ejemplos de caption (cada clip incluye captions revisados de sujeto, escena, movimiento, relaciones espaciales y cámara). No hubo partición de validación independiente: el split de validación anterior (816 clips / 4.080 ejemplos) se incorporó al entrenamiento. Los hiperparámetros documentados son: batch efectivo nominal de 320 en 16 GPU, micro-batch de 2 con 10 pasos de acumulación, tasa de aprendizaje 3e-5 con schedule coseno y 5% de warmup, precisión BF16, 8 FPS, hasta 128 frames por clip, 65.536 píxeles por frame y 8.192 tokens totales. El entrenamiento terminó en el paso de optimizador 320 (época 5,0000). Los checkpoints contienen solo los pesos del modelo; no se conserva el estado del optimizador, del scheduler ni del RNG, por lo que no es posible reanudar una ejecución interrumpida de forma exacta. No se documentan fases de RLHF o DPO.

## Capacidades

- Generación de subtítulos de vídeo: describir sujeto, escena, movimiento, relaciones espaciales y cámara de un clip.
- Procesamiento de entrada image-text-to-text (vídeo muestreado a 8 FPS, hasta 128 frames).
- Generación de texto conversacional heredada del modelo base Qwen3.5-9B.
- Comprensión de imágenes y vídeo a través de la torre de visión congelada del modelo base.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidad especial de captioning detallado con captions revisados y cadenas objetivo exactas preservadas durante el entrenamiento.

## Casos de uso

- Indexación y búsqueda de archivos de vídeo: el modelo puede generar descripciones estructuradas (sujeto, escena, movimiento, cámara) que alimenten un índice de búsqueda semántica sobre una videoteca, aprovechando la granularidad de los captions de entrenamiento.
- Accesibilidad audiovisual: generación de subtítulos descriptivos para personas con discapacidad visual, con información de escena, movimiento y encuadre que va más allá de una simple transcripción.
- Etiquetado automático de datasets de vídeo: uso del modelo para preanotar clips que luego se revisan manualmente, reduciendo el coste de construcción de corpus de visión.
- Moderación y análisis de contenido: descripción automática de escenas y movimientos para clasificar o auditar grandes volúmenes de vídeo.
- Gestión de archivos multimedia: generación de metadatos descriptivos para DAM (digital asset management) y sistemas de archivo, con campos diferenciados de escena y cámara.
- Investigación en captioning de vídeo: servir como punto de partida para experimentos de ajuste fino multimodal, dado que el repositorio documenta hiperparámetros y composición del dataset de forma detallada.
- Análisis de producción audiovisual: descripción de encuadre y movimiento de cámara para tareas de postproducción o control de calidad de material rodado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la muestra de generación de 100 ejemplos es un diagnóstico sobre datos de entrenamiento, no una evaluación sobre datos retenidos, y que las puntuaciones de solapamiento con las referencias son diagnósticos, no medidas de grounding visual ni de precisión factual.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9.400 millones de parámetros a 2 bytes), más activaciones y caché KV; en la práctica se recomienda al menos 24 GB para secuencias cortas.
- Cuantización: no se publican pesos cuantizados; en caso de generarlos, en 8 bits los pesos ocuparían unos 9,4 GB y en 4 bits unos 4,7 GB, más el coste de la torre de visión y el proyector.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda; RTX 4090 (24 GB) puede ser suficiente en BF16 con secuencias moderadas, y GPUs de 16 GB requerirían cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con cuidado del presupuesto de tokens; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantización.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con la API de endpoints (tag endpoints_compatible); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste por clip crece con el número de frames (hasta 128) y el presupuesto de 8.192 tokens usado en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caption_qwen35_9b_trainset_100_102726 | 9,41 B | no disponible | Captioning de vídeo (fine-tune) | no disponible | Hugging Face, 20 descargas |
| Qwen/Qwen3.5-9B (base) | ~9,4 B | no disponible | Multimodal general image-text-to-text | según modelo base (no verificada aquí) | Hugging Face |
| Alternativas de captioning de vídeo de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este fine-tune con el modelo base ni con alternativas de la misma categoría.

## Limitaciones y advertencias

- No existe partición de validación independiente: el split de validación anterior se incorporó al entrenamiento, por lo que no hay evidencia de generalización a clips no vistos.
- Las métricas de solapamiento de captions son diagnósticos sobre datos de entrenamiento y no miden grounding visual ni precisión factual.
- Licencia no declarada: no se puede asumir permiso para uso comercial; conviene contactar con el autor o con el titular de la licencia del modelo base.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en descripciones de movimiento y relaciones espaciales.
- Sesgos no documentados: no se publica información sobre composición demográfica o geográfica del dataset de clips.
- Solo se actualizó el modelo de lenguaje; la torre de visión congelada limita la adaptación a dominios visuales muy distintos del dataset de entrenamiento.
- No se conserva el estado de optimizador, scheduler ni RNG: los checkpoints no permiten reanudar el entrenamiento de forma exacta.
- El tamaño del repositorio (94,1 GB) sugiere que se incluyen múltiples checkpoints; conviene verificar qué archivos descargar antes de consumir ancho de banda.
- Número de descargas muy bajo (20) y ausencia de likes: no hay validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/georgeliu59/caption_qwen35_9b_trainset_100_102726
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- LLaMA-Factory (herramienta de entrenamiento citada): https://github.com/hiyouga/LLaMA-Factory
- Documentación de transformers: https://huggingface.co/docs/transformers
