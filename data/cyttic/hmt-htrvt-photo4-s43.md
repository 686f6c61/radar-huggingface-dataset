# cyttic/hmt-htrvt-photo4-s43

## Resumen

cyttic/hmt-htrvt-photo4-s43 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) entrenado con cabecera CTC y publicado por el usuario cyttic como parte de un estudio de aumentación de datos denominado "htr-metrics-transfer". El modelo corresponde a la variante de arquitectura `htrvt` con la estrategia de aumentación `photo4` y la semilla 43, y se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo.

El problema que aborda es la transcripción automática de escritura manuscrita, en este caso en lengua hebrea (único idioma declarado en el repositorio). Su relevancia es acotada: se trata de un artefacto de investigación experimental, sin descargas ni interacciones registradas, cuyo interés principal es documentar el efecto de una técnica concreta de aumentación sobre las métricas de error.

El modelo pesa 13.821.574 parámetros en formato safetensors, con un repositorio de aproximadamente 0,1 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en hardware modesto. No se dispone de información sobre la longitud de contexto ni sobre la arquitectura interna más allá de las etiquetas `htr` y `ctc`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas `htr` y `ctc`; cabecera de decodificación CTC) |
| Parámetros totales | 13.821.574 |
| Parámetros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card únicamente identifica la arquitectura mediante el identificador `htrvt` y la etiqueta `ctc`, lo que indica un modelo de reconocimiento de texto manuscrito con decodificación Connectionist Temporal Classification. No se detalla el número de capas, el mecanismo de atención ni si se trata de un transformer, un modelo híbrido CNN-transformer o de otra familia. El número total de parámetros (13.821.574) sí está disponible en los metadatos del Hub.

El entrenamiento se realizó sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores de desarrollo, con la aumentación `photo4` y la semilla 43, dentro del estudio "htr-metrics-transfer". En la evaluación sobre el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje, se obtuvieron CER 0,0717 y WER 0,3078. Los detalles completos del experimento se remiten a un archivo `results.json` no incluido en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo mediante decodificación CTC.
- Inferencia con decodificación greedy sin modelo de lenguaje, tal como se documenta en la evaluación publicada.
- Capacidad de transcripción en el dominio de los conjuntos de entrenamiento y evaluación del proyecto `cyttic/hhd-optionb-split`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multietapa, visión, audio o modo de pensamiento.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transcribe líneas de escritura manuscrita a texto plano con una base de 13,8 M de parámetros, adecuada para procesos por lotes sobre colecciones históricas.
- Investigación en aumentación de datos para HTR: el modelo sirve como punto de comparación frente a otras variantes del mismo estudio (`photo4` con otras semillas u otras estrategias de aumentación) para medir la transferencia de métricas.
- Evaluación reproducible de pipelines CTC: al documentarse CER 0,0717 y WER 0,3078 sin modelo de lenguaje, sirve como referencia base para medir la mejora que aportan decodificadores con LM o beam search.
- Prototipado de OCR manuscrito para desarrolladores que necesiten validar un flujo de transcripción en hebreo antes de invertir en modelos mayores.
- Benchmarking de cuantización y despliegue: con 0,1 GB de pesos, permite experimentar con cuantizaciones y medir su impacto en CER/WER en hardware convencional.
- Extracción de texto para anotación asistida: puede generar transcripciones iniciales que un revisor humano corrige, reduciendo el coste de anotar nuevos conjuntos de escritura manuscrita hebrea.

## Benchmarks y rendimiento

| Conjunto | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B (test) | Greedy | No | 0,0717 | 0,3078 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros), ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 13,8 M de parámetros en safetensors los pesos ocupan del orden de decenas de MB en precisión nativa (el repositorio completo mide 0,1 GB).
- GPU recomendadas: no disponibles. Por tamaño, el modelo es ejecutable en GPU de gama de consumo y en CPU.
- Cabida en GPU de consumo: previsiblemente sí en cualquier GPU moderna con más de 1 GB de VRAM, dado el tamaño del artefacto.
- Opciones de despliegue: no disponibles en la información proporcionada; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de HTR en hebreo con los que establecer una tabla de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir bajo la misma licencia, lo que impide su integración en productos comerciales.
- Modelo experimental de investigación: deriva de un estudio de aumentación con una semilla concreta (43), sin garantías de robustez fuera del dominio evaluado.
- Único idioma declarado (hebreo); no hay evidencia de funcionamiento en otros idiomas.
- El WER de 0,3078 es elevado en comparación con el CER de 0,0717, lo que indica errores a nivel de palabra que pueden degradar tareas posteriores que dependan de segmentación por palabras.
- La métrica se reportó sin modelo de lenguaje; en producción con LM los resultados variarán y no están documentados.
- No hay información sobre sesgos, riesgo de alucinación ni longitud máxima de secuencia de entrada.
- Sin descargas ni interacciones en el Hub: no existe validación comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo4-s43
- Dataset de entrenamiento referenciado en la model card: `cyttic/hhd-optionb-split` (referencia textual, sin URL en la información disponible)
- Detalles de resultados: archivo `results.json` mencionado en la model card (sin URL en la información disponible)
