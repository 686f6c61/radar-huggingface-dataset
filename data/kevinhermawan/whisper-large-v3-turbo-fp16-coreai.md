# kevinhermawan/whisper-large-v3-turbo-fp16-CoreAI

## Resumen

Whisper large-v3-turbo para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper large-v3-turbo de OpenAI al formato Core AI de Apple, empaquetado en float16 para inferencia en dispositivo. El autor de la conversión es Kevin Hermawan, mientras que el modelo original es de OpenAI. El objetivo es permitir transcripción de voz local en hardware Apple sin depender de servicios en la nube.

El modelo resuelve el problema de la transcripción multilingüe en tiempo real sobre dispositivos, manteniendo el rendimiento del modelo original pero con un formato optimizado para el runtime Core AI. El repositorio ocupa 1,6 GB y separa el pipeline en tres submodelos (`features`, `encoder` y `decoder`) más metadatos de tokenización y decodificación.

La relevancia actual radica en la creciente demanda de ASR privado y de baja latencia en aplicaciones nativas de Apple, donde Core AI permite ejecutar modelos sin salir del dispositivo. Al estar basado en `openai/whisper-large-v3-turbo`, hereda su cobertura de más de 90 idiomas y su licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (modelo base: whisper-large-v3-turbo, ~809 M según el original; el repo no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s a 16 kHz mono |
| Tipos de cuantizacion | float16 (encoder y decoder); features en float32 |
| Idiomas soportados | más de 90 idiomas, incluidos es, en, fr, de, it, pt, zh, ja, ko, ar, hi, ru, entre otros |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder para ASR entrenado por OpenAI con supervisión débil a gran escala sobre datos de audio y texto multilingües (ver paper arXiv:2212.04356). La variante "turbo" reduce el número de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo la calidad del encoder.

La conversión a Core AI divide el pipeline en tres artefactos: `features.aimodel` (calcula log-mel en float32 a partir de 30 s de audio a 16 kHz mono), `encoder.aimodel` (produce las claves y valores de cross-attention por capa del decoder) y `decoder.aimodel` (genera logits y scores de cross-attention de las cabezas de alineación). El autor indica que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con `generate` de Transformers, lo que valida la fidelidad de la conversión. No se documentan detalles adicionales de entrenamiento o ajuste fino en la información disponible.

## Capacidades

- Reconocimiento automático del habla multilingüe en más de 90 idiomas.
- Transcripción de audio de hasta 30 s por ventana, con posibilidad de encadenar ventanas para audio largo.
- Detección de idioma y traducción al inglés (capacidades heredadas del modelo base).
- Salida de logits y scores de alineación para marcas temporales a nivel de palabra.
- Ejecución en dispositivo (on-device) mediante el runtime Core AI de Apple.
- Tokenización incluida en `tokens.json` y constantes de decodificación en `manifest.json`.
- No se documenta soporte de tool calling, agentes ni visión en esta conversión.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa ventanas de 30 s y permite encadenar segmentos para actas completas sin enviar audio a la nube, adecuado por privacidad y por la licencia MIT.
- Subtitulado automático de vídeo en apps de macOS/iOS: la salida de alineación permite generar marcas temporales por palabra para sincronizar subtítulos.
- Dictado por voz en aplicaciones nativas: al ejecutarse en dispositivo con Core AI, se evita la latencia de red y se mantiene la funcionalidad offline.
- Atención al cliente con grabaciones: transcripción por lotes de llamadas en más de 90 idiomas para análisis de calidad y cumplimiento.
- Indexación y búsqueda de audio: convertir archivos de audio a texto para alimentar motores de búsqueda o sistemas RAG locales.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en dispositivos Apple.
- Investigación en ASR: punto de partida reproducible (float16, Core AI) para experimentos de decodificación y comparación con el modelo original en Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que los tokens greedy del modelo convertido coinciden con `generate` de Transformers sobre `jfk.flac`, sin métricas de WER ni latencia.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 1,6 GB; en float16 el conjunto encoder+decoder requiere del orden de 1,5-2 GB de memoria, aunque el autor no publica cifras exactas.
- Hardware objetivo: dispositivos Apple compatibles con el runtime Core AI (macOS/iOS con Neural Engine o GPU integrada); no se especifican modelos concretos.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, ya que el formato Core AI está pensado para hardware Apple.
- Despliegue: runtime Core AI de Apple; para el modelo original en otros entornos se puede usar Transformers, faster-whisper, Whisper.cpp o vLLM (ASR), aunque no forman parte de esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v3-turbo-fp16-CoreAI | ~809 M (base) | ventanas de 30 s | >90 | MIT | Core AI (float16) |
| openai/whisper-large-v3-turbo | ~809 M | ventanas de 30 s | >90 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | ~1550 M | ventanas de 30 s | >90 | MIT | safetensors / PyTorch |
| openai/whisper-small | ~244 M | ventanas de 30 s | >90 | MIT | safetensors / PyTorch |

La comparación de rendimiento (WER) no está disponible en la información proporcionada. La diferencia principal frente a las alternativas es el formato Core AI, orientado a inferencia on-device en Apple, mientras que los modelos de OpenAI se distribuyen en PyTorch/safetensors para servidores o GPUs.

## Limitaciones y advertencias

- Solo se distribuye en formato Core AI; no hay pesos safetensors ni GGUF en este repositorio, lo que limita su uso fuera del ecosistema Apple.
- No se han publicado métricas de WER, latencia ni throughput para esta conversión.
- El modelo base Whisper puede alucinar texto en silencios o audio ruidoso y presenta sesgos hacia variedades del inglés y hacia datos de entrenamiento web.
- La cobertura de idiomas es amplia pero desigual; el rendimiento en lenguas de bajos recursos es inferior.
- Ventana fija de 30 s: audio más largo requiere segmentación y encadenamiento manual.
- La licencia MIT permite uso comercial, pero el autor aclara que el repositorio no está afiliado ni respaldado por Apple u OpenAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-turbo-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper: https://arxiv.org/abs/2212.04356
