# cyttic/hmt-trocrctc-stroke3-s43

## Resumen

`cyttic/hmt-trocrctc-stroke3-s43` es un modelo de reconocimiento de texto manuscrito (HTR, handwriting text recognition) desarrollado por el usuario de Hugging Face `cyttic`. Forma parte de un estudio de aumentación de datos denominado `htr-metrics-transfer`, en el que se compara el efecto de distintas estrategias de aumento sobre una arquitectura `trocrctc` (TrOCR con cabeza CTC). No es un modelo conversacional ni un LLM: es un modelo de visión especializado en transcribir líneas de escritura manuscrita en hebreo (`he`).

El modelo concreto corresponde a la variante con aumento `stroke3` y semilla 43. Se entrenó con el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo los escritores de validación, lo que implica una separación por escritor que reduce la fuga de identidad entre train y test. Los pesos ocupan aproximadamente 0,3 GB con 87.279.756 parámetros en formato `safetensors`, lo que sitúa al modelo en el rango de los cientos de millones de parámetros, típico de un encoder de visión con decoder ligero.

Su relevancia es acotada a investigación: la licencia `cc-by-nc-sa-4.0` prohíbe el uso comercial, el modelo tiene cero descargas y cero likes en el Hub, y la model card remite a un `results.json` externo para el detalle experimental. Resulta útil como referencia reproducible de una ablación de aumentación en HTR hebreo, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (`trocrctc`), encoder de visión + decoder secuencial |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors sin cuantizar en el repo) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |
| Tarea / pipeline | HTR (handwriting text recognition); el campo `pipeline` del Hub no está informado |
| Decodificacion evaluada | greedy, sin modelo de lenguaje |
| Tamano del repositorio | 0,3 GB |
| Variante de aumento | `stroke3`, semilla 43 |

## Arquitectura y entrenamiento

La nomenclatura `trocrctc` indica una variante de TrOCR (Transformer-based Optical Character Recognition) en la que el objetivo de entrenamiento es CTC en lugar de la decodificación autoregresiva estándar de TrOCR. En esta configuración, un encoder de visión procesa la imagen de la línea manuscrita y produce una secuencia de representaciones; una cabeza CTC alinea esa secuencia con la transcripción objetivo sin necesidad de un decoder autoregresivo completo. Con 87,3 millones de parámetros, el modelo es compacto y compatible con inferencia en GPU de consumo, aunque el dato concreto de memoria no está publicado.

El entrenamiento forma parte del estudio `htr-metrics-transfer` y se realizó sobre el split de train de `cyttic/hhd-optionb-split` con los escritores del conjunto de desarrollo excluidos, lo que constituye una división por escritor. Se aplicó la augmentation `stroke3` con semilla 43 y se evaluó en el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje. No se informan en la model card el número de tokens de entrenamiento, la composición del corpus, ni si se empleó RLHF, DPO u otro post-entrenamiento; en un modelo HTR estos procedimientos no son de aplicación habitual y no hay evidencia de que se usaran.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de escritura en hebreo: el modelo recibe una imagen y devuelve la transcripción correspondiente.
- Decodificación CTC greedy: la evaluación publicada se hizo con decodificación greedy y sin modelo de lenguaje, por lo que el modelo no incorpora corrección léxica externa.
- Alineación secreto-secuencia sin decoder autoregresivo: al usar CTC, el modelo produce la secuencia en un solo paso por muestra, lo que reduce latencia frente a un decoder autoregresivo.
- Generalización entre escritores: el diseño de splits por escritor permite medir el rendimiento sobre escritores no vistos durante el entrenamiento.
- Reproducibilidad experimental: semilla fija (43), variante de aumento documentada (`stroke3`) y resultados de referencia (CER y WER) publicados.
- No soporta vision general, tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, generación de código ni conversación multi-turno: es un modelo de transcripción, no un modelo de lenguaje generativo.

## Casos de uso

