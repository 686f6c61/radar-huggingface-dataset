# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s43

## Resumen
El modelo `optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s43` es un sistema OCR de lectura de líneas de texto manuscrito desarrollado por el usuario `cyttic`. Se trata de un reconocedor CRNN (red neuronal convolucional recurrente) con salida CTC, compuesto por cinco bloques convolucionales y un BiLSTM de tres capas al estilo de PyLaia, entrenado sobre la partición Option-B del conjunto de datos HHD (`cyttic/hhd-optionb-split`).

El modelo se enmarca dentro de un experimento de curva de aprendizaje: se ha afinado con solo 500 líneas de entrenamiento procedentes de 50 escritores, partiendo del punto de control previo `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`. Su propósito es ilustrar cómo se degrada el reconocimiento cuando se reduce drásticamente el número de escritores de entrenamiento, manteniendo una codificación de idioma y aumentos de datos activos (pinkas).

Es relevante para investigadores de OCR histórico y reconocimiento de escritura manuscrita que necesiten una línea base reproducible de bajo coste, con métricas detalladas y predicciones guardadas, en un repositorio muy ligero (aproximadamente 5,3 millones de parámetros).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (5 bloques convolucionales + BiLSTM de 3 capas) con decodificación CTC, estilo PyLaia |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas; longitud de secuencia no especificada) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se listan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento
La arquitectura sigue el esquema CRNN de PyLaia: un extractor convolutional de cinco bloques que reduce la imagen de la línea a una secuencia de mapas de características, seguido de un BiLSTM de tres capas que modela el contexto temporal y una capa de salida CTC. El modelo emplea codificación de idioma (`lc`) y aumentos de datos con pinkas durante el entrenamiento.

El entrenamiento parte del punto de control `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y utiliza una submuestra anidada de 500 líneas de 50 escritores (`SUBSET_SEED 44`) sobre la partición Option-B de HHD. El mejor epoch fue el 51, evaluado sobre el 20 % fijo de escritores de desarrollo, sin fase 2 (fine-tuning completo). No se especifica número de tokens, ni uso de RLHF/DPO (no aplica a OCR). Los archivos del repositorio incluyen los logs de entrenamiento, `results.json` y `test_predictions.tsv`.

## Capacidades
- Reconocimiento de texto en líneas de escritura manuscrita mediante decodificación greedy sobre la salida CTC.
- Codificación de idioma (`lc`) para ajustar la predicción al idioma de destino.
- Funcionamiento con entradas de imagen preprocesadas (en la evaluación se aplica "contrast-stretched input").
- Aumento de datos con pinkas empleado durante el entrenamiento (no en inferencia).
- Sin soporte conocido de tool calling, agentes, visión general (fuera de OCR), audio ni modo "thinking".
- No se documentan capacidades multilingües; el campo de idiomas figura como no disponible.

## Casos de uso
- Lectura de transcripciones de líneas manuscritas en colecciones de archivo: el modelo convierte recortes de línea en cadenas de texto con una salida CTC que el pipeline puede corregir con diccionarios del corpus.
- Línea base de curva de aprendizaje: permite comparar cómo varía el CER al cambiar el número de escritores de entrenamiento, útil para decidir cuántos anotadores necesitar antes de escalar una anotación.
- Validación de aumentos pinkas: al partir de un punto de control ya aumentado, sirve para medir el efecto del aumento en regímenes de pocos datos.
- Prototipado de OCR histórico en entornos con recursos limitados: con 5,3 millones de parámetros puede correr en CPU o GPU doméstica para pruebas de preprocesado (por ejemplo, contraste y binarización).
- Evaluación reproducible de pipelines de OCR: al incluir `test_predictions.tsv` y `results.json`, se puede usar como benchmark de referencia con 955 líneas de test y métricas CER/WER publicadas.
- Sistemas de transcripción asistida en archivos con pocos escritores: el modelo está entrenado para el dominio de HHD y sirve como componente inicial antes de aplicar un modelo de idioma o una fase de corrección.

## Benchmarks y rendimiento

| Conjunto | Líneas | CER | WER |
|---|---|---|---|
| Test (955 líneas, greedy, contraste estirado) | 955 | 0.0943 | 0.4014 |
| Dev (20 % de escritores, mejor epoch 51) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible explícitamente; con 5,3 millones de parámetros en safetensors, los pesos ocupan unas decenas de MB y la inferencia por línea requiere muy poca memoria (del orden de centenas de MB incluyendo activaciones de BiLSTM y CNN).
- GPU recomendadas: no se especifican en la ficha; por tamaño, cualquier GPU de consumo (por ejemplo RTX 3090/4090) es sobrada; también es viable en CPU.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros.
- Opciones de despliegue: no se documentan; el formato safetensors y el estilo PyLaia sugieren PyTorch/PyLaia o un exportador a ONNX. No hay instrucciones para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas publicadas para este modelo en la información proporcionada. Como alternativas de la misma categoría se podrían considerar otros CRNN/CTC de PyLaia del mismo autor (el punto de control base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`), pero no se han aportado sus métricas para comparar.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s43 | 5.329.926 | no disponible | CER 0.0943 / WER 0.4014 en test (955 líneas) | MIT | Hugging Face |
| Punto de control base `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR de la misma serie | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos, pero al entrenar con solo 50 escritores hay un riesgo claro de sobreajuste al estilo de escritura de esos escritores y de pobre generalización a nuevos escritores.
- Alucinación: en OCR la salida CTC puede producir inserciones y sustituciones; el WER de 0.4014 indica un volumen importante de errores a nivel de palabra.
- Contexto e idioma: no se especifica el idioma cubierto; la codificación de idioma `lc` no viene acompañada de lista de idiomas.
- Licencia: MIT, permisiva para uso comercial, pero sin garantías del autor.
- Caveats de producción: el modelo se ha entrenado sobre 500 líneas con fines experimentales y su mejor epoch es el 51; no se ha realizado fase 2, y el preprocesado de entrada (contraste estirado) es obligatorio en la evaluación. No se especifica compatibilidad con bibliotecas estándar de inferencia.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de verificación externa.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n500-o44-s43
- Punto de control base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Partición de datos: https://huggingface.co/cyttic/hhd-optionb-split
- Paper o blog: no disponible
- Demo: no disponible
