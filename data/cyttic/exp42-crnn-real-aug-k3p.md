# cyttic/exp42-crnn-real-aug-k3p

## Resumen
`cyttic/exp42-crnn-real-aug-k3p` es un checkpoint experimental de reconocimiento óptico de escritura manuscrita (readers CTC) entrenado sobre el dataset Pinkas, publicado por el usuario `cyttic` en Hugging Face. Se trata de una red convolucional recurrente (CRNN) con salida CTC, entrenada desde cero ("finetune from scratch") con semilla 42 y un conjunto de tan solo 83 líneas reales procedentes de 3 páginas del piloto Pinkas (exp42), con aumento de datos activado durante el entrenamiento.

El modelo resuelve un problema muy acotado: transcribir líneas de manuscrito histórico del corpus Pinkas. No es un modelo de propósito general ni un LLM: el metadato del Hub indica 5.329.926 parámetros de pesos y el repositorio pesa 0,0 GB (solo contiene `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento). Su relevancia es la de un artefacto de investigación reproducible: permite analizar el efecto del aumento de datos con tan pocas líneas de entrenamiento y documenta métricas de validación (CER 0,3795, WER 0,8769 sobre 108 líneas en 3 páginas).

Publicado el 3 de diciembre de 2026 y actualizado el 17 de diciembre de 2026, no registra descargas ni «likes», y la licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con decoder CTC |
| Parámetros totales | 5.329.926 (según metadatos de pesos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo safetensors publicados) |
| Idiomas soportados | no disponible en metadatos; orientado a transcripción de manuscrito del corpus Pinkas |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La model card describe un «crnn CTC reader»: una red convolucional recurrente con salida CTC, entrenada desde cero con la semilla 42 (`crnn_real_aug_k3_s42`). El entrenamiento utilizó 83 líneas reales de 3 páginas del piloto Pinkas (exp42), con aumento de datos a nivel de tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Se trata de un ajuste realizado sobre un dataset muy reducido, lo que explica tanto el tamaño reducido del checkpoint como el carácter exploratorio del experimento.

Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). No se documentan detalles sobre número de capas, dimensiones ocultas, tipo de celdas recurrentes (LSTM/GRU), decodificación especulativa ni técnicas de ajuste adicionales como RLHF o DPO: no disponible.

## Capacidades
- Reconocimiento de texto manuscrito (OCR/HTR) a nivel de línea mediante decodificación CTC.
- Transcripción greedy sobre páginas del corpus Pinkas, con contraste aplicado (contrast-stretched) en las páginas de desarrollo.
- Aumento de datos durante el entrenamiento para compensar la escasez de muestras.
- Evaluación reproducible de CER y WER mediante el archivo `dev_predictions.tsv` y `results.json`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos «thinking». No disponible.

## Casos de uso
- Transcripción de líneas manuscritas del corpus Pinkas: el modelo está entrenado específicamente con 83 líneas reales de este corpus y puede decodificar líneas con el mismo estilo y dominio.
- Investigación de culturas con pocos datos (few-shot HTR): sirve como línea base para medir el efecto del aumento de datos y del reducido número de líneas de entrenamiento en tareas de HTR.
- Reproducción de experimentos académicos: el log de entrenamiento, `results.json` y `dev_predictions.tsv` permiten reproducir la evaluación documentada (CER 0,3795; WER 0,8769 sobre 108 líneas).
- Evaluación de sistemas CTC: sirve como punto de comparación de decodificación greedy y medidas de error de carácter/palabra en manuscrito histórico.
- Prototipado de pipelines de HTR en archivos históricos: integrable como componente de un lector de líneas previo a un post-procesado lingüístico.
- Análisis del impacto del aumento de datos: el script `pinkas_augment.py` facilita experimentar con transformaciones sobre datos reales.
- Nota: no es adecuado para OCR general, documentos modernos, idiomas fuera del corpus ni aplicaciones comerciales sin permiso (licencia CC BY-NC-SA 4.0).

## Benchmarks y rendimiento
Datos publicados en la model card para las páginas de desarrollo (3 páginas, 108 líneas, «contrast-stretched», decodificación greedy):

| Conjunto | Líneas | CER | WER |
|---|---|---|---|
| Dev (3 páginas, contrast-stretched, greedy) | 108 | 0,3795 | 0,8769 |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Con 5.329.926 parámetros y pesos en safetensors, el tamaño del repo es 0,0 GB (pesos de precisión completa/FP16), por lo que debería caber en cualquier GPU de consumo; no obstante, no se detallan requisitos exactos.
- GPU recomendadas: no disponible. Un checkpoint de ~5,3M de parámetros es compatible con GPUs de consumo (por ejemplo, RTX 3060/4090) y con CPU, aunque no hay datos de throughput ni latencia.
- Opciones de despliegue: no se documentan; al ser un CRNN CTC sabido y con safetensors, se requiere un wrapper de inferencia del autor (no incluido en la información). No disponible para vLLM, llama.cpp, Ollama o TGI (no aplicables).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye modelos comparables ni resultados de referencia de otras arquitecturas CRNN/HTR.

## Limitaciones y advertencias
- Entrenado con solo 83 líneas reales de 3 páginas: altísima probabilidad de sobreajuste y generalización muy limitada fuera del corpus Pinkas.
- CER de 0,3795 y WER de 0,8769 en desarrollo: rendimiento bajo para uso en producción; el WER indica que la mayoría de palabras no se transcriben correctamente.
- Sesgos y dominio: restringido al estilo, idioma y grafía del corpus Pinkas y a las páginas contrast-stretched.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia; debe revisarse el cumplimiento en cualquier producto.
- Idiomas y contexto no especificados: no disponible.
- Metadatos incompletos (pipeline no disponible, idiomas no disponibles, 0 descargas): no dispone de validación de la comunidad.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero una decodificación CTC puede producir caracteres espurios; la salida debe post-procesarse.
- Fecha de creación/actualización en 2026 y experimento «exp42»: artefacto de investigación, no un modelo destinado a producción.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-k3p
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, The Pinkas Dataset, Zenodo 2019 (CC-BY-4.0) — no se proporciona URL directa en la información disponible.
- Repositorio, paper o demo adicionales: no disponibles.