- Reconocimiento de manuscritos hebreos en archivos históricos: el modelo transcribe líneas de documentos digitalizados en hebreo, una tarea para la que hay pocos modelos públicos y donde la separación por escritores del entrenamiento resulta relevante para evaluar generalización sobre manos nuevas.
- Investigación en aumento de datos para HTR: al estar etiquetado con la variante `stroke3` y la semilla 43, sirve como punto de comparación reproducible frente a otras variantes del mismo estudio `htr-metrics-transfer` para medir cuánto aporta cada aumento sobre la métrica CER.
- Evaluación de separación por escritor: es un caso de uso directo validar el impacto de los splits por escritor en la transferencia de métricas, comparando este modelo (entrenado sin los escritores de dev) contra modelos con fuga de identidad.
- Procesamiento de formularios manuscritos en hebreo en un entorno de investigación: transcripción de campos manuscritos con un modelo de 87 M de parámetros que cabe en una GPU de consumo, sin necesidad de infraestructura de LLM.
- Línea base de un sistema OCR híbrido: el modelo puede combinarse con un modelo de lenguaje para corregir errores posteriores a través de una decodificación guidada por LM, ya que su rendimiento base (CER 0,1109, WER 0,4585) se midió sin LM y deja margen a la post-corrección.
- Filtrado y búsqueda en fondos manuscritos hebreos: transcripción agregada de líneas de un corpus digitalizado para habilitar búsqueda por texto, con la cautela de la licencia no comercial que restringe el uso a entornos de investigación y educación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento son los publicados en la model card para el conjunto de test HHD Option-B, con decodificación greedy y sin modelo de lenguaje:

| Metrica | Resultado | Condiciones |
|---|---|---|
| CER | 0,1109 | HHD Option-B test, greedy, sin LM |
| WER | 0,4585 | HHD Option-B test, greedy, sin LM |

No se publican resultados de otros benchmarks (MMLU, HumanEval, GSM8K y similares son inaplicables a un modelo HTR) ni comparaciones cuantitativas con otros modelos de la misma tarea en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada. Con 87,3 millones de parámetros y pesos de 0,3 GB en el repositorio, la inferencia en fp32 o fp16 cabe holgadamente en GPU de consumo, pero el valor exacto de pico de memoria durante el procesamiento de imágenes no se informa.
- GPU recomendadas: no publicadas por el autor. Por tamaño del modelo, cualquier GPU con varios GB de VRAM es suficiente.
- Compatibilidad con GPU de consumo: muy probable por el número de parámetros y el tamaño del repo (0,3 GB), aunque no hay confirmación del autor.
- Opciones de despliegue: no se documentan en la model card. Al publicarse en `safetensors`, el uso natural es con la librería `transformers` de Hugging Face cargando el checkpoint; no hay versiones GGUF ni consta soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-stroke3-s43 | 87,28 M | no disponible | HTR en hebreo | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| Otras variantes `trocrctc` del estudio `htr-metrics-transfer` (distintos aumentos y semillas) | del mismo orden | no disponible | HTR en hebreo | previsiblemente la misma | referencias internas del estudio, no detalladas |
| Modelos HTR hebreo generalistas | no disponible | no disponible | HTR | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con cifras de parámetros, contexto y licencia que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y restringida la distribución de derivados a la misma licencia. Incompatible con integración en productos o servicios de pago.
- Alcance monoidioma y mono tarea: solo hebreo y solo transcripción de texto manuscrito; no es un modelo generativo multiidioma ni admite instrucciones.
- Riesgo de alucinación léxica: con decodificación CTC sin modelo de lenguaje, no hay corrección contextual; un WER de 0,4585 implica que casi la mitad de las palabras se transcriben con al menos un error en el conjunto de test.
- Separación por escritores: el resultado de test es sobre escritores no vistos en entrenamiento, lo que es metodológicamente correcto pero hace que el rendimiento real sobre nuevas manos deba esperarse en el orden de las métricas publicadas, no mejor.
- Cero tracción en el Hub: 0 descargas y 0 likes, y el campo `pipeline` vacío; no hay evidencia de validación externa ni soporte de terceros.
- Documentación escueta: la model card no detalla la composición del corpus de entrenamiento, los hiperparámetros, la arquitectura de la cabeza CTC ni los requisitos de hardware; los detalles remiten a un `results.json` que no forma parte de la información disponible.
- Contexto de imagen no especificado: no se documenta la resolución de entrada ni la longitud máxima de línea que el modelo puede procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-stroke3-s43
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/cyttic/hhd-optionb-split
- Perfil del autor: https://huggingface.co/cyttic
