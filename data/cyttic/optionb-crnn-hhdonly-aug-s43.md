# cyttic/optionb-crnn-hhdonly-aug-s43

## Resumen

`optionb-crnn-hhdonly-aug-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) basado en una red convolucional recurrente (CRNN) con capa de salida CTC, entrenado desde cero por el usuario cyttic sobre el conjunto de datos HHD en su partición Option-B (`cyttic/hhd-optionb-split`). Su tarea concreta es la lectura de líneas de texto manuscrito: recibe una imagen de una línea y devuelve la transcripción de caracteres, con una tasa de error de caracteres (CER) de 0,0722 y una tasa de error de palabras (WER) de 0,3084 sobre el conjunto de test de 955 líneas.

El modelo sigue un diseño de estilo PyLaia con 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, y cuenta con 5.329.926 parámetros en total. El entrenamiento se realizó en dos fases: primero con el 80 % de los escritores del conjunto de entrenamiento (mejor época en la 117 sobre el 20 % restante) y después con 117 épocas adicionales sobre las 4.821 líneas completas de entrenamiento, con aumento de datos activado.

Su relevancia es acotada pero específica: es un checkpoint pequeño, reproducible (semilla 43) y publicado con artefactos de evaluación (predicciones de test, logs y `results.json`), lo que lo hace útil como referencia para tareas de transcripción manuscrita histórica o documental. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión secuencial por imagen de línea, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (transcripción de escritura manuscrita; alfabeto no especificado) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para HTR: cinco bloques convolucionales extraen características de la imagen de la línea de texto y una BiLSTM de tres capas modela la secuencia resultante, con decodificación CTC para alinear la salida con la transcripción. El conjunto de datos utilizado es la partición Option-B de HHD (`cyttic/hhd-optionb-split`), con 4.821 líneas de entrenamiento y 955 líneas de test.

El entrenamiento se llevó a cabo desde cero con la semilla 43 y en dos fases: una primera fase con el 80 % de los escritores de entrenamiento, validando sobre el 20 % restante (mejor época 117), y una segunda fase de 117 épocas sobre la totalidad de las 4.821 líneas. Se aplicó aumento de datos en entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. En test, con decodificación greedy y entrada con contraste estirado, se obtuvieron CER 0,0722 y WER 0,3084. No se indica en la información disponible si hubo ajuste fino con RLHF/DPO ni detalles sobre el vocabulario o los idiomas del corpus HHD.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR/HTR) mediante imagen como entrada y transcripción como salida.
- Decodificación CTC en modo greedy para obtener la secuencia de caracteres.
- Funcionamiento con entrada preprocesada (en la evaluación se aplicó estirado de contraste a la imagen).
- Robustez parcial frente a variaciones de escritura gracias al aumento de datos en entrenamiento.
- No se dispone de datos sobre soporte de tool calling, agentes, visión general, audio, modo de razonamiento o capacidades multilingües explícitas.

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas segmentadas de documentos manuscritos, y su CER de 0,0722 sobre el conjunto de test lo hace adecuado como paso inicial de transcripción con revisión posterior.
- Pipelines de preservación documental: integrado tras un segmentador de líneas, puede procesar lotes de imágenes y generar transcripciones automatizadas para catálogos o repositorios archivísticos.
- Anotación asistida en proyectos de humanidades digitales: sirve como preanotador para que investigadores corrijan transcripciones, reduciendo el esfuerzo manual en corpus de escritura manuscrita.
- Evaluación comparativa de modelos HTR: al publicarse con `results.json`, `test_predictions.tsv` y logs, funciona como línea base reproducible (semilla 43) frente a otros enfoques en la misma partición Option-B de HHD.
- Investigación en reconocimiento de escritura con datos limitados: con solo 4.821 líneas de entrenamiento y 5,3 millones de parámetros, es un caso de estudio de entrenamiento desde cero con aumento de datos.
- Experimentos de destilación o compresión: su tamaño reducido permite desplegarlo en entornos con recursos limitados y usarlo como profesor o alumno en estudios de eficiencia, siempre que se respete la licencia no comercial.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Condiciones |
|---|---|---|---|
| CER | 0,0722 | Test HHD Option-B (955 líneas) | Decodificación greedy, entrada con contraste estirado |
| WER | 0,3084 | Test HHD Option-B (955 líneas) | Decodificación greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 5,3 millones de parámetros, el peso en precisión completa ocupa aproximadamente 21 MB en fp32 y unos 11 MB en fp16, más el coste de activaciones de la CRNN.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es más que suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen, dado el reducido número de parámetros.
- Opciones de despliegue: no disponibles en la información del repositorio; el formato safetensors sugiere carga con PyTorch o frameworks compatibles, pero no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-aug-s43 | 5,3 M | no aplica (imagen de línea) | CER 0,0722 / WER 0,3084 en test HHD Option-B | CC BY-NC-SA 4.0 | Hugging Face (cyttic) |
| Alternativas CRNN/PyLaia para HTR | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada; la comparación queda limitada a la línea base que el propio autor reporta en la misma partición.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia, además de atribución.
- El modelo está entrenado específicamente sobre la partición HHD Option-B; su generalización a otros corpus, escritores o dominios documentales no está verificada.
- El WER de 0,3084 implica que cerca de un tercio de las palabras del test presentan errores, por lo que no es apto para transcripción sin revisión humana en contextos sensibles.
- Los resultados reportados dependen de condiciones concretas (decodificación greedy y entrada con contraste estirado); sin ese preprocesamiento el rendimiento puede degradarse.
- No se especifican idiomas, alfabeto ni composición del corpus, lo que dificulta evaluar sesgos o cobertura lingüística.
- Riesgo de alucinación en el sentido de transcripciones plausibles pero incorrectas en líneas con escritura degradada, típico de los modelos CTC.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB en metadatos del Hub, lo que puede indicar inconsistencias en la publicación o falta de difusión; conviene verificar los archivos antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s43
- Partición de datos referenciada: `cyttic/hhd-optionb-split` (no se proporciona URL directa en la información disponible)
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
