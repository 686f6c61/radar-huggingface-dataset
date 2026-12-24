# cyttic/optionb-crnn-hhdonly-aug-s42

## Resumen

`cyttic/optionb-crnn-hhdonly-aug-s42` es un modelo de reconocimiento automático de escritura manuscrita (HTR, *handwritten text recognition*) de tipo línea completa, publicado por el usuario `cyttic`. Emplea una arquitectura CRNN (convolutional recurrent neural network) de estilo PyLaia: 5 bloques convolucionales seguidos de un BiLSTM de 3 capas y una cabeza CTC para decodificar secuencias de caracteres sin segmentación previa.

El modelo se entrenó desde cero sobre la partición Option-B del conjunto HHD (`cyttic/hhd-optionb-split`), con un currículo en dos fases: primero con el 80 % de los escritores de entrenamiento alcanzando su mejor época en la 72 sobre el 20 % restante, y después 72 épocas adicionales sobre las 4821 líneas completas de entrenamiento. En el conjunto de test (955 líneas, decodificación greedy, entrada con contraste estirado) reporta CER 0.0690 y WER 0.2964, unas cifras razonables para la tarea.

Es relevante para quien necesite un modelo de transcripción de líneas manuscritas autocontenido y entrenable en hardware modesto, con pesos en safetensors y todos los artefactos de evaluación (predicciones, logs y `results.json`) en el repositorio. Con 5 329 926 parámetros es ligero comparado con los transformadores de visión actuales, pero su licencia `cc-by-nc-sa-4.0` restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas + cabeza CTC, estilo PyLaia) |
| Parametros totales | 5 329 926 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de transcripción de líneas, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni versiones cuantizadas) |
| Idiomas soportados | no disponibles (el modelo card no declara idiomas; el conjunto HHD se asocia habitualmente a escritura latina, pero no se especifica) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors (`model.safetensors`), acompañado de `results.json`, `test_predictions.tsv` y logs de entrenamiento |

## Arquitectura y entrenamiento

La arquitectura es un CRNN de estilo PyLaia: cinco bloques de convoluciones (con reducción espacial progresiva sobre la imagen de la línea) que alimentan un BiLSTM de tres capas, encargado de modelar la secuencia temporal y de generar log-probabilidades por fotograma. La salida se entrena con la función de pérdida CTC (Connectionist Temporal Classification), lo que permite alinear signatura de caracteres con secuencias de etiquetas de longitud variable sin requerir segmentación por carácter. La decodificación en test se realizó en modo greedy.

El entrenamiento se dividió en dos fases. La fase 1 utilizó el 80 % de los escritores de entrenamiento, validando sobre el 20 % restante (mejor época: 72). La fase 2 continuó 72 épocas más sobre todas las 4821 líneas del conjunto de entrenamiento. Se aplicó data augmentation durante el entrenamiento según el script `exp42_pinkas/pinkas_augment.py`. La entrada de evaluación se preprocesó con *contrast stretching*. No se documenta uso de RLHF, DPO ni datos externos.

## Capacidades

- Reconocimiento de escritura manuscrita a nivel de línea, con salida de transcripción directa (decodificación CTC greedy).
- Modelado secuencial de signatura mediante BiLSTM, apto para escritura con ligaduras y trazos variables.
- Robustez frente a variaciones de contraste en la entrada (evaluado con *contrast stretching*).
- Alineación automática entre imágenes y etiquetas durante el entrenamiento gracias a CTC, sin segmentación manual.
- No se documentan capacidades de generación de texto, razonamiento, tool calling ni agentes.
- No se documentan capacidades multilingües ni el conjunto de idiomas cubiertos.
- No se documentan capacidades de visión más allá de la lectura de líneas (detección, layout, etc.).

## Casos de uso

