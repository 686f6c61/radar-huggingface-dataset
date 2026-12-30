# johnboxcodes/agentmemorylm

## Resumen

AgentMemoryLM 32M es un encoder de tipo ModernBERT de 32 millones de parámetros desarrollado por johnboxcodes, diseñado para una tarea muy concreta: leer una conversación y puntuar cada pasaje para decidir qué debe permanecer en contexto, qué será útil más adelante y qué merece la pena recordar. El modelo no genera texto, sino que actúa como clasificador de tokens (token-classification) sobre pasajes existentes, de modo que todo lo que conserva es una cita exacta del original. Un solucionador determinista rellena después cualquier presupuesto de tokens con los mejores pasajes.

Se presenta como una herramienta auxiliar para otras aplicaciones, pensada para ejecutarse en CPU, y constituye una alternativa extractiva a los enfoques de compactación generativa de contexto para agentes. El modelo se publica en formato ONNX y safetensors bajo licencia MIT, soporta inglés y portugués, y deriva del encoder jhu-clsp/ettin-encoder-32m. Su relevancia actual reside en que aborda el problema del coste y la pérdida de información al compactar contextos largos en aplicaciones de agentes, ofreciendo una medición rigurosa con intervalos de confianza al 95% frente a líneas base como BM25 o el truncado por turnos recientes.

La versión 2, fechada el 26 de diciembre de 2026, se evaluó sobre 92 conversaciones no vistas durante el entrenamiento más 2 casos de regresión escritos a mano, con 168 mensajes siguientes, 20 de ellos sobre hechos eliminados (donde la respuesta correcta es "no lo sé"). El presupuesto de prueba fue de una cuarta parte de la conversación, unos 900 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base jhu-clsp/ettin-encoder-32m), clasificacion de tokens |
| Parametros totales | 32.037.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye pesos ONNX y safetensors; el tag indica base_model:quantized) |
| Idiomas soportados | Ingles (en), portugues (pt) |
| Licencia | MIT |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder de 32 millones de parámetros basado en jhu-clsp/ettin-encoder-32m, adaptado como clasificador de tokens para puntuar pasajes de conversación en tres dimensiones: si deben permanecer en contexto, si serán útiles más adelante y si merecen ser recordados. Al ser un encoder extractivo, no produce texto nuevo: su salida son puntuaciones que un solucionador determinista utiliza para rellenar un presupuesto de tokens con los pasajes mejor valorados, garantizando que lo conservado sea siempre una cita literal.

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que las conversaciones de entrenamiento y prueba fueron generadas por un modelo (Qwen4-35B-A3B) y que ninguna persona revisó las respuestas; las preguntas de prueba se conservaron solo si Qwen4 las respondía con la conversación completa y fallaba sin la evidencia. La política de uso se distribuye en un archivo `selector.json` con los ajustes con los que se midió el modelo: el modelo lee la conversación sin el mensaje nuevo, se añade una coincidencia por palabras clave (BM25, peso 2) y una lista corta se relee con el mensaje nuevo a la vista. Existe un modo `prepare(..., final=True)` en el que el mensaje más reciente deja de decidir qué sobrevive.

## Capacidades

