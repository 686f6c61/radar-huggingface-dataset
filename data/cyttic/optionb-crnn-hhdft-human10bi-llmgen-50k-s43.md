# cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s43

## Resumen

`optionb-crnn-hhdft-human10bi-llmgen-50k-s43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una arquitectura CRNN con CTC, publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje: se trata de un sistema de lectura de líneas de texto manuscrito entrenado sobre el particionado Option-B del conjunto histórico HHD (`cyttic/hhd-optionb-split`), con inicialización desde el checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`.

El modelo resuelve la transcripción automática de líneas manuscritas, un problema habitual en digitalización de archivos históricos. Su relevancia radica en que reporta métricas de error concretas (CER 0,0771 y WER 0,3248 sobre 955 líneas de test) y publica artefactos de evaluación (predicciones, logs de entrenamiento y `results.json`), lo que permite reproducir y auditar el pipeline.

Con 5,33 millones de parámetros, es un modelo compacto, pensado para ejecutarse en infraestructura modesta y para ser entrenado con conjuntos de datos de tamaño medio (4.821 líneas de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de líneas: cinco bloques convolucionales para extraer características visuales de la imagen de la línea, seguidos de una red BiLSTM de tres capas que modela el contexto secuencial, y una capa de salida CTC para decodificar la transcripción sin alineamiento explícito. Este esquema corresponde al estilo de los modelos PyLaia, ampliamente usados en reconocimiento de manuscrito histórico.

El entrenamiento se realizó en dos fases según la model card. La fase 1 utilizó el 80 % de los escritores del conjunto de entrenamiento, con selección del mejor epoch (epoch 22) sobre el 20 % restante. La fase 2 continuó durante 22 epochs sobre todas las 4.821 líneas de entrenamiento. El modelo parte del checkpoint preentrenado `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, un setup que sugiere un preentrenamiento previo con datos sintéticos generados por LLM y datos de 10.000 escritores. No se reporta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; la innovación técnica destacable es el procedimiento de preentrenamiento y ajuste fino en dos fases junto con el preprocesado de entrada con contraste estirado.

## Capacidades

- Reconocimiento de texto manuscrito en líneas completas mediante decodificación CTC greedy.
- Transcripción de imágenes de línea con preprocesado de contraste estirado.
- Salida de transcripciones alineadas a nivel de caracteres y palabras (evaluables con CER y WER).
- Artefactos reproducibles: predicciones de test (`test_predictions.tsv`), resultados (`results.json`) y logs de entrenamiento.
- No dispone de capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling, agentes ni modo thinking, al no ser un modelo de lenguaje.
- Soporte multilingüe: no disponible; no se documentan los idiomas cubiertos por el conjunto HHD Option-B.

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas de colecciones documentales y produce texto plano indexable, con un CER de 0,0771 que lo hace viable para generar índices de búsqueda y revisión humana posterior.
- Extracción de datos de registros manuscritos: en libros de actas, censos o registros parroquiales, se aplica línea a línea para alimentar bases de datos estructuradas.
- Procesamiento por lotes en pipelines de preservación digital: por su tamaño reducido (5,33 M de parámetros) puede ejecutarse en CPU o GPU de gama baja dentro de flujos automatizados de digitalización masiva.
- Validación y comparación de modelos OCR: al publicar predicciones y métricas, sirve como línea base reproducible frente a otros checkpoints del mismo autor (variantes `hhdgeom`, `p0pre`, distintas semillas).
- Investigación en reconocimiento de escritura histórica: punto de partida para experimentos de ajuste fino sobre nuevos conjuntos de escritores o dominios documentales.
- Etiquetado asistido para construir nuevos corpus: las transcripciones del modelo pueden servir como preanotaciones que después se corrigen manualmente, reduciendo el coste de anotación.
- Limitación de uso: cualquier aplicación comercial queda excluida por la licencia CC BY-NC-SA 4.0, por lo que los casos anteriores quedan restringidos a contextos de investigación y no lucrativos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0.0771 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0.3248 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |

No se han publicado en la información disponible resultados frente a modelos externos ni comparativas con otros sistemas de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros el peso en precisión completa ronda decenas de megabytes, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en GPU consumer: sí, con amplio margen; también es viable en CPU para procesamiento por lotes.
- Opciones de despliegue: no disponible en la información proporcionada; únicamente se documentan los artefactos del repositorio (`model.safetensors`, `results.json`, `test_predictions.tsv`, logs).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s43` | 5,33 M | no aplica (OCR) | CER 0,0771 / WER 0,3248 en test propio | CC BY-NC-SA 4.0 | Hugging Face |
| `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` (checkpoint base) | no disponible | no aplica (OCR) | no disponible | no disponible | Hugging Face (referenciado) |
| Modelos PyLaia genéricos | no disponible | no aplica (OCR) | no disponible | no disponible | no disponible |
| Tesseract | no disponible | no aplica (OCR) | no disponible | no disponible | no disponible |

La información disponible no incluye métricas comparables de estos modelos; la tabla recoge únicamente lo documentado.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; no es apta para productos comerciales.
- Rendimiento modesto en WER (0,3248): la tasa de error a nivel de palabra casi duplica la de carácter, lo que obliga a revisión humana en transcripciones de calidad.
- Sesgos conocidos: no disponibles; dependen del conjunto HHD Option-B, cuyo dominio documental e idiomas no se documentan.
- Riesgo de alucinación: aplicable en el sentido de transcripciones incorrectas, especialmente en escritura degradada o palabras fuera del vocabulario de entrenamiento; no hay mecanismo de abstención.
- Limitaciones de contexto e idioma: no se indican idiomas ni dominios cubiertos; el modelo está entrenado para líneas de texto, no para documentos completos ni para texto impreso.
- Ausencia de comparativa pública frente a otros modelos y de requisitos de hardware explícitos, lo que dificulta estimar su rendimiento en producción sin reproducción propia.
- El repositorio se muestra con tamaño de 0,0 GB y sin descargas ni likes en el momento de la consulta: no hay evidencia de adopción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdft-human10bi-llmgen-50k-s43
- Conjunto de datos del particionado: https://huggingface.co/cyttic/hhd-optionb-split
- Checkpoint preentrenado base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
