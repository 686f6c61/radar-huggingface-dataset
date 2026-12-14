# LzByte/cohere-transcribe-2.0-ca

## Resumen

Cohere Transcribe 2.0 CA es un modelo de reconocimiento automático del habla (ASR) para catalán y castellano, incluidos audios en los que ambas lenguas se alternan dentro de la misma grabación. Lo desarrolla LzByte como un ajuste fino independiente sobre CohereLabs/cohere-transcribe-2.0, el modelo base de Cohere, y no es un lanzamiento oficial de Cohere. Su propósito es cubrir una carencia del modelo base: este no soporta catalán y supera el 70 % de WER en habla catalana.

El modelo conserva la arquitectura, el tamaño y el coste de inferencia del modelo base, ya que el catalán se incorporó mediante un adaptador LoRA que después se fusionó en los pesos. Esto permite cargarlo con el mismo código que el modelo original. Detecta el idioma de forma automática, produce texto con puntuación, mayúsculas y números en dígitos, y ofrece marcas de tiempo a nivel de palabra.

Es relevante para desarrolladores que necesitan transcripción bilingüe catalán-castellano en producción, especialmente en escenarios de code-switching donde los sistemas genéricos fallan. El autor advierte de que existe una versión posterior (v2) más precisa en catalán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 48 capas) + decoder de 8 capas; adaptación LoRA fusionada |
| Parametros totales | 2.15B (modelo base); 70M entrenados en el adaptador (3.3 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 34 segundos |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors y GGUF) |
| Idiomas soportados | catalán (central, valenciano, balear, noroccidental y septentrional) y castellano, también mezclados |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2.0, un sistema ASR con encoder FastConformer de 48 capas y decoder de 8 capas, de 2.15B parámetros. Sobre esa base se añadieron adaptadores LoRA de rango 32 y alpha 64 en las proyecciones de atención y feed-forward de las 48 capas del encoder y de las 8 del decoder; los módulos convolucionales del encoder no se adaptaron. Se entrenaron 70M parámetros (3.3 % del total) más los embeddings de dos tokens de prompt: el token de idioma catalán `<|ca|>`, presente en el vocabulario base aunque el catalán no fuera uno de sus idiomas, y `<|nopnc|>`. El resto de pesos permaneció congelado.

Para el lanzamiento, el adaptador se fusionó en los pesos base con escala 0.9 (`W' = W + 0.9 · (alpha/r) · B·A`), un valor elegido sobre datos de validación que mantiene la precisión en catalán y mejora la del castellano. El entrenamiento usó datos con degradación simulada de teléfono, videollamada y reverberación de sala, y segmentos de hasta 34 segundos. Según el autor, solo se emplearon datos con licencia para uso comercial. También se añadió `ca` a la lista de idiomas de la plantilla de prompt (`chat_template.jinja`).

## Capacidades

- Transcripción de voz a texto en catalán y castellano, en grabaciones separadas o mezcladas en la misma.
- Detección automática del idioma, sin necesidad de fijarlo por grabación; escribe cada tramo en la lengua hablada.
- Salida con puntuación, mayúsculas y números en dígitos.
- Marcas de tiempo a nivel de palabra, lo que permite asignar el texto a hablantes a partir de una diarización.
- Robustez ante degradaciones de audio: teléfono, videollamada y reverberación de sala.
- Manejo de segmentos de audio de hasta 34 segundos.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado de medios audiovisuales en catalán: el modelo genera texto con puntuación y marcas de tiempo por palabra, lo que facilita la sincronización de subtítulos en plataformas de vídeo.
- Transcripción de sesiones parlamentarias: rinde especialmente bien en habla parlamentaria catalana (15.4 % de WER frente a 30.5 % de Whisper large-v3), un dominio con vocabulario formal y mezcla frecuente de castellano.
- Atención al cliente en Cataluña: permite transcribir llamadas donde el usuario alterna catalán y castellano sin configurar el idioma por llamada, gracias a la detección automática.
- Actas y notas de reuniones: con marcas de tiempo por palabra y soporte de reverberación de sala, se puede combinar con diarización para atribuir intervenciones a cada participante.
- Análisis de contenido en redes y televisión: útil para indexar y buscar emisiones con code-switching catalán-castellano, un escenario donde los sistemas genéricos obtienen WER muy superiores.
- Accesibilidad y documentación: transcripción de entrevistas, clases o vídeos divulgativos en catalán para generar documentos de texto o subtítulos accesibles.

