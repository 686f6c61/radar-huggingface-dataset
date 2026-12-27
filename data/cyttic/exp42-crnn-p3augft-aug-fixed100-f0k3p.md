# cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p

## Resumen

`exp42-crnn-p3augft-aug-fixed100-f0k3p` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita histórica, concretamente en las líneas del dataset Pinkas (registros manuscritos de la comunidad judía). Lo desarrolla el usuario `cyttic` dentro de una familia experimental de modelos de OCR denominada "exp42", con arquitectura CRNN (Convolutional Recurrent Neural Network) y decodificación CTC.

El modelo es un ajuste fino de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, entrenado con 108 líneas reales de 3 páginas de adaptación y con aumento de datos activado durante el entrenamiento. Cuenta con 5.329.926 parámetros y un repositorio de 0,0 GB con pesos en safetensors. Su relevancia es acotada: se trata de un checkpoint de investigación para transcripción de documentos manuscritos históricos, no un modelo de propósito general.

Los resultados que el autor reporta en las páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) son CER 0,1576 y WER 0,4987, lo que indica un nivel de error de caracteres moderado y un error de palabra elevado, coherente con un ajuste sobre un conjunto de datos pequeño y una tarea de escritura manuscrita difícil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrada de imagen por lineas, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para reconocimiento de líneas de texto: una parte convolucional que extrae características de la imagen de la línea manuscrita y una parte recurrente que modela la secuencia, con decodificación CTC para alinear secuencia de imagen y transcripción sin segmentación manual. El checkpoint es un fine-tune del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k`, semilla 42, entrenado sobre 108 líneas reales de 3 páginas del dataset Pinkas.

El entrenamiento utilizó aumento de datos (script `exp42_pinkas/pinkas_augment.py`), con plegado de rotación A1 en fold 0. Las páginas reservadas para evaluación fueron Pinkas páginas 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El calendario de entrenamiento fue fijo a 100 épocas y se empleó el modelo final, sin selección basada en las páginas de desarrollo. El dataset Pinkas proviene de Rabaev, Kurar Barakat y El-Sana (*The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0).

## Capacidades

- Transcripción de líneas de texto manuscrito histórico mediante OCR con decodificación CTC.
- Procesamiento de imágenes de líneas de documento, con preprocesado de contraste estirado y decodificación greedy en la evaluación reportada.
- Ajuste específico al dominio Pinkas (escritura manuscrita de registros históricos), no a texto impreso ni a texto general.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de generación de texto, código, matemáticas ni visión general más allá del OCR de líneas.
- No se documentan capacidades multilingües; el modelo está orientado a una colección manuscrita concreta.

## Casos de uso

- Digitalización de archivos históricos: transcripción línea a línea de manuscritos tipo Pinkas para construir corpus consultables, aprovechando el ajuste específico al dominio y a la escritura manuscrita del dataset.
- Proyectos de investigación en humanidades digitales: generación de transcripciones preliminares y medición de error (CER/WER) sobre páginas reservadas para evaluar metodologías de OCR manuscrito.
- Prototipos de pipelines de OCR: integración como componente de reconocimiento de líneas dentro de un sistema que primero detecte y recorte líneas de la página y luego aplique este CRNN.
- Evaluación de técnicas de aumento de datos: el modelo sirve como referencia experimental para comparar el efecto de la aumentación (rotación, transformaciones) frente a checkpoints base de la misma familia exp42.
- Mejora de modelos base mediante adaptación: uso del modelo como punto de partida para fine-tune sobre nuevas páginas del corpus Pinkas o colecciones manuscritas relacionadas.
- Extracción estructurada de registros manuscritos: combinación de la transcripción de líneas con reglas posteriores para extraer campos de registros históricos, asumiendo la tasa de error documentada.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | CER | WER | Notas |
|---|---|---|---|---|
| exp42-crnn-p3augft-aug-fixed100-f0k3p | Dev Pinkas (3 paginas, 108 lineas) | 0,1576 | 0,4987 | Contraste estirado, decodificacion greedy |
| Modelo base `exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k` | no disponible | no disponible | no disponible | Origen del fine-tune |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible; el modelo es un OCR especializado y no aplica esta clase de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros el modelo es muy pequeño (del orden de decenas de MB en fp32) y debería ejecutarse incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna es sobrada para este tamaño de modelo.
- Compatibilidad con GPU consumer: sí, previsiblemente en cualquier GPU: la limitación vendría antes por el pipeline de preprocesado de imagen que por el modelo.
- Opciones de despliegue: no se documentan. Al no haber ficha de pipeline en el Hub ni formato GGUF, la integración requiere cargar el `model.safetensors` con PyTorch y un vocabulario/decodificador CTC compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-fixed100-f0k3p | 5,33 M | imagen de linea | CER 0,1576 / WER 0,4987 en dev Pinkas | MIT | Hugging Face |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k | no disponible | imagen de linea | no disponible | no disponible | Hugging Face (referenciado como base) |
| Otros modelos OCR generalistas (p. ej. basados en CRNN o vision-language) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de evaluación muy pequeño (3 páginas, 108 líneas): las métricas reportadas tienen alta varianza y no garantizan generalización.
- WER 0,4987 implica que aproximadamente la mitad de las palabras difieren; el modelo no es apto como transcripción final sin revisión humana.
- Entrenado con 108 líneas reales de adaptación y un dataset específico (Pinkas), por lo que el dominio está muy restringido.
- El calendario fijo de 100 épocas y la ausencia de selección por páginas de desarrollo sugiere que el modelo final no fue optimizado contra sobreajuste.
- Riesgo de alucinación en el sentido de sustituciones o confusiones de caracteres en escritura manuscrita ambigua (propiedad inherente a CTC en este estatus).
- No se documentan sesgos del modelo por parte del autor; no obstante, los sesgos del modelo heredan los del corpus Pinkas.
- Licencia MIT: permite uso comercial, pero el dataset fuente Pinkas tiene licencia CC-BY-4.0, por lo que las obligaciones de atribución del dataset pueden aplicar a desarrollos derivados.
- No hay ficha de pipeline, etiquetas de idioma ni documentación de preprocesado en la model card más allá de menciones a contraste estirado y decodificación greedy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-fixed100-f0k3p
- Modelo base referenciado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-f0k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log`.
