# 1Priyanshu18/earshot-intent-modernbert

## Resumen

Earshot-intent-modernbert es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de answerdotai/ModernBERT-base. Lo desarrolla el usuario 1Priyanshu18 y forma parte de Earshot, un detector de llamadas fraudulentas en tiempo real publicado en GitHub. El modelo recibe la transcripción de una llamada telefónica y devuelve una puntuación de probabilidad de que se trate de una estafa (etiqueta 1) o de una llamada normal (etiqueta 0). Resuelve un problema concreto: la detección temprana de fraudes telefónicos a partir de texto transcrito, sin necesidad de análisis de audio.

La relevancia práctica está en su uso como componente de intención dentro de un pipeline mayor: el audio se transcribe (por ejemplo con Whisper) y el texto se clasifica con este modelo. Se entrenó únicamente durante 3 épocas sobre dos conjuntos sintéticos de diálogos (BothBosu/Scammer-Conversation y BothBosu/multi-agent-scam-conversation), con diálogos completos y recortados al 25 % y al 50 %. El autor reporta AUROC de 0,999 / 1,000 / 0,997 sobre llamadas reales tras el 25 / 50 / 100 % de cada llamada, aunque advierte que parte de esa separación puede deberse al estilo (robocalls como monólogos frente a conversaciones de atención al cliente), por lo que debe interpretarse como cota superior.

Se trata de un modelo pequeño (base ModernBERT), con licencia Apache-2.0, sin descargas ni likes en el momento de la consulta y con fecha de creación de diciembre de 2026. Es un artefacto de nicho, útil como referencia para quien construya detección de fraude telefónico, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base), fine-tuning para clasificación de secuencias |
| Parametros totales | no disponible (modelo base ModernBERT-base; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (las entradas más largas se truncan) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (repositorio de Hugging Face; no se detalla safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base, un encoder transformer moderno, y se ajusta como clasificador binario de secuencias. La entrada es una transcripción de llamada y la salida, una puntuación de similitud con estafa. El autor indica que el entrenamiento se realizó durante solo 3 épocas sobre los dos conjuntos sintéticos de diálogos de BothBosu, usando cada diálogo completo y también recortado a su primer 25 % y 50 %, lo que permite al modelo emitir juicios con contexto parcial de la llamada.

No se documentan en la información disponible detalles sobre el volumen total de tokens, la composición exacta del dataset, el uso de RLHF/DPO (no procede en un clasificador) ni innovaciones técnicas adicionales. La longitud máxima efectiva de entrada es de 512 tokens, con truncamiento explícito de las secuencias más largas. La evaluación del autor se hizo sobre 1.022 robocalls de la FTC transcritas con Whisper frente a 889 llamadas de atención al cliente (CallCenterEN).

## Capacidades

- Clasificación binaria de texto: distingue transcripciones de llamadas fraudulentas (etiqueta 1) de llamadas normales (etiqueta 0).
- Puntuación progresiva: puede evaluar la llamada con solo el 25 %, el 50 % o el 100 % de la transcripción, lo que habilita detección temprana.
- Detección de intención orientada a fraude telefónico, incluida la modalidad de robocall.
- Integración en pipelines de transcripción (audio a texto con Whisper u otros ASR) y clasificación posterior.
- Trabajo en inglés exclusivamente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de forma nativa.

## Casos de uso

- Detección de robocalls en tiempo real: el modelo clasifica los primeros fragmentos de la transcripción (25 %) con AUROC reportado de 0,999, lo que permite alertar al usuario antes de que la llamada avance.
- Filtro previo en centralitas VoIP: integrar la clasificación en el flujo de transcripción de una PBX para marcar llamadas sospechosas y derivarlas a revisión humana.
- Moderación de call centers: puntuar las llamadas entrantes y salientes para identificar intentos de ingeniería social dirigidos a agentes.
- Investigación y análisis de fraude: procesar lotes de transcripciones históricas y priorizar las de mayor puntuación para análisis forense.
- Prototipado de asistentes de protección al consumidor: usar el modelo como componente de intención en una app que avise al usuario durante la llamada.
- Evaluación comparativa de ASR: medir cómo varía la puntuación de fraude según la calidad de la transcripción de distintos motores de reconocimiento de voz.
- Docencia y experimentación: servir de ejemplo reproducible de fine-tuning de ModernBERT para clasificación de diálogos con contexto truncado.

## Benchmarks y rendimiento

El autor publica una evaluación sobre llamadas reales: 1.022 robocalls de la FTC transcritas con Whisper frente a 889 llamadas de atención al cliente (CallCenterEN).

| Fracción de la llamada usada | AUROC reportado |
|---|---|
| 25 % | 0,999 |
| 50 % | 1,000 |
| 100 % | 0,997 |

El propio autor advierte que los robocalls son monólogos y las llamadas normales son conversaciones, por lo que parte de la separación puede atribuirse al estilo y la métrica debe tomarse como cota superior. No se publican resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar, ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de ModernBERT-base, es un modelo pequeño que cabe holgadamente en GPUs de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; por tamaño del modelo base, una GPU de consumo reciente sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí, sin cifras confirmadas.
- Opciones de despliegue: al ser un modelo de Hugging Face con pipeline text-classification, puede servirse con Transformers, Text Embeddings Inference (TEI) o exportarse a ONNX; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Base | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| 1Priyanshu18/earshot-intent-modernbert | ModernBERT-base | 512 tokens | Clasificación binaria de fraude telefónico | Apache-2.0 |
| answerdotai/ModernBERT-base | ModernBERT | hasta 8.192 tokens (según modelo base) | Encoder de propósito general | Apache-2.0 |
| Clasificadores de spam/SMS genéricos | variable | variable | Clasificación de texto | variable |

No se han publicado comparaciones directas con otros detectores de fraude telefónico en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos de dos conjuntos de diálogos; la generalización a llamadas reales de dominios distintos no está garantizada.
- El autor reconoce que parte del AUROC elevado puede deberse a diferencias de estilo entre robocalls (monólogos) y llamadas normales (conversaciones), por lo que la métrica es una cota superior.
- Truncamiento a 512 tokens: llamadas largas pierden contexto si no se segmentan adecuadamente.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de falsos positivos en llamadas legítimas con estructura similar a un monólogo o con lenguaje persuasivo.
- Sin descargas ni validación comunitaria en el momento de la consulta; no hay evidencia independiente de su robustez.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta sesgos específicos.
- Depende de la calidad de la transcripción previa (ASR); errores de reconocimiento pueden degradar la clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1Priyanshu18/earshot-intent-modernbert
- Repositorio del proyecto Earshot: https://github.com/1Priyanshu18/earshot
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset BothBosu/Scammer-Conversation: https://huggingface.co/datasets/BothBosu/Scammer-Conversation
- Dataset BothBosu/multi-agent-scam-conversation: https://huggingface.co/datasets/BothBosu/multi-agent-scam-conversation
