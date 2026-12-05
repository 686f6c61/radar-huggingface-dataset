# cyttic/optionb-crnn-lc-hhdonly-aug-n500-s43

## Resumen

`optionb-crnn-lc-hhdonly-aug-n500-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Se trata de una red neuronal convolucional recurrente (CRNN) con capa de salida CTC, entrenada con la librería PyLaia para leer líneas de texto manuscrito. El modelo forma parte de un experimento de curva de aprendizaje sobre el conjunto de datos HHD en su partición "Option-B" (`cyttic/hhd-optionb-split`), concretamente la ejecución `lc_hhdonly_n500_s43` con semilla 43, entrenada desde cero con solo 500 líneas de entrenamiento procedentes de 29 escritores.

Es importante subrayar que este modelo **no es un modelo de lenguaje** ni un transformador generativo: es un reconocedor de líneas manuscritas de ámbito muy restringido, entrenado con un conjunto de datos deliberadamente diminuto para estudiar el comportamiento de la curva de aprendizaje. Los resultados publicados en la model card son muy pobres: CER 1.0000 y WER 1.0000 sobre el conjunto de test de 955 líneas, lo que indica que el modelo no acierta ningún carácter ni palabra en la práctica. Por tanto, su relevancia no es como herramienta de producción, sino como artefacto de investigación sobre el efecto del tamaño de los datos de entrenamiento en HTR.

El repositorio tiene 0 descargas y 0 *likes*, un tamaño de 0.0 GB (pesos de 5.329.926 parámetros) y licencia MIT. La fecha de creación indicada (2026-12-05) es futura respecto a la redacción habitual de fichas, lo que sugiere un posible error de metadatos o un experimento planificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de imagen, no de texto) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (más `results.json`, `test_predictions.tsv` y logs de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales que extraen características de la imagen de la línea manuscrita, seguidos de una BiLSTM de tres capas que modela la secuencia y una capa de salida CTC que permite alinear sin segmentación previa. Es el esquema habitual de PyLaia, una herramienta consolidada en la comunidad de reconocimiento de escritura histórica.

El entrenamiento se realizó desde cero sobre la partición HHD Option-B, con 500 líneas de entrenamiento procedentes de 29 escritores seleccionados mediante subconjuntos anidados de escritores (SUBSET_SEED 42). Se aplicó aumento de datos (*augmentation*) en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py` y se usó una entrada con estiramiento de contraste (*contrast-stretched*). El mejor epoch fue el 1 sobre el 20 % fijo de escritores de desarrollo, sin fase 2. No se mencionan RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal; es un pipeline de entrenamiento supervisado convencional para HTR.

## Capacidades

- Reconocimiento de líneas de escritura manuscrita mediante decodificación greedy CTC.
- Salida de transcripción a nivel de carácter y palabra (aunque con los resultados publicados, la salida es esencialmente incorrecta).
- Procesamiento de imágenes de línea con estiramiento de contraste como preprocesado.
- No soporta *tool calling* ni *function calling*.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües declaradas.
- No dispone de modo *thinking*, visión general, audio ni otras capacidades especiales más allá del HTR.

## Casos de uso

- Estudio de curvas de aprendizaje en HTR: sirve como punto de referencia para medir cómo evoluciona el CER/WER al variar el número de líneas de entrenamiento (aquí, 500 líneas de 29 escritores), comparándolo con ejecuciones de más datos.
- Reproducción de experimentos de investigación: el repositorio incluye `results.json`, `test_predictions.tsv` y logs, lo que permite auditar el pipeline de PyLaia y el script de aumento `pinkas_augment.py`.
- Docencia sobre arquitecturas CRNN-CTC: el modelo es un ejemplo compacto (5,3 M de parámetros) para explicar la combinación de convoluciones, BiLSTM y CTC en un caso real.
- Pruebas de infraestructura de inferencia HTR: al ser tan pequeño, permite validar pipelines de despliegue de PyLaia sin coste de cómputo apreciable.
- Análisis de fallos y calibración de métricas: con CER y WER de 1.0000, es útil como caso negativo para verificar que las herramientas de evaluación detectan correctamente un modelo que no aprende.
- Comparación de estrategias de aumento de datos: permite contrastar el efecto de `pinkas_augment.py` frente a ejecuciones sin aumento sobre el mismo subconjunto de escritores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de 955 líneas (decodificación greedy, entrada con estiramiento de contraste):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 1.0000 |
| WER (Word Error Rate) | 1.0000 |
| Mejor epoch (dev) | 1 |
| Líneas de entrenamiento | 500 (29 escritores) |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 5,3 M de parámetros (aproximadamente 21 MB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU para inferencia por líneas.
- Opciones de despliegue: PyLaia (framework nativo del modelo); no se han publicado variantes GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER/WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-hhdonly-aug-n500-s43 | 5,3 M | no aplica (HTR por líneas) | 1.0000 / 1.0000 | MIT | Hugging Face (0 descargas) |
| Otros modelos PyLaia sobre HHD | no disponible | no aplica | no disponible | variable | no disponible en la información proporcionada |
| Modelos HTR basados en transformadores (p. ej. TrOCR) | no disponible | no aplica | no disponible | variable | no disponible en la información proporcionada |

No se dispone de datos verificables de alternativas comparables en la información proporcionada; la comparativa anterior solo refleja lo declarado en la model card de este modelo.

## Limitaciones y advertencias

- Rendimiento nulo en test: CER y WER de 1.0000 indican que el modelo no produce transcripciones correctas; no es apto para uso en producción.
- Entrenado con solo 500 líneas de 29 escritores, lo que provoca un ajuste insuficiente y una generalización prácticamente inexistente.
- Sesgos de escritor: al cubrir solo 29 escritores, no representa la variabilidad de estilos manuscritos reales.
- Riesgo de alucinación de caracteres: la decodificación CTC greedy puede generar secuencias plausibles pero incorrectas.
- Idiomas no declarados; no hay garantía de soporte para ningún idioma concreto.
- Licencia MIT permite uso comercial, pero el estado del modelo hace inviable cualquier aplicación real.
- La fecha de creación del repositorio (2026-12-05) es anómala y conviene verificarla antes de citarlo.
- No se han publicado variantes cuantizadas ni pesos en formatos distintos de safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n500-s43
- Partición de datos referenciada: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- PyLaia (framework de entrenamiento e inferencia): https://github.com/jpuigcerver/PyLaia
- Script de aumento citado (`exp42_pinkas/pinkas_augment.py`): no disponible como enlace público en la información proporcionada.
