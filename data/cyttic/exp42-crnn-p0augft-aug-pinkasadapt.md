# cyttic/exp42-crnn-p0augft-aug-pinkasadapt

## Resumen

`exp42-crnn-p0augft-aug-pinkasadapt` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, por sus siglas en inglés) desarrollado por el usuario `cyttic` en el marco de la serie experimental "exp42". Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas de texto manuscrito del conjunto de datos Pinkas, un corpus de registros históricos en hebreo publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo en 2019.

El modelo parte de un fine-tuning del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` (semilla 42) sobre 564 líneas reales de Pinkas procedentes de 18 páginas de adaptación, con aumento de datos activado durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). Con 5.329.926 parámetros, es un modelo pequeño orientado a una tarea muy concreta: transcribir líneas manuscritas con contraste realzado.

Su relevancia es acotada pero técnica: demuestra una adaptación de dominio eficaz sobre un corpus histórico de bajo recurso, alcanzando un CER de 0,1024 y un WER de 0,3536 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con decodificación greedy. No obstante, su licencia no comercial (CC-BY-NC-SA-4.0) y la ausencia de idiomas declarados en los metadatos limitan su uso a investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible en metadatos; el corpus de entrenamiento es Pinkas (hebreo histórico) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para reconocimiento de líneas de texto: capas convolucionales que extraen características visuales seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida con pérdida CTC (Connectionist Temporal Classification), lo que permite alinear imágenes de líneas con transcripciones sin segmentación por carácter. El modelo cuenta con 5.329.926 parámetros, un tamaño propio de modelos ligeros de HTR entrenados desde cero o por fine-tuning.

El entrenamiento combina un pre-entrenamiento previo en el checkpoint base `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y un fine-tuning sobre 564 líneas reales de Pinkas de 18 páginas de adaptación. Durante el fine-tuning se aplicó aumento de datos (script `exp42_pinkas/pinkas_augment.py`), y la evaluación se realizó sobre 3 páginas de desarrollo (108 líneas) con contraste realzado y decodificación greedy. No se indica el número de tokens (no es un modelo de lenguaje), ni el uso de RLHF o DPO (no aplicable). El corpus Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).

## Capacidades

- Reconocimiento de líneas de texto manuscrito (HTR) sobre imágenes con contraste realzado.
- Transcripción a nivel de línea con salida CTC, sin necesidad de segmentación previa por palabra o carácter.
- Decodificación greedy (la única reportada en la evaluación).
- Adaptación de dominio a un corpus histórico específico (Pinkas).
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, visión general fuera de HTR ni audio.
- El soporte multilingüe no está documentado; los datos de entrenamiento son del conjunto Pinkas, en hebreo histórico.

## Casos de uso

- Digitalización de registros históricos: el modelo transcribe líneas manuscritas de documentos tipo Pinkas en imágenes de contraste realzado, lo que permite construir transcripciones indexables de archivos históricos con un CER cercano al 10 %.
- Asistencia a la paleografía: un investigador puede usar las predicciones como primera pasada automática sobre un lote de líneas y corregir manualmente, reduciendo el tiempo de transcripción frente a la lectura completa.
- Pre-procesamiento de pipelines de OCR histórico: integrar el modelo como etapa de reconocimiento de línea dentro de un pipeline que antes haya segmentado páginas en líneas y normalizado contraste.
- Investigación en HTR de bajo recurso: sirve de punto de partida (fine-tuning) para otros corpus manuscritos con pocas líneas etiquetadas, gracias a su tamaño reducido y a su receta de aumento de datos.
- Evaluación de técnicas de aumento de datos: el modelo está específicamente adaptado con `pinkas_augment.py`, por lo que puede usarse como referencia en experimentos comparativos de aumentación.
- Prototipado educativo: con unos 5,3 millones de parámetros, es viable entrenarlo o inferirlo en hardware modesto para demostraciones de CRNN + CTC.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1024 | 3 páginas de desarrollo, 108 líneas, contraste realzado, greedy |
| WER | 0,3536 | 3 páginas de desarrollo, 108 líneas, contraste realzado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y estas métricas no son directamente comparables con las de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5,3 millones de parámetros, el peso en punto flotante de 32 bits ronda los 21 MB y en 16 bits los 11 MB, cantidades muy por debajo de cualquier GPU consumer.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU sería suficiente, aunque no hay datos medidos.
- Cabe en GPU consumer: sí, por tamaño de parámetros (no confirmado por el autor).
- Opciones de despliegue: no documentadas. El formato safetensors sugiere carga con `transformers` o PyTorch, pero no se indica framework de entrenamiento ni servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de HTR ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir derivados con la misma licencia.
- El rendimiento se evalúa solo sobre 3 páginas (108 líneas) con contraste realzado y decodificación greedy; la generalización a otras páginas o a imágenes sin realce de contraste no está documentada.
- El WER de 0,3536 indica que más de un tercio de las palabras contienen errores en el conjunto de desarrollo, por lo que es necesario revisión humana en producción.
- Sesgos conocidos: no disponibles, aunque el entrenamiento se limita a un corpus histórico concreto (Pinkas) y a 564 líneas reales de adaptación.
- Idiomas: los metadatos no declaran idiomas; el corpus Pinkas es en hebreo histórico, por lo que el modelo no debe asumirse válido para otros idiomas.
- Riesgo de alucinación: propio de los modelos CTC en HTR (inserción de caracteres espurios), no cuantificado en la información disponible.
- Licencia del corpus: Pinkas es CC-BY-4.0, pero el modelo resultante se distribuye bajo CC-BY-NC-SA-4.0, más restrictiva.
- No hay información sobre el framework de entrenamiento ni sobre el script de inferencia, lo que complica su reproducción directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-pinkasadapt
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Conjunto de datos Pinkas (Zenodo, 2019): no se proporciona URL directa en la información disponible; referencia: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
