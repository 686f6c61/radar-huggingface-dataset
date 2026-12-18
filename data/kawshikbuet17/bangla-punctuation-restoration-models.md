# kawshikbuet17/bangla-punctuation-restoration-models

## Resumen

`kawshikbuet17/bangla-punctuation-restoration-models` es un repositorio agregador que reúne, en formato ONNX, hasta once modelos de restauración de puntuación para bengalí (bangla). El objetivo de estos modelos es reinsertar signos como el danda bengalí (।), la coma, el signo de interrogación y la exclamación en texto que carece de ellos, un escenario típico de la salida de sistemas de reconocimiento automático del habla (ASR). El repositorio lo mantiene el usuario kawshikbuet17 y no entrena modelos propios: convierte a ONNX (o copia, cuando el autor original ya publica ONNX) pesos de terceros para que puedan ejecutarse en CPU de gama baja y en el navegador mediante ONNX Runtime Web.

La colección abarca desde modelos pequeños de 58,2M de parámetros hasta variantes de 237,0M, con arquitecturas de tipo transformer encoder para etiquetado de tokens (token classification). La relevancia práctica reside en que todos los modelos están empaquetados de forma homogénea (ONNX, tokenizer, `browser.json` con ajustes para el código del navegador, licencia original y README de verificación), lo que facilita su despliegue tanto en servidor como en cliente sin depender de que los repositorios originales sigan disponibles.

El repositorio ocupa 30,6 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se publicó el 6 de diciembre de 2026. Cada carpeta conserva la licencia de su modelo de origen, por lo que la licencia del conjunto es "per-model" (otra) y debe revisarse modelo a modelo antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder para etiquetado de tokens (token classification); variantes concretas no disponibles |
| Parametros totales | Entre 58,2M y 237,0M segun el modelo del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Bengalí (bn) |
| Licencia | Per-model: Apache-2.0 en varios modelos, "other" en bangla-punctuation-v2 y bangla-punctuation-extended-v3, y "not stated (demo only)" en bangla-punct-model |
| Formato de pesos | ONNX (ejecutable en navegador y servidor) |

Desglose de modelos incluidos:

| Carpeta | Modelo original | Autores | Parametros | Licencia |
|---|---|---|---|---|
| `punct_cap_seg_47_language/` | 1-800-BAD-CODE/punct_cap_seg_47_language | 1-800-BAD-CODE | 58,2M | Apache-2.0 |
| `bangla-punctuation-muril6/` | omnixima/bangla-punctuation-muril6 | omnixima | 63,5M | Apache-2.0 |
| `bangla-punctuation-v2/` | HasinManjare/bangla-punctuation-v2 | HasinManjare | 110,0M | other |
| `bangla-punctuation-extended-v3/` | HasinManjare/bangla-punctuation-extended-v3 | HasinManjare | 110,0M | other |
| `punctuation-restoration-small/` | Horizon-Labs/punctuation-restoration-small | Horizon-Labs | 140,6M | Apache-2.0 |
| `multilingual-punctuation-truecase-small/` | Horizon-Labs/multilingual-punctuation-truecase-small | Horizon-Labs | 140,6M | Apache-2.0 |
| `bangla-punct-model/` | itsmeaminul/bangla-punct-model | itsmeaminul | 163,8M | no declarada (solo demo) |
| `asr-punctuation-restore-bn-6layers/` | SayedShaun/asr-punctuation-restore-bn (6 capas) | SayedShaun (pesos de tugstugi) | 194,4M | Apache-2.0 |
| `asr-punctuation-restore-bn-8layers/` | SayedShaun/asr-punctuation-restore-bn (8 capas) | SayedShaun (pesos de tugstugi) | 208,6M | Apache-2.0 |
| `asr-punctuation-restore-bn-11layers/` | SayedShaun/asr-punctuation-restore-bn (11 capas) | SayedShaun (pesos de tugstugi) | 229,9M | Apache-2.0 |
| `asr-punctuation-restore-bn-12layers/` | SayedShaun/asr-punctuation-restore-bn (12 capas) | SayedShaun (pesos de tugstugi) | 237,0M | Apache-2.0 |

## Arquitectura y entrenamiento

Los modelos son clasificadores de tokens basados en transformer encoder: reciben una secuencia de texto sin puntuación y asignan a cada token una etiqueta que indica si debe insertarse un signo de puntuación (danda, coma, interrogación, exclamación, etc.) o ninguno. La familia `asr-punctuation-restore-bn` de SayedShaun muestra una escalera explícita de profundidad (6, 8, 11 y 12 capas) con parámetros crecientes de 194,4M a 237,0M, lo que confirma que la variación entre modelos se debe principalmente al número de capas del encoder. El modelo `bangla-punctuation-muril6` indica en su nombre el uso del backbone MuRIL, un modelo multilingüe preentrenado para lenguas indias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición de los datasets, el uso de RLHF/DPO (poco habitual en etiquetado de tokens) ni innovaciones técnicas como decodificación especulativa. Tampoco se detalla el proceso de conversión a ONNX ni la verificación numérica frente a los pesos originales, más allá de la afirmación de que cada README documenta cómo se comprobó. Cada carpeta incluye un archivo `browser.json` con ajustes para el código del navegador de la demo.

## Capacidades

