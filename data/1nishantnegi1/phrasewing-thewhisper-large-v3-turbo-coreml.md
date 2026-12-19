# 1NishantNegi1/phrasewing-thewhisper-large-v3-turbo-coreml

## Resumen

Phrasewing es una conversión a CoreML del modelo de reconocimiento automático del habla (ASR) TheStageAI/thewhisper-large-v3-turbo, que a su vez es un ajuste fino de openai/whisper-large-v3-turbo. El objetivo de esta conversión es permitir la inferencia en el Neural Engine de Apple Silicon (Macs con chip M y dispositivos iOS/iPadOS), algo que no es posible con los pesos originales en safetensors. El autor de la conversión es el usuario 1NishantNegi1 y el modelo se distribuye bajo licencia CC-BY-4.0.

La relevancia de esta ficha radica en que cubre el nicho de ASR local en hardware Apple: frente a la inferencia en GPU o CPU convencional, el uso de CoreML permite ejecutar el modelo con latencia baja y consumo energético reducido en dispositivos de consumo. El repo ocupa 1,6 GB, coherente con un modelo Whisper large-v3-turbo cuantizado o empaquetado en bundles `.mlmodelc`.

No se dispone de información sobre el dataset de entrenamiento, los idiomas exactos soportados ni el rendimiento medido de esta conversión concreta; los datos que siguen se limitan a lo publicado en la ficha de Hugging Face y en la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) convertido a CoreML; no disponible el detalle de capas y dimensiones |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s por segmento) |
| Tipos de cuantización | no disponible (bundles `.mlmodelc` compilados; no se especifica precisión) |
| Idiomas soportados | no disponible (Whisper large-v3-turbo base es multilingüe) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CoreML `.mlmodelc` (bundles compilados para Apple Neural Engine) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, un modelo encoder-decoder basado en transformer diseñado para transcripción y traducción de voz. La variante "turbo" de Whisper reduce el número de capas del decoder respecto a large-v3, lo que disminuye el coste de inferencia a cambio de una ligera pérdida de precisión. TheStageAI/thewhisper-large-v3-turbo es un ajuste fino de openai/whisper-large-v3-turbo (MIT) cuyos detalles de entrenamiento no se documentan en la información disponible.

La conversión realizada por 1NishantNegi1 consiste en transformar los pesos `model.safetensors` del modelo base a bundles `.mlmodelc` mediante la herramienta de código abierto `whisperkittools` y el compilador de CoreML de Apple. No se ha realizado entrenamiento adicional: se trata exclusivamente de una conversión de formato para habilitar la ejecución en el Neural Engine de Apple Silicon. No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático del habla (ASR) en dispositivos Apple Silicon mediante WhisperKit y CoreML.
- Transcripción de audio en ventanas de hasta 30 segundos por segmento, con encadenamiento de segmentos para audios largos.
- Capacidad multilingüe heredada de Whisper large-v3-turbo (no se detalla la lista de idiomas en esta ficha).
- Traducción de voz a texto en inglés (capacidad estándar de Whisper; no verificada en esta conversión).
- Ejecución en el Neural Engine de Apple, con aceleración por hardware y bajo consumo energético.
- No se documenta soporte de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción local en Mac: integración en aplicaciones de escritorio para macOS que transcriben reuniones o notas de voz sin enviar audio a la nube, aprovechando el Neural Engine.
- Subtitulado de vídeo en dispositivos Apple: generación de subtítulos automáticos en apps de edición para iOS/iPadOS con latencia baja y sin conexión.
- Asistentes de voz offline: dictado por voz en aplicaciones de productividad que requieren privacidad y funcionamiento sin red.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en dispositivos Apple.
- Procesamiento de reuniones y llamadas: pipelines locales que segmentan audio de 30 s y encadenan transcripciones para generar actas.
- Investigación en ASR: banco de pruebas para comparar la precisión de Whisper large-v3-turbo en CoreML frente a la inferencia en GPU o CPU.
- Análisis de contenido multimedia: indexación y búsqueda de audio en bibliotecas locales mediante transcripción previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente: el formato `.mlmodelc` está pensado para el Neural Engine de chips Apple M1/M2/M3/M4 y dispositivos iOS/iPadOS compatibles.
- No es ejecutable en GPU NVIDIA, AMD ni en CPU x86 sin una conversión adicional.
- Tamaño del repo: 1,6 GB, lo que da una idea del espacio en disco necesario para los bundles.
- Despliegue mediante WhisperKit (librería de Argmax para Swift/Apple) y las herramientas `whisperkittools`.
- VRAM/RAM estimada: no disponible; en Apple Silicon se comparte memoria unificada, y el modelo debe caber en la memoria del dispositivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Ejecución en Apple Silicon | Notas |
|---|---|---|---|---|
| 1NishantNegi1/phrasewing-thewhisper-large-v3-turbo-coreml | CoreML `.mlmodelc` | CC-BY-4.0 | Sí (Neural Engine) | Conversión de TheStageAI/thewhisper-large-v3-turbo |
| TheStageAI/thewhisper-large-v3-turbo | safetensors | no disponible | No directamente (requiere conversión) | Modelo base del que deriva esta conversión |
| openai/whisper-large-v3-turbo | safetensors | MIT | No directamente (requiere conversión) | Modelo original de OpenAI |
| whisper-large-v3 | safetensors | MIT | No directamente | Versión no turbo, mayor coste de inferencia |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La licencia CC-BY-4.0 exige atribución al autor de la conversión y al modelo base; es compatible con uso comercial siempre que se cumplan las condiciones de atribución.
- El modelo base original (openai/whisper-large-v3-turbo) es MIT, pero esta conversión se distribuye bajo CC-BY-4.0, lo que introduce obligaciones adicionales de atribución.
- Al ser una conversión de formato sin entrenamiento adicional, hereda los sesgos y errores de Whisper large-v3-turbo, incluidas posibles alucinaciones en segmentos de audio con ruido o silencio.
- La precisión puede degradarse respecto al modelo original en safetensors si la conversión a CoreML implica cuantización, extremo que no se documenta.
- Dependencia exclusiva del ecosistema Apple: no es portable a otras plataformas sin reconversión.
- No se documentan los idiomas soportados en esta conversión concreta; conviene verificar el comportamiento multilingüe antes de usarla en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su calidad o estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/1NishantNegi1/phrasewing-thewhisper-large-v3-turbo-coreml
- Modelo base (TheStageAI): https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Modelo original (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
