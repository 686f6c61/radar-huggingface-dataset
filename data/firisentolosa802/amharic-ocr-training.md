# firisentolosa802/amharic-ocr-training

## Resumen

`amharic-ocr-training` es un repositorio de entrenamiento publicado por el usuario firisentolosa802 en Hugging Face, dedicado a un modelo de reconocimiento óptico de caracteres (OCR) para amhárico basado en la arquitectura VGG + BiLSTM + CTC. El repositorio ocupa 102,5 GB e incluye un historial de validación que se actualiza automáticamente tras cada época de entrenamiento, con métricas de pérdida, exactitud, WER y CER.

Se trata de un trabajo experimental en curso: ha completado cinco épocas visibles en la model card, alcanzando un 45,31 % de exactitud y un CER de 0,1065 en la época 5. No tiene descargas ni likes, no declara licencia ni idiomas, y no especifica pipeline en Hugging Face. Es relevante ahora porque documenta un esfuerzo abierto por construir OCR para un idioma con recursos limitados como el amhárico, aunque su estado es claramente preliminar.

No hay información sobre parámetros totales, longitud de contexto, cuantización ni formato de pesos más allá de lo que se deduce del tipo de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VGG + BiLSTM + CTC (reconocimiento de texto en imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a amhárico según el nombre y la model card) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card indica explícitamente la arquitectura VGG + BiLSTM + CTC, un esquema clásico de reconocimiento de texto en escenas e imágenes: una red convolucional tipo VGG extrae características visuales, una BiLSTM modela la secuencia temporal de características y la CTC permite alinear secuencias de texto sin segmentación previa de caracteres. No se detalla el número de capas, canales, tamaño de vocabulario ni dimensiones ocultas.

El entrenamiento se documenta época a época. En la época 1 la pérdida de validación fue 0,597060, con exactitud del 37,8328 %, WER de 0,462780 y CER de 0,142045; en la época 2 pasó a 0,512452 de pérdida, 42,6527 % de exactitud, WER 0,422589 y CER 0,117549; la época 3 solo registra pérdida (0,482650), sin métricas de exactitud, WER ni CER; en la época 4 la pérdida bajó a 0,468610 con 44,9070 % de exactitud, WER 0,401165 y CER 0,107159; y en la época 5 la pérdida fue 0,470108 con 45,3081 % de exactitud, WER 0,398286 y CER 0,106498. No se indica el tamaño del corpus, la composición del dataset, ni si hubo procesos de aumento de datos, RLHF o DPO (poco habituales en OCR). Tampoco se especifica el número de pasos globales por época más allá de los 17.906 pasos registrados en la época 1 (un múltiplo consistente de unos 17.906 pasos por época).

## Capacidades

- Reconocimiento de texto en imágenes (OCR) para amhárico, según el objetivo declarado en el nombre y la model card.
- Salida a nivel de secuencia mediante CTC (no requiere segmentación previa de caracteres).
- Evaluación con métricas WER y CER, adecuadas para transcripción de texto.
- No se documentan capacidades de generación de texto libre, razonamiento, visión más allá del OCR, tool calling, agentes ni modo thinking.
- No se declara soporte multilingüe; el idioma objetivo aparente es el amhárico.

## Casos de uso

- Digitalización de documentos históricos en amhárico: el modelo puede transcribir manuscritos o impresos escaneados mediante el pipeline VGG + BiLSTM + CTC, aunque el CER de 0,1065 actual exige revisión humana posterior.
- Extracción de texto de carteles y rótulos en imágenes de calle para proyectos de accesibilidad o cartografía, usando el OCR como paso previo a un traductor o índice de búsqueda.
- Normalización de formularios administrativos escaneados en amhárico: aplicar el modelo para obtener texto bruto y post-procesar con reglas o un corrector ortográfico.
- Conjunto de datos de entrenamiento para modelos de OCR más grandes: el repositorio de 102,5 GB y su historial de validación pueden servir como referencia de reproducibilidad y de curvas de aprendizaje.
- Investigación en OCR de lenguas de bajos recursos: base para comparar arquitecturas VGG + BiLSTM + CTC frente a alternativas transformer en etíope/amhárico.
- Prototipos de lectura asistida en aplicaciones móviles o web para usuarios que necesitan digitalizar textos en amhárico, siempre con verificación humana por la exactitud actual inferior al 50 %.

## Benchmarks y rendimiento

Datos de validación publicados en la model card (métricas en conjunto de validación, no benchmarks estándar comparables con MMLU, HumanEval o GSM8K):

| Epoch | Global step | Validation loss | Accuracy | WER | CER |
|---:|---:|---:|---:|---:|---:|
| 1 | 17906 | 0,597060 | 37,8328 % | 0,462780 | 0,142045 |
| 2 | 35812 | 0,512452 | 42,6527 % | 0,422589 | 0,117549 |
| 3 | 53718 | 0,482650 | no disponible | no disponible | no disponible |
| 4 | 71624 | 0,468610 | 44,9070 % | 0,401165 | 0,107159 |
| 5 | 89530 | 0,470108 | 45,3081 % | 0,398286 | 0,106498 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas de la tabla corresponden a validación interna del propio entrenamiento y no son directamente comparables con otros modelos sin conocer el dataset de evaluación.

## Requisitos de hardware

- El tamaño del repositorio es de 102,5 GB (probablemente checkpoints y datos de entrenamiento), por lo que el almacenamiento necesario para clonar o descargar completo es elevado.
- VRAM para inferencia: no disponible; no se especifican parámetros ni formato de pesos. Un modelo VGG + BiLSTM + CTC típico suele caber en GPU de consumo (8–16 GB), pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. No se indican A100, H100, RTX 4090 ni otras.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada; no se declaran parámetros, licencia, contexto ni benchmarks que permitan una comparación técnica rigurosa con alternativas como TrOCR, CRNN o modelos OCR basados en transformer para amhárico. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Exactitud baja: 45,3081 % en la época 5, con WER de 0,398286 y CER de 0,106498; insuficiente para uso en producción sin revisión humana.
- Entrenamiento en curso: la model card se actualiza época a época y la época 3 carece de métricas de exactitud, WER y CER, lo que sugiere un registro incompleto.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución; es necesario contactar con el autor.
- Idiomas no declarados en los metadatos de Hugging Face; el objetivo aparente es el amhárico, pero no hay confirmación formal.
- Sin pipeline declarado en Hugging Face ni formato de pesos documentado, lo que dificulta su carga directa con bibliotecas estándar.
- Riesgo de sobreajuste o sesgo por un dataset no documentado (composición, fuentes, dominios de imagen desconocidos).
- Tamaño del repositorio de 102,5 GB: coste elevado de descarga y almacenamiento para un modelo en fase temprana.

## Enlaces

- Hugging Face: https://huggingface.co/firisentolosa802/amharic-ocr-training
- Historial de validación (CSV): training_history/validation_history.csv (referenciado en la model card)
- Historial de validación (JSON): training_history/validation_history.json (referenciado en la model card)
