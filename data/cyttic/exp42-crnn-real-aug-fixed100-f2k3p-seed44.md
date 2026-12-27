# cyttic/exp42-crnn-real-aug-fixed100-f2k3p-seed44

## Resumen

`exp42-crnn-real-aug-fixed100-f2k3p-seed44` es un modelo de reconocimiento de texto manuscrito (OCR de línea) entrenado por el usuario `cyttic` dentro del proyecto experimental "Pinkas pilot" (exp42). Se trata de un lector CRNN con cabecera CTC, entrenado desde cero con semilla 44 sobre 83 líneas reales del corpus Pinkas (manuscritos hebreos históricos) procedentes de tres páginas de adaptación. El modelo resuelve la transcripción de líneas manuscritas mediante decodificación greedy sobre la salida CTC.

La relevancia es acotada: es un artefacto de investigación para evaluar regímenes de muy pocos datos (83 líneas) y el efecto de la aumentación de datos, no un modelo de propósito general. El desarrollo usa una aumentación con rotación A1 (fold 2) y un esquema fijo de 100 épocas sin selección de modelo por conjunto de desarrollo. El peso total es de 5.329.926 parámetros en formato `safetensors`, bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para reconocimiento de líneas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (aviso de la model card en inglés; el corpus Pinkas es de manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

CRNN con módulo de decodificación CTC, entrenado desde cero (sin inicialización desde checkpoint externo) durante 100 épocas con una planificación fija. El conjunto de entrenamiento son 83 líneas reales del corpus Pinkas, correspondientes a tres páginas de adaptación. Se aplicó aumentación de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py` del autor, con rotación de tipo A1 (fold 2).

Las páginas de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) se reservaron para evaluación y no participaron en la selección de hiperparámetros ni de checkpoint. Las páginas retenidas por el particionado de rotación A1 indicadas son: pinkas:Page 112_2, Page 127_2, Page 131_1, Page 116_2, Page 105_2 y Page 113_1. No consta información sobre el optimizador, la tasa de aprendizaje, la composición exacta de la aumentación ni el uso de RLHF/DPO, que no aplican a una tarea de clasificación secuencial.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea mediante CRNN + CTC y decodificación greedy.
- Transcripción de documentos históricos del corpus Pinkas (manuscritos hebreos).
- Entrenamiento y evaluación en régimen de muy pocos datos (83 líneas).
- No hay soporte de tool calling, function calling ni agentes.
- No dispone de modo de razonamiento (etiquetas think no mencionadas en la model card).
- No hay capacidades multilingües documentadas ni vision de escena general.

## Casos de uso

- Investigación en OCR de pocos recursos: sirve como línea base reproducible para medir el efecto de la aumentación A1 sobre un conjunto diminuto de 83 líneas de manuscrito.
- Transcripción asistida de manuscritos históricos hebreos: puede emplearse para priorizar por confianza qué líneas de un archivo requieren revisión humana antes de pasar a un sistema de reconocimiento de mayor escala.
- Estudio de ablación de aumentación de datos: el nombre de la ejecución (`real_aug_fixed100`) permite comparar directamente frente a variantes sin aumentación o con otro esquema de épocas.
- Validación de particionado por páginas: el esquema de rotación A1 (con páginas retenidas explícitas) sirve para auditar fugas de datos entre entrenamiento y evaluación en proyectos de digitalización documental.
- Prototipado de pipelines CTC: útil para depurar decodificación greedy, estirado de contraste y métricas CER/WER antes de escalar a un modelo mayor.
- Análisis de errores en transcripción histórica: los ficheros `dev_predictions.tsv` y `results.json` permiten construir tablas de confusiones por carácter y reconducir anotaciones del corpus.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev, greedy) | 0.4216 |
| WER (dev, greedy) | 0.8970 |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; con 5.329.926 parámetros de pesos, el modelo en `float32` ocupa aproximadamente 21 MB y en `float16` alrededor de 11 MB, sin contar activaciones.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer reciente (RTX 3060, RTX 4090) es sobrada, e incluso CPU puede ser viable.
- Cabe en GPU consumer: sí, con amplio margen, por el reducido número de parámetros.
- Opciones de despliegue: no documentadas. El formato `safetensors` es compatible con `transformers`/`PyTorch`, pero no consta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos comparativos publicados en la model card ni información suficiente para identificar alternativas de la misma categoría (CRNN + CTC para manuscritos de pocos recursos). No disponible.

## Limitaciones y advertencias

- Régimen de entrenamiento extremadamente pequeño: 83 líneas reales de 3 páginas; el modelo no debe extrapolarse a manuscritos fuera de este dominio.
- CER de 0.4216 y WER de 0.8970 en desarrollo: calidad insuficiente para producción sin revisión humana.
- No se aplicó selección de modelo por conjunto de desarrollo (planificación fija a 100 épocas), por lo que no hay garantía de que el checkpoint final sea el mejor disponible.
- El corpus Pinkas es de manuscritos hebreos; la model card no documenta idiomas de salida ni normalización de texto, y no debe asumirse cobertura multilingüe.
- No se documenta cuantización, latencia ni despliegue; cualquier uso en producción requiere caracterización propia.
- Sesgos conocidos: no disponibles. Riesgo de alucinación en CTC: no documentado, pero la decodificación greedy sobre vocabulario cerrado puede omitir caracteres o fusionar glifos.
- Licencia MIT: permite uso comercial y modificación, siempre con atribución; el corpus de entrenamiento Pinkas (Zenodo 2019, CC-BY-4.0) impone sus propias obligaciones de atribución.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-fixed100-f2k3p-seed44
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible en la búsqueda web realizada
- Otros enlaces relevantes: no disponible; la búsqueda web devolvió únicamente resultados no relacionados con el modelo.