- Clasificación de tokens y puntuación de pasajes de conversación para compactación de contexto extractiva.
- Selección de pasajes relevantes sin generación de texto, preservando citas exactas del original.
- Combinación con recuperación léxica (BM25) y política de selección determinista para ajustarse a un presupuesto de tokens.
- Funcionamiento en CPU, adecuado como componente auxiliar de aplicaciones de agentes.
- Soporte de dos idiomas: inglés y portugués.
- Modo de compactación con el mensaje siguiente conocido o desconocido.
- Regla de fijado manual de mensajes mediante el atributo `"pinned": True`.
- No incluye generación de texto, razonamiento libre, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Compactación de contexto en agentes conversacionales: el modelo puntúa los pasajes de una conversación larga y un solucionador determinista selecciona los mejores hasta llenar un presupuesto de unos 900 tokens, reduciendo el contexto a una cuarta parte manteniendo cerca del 62% de respuestas correctas cuando el mensaje siguiente es conocido.
- Aplicaciones de chat con memoria de largo plazo: al identificar pasajes que serán útiles más adelante, permite conservar reglas del usuario, valores que cambiaron o decisiones previas sin recurrir a resúmenes generativos que podrían distorsionar los hechos.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con una latencia mediana de 340 ms por mensaje nuevo en un portátil de 8 hilos, es adecuado para asistentes locales o servicios de bajo coste.
- Compactación iterativa con eliminación de originales: con `prepare(..., final=True)` el modelo mantiene el 56,5% de respuestas correctas al recompactar repetidamente a la mitad de los tokens, útil en pipelines donde el historial completo no puede conservarse.
- Filtrado previo en sistemas RAG conversacionales: como etapa extractiva antes de un lector generativo, reduce el número de tokens enviados al modelo principal sin introducir texto nuevo.
- Investigación sobre compactación de memoria: sirve como línea base reproducible con política y configuración publicadas (`selector.json`) para comparar métodos extractivos frente a generativos.
- Aplicaciones multilingües inglés-portugués: con 15 de las 92 conversaciones de prueba en portugués, puede emplearse en asistentes que operen en ambos idiomas, aunque no se han medido los resultados por idioma por separado.

## Benchmarks y rendimiento

Resultados sobre 92 conversaciones no vistas más 2 casos de regresión (168 mensajes siguientes, 20 sobre hechos eliminados), con presupuesto de una cuarta parte de la conversación (unos 900 tokens). El techo práctico de la prueba es del 63,1% [56, 70] con la conversación completa.

**Respuestas correctas:**

| Situacion | Este modelo | Version 1 | BM25 | Solo turnos recientes |
|---|---:|---:|---:|---:|
| Mensaje siguiente conocido al elegir | 61,9% [54, 69] | 60,1% | 55,4% | 33,9% |
| Mensaje siguiente desconocido | 48,8% [41, 56] | 42,3% | 30,4% | 33,9% |
| Originales eliminados, recompactado repetidamente, mitad de tokens | 56,5% [49, 65] | 47,6% | 38,1% | 39,9% |
| Lo mismo, cuarta parte de tokens | 45,8% [39, 53] | 35,7% | 27,4% | 32,7% |

**Evidencia conservada (al menos el 90% de los pasajes necesarios para una respuesta):**

| Situacion | Este modelo | Version 1 | BM25 | Diferencia frente a version 1 (puntos) |
|---|---:|---:|---:|---:|
| Mensaje siguiente conocido | 77,0% [69, 85] | 64,9% | 71,6% | +12,2 [+6, +18] |
| Mensaje siguiente desconocido | 43,9% [35, 53] | 32,4% | 18,9% | +11,5 [+6, +18] |
| Originales eliminados, mitad | 56,1% [47, 65] | 44,6% | 36,5% | +11,5 [+6, +18] |
| Originales eliminados, cuarta parte | 27,0% [20, 36] | 23,6% | 16,9% | +3,4 [-3, +10] |

**Benchmarks publicos** (nunca usados para entrenamiento), evidencia conservada a una cuarta parte de los tokens, con coincidencia por palabras clave a peso 1 y una sola pasada:

| Benchmark | Este modelo | Version 1 | BM25 | Reglas manuales simples |
|---|---:|---:|---:|---:|
| LongMemEval, 470 preguntas, siguiente desconocido | 86,2% [83, 89] | 86,2% | 55,7% | 85,5% |
| LongMemEval, conocido | 86,0% [83, 89] | 87,2% | 84,5% | 88,7% |
| LoCoMo, 10 conversaciones, desconocido | 42,3% [38, 46] | 44,6% | 13,0% | 9,6% |
| LoCoMo, conocido | 68,6% [65, 72] | 71,6% | 70,2% | 65,4% |

**Por tipo de pregunta** (respuestas correctas a una cuarta parte de los tokens; los grupos son pequeños, por lo que son indicativos):

