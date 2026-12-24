# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k` es un modelo de reconocimiento de texto en imágenes (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario cyttic en Hugging Face. No es un modelo de lenguaje: es un lector de líneas de texto entrenado específicamente sobre el conjunto sintético `cyttic/heb-pinkasglyph-f0k12p-llmgen-50k`, derivado del Pinkas Dataset (documentos manuscritos históricos en hebreo, Zenodo 2019).

El modelo corresponde al experimento exp42 (`crnn_f0k12p_p3pre_aug`), con preentrenamiento desde cero, semilla 42 y aumento de datos activado durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). Con 5.329.926 parámetros, es un modelo muy ligero pensado para experimentación en transcripción de manuscritos, no para despliegue generalista.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, métricas de desarrollo modestas (CER 0,2638 y WER 0,7688 sobre 3 páginas y 108 líneas) y una licencia no comercial, por lo que debe evaluarse como punto de partida reproducible más que como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC para reconocimiento de texto en imagen |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; entrada de imagen por línea de texto) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible en metadatos; el dataset de origen es manuscrito hebreo del Pinkas Dataset |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Arquitectura CRNN con decodificación CTC (Connectionist Temporal Classification), el esquema clásico para lectura de líneas de texto: una pila convolucional extrae características de la imagen y una capa recurrente modela la secuencia antes de la predicción por CTC. El modelo se entrena desde cero (`pretrain from scratch`), sin inicialización desde un backbone preentrenado, con semilla 42.

El entrenamiento usa el conjunto sintético `cyttic/heb-pinkasglyph-f0k12p-llmgen-50k` con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). La configuración A1 emplea `rotation fold 0`, lo que implica un esquema de validación cruzada por pliegues sobre rotaciones. Las páginas reservadas para evaluación (held-out) son pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. No se documentan en la información disponible el número de épocas, el número de tokens o líneas de entrenamiento, la composición exacta del dataset sintético ni el uso de técnicas de refinamiento adicionales.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) a nivel de línea mediante CRNN + CTC.
- Transcripción de manuscritos históricos, específicamente documentos del Pinkas Dataset.
- Entrenamiento y evaluación con aumento de datos de rotación (rotation fold 0).
- Decodificación greedy documentada en la evaluación de desarrollo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el dominio documentado es manuscrito hebreo del Pinkas Dataset.
- Capacidades especiales adicionales (visión general, audio, modo de razonamiento): no disponibles. No es un modelo de lenguaje y no genera texto libre.

## Casos de uso

- Transcripción de manuscritos históricos del Pinkas Dataset: el modelo está entrenado específicamente sobre el conjunto sintético derivado de ese corpus, por lo que su uso natural es la lectura de líneas de esas páginas, con la salvedad de las métricas de desarrollo (CER 0,2638).
- Línea base reproducible para experimentos de OCR: al estar fijados semilla 42, configuración de aumento y partición de páginas held-out, sirve como referencia cuantitativa para comparar nuevas variantes de arquitectura o de datos sintéticos.
- Generación y validación de datos sintéticos: el modelo permite medir hasta qué punto el conjunto `heb-pinkasglyph-f0k12p-llmgen-50k` (generado con LLM) transfiere a páginas reales no vistas del Pinkas Dataset.
- Estudio de aumento de datos: la inclusión de `pinKas_augment.py` y del pliegue de rotación permite analizar el impacto del aumento en un pipeline CRNN+CTC de bajo coste computacional.
- Prototipado en entornos con recursos muy limitados: con 5,3 millones de parámetros, el modelo puede ejecutarse en CPU o en GPU de gama baja para pruebas de concepto de lectura de líneas.
- Investigación en humanidades digitales: apoyo a la indexación preliminar de documentos históricos, siempre con revisión humana dado el WER de 0,7688 en desarrollo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del autor:

| Conjunto | Páginas | Líneas | Decodificación | CER | WER |
|---|---|---|---|---|---|
| Dev (contrast-stretched) | 3 | 108 | Greedy | 0,2638 | 0,7688 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el modelo ocupa del orden de decenas de megabytes en precisión de entrenamiento, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada, y también GPU integradas o CPU.
- Cabe en consumer GPU: sí, con amplio margen, dado el tamaño de 5,3 millones de parámetros.
- Opciones de despliegue: no documentadas por el autor. Al ser un CRNN con pesos safetensors, requiere cargar la arquitectura correspondiente en PyTorch u otro framework compatible; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de la misma tarea (OCR de manuscritos hebreos con CRNN+CTC) ni datos de rendimiento de alternativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k | 5.329.926 | no disponible (OCR por línea) | CER 0,2638 / WER 0,7688 en dev | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas de desarrollo débiles: CER 0,2638 y WER 0,7688 sobre solo 3 páginas y 108 líneas, insuficientes para afirmar generalización.
- Dominio muy restringido: entrenado sobre un conjunto sintético derivado del Pinkas Dataset; no hay evidencia de funcionamiento fuera de ese corpus ni en otros idiomas o alfabetos.
- Evaluación con preprocesado específico: las métricas de desarrollo se obtuvieron con imágenes contrast-stretched y decodificación greedy, por lo que no son directamente comparables con otros pipelines.
- Riesgo de sobreajuste al conjunto sintético: al preentrenarse desde cero con datos generados por LLM, la transferencia a manuscritos reales no está cuantificada más allá del conjunto de desarrollo.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia, además de atribución; esto limita su integración en productos.
- Datos de origen: el Pinkas Dataset se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que deben respetarse ambas licencias.
- Artefacto de investigación sin mantenimiento aparente: 0 descargas, 0 likes y ausencia de pipeline declarado en el Hub.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni generación libre; cualquier uso debe ser como lector de imágenes por línea.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k12p-llmgen-50k
- Dataset sintético referenciado: `cyttic/heb-pinkasglyph-f0k12p-llmgen-50k` (referencia interna de la model card; URL no disponible)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL exacta no disponible en la información proporcionada
- Archivos del repositorio citados: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (repositorio no disponible)
