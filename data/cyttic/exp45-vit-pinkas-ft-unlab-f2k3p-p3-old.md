# cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old

## Resumen

`exp45-vit-pinkas-ft-unlab-f2k3p-p3-old` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) basado en Vision Transformer con cabeza CTC, desarrollado por el usuario `cyttic`. Se trata de un ajuste fino (finetune) del checkpoint previo `cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3`, entrenado con 83 líneas reales del corpus Pinkas (manuscritos históricos hebreos) y semilla 42. El modelo forma parte de la serie experimental "exp45" del autor, orientada a la lectura automática de documentos históricos.

El problema que resuelve es la transcripción de líneas manuscritas del dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0) mediante un pipeline de visión + CTC. Con 88,5 millones de parámetros y un repositorio de 0,4 GB, es un modelo compacto pensado para investigación en HTR más que para despliegue generalista. Su relevancia es limitada fuera del ámbito de la transcripción de manuscritos históricos, ya que no es un modelo de lenguaje generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto manuscrito |
| Parámetros totales | 88.496.664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas, presumiblemente hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT con salida CTC (*Connectionist Temporal Classification*), una arquitectura habitual en HTR que permite alinear secuencias de caracteres con imágenes de líneas de texto sin necesidad de segmentación previa a nivel de carácter. El checkpoint es un finetune del modelo `cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3`, entrenado con 83 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación, con semilla 42.

El entrenamiento utilizó aumentación de datos en tiempo de ejecución (`exp42_pinkas/pinkas_augment.py`), con un esquema de validación cruzada A1 *rotation fold 2*. Las páginas reservadas para evaluación (*held-out*) fueron pinkas:Page 112_2, Page 127_2, Page 131_1, Page 116_2, Page 105_2 y Page 113_1. El conjunto de desarrollo consta de 3 páginas (108 líneas) con contraste estirado y decodificación voraz (*greedy*). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de imagen (HTR) mediante decodificación CTC.
- Transcripción de manuscritos históricos del corpus Pinkas.
- Procesamiento de imágenes con aumentación de datos durante el entrenamiento (rotación, contraste).
- No soporta generación de texto libre, razonamiento, código ni matemáticas: no es un modelo de lenguaje.
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se limita al corpus Pinkas.
- No dispone de modo *thinking*, visión generalista, audio ni otras modalidades.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas del corpus Pinkas, útil para proyectos de preservación documental que necesiten convertir imágenes de páginas en texto indexable.
- Investigación en HTR: sirve como checkpoint base o de comparación para experimentos de reconocimiento de escritura manuscrita con arquitecturas ViT+CTC.
- Evaluación de técnicas de aumentación: al haberse entrenado con aumentación explícita (rotación, contraste), puede usarse para estudiar el impacto de estas técnicas en la tasa de error de carácter (CER).
- Validación de pipelines de preprocesado: el modelo permite medir cómo afectan variaciones de contraste y rotación a la transcripción, gracias a la configuración de evaluación con contraste estirado.
- Benchmark interno de la serie exp45: sirve para comparar variantes de la familia `exp45-vit-pinkas` (pre-entrenamiento, finetune, distintas semillas).
- Prototipado académico de lectura de manuscritos hebreos: con 88,5 M de parámetros y 0,4 GB, es ligero enough para experimentar en una GPU de gama media en entornos de investigación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1717 |
| WER (Word Error Rate) | 0,5433 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88,5 M de parámetros en safetensors (0,4 GB de repo), la inferencia en precisión completa requiere aproximadamente 0,4-0,7 GB de VRAM, más el coste de procesar las imágenes de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, con holgura.
- Opciones de despliegue: no se especifican en la model card; al ser un ViT+CTC en safetensors, sería desplegable con PyTorch o Transformers si el código de inferencia está disponible (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, los modelos HTR basados en ViT+CTC (por ejemplo, variantes de TrOCR o modelos específicos de manuscritos históricos) suelen oscilar entre 60 y 300 millones de parámetros, pero no se han encontrado datos concretos para establecer una comparativa rigurosa con este checkpoint.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp45-vit-pinkas-ft-unlab-f2k3p-p3-old | 88,5 M | no aplica | MIT | Hugging Face |
| Alternativas HTR ViT+CTC | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente con 83 líneas del corpus Pinkas, por lo que su generalización a otros manuscritos o estilos caligráficos es muy limitada.
- Riesgo de alucinación: en HTR, el equivalente es la inserción de caracteres espurios; el CER de 0,1717 y el WER de 0,5433 en desarrollo indican una tasa de error considerable para producción.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa contexto textual ni soporta instrucciones. El idioma de entrenamiento no está declarado explícitamente.
- Restricciones de licencia: la licencia del modelo es MIT, pero el corpus Pinkas subyacente es CC-BY-4.0, por lo que el uso de los datos de entrenamiento requiere atribución.
- Caveat para producción: el nombre del checkpoint incluye "old" y forma parte de una serie experimental; no hay garantías de mantenimiento, documentación de inferencia ni pipeline declarado en el Hub.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f2k3p-p3-old
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f2k3p-p3
- Dataset Pinkas (Zenodo 2019, CC-BY-4.0): referencia citada en la model card; no se proporciona URL directa en la información disponible.
