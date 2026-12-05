# cyttic/exp42-crnn-real-aug-f0k12p-seed43

## Resumen

exp42-crnn-real-aug-f0k12p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, handwritten text recognition) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo desarrolla el usuario cyttic dentro de una serie de experimentos denominada "Pinkas pilot (exp42)", y se corresponde con la ejecución concreta `crnn_f0k12p_real_aug_s43`, entrenada desde cero con semilla 43 sobre 428 líneas reales del corpus Pinkas.

El modelo resuelve la transcripción de líneas de manuscrito histórico, en concreto del dataset Pinkas (documentos hebreos históricos recopilados por Rabaev, Kurar Barakat y El-Sana, publicados en Zenodo en 2019). Con 5.329.926 parámetros, es un modelo muy compacto orientado a una tarea única y acotada, no un modelo de lenguaje generativo. Su relevancia es la de un artefacto de investigación reproducible: documenta una configuración experimental concreta (aumento de datos activado, fold 0 de rotación A1, páginas de validación reservadas) y publica métricas de desarrollo junto a los pesos.

No dispone de pipeline declarado en Hugging Face, no declara idiomas soportados y el repositorio ocupa 0.0 GB según la información de la plataforma. Se distribuye bajo licencia MIT e incluye, además de los pesos en safetensors, el fichero `results.json`, las predicciones de desarrollo en `dev_predictions.tsv` y el registro de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (tarea de transcripción de manuscrito hebreo histórico según el corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para HTR: una pila de capas convolucionales que extrae rasgos de la imagen de la línea de texto, seguida de capas recurrentes que modelan la secuencia temporal y una cabeza de clasificación por carácter decodificada con CTC. El modelo se entrenó "from scratch" (sin inicialización desde otro checkpoint) con semilla 43.

El entrenamiento usó 428 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas, con aumento de datos activado mediante `exp42_pinkas/pinkas_augment.py` y fold 0 de rotación A1. Las páginas de validación reservadas fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El conjunto de desarrollo empleado para medir métricas consta de 3 páginas y 108 líneas, con contraste estirado y decodificación greedy. No se documentan en la información disponible el número de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo CTC de este tipo).

## Capacidades

- Transcripción de líneas de manuscrito histórico a nivel de carácter mediante decodificación CTC.
- Reconocimiento sobre imágenes de línea con contraste estirado (preprocesado documentado en las métricas de desarrollo).
- Entrenamiento con aumento de datos (rotaciones y transformaciones) para mejorar la robustez frente a variabilidad de escritura.
- Evaluación reproducible: el repositorio incluye predicciones de desarrollo y registro de entrenamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto libre.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas del corpus Pinkas y sirve como base para pipelines de indexación y búsqueda en archivos históricos, dado que fue entrenado específicamente sobre ese dominio.
- Investigación en HTR: al ser un experimento reproducible con semilla fija, fold y páginas de validación documentadas, permite replicar y comparar variantes de aumento de datos y arquitectura en trabajos académicos.
- Línea base para experimentos de bajo coste computacional: con 5,3 millones de parámetros puede entrenarse y ejecutarse en hardware modesto, lo que lo hace útil como referencia en ablaciones.
- Prototipado de transcripción asistida: integrado en una herramienta de revisión humana, el modelo puede proponer transcripciones de línea que un paleógrafo corrige después, aprovechando su CER de desarrollo del 11,85 %.
- Evaluación de técnicas de preprocesado: las métricas publicadas con contraste estirado permiten medir el impacto de distintas normalizaciones de imagen sobre el reconocimiento.
- Docencia y formación en visión por computador: ejemplo compacto y completo de pipeline CRNN+CTC con datos, métricas y registro de entrenamiento incluidos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0.1185 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0.3894 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a un modelo de reconocimiento de escritura.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de decenas o pocos cientos de MB, dado el tamaño de 5,3 millones de parámetros en safetensors; no se dispone de una cifra oficial publicada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se documentan requisitos específicos (A100, H100 o RTX 4090 no son necesarias).
- Cabe en GPU consumer: sí, con amplio margen, así como en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo CRNN+CTC en safetensors, requeriría cargar los pesos con el código de inferencia del autor (no incluido en la model card) o reimplementar el pipeline.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma serie exp42 ni resultados de referencia frente a alternativas de HTR, por lo que no es posible establecer una comparación con datos verificables.

## Limitaciones y advertencias

- Entrenado sobre un corpus muy pequeño (428 líneas reales de 12 páginas), lo que limita su generalización fuera del dominio Pinkas.
- El WER de desarrollo (0.3894) es notablemente alto en comparación con el CER (0.1185), lo que indica errores a nivel de palabra que requieren revisión humana.
- Las métricas publicadas corresponden a un conjunto de desarrollo de solo 3 páginas y 108 líneas; la varianza estadística es elevada.
- No se declaran idiomas soportados ni se documenta el comportamiento fuera del hebreo histórico del corpus.
- Riesgo de alucinación y de sustituciones a nivel de carácter inherente a la decodificación CTC; no hay mecanismo de confianza documentado.
- No se documentan sesgos específicos, aunque el modelo refleja únicamente el estilo de escritura de las páginas de entrenamiento.
- Licencia MIT: permite uso comercial, pero el corpus Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que deben respetarse las condiciones de atribución de los datos.
- No hay pipeline declarado ni código de inferencia en la model card, lo que añade coste de integración en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-aug-f0k12p-seed43
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la información proporcionada
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento
