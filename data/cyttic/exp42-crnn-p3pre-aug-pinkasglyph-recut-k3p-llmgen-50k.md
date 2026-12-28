# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k

## Resumen

El modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k` es un lector OCR especializado en escritura hebrea histórica (manuscritos del tipo Pinkas), desarrollado por el autor `cyttic` dentro de su línea experimental "Pinkas pilot (exp42)". Se trata de una red neuronal recurrente convolucional (CRNN) con cabeza CTC, entrenada desde cero con semilla 42, no de un modelo de lenguaje generativo pese a las siglas "llmgen" en el nombre del dataset sintético asociado.

El problema que resuelve es el reconocimiento de texto manuscrito en hebreo sobre documentos históricos: recibe imágenes de líneas de texto y produce transcripciones de caracteres mediante decodificación CTC voraz (greedy). Su relevancia es acotada y experimental: el repositorio tiene 0 descargas y 0 likes, se creó el 27 de diciembre de 2026 y ocupa 0.0 GB, lo que indica un peso muy reducido (5.329.926 parámetros según metadatos del Hub).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (escritura manuscrita histórica del corpus Pinkas); "no disponibles" en metadatos del Hub |
| Licencia | MIT |
| Formato de pesos | safetensors (junto con `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

Arquitectura CRNN con cabeza CTC para reconocimiento óptico de caracteres a nivel de línea: una parte convolucional extrae características de la imagen y una parte recurrente modela la secuencia, que la cabeza CTC traduce en transcripción. No es un transformer ni un modelo de lenguaje. El entrenamiento parte de inicialización aleatoria (*pretrain from scratch*) con semilla 42 y usa un conjunto sintético denominado `cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k`, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`).

Los datos proceden del corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, licencia CC-BY-4.0). El conjunto de validación consta de 3 páginas y 108 líneas con contraste estirado, evaluado con decodificación greedy. No se documenta en la información proporcionada el número de tokens o muestras efectivas de entrenamiento, la composición detallada del dataset sintético, ni el uso de RLHF/DPO (no aplicable en un modelo OCR).

## Capacidades

- Reconocimiento de líneas de texto manuscrito en hebreo histórico a partir de imágenes, mediante CRNN + CTC.
- Decodificación greedy de la salida CTC para producir cadenas de caracteres.
- Entrenamiento con aumento de datos sintético, orientado a glifos manuscritos recortados ("recut") del corpus Pinkas.
- Soporte de tool calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el entrenamiento descrito se centra en hebreo.
- Capacidades especiales (modo thinking, vision, audio): solo vision de entrada para OCR; modo thinking y audio no disponibles.

## Casos de uso

- Digitalización de manuscritos históricos en hebreo: el modelo puede transcribir líneas detectadas previamente por un sistema de segmentación de página, reduciendo el trabajo manual de paleógrafos e investigadores sobre el corpus Pinkas.
- Búsqueda y consulta de archivos rabbinicos: transcripciones producidas por el lector permiten indexar y buscar términos en colecciones manuscritas digitalizadas.
- Etiquetado asistido para entrenar modelos mayores: las predicciones del CRNN (CER 0.2759 en dev) pueden servir como pre-anotaciones a revisar por un humano antes de construir datasets de mayor calidad.
- Investigación sobre reconocimiento de escritura hebraica: con 5.3M de parámetros y safetensors, es un modelo ligero y reproducible (semilla 42) apto como línea base en experimentos académicos de HTR (*Handwritten Text Recognition*).
- Educación y difusión de patrimonio: aplicación interactiva que muestre una línea manuscrita y su transcripción aproximada para estudiantes de paleografía hebrea.
- Validación de pipelines sintéticos: el dataset `heb-pinkasglyph-recut-k3p-llmgen-50k` generado por LLM permite estudios sobre el impacto de datos sintéticos en OCR de glifos raros, usando este modelo como punto de comparación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy). No se han publicado resultados de otros benchmarks en la información disponible.

| Metrica | Valor | Conjunto evaluado |
|---|---|---|
| CER | 0.2759 | dev (3 paginas, 108 lineas, greedy) |
| WER | 0.7720 | dev (3 paginas, 108 lineas, greedy) |

No hay comparativas con otros modelos en la información proporcionada.

## Requisitos de hardware

- Inferencia en CPU: viable en la práctica, dada la arquitectura CRNN y los 5,3 millones de parámetros; el repo ocupa 0.0 GB.
- VRAM estimada: no disponible en la información proporcionada; por tamaño, el modelo debería caber en cualquier GPU consumer (p. ej., RTX 3060, RTX 4090) con amplio margen.
- GPU recomendadas: no especificadas por el autor; cualquiera con soporte habitual de PyTorch para CRNN es suficiente.
- Opciones de despliegue: no documentadas para vLLM o llama.cpp (no aplican a un CRNN); despliegue mediante PyTorch/safetensors y un script propio de inferencia sobre imágenes.
- Latencia y throughput: no disponibles; el procesamiento es por línea de texto segmentada (108 líneas en el conjunto dev).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros lectores HTR hebraicos ni resultados de modelos alternativos.

## Limitaciones y advertencias

- Calidad moderada en el conjunto dev: CER de 0.2759 y WER de 0.7720 indican que alrededor de una cuarta parte de los caracteres y más de tres cuartas partes de las palabras no se aciertan exactamente; no es adecuado para transcripción sin revisión humana.
- Evalúa sobre contrast-stretching: las imágenes requieren preprocesado similar al de entrenamiento y al de evaluación.
- El modelo espera líneas ya segmentadas; no incluye detección de página ni de líneas.
- Datos de entrenamiento sintéticos: posibles sesgos hacia la distribución de glifos generados y del corpus Pinkas; puede degradarse en otros estilos manuscritos o hebreo moderno impreso.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero el CTC puede producir secuencias plausibles incorrectas en imágenes borrosas.
- Licencia MIT en pesos; sin embargo, el corpus Pinkas subyacente es CC-BY-4.0 (Rabaev et al., Zenodo 2019), por lo que el uso comercial requiere atribución del dataset.
- Repositorio experimental con 0 descargas: sin mantenimiento ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-recut-k3p-llmgen-50k
- Dataset sintético citado: https://huggingface.co/cyttic/heb-pinkasglyph-recut-k3p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; URL directa no disponible en la información proporcionada.
