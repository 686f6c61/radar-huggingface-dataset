# cyttic/exp42-crnn-p3augft-aug-k12p-seed44

## Resumen

`cyttic/exp42-crnn-p3augft-aug-k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) de escritura manuscrita basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el autor `cyttic` en Hugging Face. No es un modelo de lenguaje: es un lector de líneas de texto manuscrito entrenado específicamente sobre el corpus Pinkas, un conjunto de manuscritos históricos hebreos del siglo XVIII procedentes de la colección del proyecto Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019).

El modelo parte de un ajuste fino sobre el checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` y se entrena con 326 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas, con aumento de datos activado durante el entrenamiento. El resultado es una variante de experimentación (run `crnn_p3augft_aug_k12_s44`, semilla 44) cuyo objetivo es la transcripción automática de líneas manuscritas en hebreo histórico, un problema de interés para proyectos de humanidades digitales y preservación documental.

Con 5.329.926 parámetros totales, el modelo es extremadamente ligero y está pensado para inferencia en entornos con recursos limitados. Su relevancia actual radica en la escasez de modelos públicos especializados en OCR de manuscritos hebreos históricos y en la dificultad intrínseca de esta tarea, donde los sistemas genéricos de OCR fallan por la variabilidad caligráfica, el deterioro del soporte y la ausencia de separación clara entre caracteres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, sin ventana de contexto de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | hebreo manuscrito histórico (corpus Pinkas); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR de líneas: un extractor convolucional que procesa la imagen de la línea de texto, seguido de una capa recurrente que modela la secuencia temporal de características y una cabeza de salida con pérdida CTC para alinear la secuencia de caracteres sin segmentación explícita. El modelo se inicializa desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` y se ajusta con 326 líneas reales del corpus Pinkas distribuidas en 12 páginas adaptadas, usando la semilla 44.

El entrenamiento incorpora aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`, lo que es crítico dado el reducido volumen del conjunto de ajuste fino. Los datos proceden del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se documentan en la información disponible detalles sobre número de épocas, composición exacta del dataset de preentrenamiento, ni uso de técnicas de optimización adicionales más allá del ajuste fino supervisado con CTC.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imágenes, específicamente sobre escritura hebrea histórica del corpus Pinkas.
- Transcripción a nivel de carácter y de palabra mediante decodificación CTC (la evaluación reportada usa decodificación greedy).
- Robustez parcial frente a variaciones de contraste, gracias al preprocesamiento con estiramiento de contraste empleado en la evaluación.
- Aumento de datos integrado en el pipeline de entrenamiento, que mejora la generalización con pocos datos reales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de OCR.
- No dispone de modo de razonamiento (thinking), visión general, audio ni capacidades multilingües más allá del hebreo del corpus.
- No se documentan capacidades de detección de layout ni de segmentación de páginas; trabaja sobre líneas ya recortadas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas de documentos del corpus Pinkas, lo que permite a archivos y bibliotecas generar texto buscable a partir de imágenes de manuscritos del siglo XVIII sin transcripción manual.
- Investigación en humanidades digitales: investigadores pueden procesar lotes de páginas y obtener transcripciones preliminares para análisis lingüístico, histórico o paleográfico, revisando después manualmente los errores señalados por las métricas CER/WER.
- Preservación documental en archivos con recursos limitados: con solo 5,3 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace viable para instituciones sin infraestructura de cómputo dedicada.
- Generación de corpus anotados para entrenamiento: las predicciones del modelo pueden servir como etiquetas débiles o preanotaciones para acelerar el etiquetado humano de nuevas páginas del corpus.
- Evaluación comparativa de pipelines de OCR histórico: al ser un checkpoint de experimentación con métricas publicadas (CER 0,1086; WER 0,3675 en dev), sirve como línea base reproducible para comparar mejoras en aumento de datos o arquitecturas.
- Integración en flujos de catalogación: combinado con un detector de líneas previo, el modelo puede alimentar sistemas de indexación de colecciones manuscritas, priorizando la revisión humana en las líneas con mayor incertidumbre.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (character error rate) | 0,1086 |
| WER (word error rate) | 0,3675 |
| Conjunto de evaluación | 3 páginas de desarrollo, 108 líneas |
| Decodificación | greedy |
| Preprocesamiento | estiramiento de contraste |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (5,3 millones de parámetros, aproximadamente 21 MB en fp32); con cuantización a 8 bits rondaría los 5-6 MB, aunque no se documentan variantes cuantizadas.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en tarjetas de consumo como GTX 1650, RTX 3060 o superiores, e incluso en CPU para lotes pequeños.
- Cabe en cualquier GPU de consumo actual y en la mayoría de sistemas embebidos con al menos unos cientos de MB de memoria libre.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo CRNN de OCR); el despliegue requeriría cargar los pesos safetensors con PyTorch y el código de inferencia del autor, que no se incluye en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los sistemas de OCR histórico para hebreo manuscrito publicados abiertamente son escasos, y no se han encontrado en la información disponible alternativas con parámetros, contexto o métricas directamente comparables.

| Modelo | Parámetros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k12p-seed44 | 5.329.926 | no aplica | 0,1086 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de experimentación (run `exp42`, semilla 44): no es un producto estable ni un checkpoint final; puede contener sesgos derivados del ajuste fino sobre un conjunto muy reducido (326 líneas).
- El conjunto de evaluación es minúsculo (3 páginas, 108 líneas), por lo que las métricas CER/WER tienen alta varianza y no garantizan el rendimiento en otras colecciones o estilos caligráficos.
- El WER de 0,3675 indica que aproximadamente una de cada tres palabras se transcribe incorrectamente en el conjunto de desarrollo; no es adecuado para transcripción automática sin revisión humana.
- Especializado exclusivamente en hebreo manuscrito histórico del corpus Pinkas; no funciona con texto impreso, otras lenguas ni escritura moderna sin reentrenamiento.
- No se documentan sesgos demográficos o culturales específicos, pero el corpus de origen condiciona fuertemente el dominio de aplicación.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propias de CTC, especialmente en líneas deterioradas o con caligrafía atípica.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en productos derivados.
- No se documentan requisitos de preprocesamiento más allá del estiramiento de contraste usado en evaluación; un pipeline distinto puede degradar notablemente los resultados.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0,0 GB reportado, lo que sugiere que los artefactos pueden no estar completamente subidos o verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): no disponible el enlace directo en la información proporcionada
