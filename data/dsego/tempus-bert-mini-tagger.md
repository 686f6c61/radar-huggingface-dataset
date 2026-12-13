# dsego/tempus-bert-mini-tagger

## Resumen

tempus-bert-mini-tagger es un modelo encoder de tipo BERT mini (11 millones de parámetros) afinado para una tarea muy concreta: extraer horas de reloj en mensajes de chat en inglés y normalizarlas a formato de 24 horas. No es un modelo generativo; no produce texto, sino que etiqueta cada token de la entrada con una etiqueta de span (fuera de tiempo, inicio de tiempo, continuación) y, en los tokens de inicio, predice la hora (0-23) y el minuto en pasos de 5. Lo desarrolla dsego como alternativa no generativa dentro de un proyecto que también afina pequeños modelos de lenguaje para la misma tarea.

El modelo resuelve un problema acotado pero real en procesamiento de lenguaje natural aplicado a asistentes y agendas: interpretar expresiones temporales ambiguas como "8" o "8pm" en el contexto de una conversación y decidir si se refieren a la mañana o a la tarde. Frente a un modelo generativo de 230 millones de parámetros del mismo proyecto, este encoder ofrece una latencia de milisegundos en CPU (1,8 ms de mediana en un Ryzen 3600) y un tamaño de 11 MB en cuantización int8, a costa de una menor precisión en los casos que requieren conocimiento del mundo.

Su relevancia actual radica en que demuestra que una tarea de extracción de entidades puede resolverse con un modelo minúsculo y desplegarse en entornos con recursos muy limitados, incluido un navegador o una Raspberry Pi 4, sin depender de infraestructura de GPU. La arquitectura es un transformer encoder BERT con vocabulario WordPiece sin distinguir mayúsculas, derivado de google/bert_uncased_L-4_H-256_A-4, con 4 capas y dimensión oculta de 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT mini, 4 capas, dimensión oculta 256, 4 cabezas) con tres cabezas lineales de clasificación por token |
| Parametros totales | 11 millones (aproximado, según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo BERT, típicamente 512 tokens; no confirmado en la información) |
| Tipos de cuantizacion | int8 (recomendado, 11 MB) y fp16 (21 MB) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8.onnx, fp16.onnx) y vocab.txt (WordPiece BERT uncased) |

## Arquitectura y entrenamiento

El modelo parte de google/bert_uncased_L-4_H-256_A-4, un BERT mini con 4 capas y dimensión oculta de 256, y añade tres salidas lineales sobre cada token: una etiqueta de span con 3 clases (outside, begins, continues), una predicción de hora con 24 clases y una predicción de minuto con 12 clases (multiplicadas por 5 para obtener el minuto real). El decoding es determinista y ocupa unas 20 líneas de código, disponible en Python (`decode` en `src/tempus/tagger.py`) y JavaScript (`web/engines/tagger.js`) en el repositorio del proyecto. Un span comienza en un token "begins" y se extiende por los tokens "continues" posteriores, y se recorta del mensaje original; el modelo no busca números ni lee dígitos mediante código, sino que aprende a hacerlo.

El entrenamiento consistió en 20 épocas sobre 11.299 mensajes sintéticos, conservando la época con mejor puntuación de validación, y tardó unos 4 minutos en un portátil. Los datos de entrenamiento y evaluación son sintéticos, escritos y verificados por modelos de lenguaje con una pequeña revisión humana por muestreo. No se menciona RLHF, DPO ni ninguna técnica de alineación; es un ajuste supervisado de token classification puro.

## Capacidades

- Extracción de horas de reloj en mensajes de chat en inglés, con normalización a formato de 24 horas.
- Resolución contextual de horas ambiguas: decide si un "7" desnudo significa mañana o tarde a partir del contexto del mensaje.
- Etiquetado de spans de tiempo en una sola pasada sobre los tokens, sin generación de texto.
- Detección de horas expresadas con dígitos, además de "noon" y "midnight".
- Salida estructurada por token: etiqueta de span, hora (0-23) y minuto en pasos de 5.
- Inferencia en CPU y en navegador mediante ONNX Runtime, sin GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistentes conversacionales y chatbots de agenda: el modelo extrae la hora de un mensaje como "see you at 8" y la normaliza a 20:00 si el contexto indica tarde, permitiendo crear eventos de calendario sin invocar un LLM generativo.
- Preprocesamiento en pipelines de NLU: se puede ejecutar como primer paso para identificar menciones temporales antes de pasar el texto a un modelo mayor, reduciendo coste y latencia en la ruta crítica.
- Aplicaciones web del lado del cliente: al pesar 11 MB en int8 y ejecutarse en ONNX Runtime Web (unos 4 ms por mensaje en un Mac con M3 Pro), puede integrarse en un navegador para resaltar horas en un chat en tiempo real.
- Sistemas embebidos y dispositivos de borde: con 9,5 ms por mensaje en una Raspberry Pi 4 con cuatro hilos, es viable en asistentes de voz locales o dispositivos IoT que necesiten interpretar recordatorios horarios.
- Moderación y análisis de conversaciones: detectar y normalizar horas en grandes volúmenes de mensajes para análisis temporal, con un coste computacional mínimo y sin depender de APIs externas.
- Filtrado de falsos positivos en extracción de entidades: su tasa de falsas alarmas del 1,7 % sobre 1.021 mensajes sin hora permite usarlo como discriminador previo en un sistema de detección de citas y recordatorios.
- Herramientas de accesibilidad: resaltar y convertir horas en texto de chat para usuarios que necesiten una lectura normalizada, con latencia imperceptible.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de exact match por mensaje (todas las horas encontradas, con span correcto y lectura de 24 horas correcta), sobre la mejor de tres ejecuciones de entrenamiento:

