# aufklarer/GLiNER2.5-Decide-340M-MLX-8bit

## Resumen

GLiNER2.5-Decide 340M MLX INT8 es una conversión al formato MLX del modelo `fastino/GLiNER2.5-Decide`, publicada por el usuario aufklarer para inferencia nativa en Apple Silicon a través del framework speech-swift. No se trata de un modelo generativo: dado un texto y un esquema de etiquetas, devuelve una probabilidad por etiqueta (clasificación de etiqueta única) o los spans del texto original correspondientes a cada entidad (extracción de entidades). Es, por tanto, un componente de enrutamiento y extracción estructurada pensado para integrarse en pipelines de agentes y asistentes de voz.

El modelo subyacente combina un encoder DeBERTa-v3-large con las cabezas de span y clasificación de GLiNER2, sumando 340M parámetros según la cifra del modelo original. La conversión no reentrena pesos: únicamente transforma el checkpoint de PyTorch a layout MLX y aplica cuantización INT8 mixta, con matrices del encoder y embeddings de tokens en 8 bits afines (grupo 64) y cabezas, normas, embeddings relativos y activaciones en float16. El resultado pesa 567 MB y cabe holgadamente en memoria unificada de un Mac.

Su relevancia actual es práctica: permite ejecutar clasificación y NER zero-shot de forma local en Apple Silicon con latencias de milisegundos (7,6 ms de mediana en enrutamiento y 8,9 ms en extracción sobre un M5 Pro), sin depender de APIs externas ni de GPUs dedicadas. Está limitado al inglés y a 512 tokens codificados (esquema y texto juntos), lo que lo circunscribe a tareas de decisión y extracción de fragmentos cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-v3-large con cabezas de span y clasificación GLiNER2 |
| Parametros totales | 340M (cifra del modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens codificados (esquema y texto juntos) |
| Tipos de cuantizacion | INT8 mixta: pesos afines de 8 bits (grupo 64) en matrices del encoder y embeddings de tokens; float16 en cabezas, normas, embeddings relativos y activaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos); MIT para el código de conversión de referencia |
| Formato de pesos | safetensors (weights.safetensors, 567 MB), librería mlx |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer bidireccional DeBERTa-v3-large al que se añaden las cabezas de GLiNER2: una cabeza de clasificación que produce una probabilidad por etiqueta del esquema y una cabeza de span que localiza menciones del texto de entrada para cada etiqueta. El modelo no genera tokens; su salida es siempre una puntuación o un conjunto de offsets sobre el texto original. La conversión a MLX no modifica los pesos más allá de la cuantización, y el autor documenta fidelidad respecto al modelo PyTorch original: en 24 casos de referencia las etiquetas, spans y offsets son idénticos, con una diferencia máxima de confianza de 0,0060 frente a un umbral de aceptación de 0,02.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO; la model card de esta conversión no los recoge. La innovación técnica relevante aquí es la propia conversión: cuantización afín INT8 por grupos de 64 aplicada selectivamente a las matrices del encoder, manteniendo en float16 las partes sensibles (normas, cabezas, embeddings relativos y activaciones), lo que reduce el peso a 567 MB conservando la fidelidad de salida. El tokenizador es Unigram e incluye tokens específicos del esquema GLiNER.

## Capacidades

- Clasificación de etiqueta única: dada una frase y un conjunto de etiquetas, devuelve una probabilidad para cada una (por ejemplo, enrutar una petición a `create_reminder`, `send_message` u `other`).
- Extracción de entidades zero-shot: localiza spans del texto para las etiquetas indicadas (persona, hora, lugar, etc.) sin entrenamiento específico por dominio.
- Salida de offsets UTF-16 sobre el texto original, apta para post-procesado programático.
- No genera texto: no hay decodificación, resumen ni respuesta libre.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; su función es servir como componente de decisión dentro de un agente externo.
- Multilingüe: no; únicamente inglés.
- Capacidad especial: modo de decisión (routing) y modo de extracción (extraction) sobre el mismo checkpoint.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: clasificar una transcripción breve entre un conjunto fijo de acciones (crear recordatorio, enviar mensaje, consultar clima) con latencias de milisegundos, adecuado para bucles interactivos en tiempo real.
- Extracción de entidades en comandos dictados: obtener persona, fecha y hora de frases como "recuérdame llamar a papá a las seis", dejando la normalización temporal al código de la aplicación.
- Preprocesado de pipelines RAG: etiquetar consultas de usuario por tipo antes de decidir qué índice o herramienta consultar, reduciendo coste frente a un LLM generativo.
- Moderación y triaje de tickets: clasificar mensajes cortos en categorías predefinidas y extraer menciones relevantes (productos, fechas, personas) para su encaminamiento.
- Extracción estructurada en formularios y correos: poblar campos a partir de texto libre corto usando esquemas de etiquetas definidos por el desarrollador.
- Componente local en aplicaciones macOS/iOS: al ejecutarse con MLX sobre memoria unificada, permite clasificación y NER en el dispositivo sin conexión ni envío de datos a terceros.
- Filtrado previo en agentes: decidir si una petición requiere invocar una herramienta antes de llamar a un modelo mayor, con un coste computacional muy inferior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas de latencia y fidelidad de la conversión:

| Metrica | Valor |
|---|---|
| Enrutamiento (mediana, 16 casos, 6 etiquetas) | 7,6 ms |
| Extracción (mediana, 8 casos, 2 etiquetas) | 8,9 ms |
| Memoria pico del proceso | 0,85 GB |
| Fidelidad vs. PyTorch original (24 casos) | etiquetas, spans y offsets idénticos; diferencia máxima de confianza 0,0060 |
| Entorno de medida | Apple M5 Pro, máquina en reposo, un proceso por variante, modelo cargado una vez, 5 llamadas cronometradas tras 5 de calentamiento |

## Requisitos de hardware

- VRAM/memoria: 0,85 GB de memoria pico del proceso en la medición del autor; el fichero de pesos ocupa 567 MB.
- Hardware objetivo: Apple Silicon con MLX (medido en M5 Pro); no está pensado para GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con memoria unificada suficiente (8 GB en adelante); no requiere GPU dedicada.
- Despliegue: librería MLX, módulo `GLiNER` de speech-swift en Swift, o la CLI `speech gliner` con subcomandos `classify` y `extract` y opción `--json`.
- Latencia: 7,6 ms de mediana en enrutamiento y 8,9 ms en extracción, incluyendo tokenización, en el hardware indicado.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama ni TGI para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER2.5-Decide 340M MLX INT8 (este) | 340M | 512 tokens | Clasificación + NER zero-shot, solo inglés | Apache-2.0 | Hugging Face, formato MLX |
| fastino/GLiNER2.5-Decide (original) | 340M | no disponible en la información | Clasificación + NER zero-shot | Apache-2.0 | Hugging Face, PyTorch |
| Modelos NER supervisados tipo BERT-base | ~110M | típicamente 512 tokens | NER por clases fijas de entrenamiento | variable | amplia |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. La diferencia principal frente al checkpoint original es el formato y la cuantización, no la capacidad; frente a NER supervisados clásicos, la ventaja es la definición de etiquetas en tiempo de inferencia sin reentrenamiento.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe documentado.
- Contexto limitado a 512 tokens codificados que incluyen el esquema de etiquetas y el texto, lo que restringe su uso a fragmentos cortos.
- No genera texto; no puede sustituir a un LLM en tareas de respuesta libre.
- Las probabilidades son puntuaciones del modelo, no garantías; requieren umbrales calibrados por aplicación.
- Los spans de entidades son menciones textuales: fechas y horas se devuelven como texto y deben normalizarse en el código del cliente.
- Los offsets son UTF-16, lo que exige cuidado al integrar con lenguajes o librerías que usan índices en bytes o en puntos de código.
- Riesgo de alucinación en el sentido de falsos positivos de extracción o clasificaciones erróneas ante entradas fuera de distribución; no se documentan sesgos específicos.
- Licencia Apache-2.0 para los pesos, permisiva para uso comercial; el código de conversión de referencia es MIT. No se imponen restricciones adicionales conocidas.
- Dependencia del ecosistema Apple: la variante MLX no es portable a CUDA sin reconversión.
- El repositorio tiene pocas descargas (77) y ningún like en el momento de la consulta; conviene validar la fidelidad en el propio caso de uso antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/GLiNER2.5-Decide-340M-MLX-8bit
- Modelo original: https://huggingface.co/fastino/GLiNER2.5-Decide
- Paper de GLiNER2: https://arxiv.org/abs/2507.18546
- Código de conversión gliner2-mlx (Andrew Chen Wang): https://github.com/Andrew-Chen-Wang/gliner2-mlx
- Framework speech-swift: https://github.com/soniqo/speech-swift
