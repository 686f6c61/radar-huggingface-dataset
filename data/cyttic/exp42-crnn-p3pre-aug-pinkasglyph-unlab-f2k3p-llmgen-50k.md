# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k

## Resumen

`cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. Se trata de un experimento concreto (`exp42`, ejecución `letters_f2_pre_s42`, semilla 42) dentro de un proyecto piloto denominado Pinkas, orientado a la lectura de texto manuscrito hebreo.

El modelo se ha preentrenado desde cero sobre un conjunto sintético (`cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k`) y se ha evaluado sobre páginas reales de *The Pinkas Dataset* (Zenodo, 2019, licencia CC-BY-4.0). Los resultados publicados en la model card son modestos: CER de 0,2619 y WER de 0,7745 sobre tres páginas de desarrollo (108 líneas, con estirado de contraste y decodificación greedy).

Su relevancia es principalmente experimental: documenta una línea de trabajo de OCR para escritura hebrea manuscrita histórica, con aumento de datos (*augmentation*) activo en entrenamiento, y sirve como punto de partida reproductible más que como modelo listo para producción. No tiene descargas ni likes y el repositorio ocupa 0,0 GB, lo que sugiere una publicación muy reciente (28 de diciembre de 2026) y de baja exposición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 793.226 (suma de tensores de `model.safetensors`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, modelo de OCR secuencia a secuencia) |
| Tipos de cuantizacion | no disponible (solo se publica safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible como etiqueta del Hub; la tarea es lectura de texto manuscrito hebreo (Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica un *crnn CTC reader* (lector CRNN con decodificación CTC). Esto implica un extractor convolucional de características sobre la imagen de línea o página, seguido de una capa recurrente que modela la secuencia temporal de rasgos y una salida de logits por posición temporal alineada mediante CTC. El modelo se preentrena desde cero (`pretrain from scratch`) con semilla 42 y sobre el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k`, generado con un proceso de `llmgen` de 50.000 muestras (según el identificador del modelo).

El entrenamiento incluye aumento de datos activo en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`), con una configuración de "rotation fold 2" (A1). La partición de evaluación consiste en páginas retenidas de Pinkas: `Page 112_2`, `Page 127_2`, `Page 131_1`, `Page 116_2`, `Page 105_2` y `Page 113_1`. El conjunto de desarrollo se compone de 3 páginas, 108 líneas, preprocesadas con estirado de contraste y decodificación greedy. No se documenta en la información disponible el número de tokens, la composición detallada del dataset sintético ni si hubo refinamiento posterior (RLHF/DPO no aplica en un CRNN de OCR).

## Capacidades

- Reconocimiento de texto en imágenes de documentos manuscritos (transcripción línea a línea o página a página) mediante salida CTC.
- Lectura orientada a escritura hebrea manuscrita histórica, específicamente sobre páginas del corpus Pinkas.
- Alineación secuencia a secuencia sin segmentación explícita de caracteres (propia de CTC).
- Entrenado con aumento de datos geométrico y de contraste, lo que favorece cierta robustez ante variaciones de rotación y contraste.
- No se documentan capacidades de tool calling, function calling, razonamiento agéntico, visión general (solo lectura de texto), ni modo "thinking".
- Capacidades multilingües: no disponibles (el modelo se ha entrenado específicamente sobre un dominio hebreo sintético y datos Pinkas).

## Casos de uso

- Digitalización de registros históricos hebreos: aplicar el modelo sobre páginas escaneadas del corpus Pinkas para obtener transcripciones CTC línea a línea, aprovechando que ha sido entrenado específicamente sobre ese dominio.
- Extracción de texto en proyectos de humanidades digitales: servir como línea base reproductible para comparar mejoras de aumentación (`pin über augmentation`) y preprocesado (estirado de contraste).
- Evaluación de pipelines de OCR en investigación: dado que el autor publica `results.json`, `dev_predictions.tsv` y el log de entrenamiento, se puede replicar la métrica CER/WER y auditar el comportamiento del modelo.
- Detección de fallos mediante alineación CTC: analizar la distribución de probabilidad por paso temporal para marcar líneas con baja confianza y derivarlas a revisión humana.
- Generación de anotaciones preliminares a bajo coste: el modelo cabe en GPU consumer y ofrece un punto de partida para transcribir grandes lotes de páginas antes de aplicar correcciones manuales.
- Investigación en síntesis de datos y *augmentation*: usar el modelo como sonda para medir cuánto transfiere el preentrenamiento sintético (`heb-pinkasglyph-unlab-f2k3p-llmgen-50k`) a páginas reales retenidas.
- Integración en prototipos de archivo documental con licencia MIT, permitiendo uso comercial o académico sin restricciones del modelo (con las reservas del dataset fuente CC-BY-4.0).

## Benchmarks y rendimiento

| Conjunto de test | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,2619 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,7745 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K, etc. no aplican) en la información disponible. No hay comparación cuantitativa con otros sistemas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 793.226 parámetros en float32, los pesos ocupan del orden de 3,2 MB; en float16 o bfloat16, aproximadamente 1,6 MB. La memoria dominante será la de las activaciones de la red convolucional sobre imágenes página, no los pesos, por lo que conviene medirla dinámicamente según la resolución de entrada (no disponible en la model card).
- GPU recomendadas: cualquier GPU consumer es suficiente en la práctica (RTX 3060, RTX 4070, RTX 4090). En CPU también es viable un procesamiento en lote por páginas.
- GPU de datacenter (A100, H100) innecesarias por tamaño, aunque útiles para procesar grandes lotes en paralelo.
- Opciones de despliegue: el checkpoint es safetensors; para inferencia se requiere cargarlo con PyTorch u ONNX Runtime dentro del código del autor (no disponible en el registro). No hay indicaciones de soporte en vLLM, llama.cpp, Ollama o TGI (estos sistemas no están diseñados para CRNN CTC de OCR; llama.cpp/TGI sí lo tienen para modelos generativos, pero no aplican a este artefacto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / secuencia | Licencia | Estado |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k` | CRNN + CTC (OCR hebreo) | 793.226 | no disponible | MIT | Publicado, 0 descargas |
| Modelos OCR genéricos (Tesseract, TrOCR, Kraken) | SLM / reCAPTCHA / CRNN | no disponible | no disponible | varias (Apache-2.0, MIT, AGPL) | No comparables cuantitativamente aquí |
| Modelos comparables en hocr.sacred/Aleph | OCR hebreo manuscrito | no disponible | no disponible | no disponible | No disponibles |

