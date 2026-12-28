# cyttic/exp42-crnn-p3augft-aug-selftrain-f1k3p-seed44

## Resumen

`exp42-crnn-p3augft-aug-selftrain-f1k3p-seed44` es un modelo de reconocimiento óptico de caracteres manuscritos (HCR/HTR) desarrollado por el usuario `cyttic`, identificado como el experimento 42 (run `lines_f1_s44`) de una línea de trabajo sobre el corpus Pinkas. Se trata de un lector CRNN con decodificación CTC, afinado a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 44, y está orientado a la transcripción de líneas de texto manuscrito en hebreo del dataset Pinkas.

El modelo se entrenó con 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación, junto con 145 líneas de otras páginas cuyas etiquetas se generaron automáticamente con un modelo de 3 páginas (sin usar transcripciones humanas adicionales), en un esquema de autoentrenamiento (self-training). Incorpora aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con una rotación A1.

Su relevancia es limitada y muy especializada: no es un modelo de propósito general, sino un artefacto experimental de un pipeline de investigación en curso. Con 5.329.926 parámetros, licencia MIT y pesos en safetensors, su interés principal reside en la reproducibilidad de un experimento concreto de HTR sobre manuscritos históricos, no en su uso como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal recurrente convolucional) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus de entrenamiento es Pinkas, manuscrito histórico en hebreo) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (convolucional + recurrente) con capa de salida CTC para transcripción de líneas de texto manuscrito. El checkpoint se obtiene por fine-tuning del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` con semilla 44. El conjunto de entrenamiento combina 83 líneas reales del corpus Pinkas (3 páginas de adaptación) con 145 líneas de otras páginas etiquetadas automáticamente por un modelo de 3 páginas, sin transcripciones humanas adicionales.

Durante el entrenamiento se aplicó aumento de datos (`exp42_pinkas/pinkas_augment.py`), incluyendo una rotación A1 con fold 1. Las páginas reservadas para evaluación (held-out) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) reporta CER 0.1629 y WER 0.5195. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR/HCR) sobre el corpus Pinkas.
- Decodificación CTC greedy sobre salida de línea.
- Fine-tuning y autoentrenamiento sobre etiquetas generadas por otro modelo del mismo pipeline.
- Aumento de datos específico para líneas manuscritas (`pinkas_augment.py`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento se restringe al corpus Pinkas.
- Modo «thinking», visión general o audio: no disponible.

## Casos de uso

- Transcripción de líneas manuscritas del corpus Pinkas: el modelo recibe una imagen de línea y devuelve la secuencia de caracteres mediante CTC. Es su uso principal y el único documentado.
- Investigación en HTR sobre manuscritos históricos: sirve como checkpoint reproducible para experimentos de fine-tuning con autoentrenamiento y aumento de datos.
- Evaluación comparativa de técnicas de aumento (rotación fold 1) sobre líneas manuscritas: el modelo permite medir el efecto del aumento en CER/WER frente al checkpoint base.
- Generación de etiquetas pseudo-reales para autoentrenamiento: puede usarse en el mismo pipeline para etiquetar nuevas líneas de Pinkas y realimentar el entrenamiento.
- Validación de pipelines de preprocesado (estirado de contraste, segmentación por línea) mediante la métrica CER/WER sobre el conjunto de desarrollo de 108 líneas.
- Reproducción de resultados experimentales: el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento para auditar el run `lines_f1_s44`.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.1629 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |
| WER | 0.5195 | Dev (3 páginas, 108 líneas, contraste estirado, greedy) |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5.329.926 parámetros y pesos en safetensors (tamaño de repo 0.0 GB), la huella es reducida y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna (incluidas GTX/RTX de gama media) es suficiente.
- Cabe en consumer GPU: sí, por el tamaño del modelo (5,3 M de parámetros).
- Opciones de despliegue: no disponible; el formato safetensors permite cargarlo con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje, sino un CRNN-CTC de OCR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN-CTC para líneas manuscritas del corpus Pinkas) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado sobre el corpus Pinkas (manuscrito histórico), no es un modelo de propósito general ni un modelo de lenguaje.
- Sesgos conocidos: no disponibles, pero el dominio de entrenamiento está restringido a las páginas y líneas del corpus Pinkas, por lo que la generalización fuera de ese dominio no está garantizada.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero la decodificación CTC puede producir transcripciones incorrectas con CER 0.1629 y WER 0.5195 en el conjunto de desarrollo.
- Limitaciones de contexto o idioma: no se documenta longitud de contexto; el idioma de entrenamiento se infiere del corpus Pinkas y no está declarado en los metadatos.
- Restricciones de licencia: los pesos están bajo licencia MIT, pero el dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) está bajo CC-BY-4.0, por lo que su uso debe respetar la atribución correspondiente.
- Caveats para producción: es un checkpoint experimental (exp42, seed 44) con 0 descargas y 0 likes; no se documenta pipeline, idiomas ni cuantizaciones. No se recomienda su uso en producción sin validación adicional.
- El modelo depende de un checkpoint previo (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k`) y de un script de aumento externo (`exp42_pinkas/pinkas_augment.py`), lo que condiciona su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-selftrain-f1k3p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
