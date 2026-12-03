# mohsenvand/Haru-4B-ONNX

## Resumen

Haru-4B-ONNX es la conversión a formato ONNX de Haru-4B, un modelo de diálogo hablado (speech-to-speech) desarrollado originalmente por higurashi-ai y adaptado para inferencia en navegador por el usuario mohsenvand. El modelo procesa audio de entrada y genera audio de salida en un esquema full-duplex, es decir, puede escuchar y hablar de forma simultánea, lo que lo diferencia de los pipelines clásicos de ASR seguido de TTS.

La conversión está pensada para ejecutarse con Transformers.js y WebGPU dentro de un worker del navegador, integrada en la aplicación Haru Voice Studio. El repositorio pesa 13,5 GB, aunque la aplicación descarga aproximadamente 7,8 GB de ficheros de modelo. Toda la señal de micrófono, la referencia de voz, el audio generado y la transcripción se procesan localmente, sin envío a servidores externos.

El modelo base tiene 4B parámetros según su denominación, emplea un backbone de lenguaje recurrente con topología derivada de Qwen3.5 y trabaja con tramas de 3.200 muestras mono a 24 kHz. Está disponible bajo licencia Apache 2.0 y soporta nueve idiomas: inglés, español, portugués, alemán, francés, chino, japonés, ruso y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje recurrente con topología ONNX Qwen3.5, más grafos de encoder, head y decoder de audio (codec y MeanFlow) |
| Parámetros totales | 4B (según denominación del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Backbone con pesos cuantizados en bloques de 8 bits y estado recurrente en coma flotante; codec y MeanFlow en FP16 |
| Idiomas soportados | en, es, pt, de, fr, zh, ja, ru, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con shards externos de pesos) |

## Arquitectura y entrenamiento

El modelo se organiza en cinco grafos ONNX independientes: `embed.onnx` combina embeddings de texto y los dos flujos de audio; `backbone.onnx` avanza el modelo de lenguaje recurrente y produce las puntuaciones de texto; `encoder.onnx` codifica el audio del micrófono o de referencia; `head.onnx` genera el siguiente latente de habla; y `decoder.onnx` decodifica ese latente a PCM. El backbone emplea una topología de grafo ONNX Community Qwen3.5-4B poblada con los pesos de Haru, lo que introduce diferencias numéricas respecto al checkpoint original.