- Restauración de puntuación en texto bengalí sin puntuar: inserta el danda bengalí (।), coma, signo de interrogación y exclamación.
- Etiquetado de tokens (token classification) a nivel de token, apto para posprocesar salidas de ASR.
- Ejecución en navegador mediante ONNX Runtime Web, además de servidor.
- Ejecución en CPU de gama baja gracias al tamaño reducido (58,2M–237,0M parámetros).
- Segmentación de frases implícita al insertar signos de fin de oración (en el modelo `punct_cap_seg_47_language`, cuyo nombre sugiere puntuación, mayúsculas y segmentación).
- Posible normalización de mayúsculas y truecasing en el modelo `multilingual-punctuation-truecase-small`.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido (etiquetas think), al ser un clasificador de tokens.

## Casos de uso

- Posprocesado de transcripciones ASR en bengalí: se pasa la salida sin puntuar del sistema de reconocimiento de voz por el modelo para insertar danda, comas y signos de interrogación, mejorando la legibilidad y la segmentación de frases antes de mostrarla al usuario.
- Subtitulado y transcripción en tiempo real en el navegador: al ejecutarse con ONNX Runtime Web, el modelo puede integrarse en una aplicación web que transcribe audio en vivo y puntúa el texto en el cliente, sin enviar datos a un servidor.
- Limpieza de corpus para entrenamiento de modelos de lenguaje: se puntúan grandes volúmenes de texto bengalí sin puntuación (por ejemplo, procedente de redes sociales o OCR) para mejorar la calidad del corpus.
- Normalización de documentos OCR: textos extraídos de imágenes suelen perder puntuación; el modelo la restaura antes de indexarlos o archivarlos.
- Sistemas de accesibilidad: lectura en voz alta de texto bengalí con pausas naturales gracias a los signos de puntuación restaurados, lo que mejora la prosodia de los sintetizadores de voz.
- Búsqueda y recuperación de información: la segmentación en frases que permite la puntuación restaurada facilita dividir documentos en pasajes para índices de búsqueda o sistemas RAG.
- Evaluación de calidad de ASR: comparar la puntuación restaurada con la de referencia para medir la calidad de la transcripción en pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall o F1 para la tarea de restauración de puntuación, ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el rango de parámetros (58,2M–237,0M), en FP32 los pesos ocupan aproximadamente entre 0,23 GB y 0,95 GB, y en FP16 entre 0,12 GB y 0,47 GB, a lo que hay que sumar el estado de activaciones y el tokenizer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente. Los modelos están pensados para CPU de gama baja y navegador.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales, y también en CPU.
- Opciones de despliegue: ONNX Runtime (servidor y Web), con soporte de navegador mediante ONNX Runtime Web; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tarea.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| punct_cap_seg_47_language (1-800-BAD-CODE) | 58,2M | No disponible | Puntuación, mayúsculas y segmentación multilingüe | Apache-2.0 | HF y copia ONNX en este repo |
| bangla-punctuation-muril6 (omnixima) | 63,5M | No disponible | Puntuación bengalí con backbone MuRIL | Apache-2.0 | HF y copia ONNX en este repo |
| asr-punctuation-restore-bn 12 capas (SayedShaun) | 237,0M | No disponible | Puntuación para ASR en bengalí | Apache-2.0 | HF y copia ONNX en este repo |
| bangla-punct-model (itsmeaminul) | 163,8M | No disponible | Puntuación bengalí | No declarada (solo demo) | HF y copia ONNX en este repo |

No se dispone de datos de rendimiento comparativo entre estos modelos, por lo que la elección debería basarse en el tamaño, la licencia y las pruebas propias sobre el dominio objetivo.

## Limitaciones y advertencias

- Licencias heterogéneas: aunque varios modelos son Apache-2.0, `bangla-punctuation-v2` y `bangla-punctuation-extended-v3` usan licencia "other" y `bangla-punct-model` no declara licencia (marcado como solo demo). Es obligatorio revisar el archivo `LICENSE.md` y la licencia de cada carpeta antes de un uso comercial.
- El repositorio es un agregador de terceros: los créditos y la responsabilidad sobre los pesos corresponden a los autores originales; el mantenedor solo convierte y copia.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre corpus bengalíes concretos puede fallar en variedades dialectales o registros poco representados.
- Riesgo de errores de puntuación: al ser un clasificador de tokens, puede insertar signos en lugares incorrectos o omitirlos; no se han publicado métricas de error.
- Limitaciones de contexto: no se especifica la longitud máxima de secuencia; secuencias muy largas pueden requerir fragmentación manual.
- Idioma: solo bengalí (bn), salvo el modelo `multilingual-punctuation-truecase-small`, cuyo alcance multilingüe no se detalla.
- Tamaño del repositorio: 30,6 GB, lo que implica descargas pesadas si se clona completo; conviene descargar solo la carpeta del modelo deseado.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que se recomienda evaluar en el dominio de aplicación antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kawshikbuet17/bangla-punctuation-restoration-models
- Demo (Space): https://huggingface.co/spaces/kawshikbuet17/bangla-punctuation-restoration-demo
- Modelo original punct_cap_seg_47_language: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language
- Modelo original bangla-punctuation-muril6: https://huggingface.co/omnixima/bangla-punctuation-muril6
- Modelo original bangla-punctuation-v2: https://huggingface.co/HasinManjare/bangla-punctuation-v2
- Modelo original bangla-punctuation-extended-v3: https://huggingface.co/HasinManjare/bangla-punctuation-extended-v3
- Modelo original punctuation-restoration-small: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo original multilingual-punctuation-truecase-small: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-small
- Modelo original bangla-punct-model: https://huggingface.co/itsmeaminul/bangla-punct-model
- Modelo original asr-punctuation-restore-bn: https://huggingface.co/SayedShaun/asr-punctuation-restore-bn
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
