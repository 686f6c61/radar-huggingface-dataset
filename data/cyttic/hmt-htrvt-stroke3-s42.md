# cyttic/hmt-htrvt-stroke3-s42

## Resumen
`cyttic/hmt-htrvt-stroke3-s42` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en inglés) desarrollado por el usuario cyttic como parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`, ola 1. Se entrenó con la variante `htrvt` y la estrategia de aumento `stroke3` con semilla 42, sobre el conjunto de entrenamiento `cyttic/hhd-optionb-split` excluyendo los escritores de validación.

El objetivo es transcribir texto manuscrito en hebreo (`he`) mediante un esquema de decodificación CTC. Con 13,82 millones de parámetros, es un modelo compacto orientado a métricas de reconocimiento, no a generación de texto ni a razonamiento. Su relevancia radica en servir como punto de referencia reproducible para medir cómo afectan las técnicas de aumento de datos (en concreto `stroke3`) al rendimiento en HTR, con métricas publicadas (CER 0,0606 y WER 0,2782) sobre el conjunto de test HHD Option-B.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como HTR con decodificación CTC) |
| Parámetros totales | 13.821.574 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (`cc-by-nc-sa-4.0`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna más allá de las etiquetas `htr` y `ctc`: se trata de un modelo de reconocimiento de texto manuscrito entrenado con pérdida CTC y decodificación voraz (greedy), sin modelo de lenguaje externo. El identificador sugiere una variante `htrvt` dentro del estudio `htr-metrics-transfer`, pero no se especifican capas, tipo de encoder (CNN, transformer o híbrido) ni mecanismo de atención.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, con el aumento `stroke3` y semilla 42, dentro de la ola 1 del estudio. Los detalles completos se remiten a un archivo `results.json` del repositorio. No se indica el número de tokens, la composición del dataset ni si hubo ajuste fino adicional (RLHF/DPO no aplica en este tipo de tarea).

## Capacidades
- Reconocimiento de texto manuscrito en hebreo a partir de imágenes, con salida decodificada mediante CTC voraz.
- Evaluación reproducible con métricas CER (tasa de error de caracteres) y WER (tasa de error de palabras).
- Entrenamiento con aumento de datos (`stroke3`) orientado a estudiar la transferencia de métricas HTR.
- No es un modelo generativo de texto libre, ni de razonamiento, ni de código.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al hebreo (`he`).
- Capacidades especiales (modo pensamiento, visión general, audio): no disponibles; la entrada es imagen de escritura manuscrita en el contexto de HTR.

## Casos de uso
- Digitalización de archivos manuscritos en hebreo: el modelo transcribe imágenes de escritura a texto con un CER de 0,0606 en el test HHD Option-B, adecuado para pipelines de preservación documental.
- Estudio comparativo de aumentación de datos: sirve como referencia (semilla 42, aumento `stroke3`) para medir el impacto de distintas estrategias de aumento en HTR frente a otras configuraciones del mismo estudio.
- Investigación en métricas de transferencia HTR: el conjunto `htr-metrics-transfer` permite analizar la correlación entre métricas de validación y test.
- Preprocesado para OCR histórico en hebreo: como primer paso en pipelines de digitalización donde se requiere texto base antes de corrección humana.
- Benchmark de referencia para modelos HTR compactos: con 13,8 M de parámetros y pesos safetensors, es ligero para experimentos de ablación.
- Extracción de texto en formularios o manuscritos hebreos controlados: útil en entornos de investigación con datos similares al corpus HHD Option-B, dado el entrenamiento específico.
- Validación de técnicas de decodificación CTC: permite reproducir el resultado con decodificación voraz sin modelo de lenguaje frente a variantes con LM.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre el test HHD Option-B (decodificación voraz, sin modelo de lenguaje):

| Métrica | Valor |
|---|---|
| CER | 0,0606 |
| WER | 0,2782 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma exacta; con 13,82 millones de parámetros y pesos safetensors (repo de 0,1 GB), la inferencia cabe en GPUs de consumo con amplio margen.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU de consumo moderna (RTX 3060 o superior) es suficiente, y también A100/H100 para procesamiento por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: no disponibles en la información proporcionada; al usar safetensors, sería necesario cargarlo con la librería del framework de entrenamiento (no indicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-stroke3-s42 | 13,82 M | no disponible | CER 0,0606 / WER 0,2782 (HHD Option-B) | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir derivados bajo la misma licencia; además impone atribución.
- Modelo especializado únicamente en hebreo (`he`); no soporta otros idiomas.
- Entrenado y evaluado sobre un corpus concreto (`cyttic/hhd-optionb-split` / HHD Option-B); el rendimiento fuera de esa distribución (otras manos, estilos o resoluciones) no está garantizado.
- El WER (0,2782) es notablemente superior al CER (0,0606), lo que indica errores frecuentes a nivel de palabra pese a una precisión razonable por carácter.
- Sin modelo de lenguaje en la decodificación: no hay corrección contextual, lo que puede aumentar errores en palabras ambiguas.
- Riesgo de sesgo hacia los escritores y características del corpus de entrenamiento; no se documentan análisis de sesgo.
- No hay información sobre cuantizaciones ni formatos optimizados (GGUF, ONNX), lo que puede complicar el despliegue en producción.
- Descargas y likes en el Hub son 0 en el momento de la consulta; es un artefacto de investigación sin validación comunitaria amplia.
- Arquitectura, datos de entrenamiento y requisitos de hardware no están documentados en detalle, lo que limita la reproducibilidad fuera del estudio original.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke3-s42
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Detalles del estudio: archivo `results.json` dentro del repositorio del modelo (no se proporciona URL directa en la información disponible).
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
