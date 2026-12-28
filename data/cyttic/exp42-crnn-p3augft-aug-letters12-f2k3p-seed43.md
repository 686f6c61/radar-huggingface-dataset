# cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p-seed43` es un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario cyttic en el ámbito del proyecto experimental "exp42" (Pinkas pilot). Está entrenado para el reconocimiento de texto manuscrito en las páginas del dataset Pinkas, un corpus histórico de registros manuscritos publicado en Zenodo en 2019.

Se trata de un fine-tuning de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` con la semilla 43, sobre 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación. Incorpora aumento de datos durante el entrenamiento (rotación, entre otras transformaciones) y emplea decodificación greedy en la evaluación.

Con 5.329.926 parámetros de pesos completos, es un modelo ligero orientado a la transcripción de texto histórico manuscrito, con licencia MIT y pesos en formato safetensors. Su interés radica en la aplicación de técnicas de aumento de datos (letters12, rotación, glyph augmentation) a un dominio muy específico de documentos históricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (Convolutional Recurrent Neural Network) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, un esquema clásico para reconocimiento de texto en imágenes que combina capas convolucionales para la extracción de características visuales, capas recurrentes para modelar las secuencias y una capa CTC para la alineación entre imágenes y transcripciones, sin necesidad de segmentación explícita a nivel de carácter.

El modelo parte de un checkpoint previo (`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`) y se somete a fine-tuning con la semilla 43 sobre 83 líneas reales del dataset Pinkas, correspondientes a 3 páginas de adaptación. Durante el entrenamiento se aplica aumento de datos activado (módulo `exp42_pinkas/pinkas_augment.py`), incluyendo rotación según el denominado "A1 rotation fold 2" y un esquema de aumento identificado como `aug-letters12`. Las páginas retenidas como held-out son pinkas:Page 112_2, pinkas:Page 127_2, pinkas:Page 131_1, pinkas:Page 116_2, pinkas:Page 105_2 y pinkas:Page 113_1.

No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre la composición completa del dataset o el uso de RLHF/DPO, ya que el modelo se entrena con supervisión directa CTC.

## Capacidades

- Reconocimiento de texto manuscrito en imágenes de documentos históricos (líneas de texto).
- Transcripción de líneas mediante decodificación CTC y búsqueda greedy.
- Manejo de variabilidad en escritura gracias a las técnicas de aumento de datos aplicadas en entrenamiento.
- Salida de predicciones alineadas (el repositorio incluye `dev_predictions.tsv`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión general fuera del OCR ni capacidades multimodales.

## Casos de uso

- Digitalización de registros históricos: transcribir líneas manuscritas de libros de registro antiguos (como el corpus Pinkas) para facilitar su indexación y consulta.
- Extracción de datos estructurables a partir de documentos escaneados: alimentar pipelines de OCR que convierten imágenes de archivo en texto plano.
- Investigación en humanidades digitales: procesar colecciones de manuscritos para su posterior análisis filológico o histórico.
- Etiquetado y revisión asistida: emplear las predicciones del modelo como primera pasada que un transcriptor humano corrige, reduciendo el esfuerzo manual.
- Validación de técnicas de aumento de datos: servir como referencia reproducible (misma semilla 43) para experimentar con esquemas de aumento sobre datos históricos.
- Integración en un pipeline de reconocimiento más amplio: actuar como módulo de lectura de líneas combinado con detectores de líneas y modelos de lenguaje para post-procesado.

## Benchmarks y rendimiento

Datos publicados en la model card sobre páginas de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Conjunto | CER | WER |
|---|---|---|
| Dev (3 páginas, 108 líneas) | 0.1503 | 0.4912 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida dado el tamaño (5,3 M parámetros); en FP32 no supera ~21 MB de pesos, y en FP16 ~11 MB, por lo que puede ejecutarse en prácticamente cualquier GPU.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3090, RTX 2060, e incluso GPU integradas) es más que suficiente; A100 o H100 no son necesarias.
- Compatibilidad con consumer GPU: sí, sin restricciones prácticas.
- Opciones de despliegue: no se documentan frameworks específicos; al estar los pesos en safetensors, es compatible con implementaciones de PyTorch. Para despliegue se requeriría exportar el modelo y definir un pipeline de OCR (detección de líneas + reconocimiento).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Licencia | Notas |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p-seed43` | 5.329.926 | CRNN + CTC | MIT | Fine-tuning sobre Pinkas, CER dev 0.1503 |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` | No disponible | CRNN + CTC | No disponible | Checkpoint base del fine-tuning |
| Otros modelos OCR históricos (p. ej. Kraken, Calamari) | No disponible | CRNN/CNN + CTC | Varía | Alternativas genéricas para OCR manuscrito; no disponibles en la información proporcionada |

No se dispone de comparativas cuantitativas directas con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado en el dominio Pinkas; su rendimiento fuera de ese corpus no está documentado y probablemente degrade.
- WER de 0.4912 en dev indica una tasa de error elevada a nivel de palabra, con CER de 0.1503; requiere revisión humana para uso en producción.
- El entrenamiento se realizó con solo 83 líneas reales, lo que limita la robustez y generalización.
- No se documentan sesgos conocidos ni idiomas soportados (posiblemente hebreo histórico por la naturaleza del corpus, pero no está confirmado en la información).
- Riesgo de alucinación en la transcripción inherente a los modelos CTC en textos degradados o con ruido.
- Licencia MIT: permite uso comercial, pero el dataset Pinkas subyacente está bajo CC-BY-4.0, lo que conviene verificar según el uso final.
- Tamaño del repo de 0.0 GB según el Hub; no se confirman archivos de configuración del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-letters12-f2k3p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (referencia citada): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
- Repositorio/paper del dataset: no disponible en la información proporcionada.
