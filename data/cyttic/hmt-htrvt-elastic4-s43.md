# cyttic/hmt-htrvt-elastic4-s43

## Resumen
cyttic/hmt-htrvt-elastic4-s43 es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) entrenado con decodificación CTC y publicado por el autor cyttic dentro de un estudio de aumentación de datos denominado htr-metrics-transfer. El usuario objetivo es investigación en transcripción automática de manuscritos en hebreo (codigo de idioma `he`), no un asistente conversacional.

El modelo tiene 13.821.574 parámetros y un repositorio de 0,1 GB en formato safetensors. Se entrenó sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de desarrollo, con la aumentación `elastic4` y la semilla 43, y se evaluó con decodificación greedy sin modelo de lenguaje sobre el conjunto de test HHD Option-B, obteniendo CER 0,0858 y WER 0,3646.

Su relevancia radica en que documenta de forma reproducible el efecto de una técnica concreta de aumentación (elastic4) sobre métricas de transcripción en un dominio poco cubierto como el hebreo manuscrito. La licencia cc-by-nc-sa-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con cabecera CTC (familia `htrvt`; detalles de capas no disponibles) |
| Parametros totales | 13.821.574 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones GGUF u otras) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo pertenece a la familia `htrvt`, un esquema de reconocimiento de texto manuscrito con salida CTC (Connectionist Temporal Classification). No se detalla en la model card el número de capas, el mecanismo de atención ni el extractor visual empleado, por lo que la arquitectura exacta queda como no disponible más allá de la cabecera CTC y los 13,8 millones de parámetros totales.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` en su partición de train, excluyendo a los escritores reservados para desarrollo, con la configuración de aumento de datos `elastic4` y semilla 43. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje, lo que aísla el rendimiento acústico/visual del modelo sin corrección léxica. Los resultados completos se remiten a un archivo `results.json` del repositorio.

## Capacidades
- Transcripción de imágenes de texto manuscrito en hebreo mediante decodificación CTC.
- Salida a nivel de carácter y de palabra evaluable con CER y WER.
- Decodificación greedy sin modelo de lenguaje (la configuración reportada).
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas ni visión general.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documenta modo de razonamiento explícito ni capacidades de audio.

## Casos de uso
- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas o regiones manuscritas y permite indexar colecciones documentales con un CER reportado de 0,0858 en el conjunto de test HHD Option-B.
- Investigación en aumentación de datos: sirve como punto de comparación reproducible (augmentation `elastic4`, semilla 43) frente a otras variantes del estudio htr-metrics-transfer para medir el impacto en CER y WER.
- Evaluación de pipelines HTR: al publicarse métricas sin modelo de lenguaje, permite calibrar el peso de la corrección léxica posterior comparando decodificación greedy con decodificación asistida por LM.
- Extracción de campos en formularios manuscritos en hebreo: integrado tras un detector de líneas o regiones, transcribe campos concretos para su posterior validación humana.
- Generación de datos etiquetados auxiliares: las transcripciones pueden usarse para preetiquetar corpus manuscritos antes de una revisión manual, reduciendo el coste de anotación.
- Línea base en proyectos de HTR en hebreo: con 13,8 millones de parámetros y un repo de 0,1 GB, es adecuado como referencia ligera para comparar modelos mayores o con LM.

## Benchmarks y rendimiento
Datos reportados por el autor en la model card (test HHD Option-B, decodificación greedy, sin modelo de lenguaje):

| Metrica | Valor |
|---|---|
| CER | 0.0858 |
| WER | 0.3646 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 13,8 millones de parámetros en safetensors y un repo de 0,1 GB, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) sería suficiente, aunque el dato no está documentado por el autor.
- Cabe en GPU consumer: sí, por el tamaño de parámetros y del repositorio (0,1 GB), aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan; el formato safetensors requiere cargar los pesos con el código del autor o un framework compatible con la arquitectura `htrvt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se han publicado comparaciones con modelos similares en la informacion disponible. El propio estudio htr-metrics-transfer incluye otras variantes (distintas aumentaciones y semillas) que serían los comparables naturales, pero no se proporcionan sus métricas en esta ficha.

| Modelo | Parametros | Contexto | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-elastic4-s43 | 13.821.574 | no disponible | 0.0858 / 0.3646 | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes de htr-metrics-transfer | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia cc-by-nc-sa-4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El WER de 0,3646 es notablemente alto en relación con el CER de 0,0858, lo que indica errores frecuentes a nivel de palabra pese a una tasa de error por carácter moderada.
- Solo soporta hebreo (`he`); no hay evidencia de multilingüismo.
- Entrenado y evaluado en un único corpus (HHD Option-B), por lo que la generalización a otras manos, épocas o estilos de escritura no está verificada.
- Las métricas se obtuvieron con decodificación greedy y sin modelo de lenguaje; en producción con LM los resultados pueden variar y no están documentados.
- No se documentan sesgos, comportamiento ante entradas fuera de dominio ni riesgos específicos de alucinación más allá de los errores propios de un sistema CTC.
- El repositorio no incluye pipeline declarado en el Hub, por lo que la integración requiere código propio.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-elastic4-s43
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