No se dispone de resultados de sistemas comparables publicados en la información proporcionada; una comparación rigurosa requeriría evaluar Tesseract, TrOCR y Kraken sobre las mismas tres páginas de desarrollo (108 líneas, CER/WER en las mismas condiciones de estirado de contraste y decodificación greedy).

## Limitaciones y advertencias

- El rendimiento publicado (CER 0,2619; WER 0,7745) es aún lejano a un uso productivo sin revisión humana; el WER superior a 0,77 indica que la mayoría de palabras se transcriben con algún error.
- La evaluación se ha hecho sobre un conjunto de desarrollo muy pequeño: 3 páginas y 108 líneas, con contraste estirado y decodificación greedy, lo que no permite extrapolar a corpus distintos (según la model card, "contrast-stretched, greedy").
- La información disponible es muy escasa: no consta el detalle de la arquitectura (nº de capas convolucionales, dimensión oculta, tipo de recurrencia LSTM/GRU), ni los datos de entrenamiento (número de muestras, composición, idioma real del texto generado), ni el preprocesado exacto.
- El modelo está especializado en escritura hebrea manuscrita y, probablemente, en el dominio visual de Pinkas; no se debe asumir transferencia a otras escrituras o fuentes impresas.
- La licencia MIT del modelo no cubre el dataset de origen: *The Pinkas Dataset* está publicado bajo CC-BY-4.0 y exige atribución (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). El uso comercial combinado con datos Pinkas debe respetar esa atribución.
- Riesgo de sesgo derivado de un entrenamiento sintético con un generador (`llmgen`) y un aumentador que pueden no representar la variabilidad real de estilos manuscritos.
- No hay garantía de mantenimiento ni soporte: el repositorio es un experimento con 0 descargas, 0 likes y fecha de creación 28 de diciembre de 2026, actualizado minutos después.
- No hay ninguna promesa de una "ventana de contexto" ni de capacidades generativas; cualquier integración debe modelar el artefacto como un lector OCR, no como un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f2k3p-llmgen-50k
- Conjunto sintético citado (referencia en la model card): `cyttic/heb-pinkasglyph-unlab-f2k3p-llmgen-50k` (enlace directo no disponible)
- *The Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0), referenciado en la model card; enlace directo a Zenodo no disponible
- Archivos publicados junto a los pesos: `model.safetensors`, `results.json`, `dev_predictions.tsv`, `train log` (accesibles en la pestaña "Files and versions" del repositorio)
- Código de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (repositorio no disponible)
