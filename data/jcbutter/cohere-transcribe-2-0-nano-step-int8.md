# jcbutter/cohere-transcribe-2.0-nano-step-int8

## Resumen

Cohere Transcribe 2.0 Nano Step Int8 es una reexportación a ONNX del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario jcbutter. No se trata de un modelo entrenado desde cero, sino de una conversión orientada al despliegue que adapta el modelo original de Cohere para dictado incremental en el navegador mediante ONNX Runtime Web. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

La aportación principal es la división del modelo en componentes ejecutables por pasos: un encoder que procesa únicamente los fotogramas de audio recién llegados reutilizando las claves y valores cacheados de los anteriores, un decoder cuantizado a int8 que verifica varios tokens candidatos en una sola pasada y un tokenizador compacto. Incorpora además Silero VAD para segmentar el habla en las pausas, lo que facilita el streaming real en lugar del procesamiento por lotes.

Es relevante porque demuestra una ruta práctica para llevar ASR de calidad a entornos con recursos limitados y sin backend dedicado, como aplicaciones web de dictado en tiempo real. La información pública disponible es escasa: no se detallan parámetros, contexto de audio ni idiomas soportados, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR exportado a ONNX, con encoder por pasos y caché de claves/valores |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámica; `down_proj` con cuantización de pesos a 8 bits (weight-only) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `silero_vad.onnx`, `tokenizer.bin`) |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de tipo encoder-decoder. La exportación mantiene esa estructura pero la reorganiza para inferencia incremental: el encoder consume por pasos los fotogramas nuevos de audio y reutiliza las claves y valores calculados para los fotogramas previos, evitando recalcular todo el contexto acústico en cada iteración. El decoder, cuantizado a int8, admite la verificación de varios tokens candidatos en una única ejecución, lo que reduce el número de pasos de decodificación.

La cuantización aplicada es int8 dinámica, con un tratamiento específico de la proyección `down_proj` en 8 bits solo para pesos. El paquete incluye Silero VAD (licencia MIT) como componente independiente para detectar pausas y segmentar el flujo de voz. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus, el uso de RLHF o DPO ni detalles del proceso de alineación del modelo original.

## Capacidades

- Reconocimiento automático del habla en modo streaming, procesando audio de forma incremental.
- Dictado en tiempo real orientado a ejecución en el navegador mediante ONNX Runtime Web.
- Detección de actividad de voz con Silero VAD para dividir el audio en segmentos de habla.
- Decodificación con verificación de múltiples tokens candidatos por paso.
- Ejecución en dispositivo (on-device) sin dependencia de un servidor de inferencia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales de visión o audio más allá de ASR: no disponible.

## Casos de uso

- Dictado web en tiempo real: el encoder por pasos y la caché de claves/valores permiten transcribir mientras el usuario habla, sin esperar a que termine la locución, integrado en una aplicación con ONNX Runtime Web.
- Notas de voz en aplicaciones de productividad: el modelo puede convertir grabaciones cortas en texto dentro del propio navegador, evitando enviar audio a servidores externos y reduciendo requisitos de privacidad.
- Subtitulado en vivo de reuniones: combinado con Silero VAD para segmentar por pausas, puede generar subtítulos incrementales en herramientas de videoconferencia basadas en web.
- Asistentes de accesibilidad: transcripción de voz a texto para usuarios con movilidad reducida en interfaces web, con latencia baja gracias a la decodificación int8.
- Procesamiento por lotes en el borde: despliegue en dispositivos con recursos limitados para transcribir archivos de audio sin infraestructura de GPU.
- Prototipado de pipelines ASR: al estar en ONNX, sirve como componente de pruebas en flujos que necesitan un motor de reconocimiento ligero antes de migrar a un servicio de mayor escala.
- Aplicaciones de campo sin conectividad: al ejecutarse en el dispositivo, permite transcribir audio en entornos sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,5 GB y la cuantización int8 reduce el peso en memoria respecto al modelo original.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el destino declarado es ONNX Runtime Web, por lo que el despliegue típico es en CPU del navegador.
- Opciones de despliegue: ONNX Runtime Web, ONNX Runtime en general; otras opciones no disponibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La información pública es mínima: no se detallan parámetros, contexto de audio, idiomas ni métricas de calidad.
- Al ser una reexportación comunitaria, no está respaldada oficialmente por Cohere; la validez de la conversión depende del autor.
- La cuantización int8 puede degradar la precisión de transcripción frente al modelo original; no se han publicado evaluaciones comparativas.
- El destino principal es ONNX Runtime Web, por lo que el rendimiento fuera de ese entorno no está documentado.
- Riesgo de alucinación y errores en audio con ruido, acentos o solapamiento de hablantes: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de Silero VAD (MIT) por separado.
- Para producción, es necesario validar la calidad de la conversión y el comportamiento del streaming con datos propios antes de desplegar.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jcbutter/cohere-transcribe-2.0-nano-step-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Silero VAD: https://github.com/snakers4/silero-vad
