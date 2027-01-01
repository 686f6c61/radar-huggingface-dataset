# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR manuscrito) desarrollado por el usuario `cyttic` dentro de la serie experimental «Pinkas pilot» (exp42), en la ejecución `read_f2_pre_s42`. No es un modelo de lenguaje generativo: es un lector CRNN con decodificación CTC entrenado para transcribir líneas manuscritas del corpus Pinkas (documentos históricos hebreos de registro comunitario), utilizando un conjunto sintético propio generado con LLM (`cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k`).

El modelo parte de un entrenamiento desde cero (pretrain from scratch) con semilla 42 y aumento de datos activado en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`, pliegue A1 de rotación 2). Su relevancia es metodológica: documenta una receta reproducible de OCR para escritura histórica con métricas abiertas (CER 0.2383 y WER 0.6966 en dev) y licencia MIT, aunque sus resultados actuales están lejos de ser aptos para producción.

El repositorio ocupa 0.0 GB y contiene pesos en safetensors, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento. El número de parámetros publicado en los metadatos del Hub es de 5.329.926.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con cabecera y decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de líneas, no de contexto textual) |
| Tipos de cuantización | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible en los metadatos del Hub; la tarea es transcripción de escritura manuscrita hebrea del corpus Pinkas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura indicada en la model card es un lector CRNN con pérdida CTC: un extractor convolucional de características seguido de una capa recurrente y una salida secuencial decodificada con CTC. El entrenamiento se realizó desde cero (`pretrain from scratch`) con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k`, con aumento de datos activado durante el entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py` (pliegue A1 de rotación 2).

El conjunto de evaluación separado está formado por seis páginas reservadas del corpus Pinkas: Page 112_2, Page 127_2, Page 131_1, Page 116_2, Page 105_2 y Page 113_1. La validación de desarrollo se midió sobre 3 páginas y 108 líneas, con contraste estirado y decodificación greedy. La model card no especifica número de tokens de entrenamiento, composición del dataset, ni si se usaron técnicas de RLHF o DPO (no aplicables a un modelo de reconocimiento). La fuente de datos real es el corpus Pinkas de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (OCR manuscrito) sobre líneas de escritura histórica del corpus Pinkas.
- Transcripción de escritura hebrea histórica con vocabulario de registros comunitarios.
- Decodificación CTC greedy sobre imágenes de línea.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; el entrenamiento se ha realizado sobre datos del corpus Pinkas.
- Generación de texto libre, código, matemáticas, visión general, modo thinking o audio: no disponible; el modelo es un lector OCR, no un LLM.

## Casos de uso

- Investigación en OCR de escritura histórica: el modelo sirve como línea base reproducible (semilla 42, augmentación documentada, conjunto sintético público) para comparar recetas de CRNN+CTC frente a otras aproximaciones en documentos hebreos del corpus Pinkas.
- Digitalización asistida de registros comunitarios judíos históricos: se usaría como primer lector de líneas para transcripción preliminar a revisar manualmente, dado el WER de 0.6966, demasiado alto para transcripción automática sin supervisión.
- Generación de datos sintéticos y evaluación de pipelines: el dataset sintético `heb-pinkasglyph-cleanread-f2k3p-llmgen-50k` y el modelo permiten medir cuánto de la transferencia del sintético al real se consigue (validación sobre páginas reservadas del Pinkas).
- Estudio de aumento de datos para escritura manuscrita: la receta de augmentación (rotación, pliegue A1) se puede reproducir y aislar para cuantificar su efecto en CER/WER sobre condiciones reales de escaneado.
- Componente de un pipeline de OCR documental: se integraría como módulo de reconocimiento de línea tras la segmentación de páginas y líneas, siempre con umbralización de confianza y revisión humana posterior.
- Reproducibilidad y auditoría científica: el repositorio incluye `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, lo que permite auditar predicciones línea a línea y reproducir la evaluación (3 páginas dev, 108 líneas).

## Benchmarks y rendimiento

| Evaluación | Conjunto | Métrica | Valor |
|---|---|---|---|
| Dev greedy, contraste estirado | 3 páginas, 108 líneas | CER | 0.2383 |
| Dev greedy, contraste estirado | 3 páginas, 108 líneas | WER | 0.6966 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks) en la información disponible; no aplican, al ser un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 5.329.926 parámetros (≈21 MB en fp32), el modelo cabe holgadamente en cualquier GPU de consumo, incluso en CPU.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU reciente, incluida una RTX 3060/4090 o una GPU integrada, es suficiente.
- Cabe en GPU de consumo: sí, por tamaño (≈5,3 M de parámetros); no se publican mediciones de memoria en tiempo de ejecución.
- Opciones de despliegue: no disponible en la information del Hub; solo se distribuyen pesos safetensors sin script de inferencia documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La búsqueda no ha proporcionado otros modelos comparables de OCR manuscrito hebreo del corpus Pinkas con los que confrontar parámetros, contexto, rendimiento y licencia.

| Modelo | Parámetros | Codificación | Licencia | Flujo de datos | Puntuación |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k | 5.329.926 | MIT | CRNN+CTC | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad insuficiente para uso productivo sin revisión humana: CER 0.2383 y WER 0.6966 sobre 108 líneas de desarrollo implican que más de dos tercios de las palabras se transcriben de forma incorrecta.
- Sesgo de dominio: el modelo está entrenado y validado exclusivamente sobre el corpus Pinkas y sobre un conjunto sintético generado con LLM; su comportamiento fuera de ese dominio (otras manos, idiomas, tipografías o resoluciones) no está documentado.
- Riesgo de alucinación en el sentido de OCR: la decodificación CTC greedy puede producir inserciones y sustituciones de caracteres sin señal de confianza calibrada en el repositorio.
- Limitaciones de idioma: los metadatos del Hub no declaran idiomas soportados; la model card solo describe el uso sobre escritura hebrea histórica del corpus Pinkas.
- Licencia: MIT para los pesos, pero los datos fuente del corpus Pinkas son CC-BY-4.0 (Zenodo 2019), lo que exige atribución si se redistribuyen derivados del conjunto de datos.
- Restricciones de uso comercial: MIT permite uso comercial, pero no se garantiza el rendimiento ni la exactitud del modelo; no hay garantía de idoneidad para decisiones con impacto.
- Sin pipeline ni script de inferencia publicados: el repositorio solo contiene pesos y artefactos de evaluación, sin código de carga ni preprocesado documentado en la información del Hub.
- Tamaño del conjunto de validación pequeño (3 páginas, 108 líneas): las métricas tienen alto margen de error estadístico.
- Metadatos incompletos: el tamaño del repositorio figura como 0.0 GB, lo que puede indicar que los artefactos no están correctamente contabilizados o incompletos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f2k3p-llmgen-50k
- Conjunto de datos sintético citado (no disponible URLilla directa en la información): `cyttic/heb-pinkasglyph-cleanread-f2k3p-llmgen-50k`
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible URL directa en la información proporcionada.
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (train log), `exp42_pinkas/pinkas_augment.py` (referenciado en la model card).