| Evaluación | int8.onnx | fp16.onnx | Media de tres ejecuciones (precisión completa) |
|---|---|---|---|
| Principal (530 mensajes) | 93,8 % | 93,8 % | 93,4 % |
| Principal, hora del día implícita solo por la situación | 84,7 % | 84,7 % | 83,8 % |
| Fresca (378 mensajes de situaciones no vistas en entrenamiento) | 94,2 % | 94,7 % | 93,6 % |
| Fresca, hora del día implícita solo por la situación | 83,6 % | 85,1 % | 82,1 % |
| Falsas alarmas en 1.021 mensajes sin hora | 1,7 % | 1,7 % | 1,9 % |

Como referencia, el modelo generativo de 230 millones del mismo proyecto (tempus-lfm2.5-230m) obtiene un 96,5 % y un 96,8 % en las dos evaluaciones principales, con un 0,2 % de falsas alarmas y unos 100 ms por mensaje en CPU.

Latencia por mensaje para int8.onnx, incluida la tokenización (mediana): 1,8 ms en 4 núcleos de un Ryzen 3600 compartido, 0,5 ms en un Apple M3 Pro, unos 4 ms en una pestaña de navegador en ese Mac, y en una Raspberry Pi 4, 9,5 ms con cuatro hilos y 21 ms con un solo hilo.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo int8 ocupa 11 MB y el fp16 21 MB, por lo que cabe en memoria RAM de cualquier dispositivo.
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/Web), y cualquier runtime compatible con ONNX. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de token classification.
- Latencia y throughput estimados: 1,8 ms por mensaje en un Ryzen 3600 (4 núcleos), 0,5 ms en un Apple M3 Pro, 9,5 ms en Raspberry Pi 4 con cuatro hilos y 21 ms con un hilo. El throughput no se publica, pero a partir de la latencia se puede estimar en cientos de mensajes por segundo en CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dsego/tempus-bert-mini-tagger | 11 M | No disponible | Extracción de horas (token classification) | Apache 2.0 | Hugging Face, ONNX |
| dsego/tempus-lfm2.5-230m | 230 M | No disponible | Extracción de horas (generativo) | No disponible en la información | Hugging Face |
| google/bert_uncased_L-4_H-256_A-4 | 11 M | No disponible | Modelo base BERT mini, sin ajuste para esta tarea | Apache 2.0 | Hugging Face |

Frente al modelo generativo del mismo proyecto, el tagger pierde entre 2 y 3 puntos de exact match en las evaluaciones principales (93,8 % frente a 96,5 %) y tiene más falsas alarmas (1,7 % frente a 0,2 %), pero es unas 55 veces más rápido en CPU (1,8 ms frente a 100 ms) y 20 veces más pequeño. Frente al BERT mini base, la diferencia es el ajuste específico para la tarea, que el modelo base no tiene.

## Limitaciones y advertencias

- Resolución de 5 minutos: todas las horas del entrenamiento caen en múltiplos de 5, y una salida de clasificación no puede nombrar un valor que nunca vio. "meet at 9:17" se lee como 09:15.
- Solo dígitos, más "noon" y "midnight": las horas escritas con letras ("dinner at seven") no estaban en los datos de entrenamiento y el modelo puede etiquetarlas pero no leerlas correctamente.
- Rendimiento débil cuando la hora del día requiere conocimiento de la vida cotidiana: alrededor del 84 % en esos mensajes, frente a más del 91 % de los modelos generativos; un encoder de 11 millones de parámetros conoce mucho menos del mundo.
- Solo inglés. Las duraciones, horas relativas y períodos vagos se ignoran por diseño.
- Los datos de entrenamiento y evaluación son sintéticos, escritos y verificados por modelos de lenguaje con una pequeña revisión humana por muestreo, lo que puede introducir sesgos de distribución respecto a conversaciones reales.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto libre), pero puede etiquetar como hora un token que no lo sea, con una tasa de falsas alarmas del 1,7 % en mensajes sin hora.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base google/bert_uncased_L-4_H-256_A-4, también Apache 2.0 según la información disponible.
- No es un modelo de propósito general: no sirve para generación de texto, razonamiento, código ni otras tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dsego/tempus-bert-mini-tagger
- Modelo base: https://huggingface.co/google/bert_uncased_L-4_H-256_A-4
- Modelo generativo del mismo proyecto: https://huggingface.co/dsego/tempus-lfm2.5-230m
- Repositorio del proyecto (código, datos y comparación completa): https://github.com/dsegovia90/tempus_finetune
