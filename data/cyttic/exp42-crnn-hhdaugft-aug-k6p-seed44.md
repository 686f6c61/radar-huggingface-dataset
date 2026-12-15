# cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-k6p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) de tipo CRNN con decodificación CTC, desarrollado por el usuario `cyttic` como parte de la serie de experimentos "Pinkas pilot (exp42)". Se trata de un finetune del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 44) entrenado sobre 136 líneas reales del dataset Pinkas, con aumento de datos activado durante el entrenamiento.

El modelo resuelve la transcripción de líneas de manuscrito histórico hebreo (Pinkas), un dominio de OCR de manuscritos con alta variabilidad de escritura. Con 5.329.926 parámetros, es un modelo compacto orientado a investigación y experimentación, no a producción generalista. Su relevancia radica en que documenta resultados reproducibles de un pipeline de OCR histórico (CER 0,1648 / WER 0,5201 en dev) sobre un dataset académico concreto.

El modelo se publica bajo licencia MIT, en formato safetensors, y no dispone de pipeline declarado en el Hub ni de idiomas especificados en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de texto generativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN (Convolutional Recurrent Neural Network) con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: capas convolucionales para extracción de características visuales, capas recurrentes para modelar la secuencia y una cabeza CTC para alinear la predicción con la transcripción sin segmentación previa. El checkpoint parte de `cyttic/optionb-crnn-hhdonly-aug-s42` y se finetunea con semilla 44 sobre 136 líneas reales de 6 páginas de adaptación del dataset Pinkas.

Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos históricos. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite reproducir y auditar el experimento.

## Capacidades

- Reconocimiento de texto en imágenes de líneas de manuscrito (OCR a nivel de línea).
- Decodificación CTC greedy (según la model card, las métricas de dev se obtienen con decodificación greedy).
- Entrenado específicamente sobre manuscrito hebreo del dataset Pinkas.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión general ni audio.
- Capacidad multilingüe: no disponible; el dominio es el manuscrito hebreo histórico.

## Casos de uso

- Digitalización de archivos históricos judíos: el modelo transcribe líneas de manuscrito hebreo (Pinkas) a texto plano, adecuado para proyectos de preservación documental con corpus similares al dataset de entrenamiento.
- Investigación en OCR de manuscritos: sirve como baseline reproducible (semilla 44, métricas CER/WER documentadas) para comparar técnicas de aumento de datos y finetuning en dominios de escritura histórica.
- Evaluación de pipelines de aumento de datos: al incluir el script `pinkas_augment.py` y el log de entrenamiento, permite medir el impacto del data augmentation en CER/WER sobre un conjunto de dev fijo (3 páginas, 108 líneas).
- Extracción de líneas para indexación documental: integrado en un pipeline previo de segmentación de líneas, puede alimentar índices de búsqueda de archivos históricos.
- Validación de modelos OCR en entornos con recursos limitados: con 5,3 M de parámetros, es viable en CPU o GPU de gama baja para inferencia por lotes de líneas.
- Reproducción académica: útil para replicar el experimento exp42 y comparar con otros checkpoints de la misma serie (`optionb-crnn-hhdonly-aug-s42`).

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre el conjunto de dev (3 páginas, 108 líneas, contrast-stretched, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER | 0,1648 |
| WER | 0,5201 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 M de parámetros, el peso en fp32 ronda los 21 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: no disponible; al ser un CRNN con pesos safetensors, requiere el código de inferencia del autor (no se documenta integración con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44` | 5.329.926 | no disponible | CER 0,1648 / WER 0,5201 (dev) | MIT | Hugging Face |
| `cyttic/optionb-crnn-hhdonly-aug-s42` | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros modelos OCR de manuscritos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (OCR de manuscritos hebreos) más allá del checkpoint base declarado.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado sobre un subconjunto muy pequeño (136 líneas reales de 6 páginas), por lo que su generalización a otros manuscritos o estilos de escritura es limitada.
- Riesgo de alucinación: en OCR, el riesgo se manifiesta como sustituciones e inserciones de caracteres; el WER de 0,5201 en dev indica una tasa de error elevada a nivel de palabra.
- Limitaciones de contexto o idioma: dominio restringido a manuscrito hebreo del dataset Pinkas; no hay soporte multilingüe declarado.
- Restricciones de licencia: el modelo es MIT, pero los datos de entrenamiento (Pinkas Dataset) son CC-BY-4.0, lo que exige atribución en usos derivados.
- Caveats para producción: no hay pipeline declarado, ni documentación de inferencia, ni cuantizaciones; el repo tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el modelo es experimental.
- Métricas obtenidas con decodificación greedy y páginas contrast-stretched; el rendimiento puede degradarse con imágenes sin preprocesado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana, CC-BY-4.0): no se proporciona URL directa en la información disponible.
