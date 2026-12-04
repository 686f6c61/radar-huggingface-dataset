# cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s42

## Resumen

exp43-crnn-exp35recipe-allreal-synpunct-s42 es un modelo de reconocimiento óptico de caracteres (OCR) de línea manuscrita desarrollado por el usuario cyttic. Se trata de una red neuronal convolucional recurrente (CRNN) con 5 bloques convolucionales y una BiLSTM de 3 capas, entrenada con CTC, que suma 5.329.926 parámetros. Su función no es la generación de texto, sino la transcripción de imágenes de líneas de escritura manuscrita a texto digital.

El modelo se ha entrenado con la receta denominada exp35 sobre el conjunto de datos HHD (train y test), incorporando conexión de error suave (SCE), escritores reales de Pinkas y un 20 % de líneas sintéticas de dígitos y puntuación por época, además de aumentación de datos Mishkefet. El mejor punto de control (época 56) alcanza un CER de 0,0527 con decodificación greedy y 0,0467 con beam search de 12 más un modelo de lenguaje de caracteres sobre la validación de escritores de HHD.

Es relevante para quienes trabajan en digitalización de documentos históricos o manuscritos: ofrece un modelo compacto (5,3 M de parámetros) con licencia MIT, pesos en safetensors y un vocabulario de 198 clases, lo que facilita su integración en pipelines de OCR de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 5 bloques convolucionales + BiLSTM de 3 capas, entrenada con CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre escritura manuscrita del dataset HHD y Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR de línea: cinco bloques convolucionales que extraen características visuales de la imagen de la línea de texto, seguidos de una BiLSTM de tres capas que modela la secuencia temporal, y una capa de salida entrenada con Connectionist Temporal Classification (CTC) sobre un vocabulario de 198 clases (índice 0 reservado para el blank). No es un transformer ni un modelo de lenguaje: no tiene ventana de contexto ni genera texto libre.

El entrenamiento sigue la receta exp35: datos HHD de train y test, función de pérdida SCE (soft connectionist error), escritores reales del conjunto Pinkas y un 20 % de líneas sintéticas de dígitos y puntuación por época, con aumentación Mishkefet. La semilla es 42 y el mejor punto de control corresponde a la época 56, seleccionado sobre un 10 % de los escritores de HHD. El repositorio incluye model.safetensors, charset.json (198 clases, blank 0), results.json y train_log.tsv.

## Capacidades

- Transcripción de líneas de escritura manuscrita a texto (OCR de línea, no de página completa).
- Reconocimiento de dígitos y signos de puntuación, reforzado por las líneas sintéticas añadidas durante el entrenamiento.
- Decodificación greedy y decodificación beam search (beam 12) con modelo de lenguaje de caracteres.
- Manejo de variabilidad de escritores gracias a la aumentación Mishkefet y a la selección de época sobre escritores de validación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades de visión general más allá de la lectura de líneas de texto.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas segmentadas de documentos de archivo; su CER de 0,0467 con beam search y LM de caracteres lo hace adecuado para corpus con escritura variable.
- Procesamiento de formularios manuscritos: reconocimiento de líneas con dígitos y puntuación (importes, fechas, códigos) gracias al refuerzo sintético de dígitos en el entrenamiento.
- Pipelines de OCR en producción de bajo coste: con 5,3 M de parámetros puede ejecutarse en CPU o GPU modesta, integrándose tras un detector de líneas de texto.
- Investigación en reconocimiento de escritura: modelo de referencia reproducible (semilla 42, receta documentada, resultados y log incluidos) para experimentos comparativos.
- Transcripción asistida de correspondencia y diarios: lectura de líneas manuscritas para su posterior corrección humana en herramientas de archivo.
- Prototipado rápido con licencia MIT: al permitir uso comercial sin restricciones, sirve para validar productos de digitalización antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER validación HHD (greedy) | 0,0527 |
| CER validación HHD (beam 12 + char LM) | 0,0467 |
| Época del mejor checkpoint | 56 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) por tratarse de un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 M de parámetros los pesos ocupan del orden de decenas de MB en fp32, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada; el modelo no requiere aceleradores de gama alta.
- Cabe en GPU consumer: sí, en todas las gamas, y también en CPU para lotes pequeños.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime propio (PyTorch u ONNX Runtime); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Licencia | Contexto |
|---|---|---|---|---|
| exp43-crnn-exp35recipe-allreal-synpunct-s42 | 5,3 M | OCR de línea manuscrita (CRNN+CTC) | MIT | no aplica |
| TrOCR (variantes base/large) | 62 M–558 M | OCR de línea manuscrita e impresa | MIT | no aplica |
| CRNN clásico (Shi et al.) | ~8 M | OCR de línea | según implementación | no aplica |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de CER queda como no disponible.

## Limitaciones y advertencias

- Modelo especializado en OCR de línea: no realiza detección de líneas ni OCR de página completa; requiere un paso previo de segmentación.
- Entrenado sobre HHD y Pinkas: el rendimiento puede degradarse en dominios, idiomas o estilos de escritura no representados.
- Riesgo de errores de transcripción en caracteres ambiguos, especialmente con escritura muy cursiva o de baja calidad de imagen.
- Idiomas soportados no documentados; no asumir cobertura multilingüe.
- Sesgos derivados de la distribución de escritores de los conjuntos de entrenamiento; no se han publicado análisis de sesgo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; conviene validar el CER en el dominio propio antes de producción.
- Sin pipeline declarado en Hugging Face ni descargas registradas, por lo que no hay evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp43-crnn-exp35recipe-allreal-synpunct-s42
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la búsqueda web.
