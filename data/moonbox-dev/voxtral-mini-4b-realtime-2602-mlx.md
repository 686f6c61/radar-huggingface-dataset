# moonbox-dev/Voxtral-Mini-4B-Realtime-2602-MLX

## Resumen

Voxtral Mini 4B Realtime 2602 MLX es una conversión al framework MLX del modelo de reconocimiento automático de voz (ASR) Voxtral Mini 4B Realtime 2602, desarrollado originalmente por Mistral AI. Esta versión la publica moonbox-dev y está optimizada para ejecutarse en Macs con Apple Silicon, aprovechando la aceleración nativa de MLX en chips de la serie M. El modelo resuelve el problema de la transcripción de audio en tiempo real (streaming) con un tamaño compacto de aproximadamente 4.000 millones de parámetros, lo que permite desplegarlo en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una alternativa práctica para desarrolladores que trabajan en el ecosistema Apple y necesitan ASR de baja latencia sin depender de GPUs NVIDIA ni de servicios en la nube. El repositorio incluye tres precisiones (bf16, fp16 y 8bit) con transcripciones idénticas al modelo original según las mediciones del autor, lo que garantiza fidelidad respecto a la referencia PyTorch.

La licencia Apache 2.0 facilita su uso comercial. No obstante, la información pública disponible sobre el modelo base es limitada: no se especifican idiomas soportados, longitud de contexto ni detalles del dataset de entrenamiento, por lo que varios campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de Mistral AI; conversión MLX) |
| Parametros totales | ~4B (según denominación "Mini 4B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp16, 8bit |
| Idiomas soportados | no disponible (la model card lo etiqueta como "multilingual") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base más allá de su naturaleza como sistema de reconocimiento automático de voz orientado a streaming en tiempo real. El nombre "Realtime" indica que el modelo está diseñado para procesar audio de forma incremental, emitiendo transcripciones a medida que llega el flujo de audio en lugar de esperar a la señal completa. Se desconoce el número de tokens de entrenamiento, la composición del dataset, y si se aplicaron técnicas de RLHF o DPO.

Esta conversión MLX no modifica la arquitectura: el autor indica que solo se convierten las partes listadas en el repositorio y que el resto del pipeline proviene del repositorio original de Mistral AI. Las tres precisiones publicadas (bf16, fp16 y 8bit) producen transcripciones idénticas al modelo PyTorch original, con métricas de WER del 0,77 % y CER del 13,86 % en las pruebas de verificación del autor. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz (ASR) en modo streaming y en tiempo real.
- Transcripción de audio con fidelidad verificada respecto al modelo original (transcripciones idénticas en bf16, fp16 y 8bit).
- Soporte multilingüe según la etiqueta de la model card, aunque sin listado explícito de idiomas.
- Ejecución nativa en Apple Silicon mediante MLX a través de la librería mlx-audio.
- Tres niveles de precisión para ajustar el equilibrio entre uso de memoria y fidelidad.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en vivo de reuniones y videoconferencias: el modo realtime permite generar subtítulos incrementales en un Mac con Apple Silicon, sin enviar audio a servicios externos y con la privacidad que ello implica.
- Subtitulado automático de contenido audiovisual: el modelo puede procesar flujos de audio y producir transcripciones que se sincronicen con el vídeo, aprovechando la baja latencia del diseño streaming.
- Asistentes de voz locales para aplicaciones de escritorio: al ejecutarse en hardware de consumo, permite integrar dictado por voz en herramientas macOS sin dependencia de la nube.
- Actas y notas de reuniones en entornos empresariales con requisitos de soberanía del dato: el despliegue local evita el envío de audio confidencial a terceros.
- Prototipado rápido de pipelines ASR en investigación: la disponibilidad de tres precisiones permite comparar fidelidad y consumo de memoria en un mismo equipo Apple.
- Accesibilidad: generación de subtítulos en tiempo real para personas con discapacidad auditiva en eventos presenciales o retransmisiones gestionadas desde un portátil Mac.
- Preprocesado de audio para pipelines de NLP: transcripción de grandes volúmenes de grabaciones antes de aplicar análisis de sentimiento, resumen o búsqueda semántica.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de verificación del autor respecto al modelo original:

| Metrica | Valor (bf16/fp16/8bit) | Original PyTorch |
|---|---|---|
| WER | 0,77 % | 0,77 % |
| CER | 13,86 % | 13,86 % |
| Transcripciones | Idénticas al original | Referencia |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 4,7 GB para 8bit, 8,9 GB para bf16/fp16 (suma de los shards de safetensors).
- Hardware objetivo: Macs con Apple Silicon (serie M1, M2, M3, M4 y posteriores) con memoria unificada suficiente.
- Cabe en equipos de consumo: un Mac con 16 GB de memoria unificada puede ejecutar la versión 8bit con margen; para bf16/fp16 se recomienda 16 GB o más.
- Opciones de despliegue: librería mlx-audio sobre MLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de la naturaleza streaming del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Voxtral Mini 4B Realtime 2602 MLX (esta ficha) | ~4B | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Voxtral Mini 4B Realtime 2602 (original Mistral AI) | ~4B | no disponible | Apache 2.0 | Hugging Face (PyTorch) |
| Whisper large-v3 (OpenAI) | ~1,55B | 30 s por ventana | MIT | Hugging Face, múltiples runtimes |

La comparación con Whisper se ofrece como referencia de categoría ASR, pero no se dispone de datos de rendimiento comparativo en la información proporcionada. No se dispone de datos para comparar WER entre estos modelos en un conjunto de evaluación común.

## Limitaciones y advertencias

- La información pública sobre el modelo base es escasa: se desconocen idiomas exactos, contexto máximo y composición del entrenamiento.
- Al ser una conversión MLX, está restringida al ecosistema Apple Silicon; no es portable a GPUs NVIDIA ni a CPU convencional sin reconversión.
- El CER del 13,86 % reportado por el autor es relativamente alto en comparación con el WER del 0,77 %, lo que sugiere posibles discrepancias a nivel de carácter que conviene validar en el dominio de uso concreto.
- Riesgo de alucinación inherente a los modelos de voz: pueden generar texto plausible en segmentos de audio con ruido o silencios.
- No se documentan sesgos conocidos ni evaluaciones de robustez ante acentos, ruido de fondo o audio de baja calidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original de Mistral AI antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Voxtral-Mini-4B-Realtime-2602-MLX
- Modelo base original: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602
- Referencia arXiv citada en los tags: arxiv:2602.11298 (no verificada en la información disponible)
