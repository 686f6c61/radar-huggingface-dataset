# cyttic/exp42-crnn-p3ft-f0k3p

## Resumen

exp42-crnn-p3ft-f0k3p es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor cyttic dentro del proyecto experimental exp42. Se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`, entrenado sobre 108 líneas reales del corpus Pinkas, un conjunto de manuscritos históricos hebreos. El modelo no es un modelo de lenguaje generativo, sino un lector de líneas de texto especializado en transcripción de escritura manuscrita histórica.

El modelo resuelve el problema de la transcripción automática de líneas de manuscritos del corpus Pinkas, un dataset académico publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana bajo licencia CC-BY-4.0. Con 5.329.926 parámetros, es un modelo compacto orientado a una tarea muy concreta: la lectura CTC de líneas de texto con tipografía manuscrita histórica. Su relevancia es limitada fuera del ámbito de la investigación en OCR histórico, ya que no soporta generación de texto, razonamiento ni tool calling.

La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face. No se han publicado resultados de benchmarks comparativos, idiomas soportados ni detalles de arquitectura más allá de la designación CRNN CTC.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por líneas, no de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre corpus Pinkas de manuscritos hebreos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un CRNN con decodificación CTC, una arquitectura clásica para OCR de líneas de texto que combina capas convolucionales para la extracción de características visuales con capas recurrentes para modelar la secuencia de caracteres, y una capa CTC para alinear la salida con la transcripción sin necesidad de segmentación explícita. El modelo parte de un checkpoint previo (`cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k`) y se ajusta finamente sobre 108 líneas reales de 3 páginas de adaptación del corpus Pinkas, con semilla 42.

El entrenamiento se realizó sin aumentación de datos en tiempo de entrenamiento (train-time augmentation: off) y con un esquema de validación cruzada por pliegues de rotación (A1 rotation fold 0). Las páginas de retención (held-out) fueron pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo (dev) consta de 3 páginas y 108 líneas, con estiramiento de contraste y decodificación greedy. Los datos de entrenamiento provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0). No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF/DPO, ya que no es un modelo generativo.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de línea sobre manuscritos históricos del corpus Pinkas.
- Transcripción de secuencias de texto mediante decodificación CTC con estrategia greedy.
- Especialización en tipografía manuscrita histórica hebrea (Pinkas), no en texto impreso genérico.
- No soporta generación de texto libre, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles; el modelo está entrenado sobre un corpus específico.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá del OCR de líneas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo transcribe líneas de texto del corpus Pinkas, adecuado para proyectos de preservación digital que trabajen con este dataset concreto.
- Investigación en OCR histórico: sirve como punto de partida o baseline para experimentos de ajuste fino sobre manuscritos con tipografía similar, dado su tamaño reducido y licencia MIT.
- Transcripción asistida en archivos y bibliotecas: puede integrarse en flujos de trabajo de transcripción de líneas de manuscritos Pinkas, con revisión humana posterior dada su tasa de error.
- Evaluación de técnicas de adaptación de dominio: al ser un finetune sobre 108 líneas, es útil para estudiar el efecto del ajuste fino con pocos datos en OCR de manuscritos.
- Reproducción de experimentos académicos: el modelo incluye results.json, dev_predictions.tsv y el log de entrenamiento, lo que facilita la reproducibilidad en investigación.
- Prototipado de pipelines de OCR con CRNN+CTC: su tamaño de 5,3 millones de parámetros permite desplegarlo en entornos con recursos limitados para pruebas de concepto.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2662 |
| WER (Word Error Rate) | 0,7117 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado el tamaño de 5,3 millones de parámetros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU para inferencia por líneas.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo safetensors de PyTorch, requeriría un wrapper de inferencia propio o adaptación a frameworks de OCR. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (OCR CRNN+CTC sobre corpus Pinkas) con los que establecer una comparación de parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre 108 líneas de 3 páginas del corpus Pinkas; su generalización a otros manuscritos o tipografías es muy limitada.
- El CER de 0,2662 y el WER de 0,7117 indican una tasa de error elevada; no es adecuado para producción sin revisión humana.
- No se dispone de información sobre sesgos conocidos, pero al ser un modelo de OCR especializado, los sesgos estarían ligados a la distribución del corpus Pinkas.
- Riesgo de alucinación: en modelos CTC no aplica el concepto de alucinación generativa, pero sí puede producir transcripciones incorrectas en líneas con tipografía no vista.
- Limitaciones de idioma: no se especifican idiomas soportados; el corpus Pinkas es de manuscritos hebreos históricos.
- Restricciones de licencia: el modelo se distribuye bajo licencia MIT, lo que permite uso comercial, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que requiere atribución.
- Caveat para producción: la licencia MIT del modelo no exime de cumplir la atribución CC-BY-4.0 del dataset de entrenamiento en productos derivados.
- No se dispone de información sobre el pipeline de Hugging Face ni sobre el formato de entrada esperado (imágenes de líneas), lo que dificulta su uso directo sin documentación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k3p
- Modelo base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k3p-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
