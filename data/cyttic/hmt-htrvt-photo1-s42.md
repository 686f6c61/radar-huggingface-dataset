# cyttic/hmt-htrvt-photo1-s42

## Resumen

`cyttic/hmt-htrvt-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) desarrollado por el autor `cyttic`, entrenado con decodificación CTC y pensado para transcribir manuscritos en hebreo (`he`). Forma parte de un estudio de aumentación de datos denominado `htr-metrics-transfer` (ola 1): el nombre indica el modelo base `htrvt` junto con la configuración de aumentación `photo1` y la semilla `42`.

El modelo resuelve la transcripción automática de imágenes de texto manuscrito, una tarea de visión y OCR donde la variabilidad caligráfica y la degradación fotográfica son habituales. Su relevancia es metodológica: se publica como punto de referencia reproducible dentro de un barrido de aumentación, con métricas concretas de error sobre el conjunto de test HHD Option-B (CER 0,0638, WER 0,2893) y los artefactos asociados (`results.json`).

Los metadatos del Hub indican 13.821.574 parámetros en pesos, un repositorio de 0,1 GB y pesos en formato safetensors. No se dispone de información sobre arquitectura interna, longitud de contexto ni cuantizaciones publicadas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto manuscrito con cabecera CTC) |
| Parámetros totales | 13.821.574 (según metadatos de pesos del Hub) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card identifica la tarea como HTR (reconocimiento de texto manuscrito) y la función de pérdida/decodificación como CTC. El identificador `htrvt` sugiere una variante de reconocedor HTR, pero el autor no detalla en la información disponible el backbone visual, el encoder, la dimensionalidad de los embeddings ni el esquema de atención. Tampoco se especifican el número de tokens de entrenamiento, la resolución de entrada ni el proceso de preprocesado.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo a los escritores del conjunto de desarrollo, y la evaluación se hizo sobre el test HHD Option-B con decodificación voraz (greedy) y sin modelo de lenguaje (no LM). Esta combinación (dividido por escritores, evaluación sin LM) es la que produce las métricas publicadas: CER 0,0638 y WER 0,2893. El detalle completo está referenciado en `results.json`, que no se ha podido inspeccionar en la información proporcionada.

## Capacidades

- Transcripción de texto manuscrito en hebreo a partir de imágenes, con decodificación CTC.
- Reconocimiento entrenado específicamente sobre datos filtrados por escritores, lo que permite evaluar generalización entre autores.
- Decodificación voraz configurable; la model card reporta el resultado sin modelo de lenguaje, por lo que la integración de un LM externo puede mejorar los resultados er, aunque no se documenta.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- El modelo está etiquetado como estudio de aumentación (`photo1`), por lo que su uso más directo es comparativo/experimental más que de producción.

## Casos de uso

- **Transcripción de archivos manuscritos en hebreo**: el modelo recibe una imagen de manuscrito y devuelve una secuencia de caracteres mediante CTC; es adecuado para digitalizar colecciones cuando se dispone de imágenes razonablemente limpias y el idioma es hebreo.
- **Evaluación de aumentación de datos**: como parte del estudio `htr-metrics-transfer` con la configuración `photo1` y la semilla 42, sirve para replicar y comparar el impacto de la aumentación fotográfica frente a otras variantes del estudio.
- **Investigación reproducible en HTR**: las métricas CER/WER y la partición por escritores permiten usar el modelo como punto de referencia en experimentos que midan transferencia de métricas entre conjuntos.
- **Preprocesado de pipelines de OCR**: puede integrarse como etapa de reconocimiento en un flujo que primero detecte líneas o regiones de texto y luego transcriba cada recorte.
- **Análisis de generalización a escritores no vistos**: dado que el entrenamiento excluye a los escritores de desarrollo, es útil para estudiar robustez frente a variación de caligrafía.
- **Construcción de datasets etiquetados**: las transcripciones generadas pueden servir como preetiquetado para revisión humana en corpus hebreos, siempre con validación posterior.

## Benchmarks y rendimiento

Datos reportados en la model card para el test HHD Option-B, decodificación greedy y sin LM:

| Conjunto de evaluación | Decodificación | CER | WER |
|---|---|---|---|
| HHD Option-B test | Greedy, sin LM | 0,0638 | 0,2893 |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 13,8 M de parámetros en FP32 el modelo ocuparía aproximadamente 55 MB en pesos, pero no se documenta el coste del encoder visual ni de los tensores intermedios.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño reducido de parámetros, aunque no está confirmado en la documentación.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors requiere cargar los pesos con la librería de entrenamiento original, no especificada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables de HTR en hebreo ni sobre otras variantes del mismo estudio. Comparativa no disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-htrvt-photo1-s42` | 13,8 M | no disponible | CER 0,0638 / WER 0,2893 (HHD Option-B, greedy, sin LM) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia; además obliga a atribución.
- Solo se ha entrenado y evaluado en hebreo; no hay evidencia de funcionamiento en otros idiomas.
- El modelo está diseñado como experimento de investigación (`hmt-htrvt-photo1-s42`, semilla 42), no como producto; no hay garantías de soporte ni mantenimiento.
- Las métricas se reportan sin modelo de lenguaje y con decodificación greedy; cualquier cambio en el pipeline de decodificación alterará CER y WER.
- Riesgo de alucinación y errores de transcripción en manuscritos degradados: el WER de 0,2893 indica que aproximadamente una de cada tres palabras puede contener errores en el conjunto de test.
- Posibles sesgos derivados de los escritores del corpus HHD Option-B; el rendimiento puede caer fuera de esa distribución.
- No hay información sobre cuantizaciones, requisitos de hardware ni integraciones con servidores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-photo1-s42
- Dataset referenciado en la model card: `cyttic/hhd-optionb-split` (no se ha verificado el enlace directo)
- `results.json` citado en la model card (no incluido en la información proporcionada)
