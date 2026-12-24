# cyttic/hmt-htrvt-stroke1-s42

## Resumen
`cyttic/hmt-htrvt-stroke1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, Handwritten Text Recognition) entrenado con CTC y emisiones en hebreo (`he`), desarrollado por el usuario `cyttic`. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer` (oleada 1), en el que se compara la variante de arquitectura `htrvt` con la augmentación `stroke1` y la semilla aleatoria 42. El modelo se entrenó sobre el conjunto de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores reservados para validación, y se evaluó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje, obteniendo un CER de 0,0613 y un WER de 0,2780.

El checkpoint publica 13.821.574 parámetros (unos 13,8 millones) en formato `safetensors`, con un tamaño de repositorio de aproximadamente 0,1 GB. No se trata de un modelo generativo de propósito general, sino de un modelo especializado en una única tarea: transcribir líneas de escritura manuscrita en hebreo a texto plano. Su utilidad inmediata es servir como referencia reproducible para medir el impacto de técnicas de aumento de datos en HTR, y como punto de partida para pipelines de digitalización de documentos hebreos.

Es relevante ahora porque la información pública sobre HTR en hebreo es escasa y los resultados se publican con protocolo experimental y métricas explícitas (CER y WER), lo que permite reproducir y comparar. Los datos disponibles son muy limitados: no hay ficha de modelo en el Hub, no hay documentación de arquitectura detallada ni benchmarks comparativos con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo HTR con salida CTC (variante denominada `htrvt`); no se detalla la topología interna |
| Parametros totales | 13.821.574 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue un esquema de reconocimiento de texto manuscrito con función de pérdida CTC, según las etiquetas `htr` y `ctc` declaradas por el autor. La variante se identifica como `htrvt`, dato que probablemente designa la configuración de red empleada en el estudio `htr-metrics-transfer`, aunque no se especifica el número de capas, las dimensiones ocultas ni el mecanismo de atención en la información disponible. Con 13,8 millones de parámetros, el modelo es de tamaño pequeño y está pensado para entrenamiento y despliegue ligeros sobre recortes de línea.

Los datos de entrenamiento proceden de `cyttic/hhd-optionb-split`, usando la partición de train con los escritores de validación eliminados, lo que configura una evaluación por escritores no vistos. La augmentación aplicada es `stroke1`, una transformación sintética orientada a deformaciones de trazo u orientadas a simular variabilidad de escritura; los objetivos y parámetros concretos de esa augmentación no se detallan. La evaluación se realizó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje (sin beam search ni rescoring), obteniendo CER 0,0613 y WER 0,2780. No hay información sobre datos preentrenados, número de tokens de entrenamiento, epochs ni uso de RLHF ni DPO.

## Capacidades
- Reconocimiento de texto manuscrito (HTR) en hebreo sobre imágenes de líneas de texto.
- Decodificación CTC para producir secuencias de salida.
- Evaluación reproducible por escritores no vistos gracias a la partición de entrenamiento declarada.
- Métricas explícitas de calidad: CER y WER publicados en la ficha y referencia a `results.json`.
- Aumentación de datos integrada en el estudio (`stroke1`), pensada para mejorar la robustez frente a variabilidad de trazo.
- Sin funcionalidades de generación de texto, conversación, tool calling, agentes, visión general, audio ni modo de razonamiento.

