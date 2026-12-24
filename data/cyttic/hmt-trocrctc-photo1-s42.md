# cyttic/hmt-trocrctc-photo1-s42

## Resumen

`cyttic/hmt-trocrctc-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario `cyttic` en el marco de un estudio de aumento de datos denominado `htr-metrics-transfer` (oleada 1). El modelo emplea una arquitectura TrOCR con cabeza CTC y se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de validación, con una estrategia de *data augmentation* concreta etiquetada como `photo1` y semilla 42.

El propósito del modelo es transcribir líneas de texto manuscrito en hebreo (`he`) a texto digital, evaluando cómo distintas estrategias de aumento de datos afectan a las métricas de reconocimiento. Su relevancia radica en que documenta resultados concretos y reproducibles sobre el conjunto de test HHD Option-B con decodificación voraz y sin modelo de lenguaje: CER 0,1220 y WER 0,4908.

Cuenta con 87.279.756 parámetros y un tamaño de repositorio de aproximadamente 0,3 GB, lo que lo sitúa en una escala manejable para experimentación en HTR. Su licencia `cc-by-nc-sa-4.0` restringe el uso comercial y obliga a compartir bajo la misma licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (transformer encoder-decoder para HTR) |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma TrOCR combinado con una cabeza de clasificación CTC (*Connectionist Temporal Classification*), orientado a la transcripción de líneas de texto manuscrito. La cabecera CTC permite alinear secuencias de salida con la imagen de entrada sin requerir segmentación previa a nivel de carácter.

El entrenamiento se realizó sobre el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo explícitamente a los escritores de desarrollo (*dev writers*) para evitar fuga de información. Se aplicó una estrategia de aumento de datos denominada `photo1` con semilla 42. No se ha documentado en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se indica si se usó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo a partir de imágenes de líneas de texto.
- Alineación automática secuencia-imagen mediante CTC, sin necesidad de segmentación por carácter.
- Decodificación voraz (*greedy decoding*) documentada en la evaluación.
- Soporte multilingüe limitado al hebreo (`he`).
- No se documenta soporte de *tool calling*, agentes, visión general, audio ni modos de razonamiento explícito.
- No se documenta capacidad de generación de texto libre; su tarea es de transcripción.

## Casos de uso

- Digitalización de archivos manuscritos hebreos: el modelo transcribe líneas de documentos históricos o administrativos escritos a mano, permitiendo construir corpus digitales a partir de material escaneado.
- Automatización de la entrada de formularios manuscritos en hebreo: integrado tras un módulo de detección de líneas, convierte respuestas manuscritas en campos estructurados, reduciendo la transcripción manual.
- Investigación en aumento de datos para HTR: el repositorio forma parte de un estudio sistemático (`htr-metrics-transfer`) que permite comparar el efecto de distintas aumentaciones sobre CER y WER, útil para investigadores que diseñan pipelines de entrenamiento.
- Evaluación reproducible de modelos HTR: con CER 0,1220 y WER 0,4908 sobre HHD Option-B, sirve como línea base documentada frente a otros modelos entrenados con la misma partición.
- Procesamiento de colecciones epistolares o manuscritos literarios en hebreo: permite una primera transcripción automática que luego se corrige manualmente, acelerando el trabajo filológico.
- Prototipado de OCR de bajo coste en entornos con recursos limitados: con ~87 M de parámetros y 0,3 GB de pesos, puede ejecutarse en hardware modesto para validar pipelines antes de escalar.
- Generación de datos sintéticos de evaluación: los resultados del estudio pueden emplearse para calibrar expectativas de calidad de transcripción en proyectos de humanidades digitales.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test HHD Option-B, con decodificación voraz y sin modelo de lenguaje:

| Métrica | Valor |
|---|---|
| CER | 0,1220 |
| WER | 0,4908 |

No se han publicado resultados adicionales de benchmarks en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con ~87 M de parámetros, en fp32 los pesos ocupan aproximadamente 0,35 GB, y en fp16 alrededor de 0,17 GB, sin contar memoria de activaciones ni buffers de imagen.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es previsiblemente suficiente, aunque no hay datos oficiales.
- Cabida en GPU consumer: probablemente sí, dado el tamaño, pero no documentado.
- Opciones de despliegue: no documentadas. Al usar safetensors y arquitectura TrOCR, podría integrarse con frameworks de la librería Transformers, aunque no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor enmarca este modelo dentro de un estudio interno (`htr-metrics-transfer`) sin referenciar alternativas concretas.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-photo1-s42 | 87,28 M | no disponible | he | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohíbe el uso comercial y obliga a compartir derivados bajo la misma licencia; además exige atribución.
- Especialización muy estrecha: entrenado únicamente para HTR en hebreo; no es un modelo generalista y no debe usarse para otras lenguas o tareas.
- El WER de 0,4908 es alto en términos absolutos, lo que sugiere que la salida requiere revisión humana en escenarios de producción.
- El CER de 0,1220 indica que aproximadamente uno de cada ocho caracteres puede ser erróneo en las condiciones evaluadas.
- Evaluación limitada: resultados reportados solo sobre HHD Option-B, con decodificación voraz y sin modelo de lenguaje; el rendimiento con decodificación con LM u otros conjuntos no está documentado.
- Riesgo de sesgo hacia los estilos de escritura presentes en el dataset de entrenamiento (`hhd-optionb-split`), ya que los escritores de desarrollo se excluyeron pero no se detalla la diversidad restante.
- No se documenta el comportamiento del modelo ante imágenes de baja calidad, rotaciones o resoluciones distintas a las de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- No se especifican limitaciones de longitud de contexto ni resolución de imagen soportada.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo1-s42
- Dataset de entrenamiento (referenciado en la model card): `cyttic/hhd-optionb-split` (no se ha proporcionado URL directa)
- Resultados detallados: fichero `results.json` citado en la model card (no se ha proporcionado URL directa)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