El procesamiento de audio se realiza en tramas de 3.200 muestras mono a 24 kHz. El backbone usa pesos cuantizados en bloques de 8 bits con estado recurrente en coma flotante, mientras que los grafos de codec y MeanFlow usan FP16 y aritmética de mayor precisión donde es necesario. El tokenizador y la configuración provienen del checkpoint original. El driver personalizado del navegador implementa el condicionamiento por carácter y por voz, el muestreo y el streaming. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Diálogo hablado full-duplex: escucha y genera audio de forma simultánea en tramas de 3.200 muestras a 24 kHz.
- Speech-to-speech directo: procesa audio de entrada y produce audio de salida sin pipeline separado de ASR y TTS.
- Condicionamiento por voz: permite usar clips de referencia para condicionar la identidad de voz generada.
- Condicionamiento por carácter: el driver del navegador implementa control del carácter de la respuesta.
- Streaming de audio: genera la salida de forma incremental.
- Transcripción: el modelo produce puntuaciones de texto junto con el audio.
- Multilingüe: soporte declarado para nueve idiomas (en, es, pt, de, fr, zh, ja, ru, ko).
- Inferencia local en navegador mediante Transformers.js y WebGPU, sin servidor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión o audio de entrada más allá del diálogo hablado: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en el navegador: la aplicación Haru Voice Studio ejecuta el modelo íntegramente en un worker del navegador con WebGPU, de modo que un asistente conversacional puede funcionar sin backend y con la señal de micrófono procesada localmente.
- Aplicaciones de privacidad estricta: al procesarse micrófono, referencia de voz, audio generado y transcripción de forma local, encaja en escenarios donde no se permite enviar audio a servidores externos, como herramientas internas de empresas con requisitos de confidencialidad.
- Prototipado rápido de interfaces de voz: al no requerir infraestructura de GPU en servidor, un equipo puede validar una experiencia de voz conversacional directamente en el navegador antes de invertir en despliegue.
- Práctica de conversación con condicionamiento de voz: el soporte de clips de referencia permite generar respuestas con una identidad de voz concreta, útil en aplicaciones de aprendizaje de idiomas o simulación de interlocutores.
- Demos y pruebas de concepto de diálogo full-duplex: el esquema de escucha y habla simultánea sirve para experimentar con interacciones donde el usuario puede interrumpir al modelo, algo que los pipelines por turnos no permiten.
- Investigación sobre modelos de habla en el borde: al publicarse los grafos ONNX y los scripts de conversión, es una base para estudiar el rendimiento de modelos de diálogo hablado en hardware de cliente con WebGPU.
- Transcripción y generación conjunta en herramientas de accesibilidad: el modelo produce texto y audio en la misma pasada, lo que puede alimentar interfaces que necesitan ambas salidas sincronizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- La aplicación descarga aproximadamente 7,8 GB de ficheros de modelo; el repositorio completo ocupa 13,5 GB.
- Inferencia validada en Chromium sobre un Apple M4 con adaptador WebGPU por hardware y soporte de `shader-f16`.
- Requiere un navegador con WebGPU y soporte de shaders de media precisión (FP16) para el rendimiento previsto.
- VRAM estimada: no disponible de forma explícita; el modelo se ejecuta sobre la memoria de la GPU integrada o dedicada expuesta por WebGPU.
- GPU de escritorio dedicadas (A100, H100, RTX 4090): no se documenta su uso en la información proporcionada, ya que el destino es la inferencia en navegador.
- Despliegue: Transformers.js con WebGPU dentro de un worker del navegador; el autor indica que se use la aplicación enlazada o su worker para la inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haru-4B-ONNX | 4B | no disponible | Audio a audio (full-duplex) | Apache 2.0 | ONNX para Transformers.js/WebGPU |
| higurashi-ai/Haru-4B | 4B | no disponible | Audio a audio (full-duplex) | Apache 2.0 | Checkpoint original en Hugging Face |
| Qwen3.5-4B-ONNX-OPT | 4B | no disponible | Texto | no disponible | ONNX (topología base del backbone) |

La comparación con modelos de diálogo hablado de otros desarrolladores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que Haru es un modelo de investigación preentrenado que puede desviarse del tema y confundir identidades de hablante.
- La conversión introduce diferencias numéricas respecto al checkpoint original, por lo que el comportamiento no es idéntico al del modelo base.
- Solo se ha probado en Chromium sobre un Apple M4 con WebGPU por hardware y `shader-f16`; otros navegadores o GPUs pueden no funcionar o rendir de forma distinta.
- Requiere mantener cada shard externo de pesos junto a su grafo en el directorio `onnx`, además de los ficheros `audio.json` y `backbone.json`.
- El uso de clips de referencia de voz exige disponer de permiso sobre ellos; el autor lo señala explícitamente.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni límites de contexto.
- Aunque la licencia es Apache 2.0, deben revisarse el LICENSE incluido y el fichero THIRD_PARTY_NOTICES.md por las dependencias de terceros.
- El número de descargas (43) y de likes (1) es muy bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohsenvand/Haru-4B-ONNX
- Modelo base: https://huggingface.co/higurashi-ai/Haru-4B
- Revisión del modelo base usada: https://huggingface.co/higurashi-ai/Haru-4B/tree/8d6e83bcd3701a76fc27a764965665da1df7da78
- Aplicación Haru Voice Studio: https://neovand.github.io/haru-voice-studio/
- Repositorio de la aplicación y scripts de conversión: https://github.com/NeoVand/haru-voice-studio
- Topología ONNX Qwen3.5 usada: https://huggingface.co/onnx-community/Qwen3.5-4B-ONNX-OPT/tree/bb072268d0912bdc5cf4f41c8c6f53a03fd68624
