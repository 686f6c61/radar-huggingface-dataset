# cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s43

## Resumen

`cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, al estilo de PyLaia. Lo publica el usuario `cyttic` como parte de un estudio de curvas de aprendizaje sobre el *split* HHD Option-B (`cyttic/hhd-optionb-split`), entrenado desde cero con 1000 líneas de entrenamiento procedentes de 74 escritores.

El modelo combina 5 bloques convolucionales con una BiLSTM de 3 capas y decodificación CTC voraz (*greedy*). Con solo 1000 líneas de entrenamiento y aumento de datos activado, alcanza un CER de 0,0983 y un WER de 0,4074 sobre un conjunto de test de 955 líneas con entrada sometida a *contrast stretching*. Es relevante como referencia experimental de bajo recurso en HTR: muestra hasta dónde llega un CRNN clásico cuando se restringe drásticamente el volumen de datos de entrenamiento.

El repositorio tiene 5.329.926 parámetros y un tamaño de 0,0 GB según los metadatos del Hub, con licencia CC BY-NC-SA 4.0 (uso no comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de líneas de texto, no de contexto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN CTC habitual en HTR: una pila de 5 bloques convolucionales extrae características de la imagen de la línea manuscrita, una BiLSTM de 3 capas modela la secuencia resultante y una cabeza CTC produce la transcripción sin necesidad de segmentación previa a nivel de carácter. La decodificación empleada en la evaluación es voraz (*greedy*).

El entrenamiento se realizó desde cero sobre el *split* HHD Option-B, con 1000 líneas de entrenamiento de 74 escritores seleccionados mediante subconjuntos anidados (`SUBSET_SEED 42`). Se aplicó aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). El mejor *checkpoint* corresponde a la época 109, evaluado sobre el 20 % de escritores de desarrollo fijo, sin fase 2. La entrada de test se sometió a *contrast stretching*. No se dispone de información sobre el número total de tokens ni sobre el uso de RLHF/DPO (no aplica a este tipo de modelo).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (transcripción imagen a texto).
- Decodificación CTC voraz sobre secuencias de caracteres.
- Robustez parcial a variaciones de contraste gracias al *contrast stretching* en la entrada de evaluación.
- Aumento de datos durante el entrenamiento para mejorar la generalización con pocos datos.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imágenes de texto manuscrito.
- Capacidades multilingües: no disponible (no se especifica el idioma del corpus HHD).

## Casos de uso

- Digitalización de archivos manuscritos históricos: el modelo transcribe líneas de documentos escaneados y puede integrarse en un pipeline de OCR/HTR para fondos documentales con escritura manuscrita, siempre que el dominio se parezca al corpus HHD.
- Reconocimiento de formularios y notas manuscritas: útil para extraer texto de líneas en formularios o cuadernos cuando no se requiere un modelo de gran escala y se dispone de recursos limitados.
- Investigación en HTR de bajo recurso: sirve como línea base reproducible (semilla 43, 1000 líneas, 74 escritores) para estudiar curvas de aprendizaje y comparar técnicas de aumento de datos.
- Prototipado académico: al tener solo ~5,3 M de parámetros, puede ejecutarse en CPU o GPU modesta para experimentos docentes o de validación de pipelines CTC.
- Evaluación de técnicas de preprocesado: el uso de *contrast stretching* en test permite comparar el impacto de mejoras de imagen sobre el CER/WER.
- Generación de datos etiquetados: las predicciones (`test_predictions.tsv`) pueden usarse para analizar errores y guiar la anotación de nuevos datos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (955 líneas, decodificación voraz, entrada con *contrast stretching*):

| Metrica | Valor |
|---|---|
| CER | 0,0983 |
| WER | 0,4074 |
| Mejor época | 109 |
| Líneas de entrenamiento | 1000 (74 escritores) |
| Líneas de test | 955 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna (RTX 3060 o superior) es suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: no disponible (el repo incluye `model.safetensors`, `results.json`, `test_predictions.tsv` y logs de entrenamiento; no se documenta integración con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un CRNN CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, los modelos HTR basados en CRNN CTC (estilo PyLaia) son comparables en arquitectura a este, pero no se aportan métricas de alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s43 | 5.329.926 | no disponible | CER 0,0983 / WER 0,4074 (test HHD) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas CRNN CTC (PyLaia, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 1000 líneas y 74 escritores: la generalización a otros escritores, dominios o estilos de escritura es limitada.
- WER elevado (0,4074) pese al CER relativamente bajo (0,0983): los errores a nivel de palabra son frecuentes, lo que limita su uso en producción sin postprocesado o corrección.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- No se especifica el idioma ni la composición del corpus HHD en la información disponible.
- Riesgo de alucinación en el sentido de transcripciones incorrectas o caracteres espurios propios de la decodificación CTC voraz.
- No se documentan sesgos específicos, pero al provenir de un conjunto reducido de escritores puede presentar sesgo hacia sus estilos caligráficos.
- El repositorio figura con 0 descargas y 0 likes y tamaño de 0,0 GB en el Hub, lo que puede indicar que los pesos no están completos o que el repo es meramente experimental; conviene verificar la disponibilidad real de `model.safetensors` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-hhdonly-aug-n1000-s43
- Split de datos referenciado: `cyttic/hhd-optionb-split` (https://huggingface.co/datasets/cyttic/hhd-optionb-split)
- Script de aumento de datos mencionado en la model card: `exp42_pinkas/pinkas_augment.py` (no se proporciona URL)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
