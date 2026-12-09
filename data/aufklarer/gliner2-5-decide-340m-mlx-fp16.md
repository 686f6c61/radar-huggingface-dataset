# aufklarer/GLiNER2.5-Decide-340M-MLX-fp16

## Resumen

GLiNER2.5-Decide 340M MLX FP16 es una conversión al formato MLX del modelo fastino/GLiNER2.5-Decide, realizada por el usuario aufklarer para permitir inferencia nativa en Apple Silicon a través de la librería speech-swift. No se trata de un modelo generativo: dado un texto y un esquema de etiquetas, devuelve una probabilidad para cada etiqueta (clasificación de etiqueta única) o fragmentos del texto original (extracción de entidades). Es, por tanto, un extractor de información estructurada, no un generador de lenguaje.

El modelo subyacente emplea un encoder DeBERTa-v3-large con las cabezas de span y clasificación propias de la familia GLiNER2. Cuenta con 340 millones de parámetros (cifra del modelo original) y una ventana de contexto de 512 tokens codificados, que incluyen conjuntamente el esquema de etiquetas y el texto a analizar. Los pesos se distribuyen en un único fichero safetensors de 972,9 MB en precisión FP16.

Su relevancia actual reside en que ofrece una alternativa ligera y de baja latencia para tareas de enrutamiento y extracción de entidades en local sobre hardware Apple, con una fidelidad prácticamente idéntica al modelo PyTorch original (diferencia máxima de confianza de 0,0012 en 24 casos de referencia). Está pensado para integrarse en asistentes y pipelines que necesitan clasificar intenciones o extraer menciones sin depender de un LLM generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large encoder con cabezas de span y clasificación GLiNER2 |
| Parametros totales | 340M (cifra del modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens codificados (esquema y texto juntos) |
| Tipos de cuantizacion | FP16 (float16 en pesos y activaciones); esta variante no ofrece otras precisiones |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 (pesos); MIT para el código de conversión de referencia |
| Formato de pesos | safetensors (MLX), fichero `weights.safetensors` de 972,9 MB |

## Arquitectura y entrenamiento

La arquitectura combina un encoder DeBERTa-v3-large con las cabezas específicas de GLiNER2 para extracción de spans y clasificación multi-etiqueta. El modelo recibe como entrada el texto y un esquema de etiquetas en una única secuencia de hasta 512 tokens, y produce, según el modo, una probabilidad por etiqueta o los spans del texto original correspondientes a cada etiqueta. Esta variante MLX es una conversión de layout de los pesos sin reentrenamiento: se parte del checkpoint upstream en la revisión `7ee5da4c2415e32259bcdc0b1a7367c32ce8d6f6` y se transforma al formato MLX siguiendo el trabajo gliner2-mlx de Andrew Chen Wang.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El paper de referencia (arXiv:2507.18546) es la fuente indicada para los detalles metodológicos de GLiNER2. La innovación destacable de esta ficha concreta es la conversión a MLX con fidelidad verificada frente al original: en 24 casos de referencia se obtuvieron etiquetas, spans y offsets idénticos, con una diferencia máxima de confianza de 0,0012 frente a un umbral de tolerancia de 0,005.

## Capacidades

- Clasificación de etiqueta única: devuelve una probabilidad para cada etiqueta de un esquema dado (por ejemplo, enrutamiento de intenciones como `create_reminder`, `send_message`, `other`).
- Extracción de entidades (NER): devuelve spans del texto original para las etiquetas solicitadas, con offsets en UTF-16.
- Definición dinámica de etiquetas: el esquema de etiquetas se pasa en tiempo de inferencia, sin necesidad de reentrenar.
- Procesamiento de texto en inglés exclusivamente.
- No genera texto: es un extractor y clasificador, no un modelo conversacional.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo clasifica una frase del usuario contra un conjunto de etiquetas de acción (crear recordatorio, enviar mensaje, etc.) con latencias de 8,8 ms de mediana en M5 Pro, lo que permite decidir la acción antes de invocar un LLM generativo.
- Extracción de entidades en notas y recordatorios: a partir de una frase como "Remind me to call Dad at six PM", extrae menciones de persona y hora para que el código de la aplicación las normalice y las convierta en campos estructurados.
- Preprocesado de pipelines RAG: clasificar y etiquetar documentos o consultas antes de la recuperación, usando esquemas de etiquetas adaptados al dominio sin reentrenar el modelo.
- Moderación y triaje de contenido: clasificación rápida de textos entrantes en categorías definidas por el operador, con un coste computacional bajo y ejecución local.
- Extracción de campos en formularios y correos: identificación de spans correspondientes a nombres, fechas o lugares en texto libre para su posterior validación y almacenamiento.
- Procesamiento por lotes en local sobre Mac: al ejecutarse con MLX en Apple Silicon con un pico de memoria de 1,58 GB, es viable procesar lotes de clasificación o extracción en un portátil sin GPU dedicada.
- Integración en aplicaciones Swift nativas: mediante el módulo `GLiNER` de speech-swift o la CLI `speech gliner`, se puede incorporar la clasificación y extracción directamente en apps de macOS/iOS.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son medidas de latencia y memoria en Apple M5 Pro (máquina en reposo, un proceso por variante, modelo cargado una vez, mediana de peticiones completas incluyendo tokenización; 16 casos de enrutamiento con seis etiquetas y 8 casos de extracción con dos etiquetas, cinco llamadas cronometradas tras cinco calentamientos):

| Métrica | Valor |
|---|---|
| Enrutamiento (mediana) | 8,8 ms |
| Extracción (mediana) | 10,0 ms |
| Pico de memoria del proceso | 1,58 GB |
| Fidelidad al modelo PyTorch upstream (24 casos) | etiquetas, spans y offsets idénticos; diferencia máxima de confianza 0,0012 (umbral 0,005) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es coherente con la naturaleza no generativa del modelo.

## Requisitos de hardware

- Memoria: pico de proceso de 1,58 GB medido en Apple M5 Pro con la variante FP16; los pesos ocupan 972,9 MB.
- Hardware objetivo: Apple Silicon (MLX); las medidas de referencia se tomaron en un M5 Pro.
- GPU dedicadas (A100, H100, RTX 4090): no aplica para esta variante MLX, que está pensada para inferencia nativa en Apple Silicon. Para GPU NVIDIA habría que usar el modelo upstream en PyTorch.
- Cabe en hardware de consumo Apple: sí, en equipos Apple Silicon con al menos 2 GB de memoria disponible para el proceso.
- Despliegue: librería MLX, módulo `GLiNER` de speech-swift (Swift) y CLI `speech gliner` con opciones `classify` y `extract` (salida JSON disponible en extracción). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia: 8,8 ms de mediana para enrutamiento con seis etiquetas y 10,0 ms para extracción con dos etiquetas en M5 Pro. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER2.5-Decide 340M MLX FP16 (esta ficha) | 340M | 512 tokens | Clasificación y extracción NER | Apache-2.0 (MIT para código de conversión) | Hugging Face, formato MLX |
| fastino/GLiNER2.5-Decide (upstream) | 340M | 512 tokens (según esta conversión) | Clasificación y extracción NER | Apache-2.0 | Hugging Face, PyTorch |
| Modelos NER encoder-only tipo DeBERTa-v3-large ajustados | ~435M (DeBERTa-v3-large) | 512 tokens | NER fija por conjunto de etiquetas | variable según ajuste | Hugging Face |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada más allá del propio modelo upstream, del que esta variante es una conversión directa sin cambios de comportamiento.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta cobertura multilingüe.
- La ventana de contexto es de 512 tokens e incluye tanto el esquema de etiquetas como el texto, por lo que textos largos o esquemas extensos reducen el espacio disponible para el contenido a analizar.
- No genera texto: no puede usarse para tareas generativas, conversacionales ni de razonamiento libre.
- Las probabilidades devueltas son puntuaciones del modelo, no garantías; el autor advierte explícitamente de ello.
- Los spans de entidades son menciones: fechas y horas se devuelven como texto y deben normalizarse en el código de la aplicación.
- Los offsets son en UTF-16, lo que requiere atención al integrar con lenguajes o librerías que usan otras unidades (por ejemplo, índices de bytes o de puntos de código).
- Esta variante está atada a MLX y Apple Silicon; no es portable directamente a otros backends sin usar el modelo upstream.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez en la información disponible.
- Licencia Apache-2.0 para los pesos, lo que permite uso comercial con las obligaciones de la licencia; el código de conversión de referencia es MIT.
- El modelo tiene un uso muy limitado en la comunidad (20 descargas, 0 likes en el momento de la consulta), por lo que la validación externa es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/GLiNER2.5-Decide-340M-MLX-fp16
- Modelo upstream: https://huggingface.co/fastino/GLiNER2.5-Decide
- Paper GLiNER2: https://arxiv.org/abs/2507.18546
- Conversión de referencia gliner2-mlx: https://github.com/Andrew-Chen-Wang/gliner2-mlx
- Librería speech-swift: https://github.com/soniqo/speech-swift