## Casos de uso
- Digitalización de archivos manuscritos hebreos: el modelo transcribe líneas de escritura y puede integrarse en un pipeline de segmentación de páginas más reconocimiento línea a línea, hasta llegar a documentos estructurados.
- Estudio de transferencia de métricas en HTR: con CER 0,0613 y WER 0,2780 sobre HHD Option-B sin LM, sirve como baseline reproducible para medir el efecto de la augmentación `stroke1` frente a variantes sin augmentación.
- Validación de arquitecturas HTR: al compartir partición de datos con la variante `htrvt`, permite comparar la misma red bajo distintas condiciones de augmentación y semillas.
- Investigación sobre sensibilidad a la semilla: la semilla 42 queda fijada en la ficha, lo que permite replicar el experimento y comparar con otras semillas del mismo estudio.
- Evaluación de robustez por escritor: al excluir los escritores de dev del train, el modelo puede usarse para medir generalización a nuevos escribientes en corpus hebreos.
- Análisis de errores en hebreo: comparar CER (0,0613) y WER (0,2780) permite detectar si los errores se concentran a nivel de carácter o de palabra, una diferencia relevante en escritura con rasgos diacríticos y sin separadores claros.
- Prototipado académico: con 13,8 millones de parámetros y 0,1 GB de repo, puede cargarse en máquinas modestas para experimentos de investigación sin infraestructura de GPU de gran escala.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Decodificacion | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | greedy | no | 0,0613 | 0,2780 |

No se han publicado resultados de benchmarks adicionales (BBOX, MMLU, HumanEval u otros) en la información disponible. Los únicos datos de rendimiento proceden de la model card y de la referencia a `results.json`, archivo no incluido en la información suministrada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. Con 13,8 millones de parámetros y pesos `safetensors`, el peso del modelo en FP32 sería de unos 55 MB, y cerca de 28 MB en FP16 o BF16; el consumo real dependerá de la resolución de entrada y del tamaño de batch.
- GPU recomendadas: no disponible; por el tamaño del checkpoint cabe en tarjetas consumer de gama baja y media (GTX, RTX, T4), aunque no se han publicado medidas de rendimiento.
- Cabe en GPU consumer: sí, estimación basada en el tamaño del checkpoint (0,1 GB de repositorio), no en mediciones del autor.
- Opciones de despliegue: no disponible; al ser un modelo de tarea específica con salida CTC, no encaja en servidores de LLM como vLLM, Ollama o TGI, y requeriría un script de inferencia propio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No hay información suficiente para establecer una comparativa. La única referencia dentro del propio estudio es la variante `htrvt` con la misma augmentación `stroke1` y la semilla 42, que no constitue un modelo alternativo externo. No se dispone de datos descriptivos de modelos HTR hebreos comparables con los que contrastar parámetros, contexto, licencia o disponibilidad.

| Modelo | Parametros | Contexto | CER / WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-htrvt-stroke1-s42 | 13,82 M | no aplica | 0,0613 / 0,2780 | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas de HTR en hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia CC BY-NC-SA 4.0: el uso comercial está restringido y las obras derivadas deben compartirse con la misma licencia; conviene revisarlo antes de cualquier aplicación de producción o de pago.
- Especialización estricta: el modelo solo cubre hebreo y la tarea HTR; no es un modelo generativo ni un asistente de propósito general y no sirve para otras tareas de texto.
- Documentación insuficiente: la ficha de modelo no describe la arquitectura ni el preprocesado; inferir el formato de entrada o la tokenización exige revisar `results.json` y el repositorio de origen.
- Riesgo de alucinación y de predicciones plausibles: en modelos CTC la decodificación greedy sin LM puede producir caracteres espurios en zonas ambiguas; la ficha ya evalúa sin modelo de lenguaje, de modo que el WER de 0,2780 refleja reconocimiento puro sin rescoring.
- Evaluación limitada a un experimental controlado: un único split, semilla fijada (42) y una variante `stroke1`; no hay intervalos de confianza ni múltiples semillas.
- Dependencia del conjunto de datos: el rendimiento depende de la distribución de escritores y formatos de `cyttic/hhd-optionb-split`; en otros corpus hebreos con otros estilos o superficies el CER y el WER podrían degradarse.
- Sin garantías de soporte: 0 descargas y 0 likes en el Hub a la fecha de consulta; el mantenimiento y la atención a incidencias no están garantizados.

## Enlaces
- Model card en Hugging Face: https://huggingface.co/cyttic/hmt-htrvt-stroke1-s42
- Conjunto de datos de origen: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Variante completa del estudio (referencia `htrvt`): https://huggingface.co/cyttic/htrvt
- Otros enlaces (paper, blog, repositorio de código, demo): no disponibles en la información proporcionada.
