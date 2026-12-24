# cyttic/hmt-trocrscratchstem-stroke4-s42

## Resumen

`cyttic/hmt-trocrscratchstem-stroke4-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) especializado en hebreo, desarrollado por el usuario `cyttic` en el marco de un estudio de aumento de datos denominado `htr-metrics-transfer`. Concretamente se trata de la variante `stroke4` (aumento por trazos) con semilla 42 del modelo base de tipo TrOCR con tallo entrenado desde cero (`trocrscratchstem`).

Con unos 24,9 millones de parámetros y un decodificador CTC en lugar de un decoder autoregresivo completo, el modelo está orientado a la transcripción de líneas o fragmentos de escritura manuscrita en hebreo. Su relevancia es metodológica: acompaña a una batería sistemática de experimentos destinada a medir cómo afecta el aumento de datos a la transferencia de métricas (CER/WER) entre conjuntos de evaluación, y publica resultados concretos de evaluación en el repositorio.

No es un modelo de propósito general: no apto como asistente conversacional ni para generación de texto libre. Su utilidad está acotada a tareas HTR en hebreo y, dado que solo registra 0 descargas y 0 me gusta y su licencia es no comercial, debe entenderse como un artefacto de investigación reproducible más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo TrOCR (encoder de visión + cabeza CTC), entrenado desde cero con tallo (`trocrscratchstem`) |
| Parametros totales | 24.928.588 (metadatos del Hub) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de imagen a secuencia; la longitud se refiere al número de caracteres transcritos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | CC BY-NC-SA 4.0 (Creative Commons Atribución-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors |
| Tarea / pipeline | HTR (reconocimiento de texto manuscrito), decodificación CTC; pipeline de Hugging Face no disponible |
| Conjunto de entrenamiento | `cyttic/hhd-optionb-split` (train menos los escritores de dev) |
| Conjunto de evaluación | HHD Option-B test |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema TrOCR: un codificador visual de tipo transformer que procesa la imagen del texto manuscrito y una cabeza de clasificación secuencial sobre tokens. En esta variante, la salida no se genera de forma autoregresiva con un decoder de lenguaje completo, sino mediante una cabeza CTC, tal como indican las etiquetas `htr` y `ctc`. El sufijo `scratchstem` indica que el modelo se entrenó desde cero con un tallo (stem) propio, sin partir de pesos preentrenados de la familia TrOCR estándar.

El entrenamiento empleó el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores de dev para evitar fuga de identidad entre particiones. La variante corresponde al aumento `stroke4`, un esquema de aumento de datos basado en manipulación de trazos, con semilla 42. La evaluación se realizó sobre el test de HHD Option-B con decodificación greedy y sin modelo de lenguaje externo, lo que da una medida directa de la calidad acústica del reconocedor sin post-proceso. Según la model card, los resultados obtenidos son CER 0,0791 y WER 0,3545, y los detalles completos remiten a `results.json`.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo (transcripción imagen a secuencia).
- Decodificación CTC greedy, sin dependencia de un modelo de lenguaje externo.
- Salida a nivel de caracteres y palabras, evaluable con CER y WER.
- Diseñado para evaluación controlada de aumentos de datos (variante `stroke4`).
- No soporta generación de texto libre, razonamiento, código, matemáticas ni visión más allá del reconocimiento.
- No incluye tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento ni de etiquetas think.
- No soporta otros idiomas distintos del hebreo.

## Casos de uso

- Evaluación de series de aumento de datos en HTR: el modelo sirve como punto experimental en el estudio `htr-metrics-transfer` para comparar cómo cambian CER y WER con distintos esquemas de aumento (`stroke4`) y semillas. Es adecuado porque su configuración está fijada y es reproducible.
- Transcripción de manuscritos hebreos en proyectos de digitalización: integrado en un pipeline de segmentación de líneas más reconocimiento CTC, permite obtener transcripciones brutas de documentos históricos o archivos antes de aplicar un post-proceso lingüístico.
- Referencia base para transferencia de métricas: al estar entrenado desde cero con tallo propio, permite medir hasta qué punto las métricas de un conjunto de evaluación se trasladan entre particiones de escritores.
- Prototipado de reconocedores CTC específicos de idioma: su reducido tamaño (24,9 M de parámetros) permite entrenar y validar variantes en GPU de consumo antes de escalar a modelos mayores.
- Validación de particiones libres de fuga de escritor: el entrenamiento excluye los escritores de dev, por lo que sirve para contrastar protocolos de evaluación en HTR hebreo.
- Estudio académico de robustez a variaciones de trazo: la variante `stroke4` permite analizar la resistencia del reconocedor a deformaciones sintéticas de la escritura.

## Benchmarks y rendimiento

Evaluación según la model card, sobre el conjunto HHD Option-B test, decodificación greedy sin modelo de lenguaje:

| Metrica | Valor |
|---|---|
| CER | 0,0791 |
| WER | 0,3545 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, que no son aplicables a un modelo HTR) ni comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida. Con 24,9 M de parámetros, un modelo en precisión completa (FP32) ocupa aproximadamente 0,10 GB de pesos; en FP16, unos 0,05 GB. Añadiendo memoria para el encoder visual y los tensores intermedios, el consumo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 2-4 GB de VRAM es suficiente. En GPU profesionales (A100, H100) sería innecesariamente sobredimensionado.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y en equipos con GPU integrada (Intel Arc, Apple Silicon), así como en CPU para procesamiento por lotes.
- Opciones de despliegue: ejecución con `transformers` (PyTorch) sobre safetensors. No hay información sobre exportación a GGUF/llama.cpp, Ollama ni soporte en vLLM o TGI, ya que son modelos orientados a texto y este es un modelo HTR con encoder visual y cabeza CTC.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos HTR en hebreo ni con otras variantes del estudio `htr-metrics-transfer`.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin permiso; además impone atribución y copyleft (ShareAlike) sobre obras derivadas. Debe revisarse si se pretende integrar en productos comerciales.
- Modelo de investigación con escasa tracción: 0 descargas y 0 me gusta en el Hub, lo que indica que no ha sido validado por la comunidad.
- Restricción de idioma: solo hebreo. Cualquier uso con otros alfabetos o idiomas dará resultados inesperados.
- Riesgo de alucinación y errores de transcripción: el WER de 0,3545 es elevado, aunque el CER (0,0791) es más contenido; en caracteres manifiestamente mal segmentados o de bajo contraste pueden aparecer sustituciones y omisiones. La evaluación sin modelo de lenguaje no aplica corrección contextual.
- Sensibilidad al dominio: entrenado con los escritores y documentos de `cyttic/hhd-optionb-split`; su generalización a nuevos escritores no está documentada.
- No es un modelo de texto libre ni de razonamiento: no debe usarse para tareas de comprensión lingüística o generación distinta de la transcripción.
- La evaluación se realizó con decodificación greedy y sin LM; el rendimiento en producción con post-proceso lingüístico puede diferir y no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrscratchstem-stroke4-s42
- Conjunto de datos asociado (mencionado en la model card): `cyttic/hhd-optionb-split` (no se proporciona URL directa)
- Archivo `results.json` del repositorio (detalles de resultados): no disponible como URL independiente