- Digitalización de archivos históricos: el modelo transcribe líneas manuscritas escaneadas, y sus métricas publicadas (CER 0.0690 sobre 955 líneas de test) permiten estimar la tasa de corrección necesaria posterior.
- Extracción de campos en formularios manuscritos: aplicado línea a línea, integra una tubería de OCR para actas, censos o registros administrativos; el uso de CTC simplifica el alineado de la salida con cada línea.
- Reentrenamiento y ajuste fino de un pipeline HTR: al publicarse `results.json`, `test_predictions.tsv` y logs, sirve como referencia reproducible para experimentar con la partición `cyttic/hhd-optionb-split`.
- Investigación en reconocimiento de escritura con recursos limitados: con 5,3 millones de parámetros, es un punto de partida asequible en GPU de gama media para comparar arquitecturas CRNN frente a transformadores.
- Sistemas de indexación de manuscritos para búsqueda: transcribir líneas y luego indexarlas permite búsqueda textual sobre fondos documentales; el coste computacional de inferencia es bajo por el tamaño reducido.
- Docencia y prototipado de evaluación HTR: las métricas CER/WER reproducibles y los artefactos incluidos facilitan la comparación de preprocesados (como *contrast stretching*) sin partir de cero.

## Benchmarks y rendimiento

Resultados reportados en el repositorio (test: 955 líneas, decodificación greedy, entrada con *contrast stretching*):

| Metrica | Valor |
|---|---|
| CER | 0.0690 |
| WER | 0.2964 |
| Mejor época fase 1 | 72 |
| Épocas fase 2 | 72 |
| Líneas de entrenamiento fase 2 | 4821 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 5,33 millones de parámetros, aunque el coste real de inferencia en CRNN depende más de la resolución de la línea de entrada y del tamaño de los mapas de activación intermedios que del número de parámetros.
- GPU recomendadas: cualquier GPU equipada con CUDA y al menos 2-4 GB de VRAM; no requiere aceleradores de gama alta como A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas integradas o de gama baja (GTX 1050, RTX 3050, RTX 4060) y también en CPU para volúmenes moderados.
- Opciones de despliegue: al tratarse de un CRNN de PyLaia con pesos safetensors, el despliegue natural es mediante PyTorch/PyLaia; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / tarea | Licencia |
|---|---|---|---|---|
| `cyttic/optionb-crnn-hhdonly-aug-s42` | CRNN (conv + BiLSTM + CTC) | 5,33 M | Transcripción de líneas manuscritas | cc-by-nc-sa-4.0 |
| Modelos HTR de tipo transformador (p. ej. TrOCR de Microsoft) | Vision transformer + decoder | decenas o cientos de millones | Transcripción de líneas manuscritas | MIT o varía según el checkpoint |
| Modelos HTR basados en PyLaia publicados en Hugging Face | CRNN similares | comparable (unos pocos millones) | Transcripción de líneas manuscritas | variable |
| Modelos OCR generalistas (p. ej. PaddleOCR) | CRNN o transformer | variable | Texto impreso y manuscrito | Apache 2.0 |

Nota: los modelos alternativos citados no se han contrastado con datos de esta búsqueda web y la comparativa es orientativa; no se dispone de cifras equivalentes de CER/WER ni de unos modelos concretos de la misma partición HHD fuera de los datos proporcionados.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y obliga a compartir bajo la misma licencia, lo que limita su incorporación a productos o servicios de pago.
- Idiomas no especificados en el model card; no se puede asumir soporte más allá del conjunto HHD utilizado.
- Sesgos: el modelo se entrenó solo con la partición Option-B del conjunto HHD, por lo que su rendimiento puede degradarse con estilos de escritura distintos a los de esos escritores.
- Riesgo de alucinación a nivel de carácter: en tareas de HTR el modo de fallo habitual son sustituciones y omisiones (el WER de 0.2964 indica un impacto apreciable en palabras, dado que solo separa a convención), así que conviene revisión humana en aplicaciones críticas.
- El CER/WER publicado corresponde a una preparación de entrada concreta (*contrast stretching* y decodificación greedy); otras configuraciones pueden dar cifras distintas.
- No hay versión cuantizada ni formato GGUF, por lo que el despliegue requiere entorno PyTorch/PyLaia.
- Repositorio con 0 descargas y 0 likes y tamaño de repo de 0,0 GB en los metadatos: pese a listar `model.safetensors`, la utilidad práctica de los archivos no se puede verificar con la información disponible.
- El modelo no tiene capabilities de asistente: no es un modelo conversacional ni soporta tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Conjunto de datos de la partición HHD Option-B: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Repositorio o referencia de PyLaia (framework de arquitectura): no disponible en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
