# cyttic/exp42-crnn-p3augft-aug-cleansim-f2k3p

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-cleansim-f2k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el contexto del proyecto experimental "Pinkas pilot (exp42)". Está especializado en la lectura de líneas de texto manuscrito procedentes del *Pinkas Dataset* (documentos históricos judíos), no en generación de texto general.

Es un resultado de ajuste fino (finetune) a partir del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k`, entrenado con semilla 42 y sobre 83 líneas reales del Pinkas repartidas en 3 páginas de adaptación. El entrenamiento incluyó aumento de datos (rotación A1 fold 2) mediante el script `exp42_pinkas/pinkas_augment.py`.

Su relevancia es puramente de investigación aplicada: documenta un experimento reproducible de adaptación de un lector CRNN-CTC a un dominio manuscrito altamente específico, con métricas de desarrollo publicadas (CER 0,1458 y WER 0,4642 en 3 páginas y 108 líneas). No es un modelo de propósito general y no debe evaluarse como un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por lineas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dominio: texto manuscrito del Pinkas Dataset) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar: capas convolucionales que extraen rasgos de la imagen de línea manuscrita, seguidas de capas recurrentes y una cabeza de salida con pérdida CTC para alinear secuencias de caracteres sin segmentación previa. El checkpoint parte de `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k` y se ajusta con 83 líneas reales del Pinkas, 3 páginas de adaptación, semilla 42 y aumento de datos con rotación (A1, fold 2). Las páginas retenidas para evaluación son `pinkas:Page 112_2`, `pinkas:Page 127_2`, `pinkas:Page 131_1`, `pinkas:Page 116_2`, `pinkas:Page 105_2` y `pinkas:Page 113_1`.

El entrenamiento se realizó con el script `exp42_pinkas/pinkas_augment.py` y se publica el log de entrenamiento junto al checkpoint. No se especifica el número de tokens ni la composición detallada del dataset más allá de la referencia al *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). No hay información sobre RLHF ni DPO, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre el dominio Pinkas.
- Decodificación CTC greedy en evaluación (así se reportan las métricas de desarrollo).
- Adaptación a un dominio documental concreto con muy pocos datos (83 líneas).
- Robustez al aumento de datos de rotación durante el entrenamiento.
- No soporta tool calling ni function calling.
- No es un modelo conversacional ni de agentes.
- No dispone de capacidades multimodales generales (visión de imágenes arbitrarias) fuera del dominio OCR para el que fue entrenado.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Digitalización de manuscritos históricos del *Pinkas Dataset*: el modelo está específicamente ajustado a este corpus (83 líneas de 3 páginas de adaptación), por lo que es adecuado para transcripción exploratoria de líneas en ese dominio concreto.
- Investigación en OCR histórico: reproduce el experimento `exp42` con semilla fija, aumento de datos y partición de validación documentada, útil para comparaciones reproducibles.
- Evaluación de pipelines CRNN-CTC: sirve como referencia de métricas (CER 0,1458 / WER 0,4642 en 108 líneas) frente a otros modelos de reconocimiento de escritura manuscrita.
- Prototipado de adaptación de dominio con datos limitados: demuestra el efecto de ajustar un CRNN preentrenado con solo 83 líneas reales más aumento por rotación.
- Análisis documental en entornos de investigación: permite medir el impacto del aumento de datos A1 fold 2 en el rendimiento sobre páginas retenidas específicas.
- Generación de predicciones de línea para revisión manual: el repo incluye `dev_predictions.tsv`, útil para auditar errores sobre las páginas de validación.

## Benchmarks y rendimiento

| Conjunto | Metricas | Modo |
|---|---|---|
| Dev pages (3 paginas, 108 lineas, contrast-stretched) | CER 0,1458 / WER 0,4642 | Greedy, decodificacion CTC |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, algo coherente con la naturaleza OCR del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (5,33 M de parámetros, muy por debajo de lo que requiere un LLM típico; un modelo así suele ejecutarse en CPU y GPUs modestas, pero no se proporciona dato oficial).
- GPU recomendadas: no disponibles explícitamente; por tamaño de red, cualquier GPU consumer o incluso CPU sería suficiente en principio, pero no consta verificación.
- Cabe en GPU consumer: probablemente sí por tamaño de parámetros, sin confirmación oficial.
- Opciones de despliegue: no disponibles; el repo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sin pipeline de inferencia auto-contenido en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-cleansim-f2k3p | 5.329.926 | no disponible (OCR por linea) | CER 0,1458 / WER 0,4642 en 3 paginas, 108 lineas (greedy) | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información de referencia de modelos comparables del mismo autor o de la misma tarea con métricas equiparables que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; el modelo está fuertemente sesgado al dominio Pinkas y a las 3 páginas de adaptación.
- Riesgo de alucinación en OCR: con WER de 0,4642, más de 4 de cada 10 palabras presentan errores en el conjunto de desarrollo, por lo que no es adecuado para transcripción fiable sin revisión humana.
- Limitación de dominio: 83 líneas reales de adaptación y aumento con una única transformación (rotación A1 fold 2), lo que restringe la generalización fuera del corpus Pinkas.
- No hay ventana de contexto textual ni idiomas declarados; el comportamiento en otros manuscritos no está verificado.
- Licencia MIT: permite uso comercial del modelo, pero el *Pinkas Dataset* del que proviene el entrenamiento está bajo CC-BY-4.0 y debe atribuirse.
- Caveat de producción: el repo no incluye pipeline de inferencia ni guion de evaluación, y las métricas se reportan solo en un conjunto de desarrollo pequeño (3 páginas, 108 líneas).
- Modelo experimental ("Pinkas pilot exp42"): sin garantías de mantenimiento ni de estabilidad más allá del experimento publicado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleansim-f2k3p
- Paper del dataset: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0).
- Checkpoint base: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleansim-f2k3p-llmgen-50k` (referenciado en la model card).
- Repositorio de código/scripts: no disponible en la información.
- Demos: no disponibles.
