# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k` es un modelo de reconocimiento de texto manuscrito (HWR/OCR) desarrollado por el usuario `cyttic` dentro de la serie experimental «Pinkas pilot» (exp42, run `sep_f0_pre_s42`). Se trata de una red neuronal convolucional recurrente (CRNN) con cabecera CTC entrenada desde cero sobre un conjunto sintético de glifos hebreos denominado `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`, orientado a la lectura de páginas manuscritas del corpus Pinkas.

El modelo resuelve la transcripción automática de líneas de manuscritos históricos en hebreo, un dominio con escasez de datos etiquetados y gran variabilidad paleográfica. Su relevancia radica en que combina preentrenamiento desde cero con aumento de datos (rotación A1, fold 0) y evaluación sobre páginas reservadas del corpus Pinkas, reportando métricas de tasa de error de carácter (CER) y de palabra (WER).

Aunque la información del Hub lo etiqueta bajo una nomenclatura de tipo LLM (`llmgen`) y cuenta con 5.329.926 parámetros en pesos completos, la model card lo describe explícitamente como un lector CRNN+CTC, no como un modelo generativo de lenguaje. No se dispone de datos de contexto, idiomas declarados ni pipeline en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con cabecera CTC |
| Parametros totales | 5.329.926 (según metadatos de pesos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre glifos manuscritos hebreos del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con decodificación CTC: capas convolucionales para extracción de características visuales de la línea de texto, seguidas de capas recurrentes y una salida CTC que evita la segmentación explícita de caracteres. El entrenamiento parte de cero (`pretrain from scratch`) con semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`, generado a partir de glifos del corpus Pinkas.

Durante el entrenamiento se aplicó aumento de datos (script `exp42_pinkas/pinkas_augment.py`), incluyendo una rotación A1 en el fold 0. Las páginas de evaluación reservadas (held-out) son `pinkas:Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1`. No se especifica el número de tokens de texto ni si hubo fases de RLHF o DPO, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito (OCR/HWR) sobre líneas de manuscritos hebreos del corpus Pinkas.
- Decodificación greedy sobre las líneas de entrada (método indicado en las métricas de desarrollo).
- Entrenamiento con aumento de datos para robustez frente a rotaciones y variaciones de trazo.
- No se documentan capacidades de generación de texto libre, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling ni de agentes.
- Capacidades multilingües: no disponibles (el modelo está orientado a glifos hebreos manuscritos).
- Capacidad especial: cabecera CTC para alineación secuencia a secuencia sin segmentación manual.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo puede transcribir líneas de manuscritos del corpus Pinkas para alimentar repositorios de texto digitalizado, aprovechando su entrenamiento específico en esa paleografía.
- Investigación en paleografía hebrea: permite obtener transcripciones automáticas preliminares sobre las que los investigadores pueden anotar variantes de escritura.
- Indexación y búsqueda de documentos: la transcripción generada puede indexarse para habilitar búsqueda por palabras dentro de fondos manuscritos.
- Evaluación de pipelines de OCR: el modelo sirve como línea base para comparar enfoques CRNN+CTC frente a modelos de visión-lenguaje en reconocimiento de escritura histórica.
- Generación de datos sintéticos validados: las predicciones sobre páginas reservadas (`dev_predictions.tsv`) permiten auditar la calidad del conjunto sintético `heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`.
- Procesos archivísticos de transcripción asistida: con un CER de 0,2507 y WER de 0,7607 en desarrollo, el modelo es adecuado como primera pasada que un transcriptor revisa manualmente, no como sustituto de la transcripción profesional.
- Reproducción de experimentos académicos: el run `sep_f0_pre_s42` publica `results.json`, log de entrenamiento y predicciones de desarrollo, lo que permite reproducir la configuración experimental en nuevos corpus.

## Benchmarks y rendimiento

| Metrica | Conjunto | Valor |
|---|---|---|
| CER (greedy, dev) | 3 páginas, 108 líneas, contraste estirado | 0,2507 |
| WER (greedy, dev) | 3 páginas, 108 líneas, contraste estirado | 0,7607 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,3 millones de parámetros el modelo es de tamaño muy reducido y es razonable esperar un consumo de memoria inferior a 1 GB en precisión completa, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con cualquier GPU moderna o incluso CPU, pero no se documentan despliegues concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí dada la escala de parámetros, sin datos confirmados.
- Opciones de despliegue: no disponibles (no se especifica vLLM, llama.cpp, Ollama, TGI ni otra herramienta).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k | 5.329.926 | no disponible | CER 0,2507 / WER 0,7607 en dev | MIT | Hugging Face (`cyttic`) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos comparables de la misma categoría (CRNN+CTC para manuscritos hebreos del corpus Pinkas).

## Limitaciones y advertencias

- El WER de desarrollo (0,7607) es alto, lo que indica que la mayoría de las palabras presentan errores; el modelo no es apto para transcripción automática sin revisión humana.
- CER de 0,2507 implica que aproximadamente uno de cada cuatro caracteres se transcribe de forma incorrecta en el conjunto de desarrollo evaluado.
- El entrenamiento se realizó íntegramente sobre datos sintéticos generados a partir de glifos; puede haber degradación al aplicarse a manuscritos reales no representados en `heb-pinkasglyph-cleansep-f0k3p-llmgen-50k`.
- El modelo se ha entrenado con una única semilla (42) y una única partición de aumento (rotación A1, fold 0), lo que limita el análisis de robustez.
- No se documentan idiomas soportados en el Hub; el uso fuera de hebreo manuscrito no está validado.
- Los metadatos del Hub no indican una licencia adicional sobre el corpus Pinkas (Zenodo 2019, CC-BY-4.0): al reutilizar el modelo conviene respetar también la atribución exigida por esa licencia de datos (Rabaev, Kurar Barakat y El-Sana).
- Aunque la licencia del modelo es MIT, no se especifican restricciones adicionales ni términos de uso comercial específicos.
- El tamaño del repositorio se reporta como 0,0 GB; conviene verificar los archivos reales antes de la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansep-f0k3p-llmgen-50k
- Conjunto de datos sintético: `cyttic/heb-pinkasglyph-cleansep-f0k3p-llmgen-50k` (referenciado en la model card)
- Corpus Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