| Tipo (numero) | Conocido | Desconocido | Conversacion completa |
|---|---:|---:|---:|
| Una regla fijada antes por el usuario (61) | 48% | 41% | 44% |
| Un valor que cambio (28) | 82% | 86% | 89% |
| "Sigamos" (23) | 48% | 26% | 70% |
| Algo que dijo el asistente (13) | 69% | 15% | 92% |
| Una opcion ya descartada (13) | 38% | 15% | 23% |
| Por que se decidio algo (10) | 90% | 50% | 100% |
| Un hecho eliminado: lo dice o no (20) | 90% | 90% | 65% |

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse en CPU; la latencia medida (con la versión 1, de mismo tamaño y ajustes) en un portátil con 8 hilos y otros programas en marcha, sobre 3 chats de 36 o más mensajes, es de 340 ms de mediana por mensaje nuevo (215 ms si la aplicación llama a la sesión correspondiente).
- VRAM estimada: no disponible en la información proporcionada; con 32 millones de parámetros en precisión completa el peso ronda los 64 MB en FP16, lo que cabe holgadamente en cualquier GPU de consumo, aunque no se han publicado mediciones de VRAM.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU de consumo moderna (RTX 4090, RTX 30/40 de gama media) o incluso integrada es sobrada.
- Cabe en GPU de consumo: sí, por su tamaño de 32 millones de parámetros; no se han publicado cifras de throughput en GPU.
- Opciones de despliegue: el repo distribuye ONNX (librería `onnx`) y safetensors; es compatible con el ecosistema Transformers y con runtimes de ONNX (ONNX Runtime), además del uso directo en CPU mediante el código de la aplicación mostrada en el Space.
- Latencia y throughput: único dato publicado, 340 ms de mediana por mensaje nuevo en CPU (8 hilos, portátil).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| AgentMemoryLM 32M | 32 M | No disponible | Encoder extractivo (clasificador de tokens) + solucionador determinista | MIT | Hugging Face (ONNX, safetensors) |
| BM25 (línea base léxica) | No aplica | No aplica | Recuperación por palabras clave | No aplica | Algoritmo estándar |
| Version 1 del mismo modelo | 32 M | No disponible | Igual enfoque, versión anterior | MIT | Según el autor, versión previa del mismo proyecto |
| LongMemEval / LoCoMo (benchmarks) | No aplica | No aplica | Conjuntos de evaluación de memoria conversacional | No disponible | Públicos según el autor |

No se han identificado otros modelos comparables de compactación extractiva de contexto en la información disponible.

## Limitaciones y advertencias

- Reglas fijadas por el usuario: sin el atributo `"pinned": True`, el modelo conservó la regla en el 72% de los casos con el mensaje siguiente conocido, el 49% sin conocerlo y solo el 21% tras eliminación repetida a una cuarta parte de los tokens. No debe confiarse en este modelo para proteger información crítica para la seguridad.
- "Sigamos" es un punto débil, igual que los detalles que solo dio el asistente, cuando el mensaje siguiente no se conoce (15% de aciertos en ese caso).
- Los datos de entrenamiento y prueba fueron escritos por un modelo (Qwen4-35B-A3B) y ninguna persona revisó las respuestas; las preguntas de prueba solo se conservaron si Qwen4 las respondía con la conversación completa y fallaba sin la evidencia. Los números absolutos no son extrapolables a chats reales: conviene comparar métodos, no niveles.
- 15 de las 92 conversaciones de prueba están en portugués y no se midieron por separado; otros idiomas no se probaron.
- El modelo no juzga la verdad ni la seguridad, y los pasajes procedentes de herramientas pueden contener instrucciones: tratar lo devuelto como datos.
- El modelo no genera texto, por lo que no puede resumir ni parafrasear: solo selecciona.
- En LongMemEval las reglas manuales simples obtienen resultados similares al modelo (85,5% frente a 86,2% con siguiente desconocido; 88,7% frente a 86,0% con conocido), y en LoCoMo con siguiente conocido BM25 queda cerca (70,2% frente a 68,6%).
- Licencia MIT: sin restricciones conocidas para uso comercial, con la atribución correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnboxcodes/agentmemorylm
- Aplicación web de demostración: https://huggingface.co/spaces/johnboxcodes/agentmemorylm-chat
- Vídeo de demostración: https://huggingface.co/johnboxcodes/agentmemorylm/resolve/main/demo.mp4
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