## Benchmarks y rendimiento

Word error rate (%), menor es mejor. Puntuación y mayúsculas ignoradas y números normalizados a dígitos.

| Conjuntos de prueba | Cohere base | Whisper large-v3 | AINA Whisper | Este modelo |
|---|---|---|---|---|
| Catalán, habla leída (3 conjuntos, 2.634 grabaciones) | 72.8 | 9.2 | 8.2 | 4.4 |
| Catalán, habla espontánea de vídeo online (518 grabaciones) | 75.6 | 14.4 | 5.9 | 8.6 |
| Catalán, habla parlamentaria (2 conjuntos, 2.792 grabaciones) | 72.5 | 30.5 | 27.7 | 15.4 |
| Catalán y castellano en la misma grabación (3 conjuntos, 1.419 grabaciones) | 49.5 | 24.4 | 22.7 | 12.9 |
| Castellano (3 conjuntos, 1.758 grabaciones) | 3.9 | 5.7 | 5.9 | 4.4 |

Desglose de la fila de mezcla de idiomas: grabaciones ensambladas con segmentos en catalán y castellano, 4.1 % (Whisper large-v3 25.4 %, AINA Whisper 21.1 %); habla parlamentaria con palabras y frases en castellano dentro de oraciones catalanas, 15.3 % (27.3 %, 22.2 %); televisión en catalán con castellano intercalado, 19.2 % (20.4 %, 24.7 %).

En habla espontánea de vídeo online, las transcripciones de referencia son literales e incluyen muletillas y repeticiones que este modelo omite por diseño; excluyéndolas, el modelo obtiene 7.1 % y AINA Whisper 4.9 %.

## Requisitos de hardware

- El modelo tiene 2.15B parámetros; el tamaño del repo es de 6.7 GB. La VRAM concreta no está especificada en la información disponible.
- Al conservar arquitectura y tamaño del modelo base, el coste de inferencia es el mismo que el de Cohere Transcribe 2.0.
- GPU recomendadas: no disponible de forma explícita; por tamaño, un modelo de 2.15B puede ejecutarse en GPU de consumo, aunque no se confirman modelos concretos.
- Opciones de despliegue: se distribuye en safetensors y GGUF, con librería transformers y compatibilidad con endpoints. No se detallan otros motores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER catalán leído | WER mezcla ca/es | Licencia |
|---|---|---|---|---|---|
| Este modelo | 2.15B | ca, es | 4.4 | 12.9 | apache-2.0 |
| Cohere Transcribe 2.0 (base) | 2.15B | sin catalán | 72.8 | 49.5 | no disponible en la información |
| Whisper large-v3 | no disponible | multilingüe | 9.2 | 24.4 | no disponible en la información |
| AINA Whisper (projecte-aina) | no disponible | ca | 8.2 | 22.7 | no disponible en la información |

## Limitaciones y advertencias

- Existe una versión posterior, `LzByte/cohere-transcribe-2.0-ca-v2`, más precisa en catalán (3.6 % de WER en habla leída y 9.5 % en parlamentaria frente a 4.4 % y 15.4 % de esta versión) y similar en castellano.
- En habla espontánea de vídeo online queda por detrás de AINA Whisper (8.6 % frente a 5.9 %), en parte porque omite muletillas y repeticiones por diseño.
- El adaptador está fusionado en los pesos y no se puede desactivar; para grabaciones íntegramente en castellano, el autor sugiere ejecutar el modelo base con `transcribe.py --lang es`.
- El modelo base no soporta catalán; esta versión es un ajuste independiente y no un lanzamiento oficial de Cohere.
- No se documentan sesgos concretos ni tasas de alucinación en la información disponible.
- El alcance del recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Licencia apache-2.0, que permite uso comercial; el autor afirma haber entrenado solo con datos con licencia comercial, aunque los conjuntos de prueba no comerciales se usaron únicamente para evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca
- Versión posterior: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca-v2
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- AINA Whisper (comparativa): https://huggingface.co/projecte-aina/whisper-large-v3-ca-3catparla
