# cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed44

## Resumen

`exp42-crnn-hhdaugft-aug-f1k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` en el marco de su proyecto experimental "Pinkas pilot" (exp42). El modelo se especializa en la lectura de líneas de texto manuscrito hebreo procedentes del conjunto de datos Pinkas, un corpus de manuscritos históricos publicado en Zenodo en 2019 por Rabaev, Kurar Barakat y El-Sana bajo licencia CC-BY-4.0.

Se trata de un fine-tuning del modelo base `cyttic/optionb-crnn-hhdonly-aug-s42` (semilla 44) entrenado sobre 374 líneas reales del Pinkas procedentes de 12 páginas de adaptación, con aumento de datos activado en tiempo de entrenamiento (rotación A1, fold 1). No es un modelo de lenguaje generativo ni un transformer: es un lector OCR especializado de aproximadamente 5,33 millones de parámetros, empaquetado en formato `safetensors` y distribuido con licencia MIT.

Su relevancia es acotada pero concreta: sirve como punto de referencia reproducible para investigaciones de OCR sobre manuscritos históricos en hebreo, con métricas de desarrollo publicadas (CER 0,1101 y WER 0,3574 sobre 108 líneas de tres páginas de desarrollo con contraste estirado y decodificación greedy).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo card indica lectura de líneas del dataset Pinkas, en hebreo manuscrito) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila convolucional extrae características visuales de cada línea de texto y una capa recurrente modela la secuencia antes de que la decodificación CTC alinee la salida con la transcripción sin necesidad de segmentación a nivel de carácter. El modelo card no detalla el número de capas convolucionales, el tipo de celda recurrente ni las dimensiones internas.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y aplica un fine-tuning con semilla 44 sobre 374 líneas reales del Pinkas extraídas de 12 páginas de adaptación. Se activó aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con una transformación de rotación A1 en el fold 1. Las páginas reservadas para evaluación (held-out) son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se especifica el número total de tokens ni el uso de RLHF/DPO, algo esperable en un modelo OCR discriminativo.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo procedentes del corpus Pinkas.
- Decodificación CTC greedy sobre la salida de la red recurrente.
- Evaluación con métricas CER (Character Error Rate) y WER (Word Error Rate).
- Aumento de datos de entrenamiento basado en rotación (transformación A1, fold 1).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión general.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del hebreo manuscrito del dataset Pinkas.

## Casos de uso

- Digitalización de manuscritos históricos hebreos: el modelo puede transcribir líneas individuales del corpus Pinkas, lo que permite alimentar pipelines de indexación y búsqueda sobre archivos históricos digitalizados.
- Investigación en OCR de escritura manuscrita: sirve como línea base reproducible (semilla 44, fine-tuning documentado) para comparar técnicas de aumento de datos o arquitecturas alternativas sobre el mismo dataset.
- Evaluación comparativa de modelos CRNN: al publicar CER y WER sobre páginas de desarrollo concretas, permite medir el impacto de cambios en preprocesado (por ejemplo, estiramiento de contraste) frente a otros checkpoints de la misma familia.
- Extracción de texto para corpus lingüísticos: las transcripciones generadas pueden incorporarse a estudios filológicos o históricos sobre documentos Pinkas, siempre con revisión humana dada la tasa de error.
- Automatización de tareas de archivística: integrado en un pipeline de digitalización, el modelo puede pre-transcribir lotes de líneas para que un revisor humano corrija solo los errores, reduciendo el tiempo de catalogación.
- Prototipado de sistemas de lectura de documentos históricos: por su tamaño reducido (5,33 M de parámetros) y licencia MIT, es adecuado para experimentar en entornos con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las métricas de desarrollo del propio modelo card:

| Conjunto | Líneas | Métrica | Valor |
|---|---|---|---|
| Dev (3 páginas, contraste estirado, greedy) | 108 | CER | 0,1101 |
| Dev (3 páginas, contraste estirado, greedy) | 108 | WER | 0,3574 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con la naturaleza de OCR especializado del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,33 millones de parámetros en safetensors, el peso en memoria es del orden de decenas de megabytes, aunque el consumo real depende del tamaño de las imágenes de entrada y del batch.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: sí, previsiblemente, dado el reducido número de parámetros, aunque no se documenta explícitamente.
- Opciones de despliegue: no disponible. Al no ser un modelo de lenguaje con arquitectura transformer estándar, no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el despliegue requeriría cargar los pesos con el código de inferencia del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo pertenece a una familia experimental del mismo autor (`cyttic/optionb-crnn-hhdonly-aug-s42` es su checkpoint base), pero no se ofrecen datos de rendimiento de ese checkpoint ni de otros sistemas OCR sobre el dataset Pinkas en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-f1k12p-seed44 | 5,33 M | no disponible | CER 0,1101 / WER 0,3574 (dev) | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR sobre Pinkas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un corpus histórico concreto (Pinkas), el modelo puede degradarse fuera de ese dominio de escritura y soporte.
- Riesgo de alucinación: en OCR, el equivalente son sustituciones, inserciones y omisiones de caracteres; el WER de 0,3574 en desarrollo indica que más de un tercio de las palabras contienen al menos un error, por lo que la salida requiere revisión humana.
- Limitaciones de contexto o idioma: el modelo está orientado a líneas de manuscrito hebreo del dataset Pinkas; no se documenta soporte para otros idiomas ni para texto impreso.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero los datos de entrenamiento (Pinkas Dataset, Zenodo 2019) están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, se creó en diciembre de 2026 y no incluye pipeline declarado; no hay documentación de inferencia, cuantizaciones ni pruebas de robustez fuera del conjunto de desarrollo. Las métricas publicadas corresponden a un conjunto de desarrollo muy pequeño (108 líneas) y con preprocesado específico (contraste estirado, decodificación greedy), por lo que no deben extrapolarse sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f1k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
