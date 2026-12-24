# cyttic/hmt-trocrctc-stroke4-s43

## Resumen

`cyttic/hmt-trocrctc-stroke4-s43` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Forma parte de un estudio de aumento de datos (`htr-metrics-transfer`) en el que se entrenan variantes de un mismo modelo base (`trocrctc`) con distintas estrategias de *augmentation* y semillas; esta variante concreta corresponde al aumento `stroke4` con semilla 43.

El modelo resuelve el problema de transcribir líneas de texto manuscrito en hebreo moderno (`he`) a texto digital, usando un cabezal CTC sobre una arquitectura tipo TrOCR. Su relevancia es experimental: sirve para medir cómo afecta un esquema concreto de aumento de datos a las métricas CER/WER en un corpus de evaluación fijo (HHD Option-B), no como modelo de propósito general ni listo para producción.

El checkpoint ocupa unos 87,3 millones de parámetros en pesos safetensors y un repositorio de 0,3 GB. La información pública disponible es mínima: solo la model card con el resultado del experimento y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabezal CTC (familia `trocrctc`); detalles internos no disponibles |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de línea de texto; dimensiones no especificadas) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `trocrctc`, es decir, una variante de TrOCR en la que la decodificación se realiza con un cabezal CTC (Connectionist Temporal Classification) en lugar de, o además de, un decodificador autorregresivo. La model card no detalla el backbone visual ni el encoder de texto, por lo que no se pueden confirmar dimensiones de capas, número de cabezas de atención ni resolución de entrada.

El entrenamiento se realizó sobre el conjunto `cyttic/hhd-optionb-split` (partición *train*) excluyendo a los escritores del conjunto de desarrollo, con el esquema de aumento `stroke4` y semilla 43. La evaluación se hizo sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje. No se indica en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si hubo ajuste fino adicional (RLHF/DPO no aplica a una tarea de OCR). El resultado del experimento es CER 0,1069 y WER 0,4451.

## Capacidades

- Transcripción de texto manuscrito en hebreo a nivel de línea (HTR).
- Decodificación greedy CTC sin modelo de lenguaje externo.
- Evaluación reproducible mediante CER y WER sobre el conjunto HHD Option-B.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión general (descripción de imágenes, VQA), audio ni traducción.
- Capacidad multilingüe limitada al hebreo según la etiqueta `language: he`.

## Casos de uso

- Digitalización de manuscritos hebreos: transcribir líneas segmentadas de documentos históricos o administrativos en hebreo, usando el modelo como componente de un pipeline de OCR con segmentación previa de líneas.
- Estudio comparativo de aumentos de datos: reproducir o contrastar los resultados CER/WER de esta semilla y `stroke4` frente a otras variantes del mismo estudio para decidir qué esquema de *augmentation* conviene en un corpus propio.
- Investigación en métodos CTC para HTR: usar el checkpoint como línea base para experimentar con rescorado por modelo de lenguaje, dado que el resultado publicado se obtuvo sin LM y deja margen (WER 0,4451).
- Generación de datos sintéticos etiquetados: emplear transcripciones asistidas por el modelo para preetiquetar líneas manuscritas y revisarlas manualmente, acelerando la anotación de nuevos conjuntos.
- Validación de pipelines de preprocesado: comparar métricas antes y después de cambios en binarización, deskewing o segmentación, manteniendo fijo este checkpoint como referencia.
- Benchmark académico interno: incorporar la variante `stroke4`/semilla 43 a una tabla de resultados de transferencia de métricas HTR, complementando los checkpoints hermanos del repositorio `cyttic`.

## Benchmarks y rendimiento

| Conjunto | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B test | Greedy | No | 0,1069 | 0,4451 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; estos benchmarks generales no son aplicables a un modelo de HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 87,3 M de parámetros en safetensors, los pesos en fp32 ocupan aproximadamente 0,35 GB, por lo que la inferencia en GPU consumer de gama media o baja (por ejemplo, 4-8 GB) es viable si se respeta la resolución de entrada.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de centro de datos (A100, H100) sin problema.
- Compatibilidad con consumer GPU: sí, presumiblemente, dado el reducido número de parámetros.
- Opciones de despliegue: no documentadas en la model card. No se publican versiones GGUF ni ONNX; sería necesario exportar desde safetensors o usar el framework de origen (no especificado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-stroke4-s43 | 87,3 M | no disponible | he | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas | CER 0,1069 / WER 0,4451 (HHD Option-B) |
| Otras variantes de cyttic (`trocrctc`, distintas aug/seeds) | similares | no disponible | he | CC BY-NC-SA 4.0 (probable) | no disponible | no disponible en la información proporcionada |
| TrOCR (Microsoft) original | no disponible | no disponible | en (principalmente) | no disponible en la información proporcionada | Hugging Face | no disponible en la información proporcionada |

No se han identificado en la información proporcionada modelos comparables con datos numéricos verificables para esta tarea y este idioma; la comparativa con alternativas queda, por tanto, incompleta.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige atribución y compartir igual; no es apta para productos comerciales sin licencia adicional.
- El WER de 0,4451 es elevado: la transcripción a nivel de palabra contiene errores frecuentes y requiere revisión humana en cualquier flujo documental.
- Entrenada exclusivamente en hebreo (`he`): no debe esperarse funcionamiento en español ni en otros idiomas.
- Modelo experimental de un estudio de *augmentation*: no es un checkpoint de producción, tiene 0 descargas y no consta validación fuera del conjunto HHD Option-B.
- La model card aporta información muy escasa sobre arquitectura, preprocesado y datos de entrenamiento; esto dificulta reproducir el pipeline exacto.
- Riesgo de alucinación en CTC: puede emitir caracteres o secuencias incoherentes en líneas con caligrafía adversa, ruido o baja resolución, sin señal de confianza documentada.
- Posibles sesgos derivados de los escritores y documentos del corpus `cyttic/hhd-optionb-split`, que no se describen en la información disponible.
- No hay soporte documentado para tool calling ni despliegue estandarizado (vLLM, Ollama, TGI), lo que encarece su integración.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke4-s43
- Dataset referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Archivo de resultados mencionado en la model card (`results.json`): no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
