# cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con cabeza CTC, publicado por el usuario `cyttic` en Hugging Face. Forma parte del "Pinkas pilot" (experimento exp42) y está especializado en la lectura de líneas de texto de manuscritos del conjunto de datos Pinkas, un corpus de registros históricos en hebreo. El modelo se obtiene por ajuste fino (*finetune*) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 42 sobre 83 líneas reales distribuidas en 3 páginas del dominio Pinkas.

Con 5.329.926 parámetros de pesos, es un modelo muy ligero orientado a inferencia de bajo coste, no a generación de texto general. La relevancia es acotada: se trata de un artefacto de investigación reproducible (incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento) más que de un modelo de propósito general. Su interés radica en documentar un pipeline completo de OCR histórico con aumento de datos y evaluación CER/WER sobre un dominio específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con decodificación CTC (lector de líneas de texto) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR, procesa imágenes de línea) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (red convolucional recurrente) con salida CTC, un diseño clásico para OCR de líneas de texto: capas convolucionales extraen características visuales de la imagen y una secuencia recurrente modela la dependencia temporal, decodificada mediante CTC sin segmentación previa. El modelo cuenta con 5.329.926 parámetros.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` y realiza un ajuste fino con 83 líneas reales de Pinkas sobre 3 páginas de adaptación, semilla 42. Durante el entrenamiento se aplica aumento de datos mediante `exp42_pinkas/pinkas_augment.py`, incluida la variante A1 de rotación (fold 1). Se fijó un calendario de 100 épocas con modelo final, sin selección de checkpoint basada en las páginas de desarrollo. Las páginas reservadas para evaluación son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. Los datos provienen de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019, CC-BY-4.0). No se informa del número de tokens de entrenamiento ni de técnicas de RLHF/DPO.

## Capacidades

- Reconocimiento de líneas de texto manuscrito en hebreo sobre el dominio Pinkas.
- Decodificación greedy mediante CTC para generar la transcripción de una imagen de línea.
- Acepta aumento de datos durante el entrenamiento (rotación, ajustes de contraste), aunque en inferencia opera sobre líneas normales o con estiramiento de contraste.
- No soporta generación de texto general, razonamiento, código ni matemáticas.
- No dispone de tool calling, function calling ni capacidades de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de registros manuscritos históricos: el modelo transcribe líneas de páginas del corpus Pinkas, permitiendo convertir imágenes de registros en texto transcrito para su indexación.
- Procesamiento de archivos con estiramiento de contraste: el modelo fue evaluado sobre páginas con contraste realzado, por lo que es adecuado en pipelines de preprocesado que apliquen esa transformación antes de la inferencia.
- Integración en un pipeline de OCR en dos fases: como lector de líneas especializado tras un detector de líneas, reduciendo el coste computacional gracias a sus 5,3 M de parámetros.
- Investigación en aumento de datos para OCR: el modelo sirve de referencia reproducible (log, `results.json`, predicciones de desarrollo) para comparar configuraciones de aumento como la rotación A1.
- Evaluación de robustez en dominio reducido: con 83 líneas de ajuste fino, es un caso de estudio de sobreajuste y generalización con calibración mínima de datos.
- Despliegue en entornos de bajos recursos: por su tamaño inferior a 6 M de parámetros, puede ejecutarse en CPU o en GPU de gama baja para tareas de transcripción puntuales.
- Reproducción experimental: los artefactos publicados permiten replicar el entrenamiento con semilla 42 y el calentamiento de 100 épocas.

## Benchmarks y rendimiento

El autor reporta resultados en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,1734 |
| WER (dev) | 0,5308 |
| Páginas de evaluación | 3 |
| Líneas de evaluación | 108 |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros el consumo es reducido, pero no se ofrece cifra exacta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible explícitamente; por tamaño debería caber en cualquier GPU consumer, aunque no se confirma.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimales: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado y evaluado únicamente sobre el corpus Pinkas (registros históricos en hebreo); el rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación en transcripción: con CER de 0,1734 y WER de 0,5308 en desarrollo, la tasa de error de palabras es alta; no apto para transcripciones sin revisión humana.
- Evaluación limitada: sólo 3 páginas (108 líneas) en desarrollo; la varianza estadística de las métricas es elevada.
- Selección de modelo: el calendario fijo de 100 épocas sin selección por páginas de desarrollo implica que no se optimizó el checkpoint por rendimiento.
- Licencia MIT: permite uso comercial y modificación, pero los datos de entrenamiento originales están bajo CC-BY-4.0, lo que puede requerir atribución en productos derivados.
- Idiomas soportados no declarados; no se confirma la cobertura más allá del hebreo del corpus Pinkas.
- Repositorio de 0,0 GB según metadatos, aunque el archivo `model.safetensors` está presente; posible discrepancia de metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f1k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): referencia citada en la model card, sin URL directa en la información disponible.
