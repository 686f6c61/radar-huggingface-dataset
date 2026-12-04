# cyttic/optionb-crnn-hhdonly-aug-s44

## Resumen

optionb-crnn-hhdonly-aug-s44 es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *handwritten text recognition*) entrenado por cyttic para leer líneas de texto en imágenes. Se trata de una red neuronal convolucional recurrente (CRNN) con una cabeza CTC, compuesta por 5 bloques convolucionales seguidos de una BiLSTM de 3 capas, siguiendo el estilo de la herramienta PyLaia. El modelo se ha entrenado desde cero sobre el conjunto de datos HHD, en su partición denominada Option-B (`cyttic/hhd-optionb-split`), con la semilla 44 y con aumento de datos activado.

Con 5.329.926 parámetros (aproximadamente 5,3 millones), es un modelo muy compacto orientado a una tarea concreta: transcribir líneas manuscritas a texto. Su relevancia es la de un artefacto especializado y reproducible dentro de una línea de experimentación (la ejecución `crnn_hhdonly_aug_s44`), con métricas de test publicadas (CER 0,0682 y WER 0,2947 sobre 955 líneas) y todos los ficheros de resultados incluidos en el repositorio.

No es un modelo de lenguaje generativo ni un asistente conversacional: no procesa instrucciones en lenguaje natural ni genera texto libre, sino que mapea una imagen de una línea manuscrita a una secuencia de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia de imagen, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre el corpus HHD; el idioma del corpus no se detalla) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica de reconocimiento de líneas: una pila de 5 bloques convolucionales que extrae rasgos visuales de la imagen de entrada, seguida de una BiLSTM de 3 capas que modela la secuencia temporal y una capa de salida con pérdida CTC para alinear la secuencia de caracteres sin segmentación previa. Este diseño es el habitual en la familia PyLaia y está pensado para imágenes de líneas de texto, no para documentos completos.

El entrenamiento se realizó desde cero en dos fases. En la fase 1 se usó el 80 % de los escritores de entrenamiento, seleccionando la mejor época (la 67) sobre el 20 % restante. En la fase 2 se entrenó durante 67 épocas sobre las 4821 líneas de entrenamiento completas. Se aplicó aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`). La evaluación de test se hizo con decodificación greedy sobre 955 líneas y con la entrada sometida a un estiramiento de contraste (*contrast stretch*). El repositorio incluye los registros de entrenamiento, el `results.json` y las predicciones de test (`test_predictions.tsv`), lo que facilita la reproducibilidad.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea: convierte una imagen de línea en una secuencia de caracteres.
- Decodificación CTC greedy, tal como se reporta en la evaluación.
- Robustez parcial a variaciones de contraste gracias al preprocesado de estiramiento de contraste usado en test.
- Aumento de datos durante el entrenamiento para mejorar la generalización.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (*thinking*), visión general, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; el modelo está atado al vocabulario y al corpus HHD.

## Casos de uso

- Digitalización de archivos manuscritos: el modelo puede transcribir líneas de documentos históricos o administrativos una vez segmentadas las líneas, lo que encaja con su entrenamiento sobre el corpus HHD.
- Transcripción de formularios y registros manuscritos: para líneas de campos concretos, su tamaño reducido permite desplegarlo en servidores modestos y procesar lotes grandes.
- Pipelines de HTR con segmentación previa: integrado tras un detector de líneas, actúa como lector de línea y devuelve la transcripción con métricas de error conocidas (CER 0,0682 en test).
- Investigación en reconocimiento de escritura: sirve como línea base reproducible (semilla 44, logs y predicciones publicadas) para comparar con otras arquitecturas o con variantes de aumento de datos.
- Evaluación de preprocesados: el uso documentado de estiramiento de contraste permite medir el impacto de esta técnica sobre el CER y el WER en un conjunto de test fijo.
- Prototipado en local: con unos 5,3 millones de parámetros, es viable ejecutarlo en CPU o en GPU de gama baja para pruebas y validaciones rápidas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,0682 | Test HHD Option-B, 955 líneas, greedy, contrast stretch |
| WER | 0,2947 | Test HHD Option-B, 955 líneas, greedy, contrast stretch |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parámetros, el modelo ocupa del orden de decenas de MB en precisión completa, aunque el dato exacto no está disponible.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso GPUs de gama baja son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer actual, y probablemente también en CPU para inferencia por lotes.
- Opciones de despliegue: no se documentan en la información disponible; al ser un modelo PyLaia-style, lo natural sería usar el ecosistema PyLaia o un cargador propio sobre safetensors. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI (estos están orientados a modelos de lenguaje y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-hhdonly-aug-s44 | 5.329.926 | no aplica | CER 0,0682 / WER 0,2947 en test HHD | MIT | Hugging Face |
| Otros modelos PyLaia/CRNN-CTC para HTR | no disponible | no aplica | no disponible | variable | no disponible |
| Modelos HTR transformer (p. ej. TrOCR) | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos comparativos verificados en la información proporcionada; la comparación con alternativas queda pendiente de una evaluación sobre el mismo conjunto de test.

## Limitaciones y advertencias

- Modelo especializado en líneas manuscritas: no acepta instrucciones en lenguaje natural ni genera texto libre.
- El vocabulario y el dominio están limitados al corpus HHD; el rendimiento fuera de ese dominio (otras lenguas, otras manos, otros estilos) no está medido.
- El WER de 0,2947 en test indica que aproximadamente una de cada tres palabras contiene algún error; no es adecuado para transcripción sin revisión humana en entornos críticos.
- Riesgo de alucinación a nivel de carácter: la decodificación CTC puede producir sustituciones o inserciones, especialmente en líneas con ruido o contraste deficiente.
- El preprocesado de test (estiramiento de contraste) forma parte del resultado reportado; usar otra normalización puede degradar las métricas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del corpus HHD y de los datos de entrenamiento subyacentes.
- No hay información sobre sesgos demográficos o de escritura; al entrenarse sobre un corpus concreto, puede estar sesgado hacia los estilos de escritura presentes en él.
- El repositorio figura con 0 descargas y 0 likes, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s44
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- PyLaia (framework de referencia): https://github.com/jpuigcerver/PyLaia
