# kevinhermawan/whisper-medium.en-fp8-CoreAI

## Resumen

Whisper medium.en-fp8-CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper medium.en de OpenAI al formato Core AI de Apple, pensada para inferencia en dispositivo (on-device) con pesos cuantizados en float8 (E4M3). El trabajo de conversión lo firma Kevin Hermawan y se publica bajo licencia MIT, heredada del modelo original. El modelo base es un transformer encoder-decoder entrenado por OpenAI con supervisión débil a gran escala para transcripción y traducción de voz.

La relevancia de esta ficha es doble: por un lado, preserva la arquitectura y el comportamiento del Whisper medium.en original (unos 769 millones de parámetros, contexto de audio de 30 segundos); por otro, demuestra una ruta de despliegue local en ecosistema Apple mediante Core AI, con artefactos separados para extracción de características, encoder y decoder. El repositorio ocupa aproximadamente 0,8 GB, lo que refleja la reducción de peso respecto al modelo en punto flotante.

No se trata de un modelo nuevo entrenado desde cero ni de una variante con fine-tuning: es una cuantización y empaquetado del modelo de OpenAI. Por tanto, sus capacidades lingüísticas y acústicas son las del Whisper medium.en original, limitadas al inglés, y su interés principal está en la eficiencia de despliegue más que en mejoras de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (el modelo base Whisper medium.en tiene aproximadamente 769 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada por ventana de transcripción |
| Tipos de cuantizacion | float8 (E4M3) en pesos, float16 en activaciones del encoder y decoder, float32 en el modelo de características |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`, `tokens.json`, `manifest.json`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un encoder que procesa características log-mel extraídas de ventanas de 30 segundos de audio a 16 kHz y un decoder autorregresivo que genera tokens de transcripción, ambos basados en transformers. El repositorio separa el pipeline en tres artefactos Core AI: `features.aimodel` calcula log-mel en float32 y emite float16; `encoder.aimodel` produce las claves y valores de atención cruzada de cada capa del decoder; `decoder.aimodel` recibe tokens y emite logits junto con las puntuaciones de atención cruzada de las cabezas de alineación. Los pesos se almacenan en float8 E4M3 con una escala float16 por canal de salida o fila de embedding, mientras que sesgos y layer norms permanecen en float16.

El entrenamiento subyacente es el descrito en el paper de Whisper (Radford et al., 2022): supervisión débil a gran escala sobre audio y transcripciones de internet, sin datos de entrenamiento adicionales aportados por esta conversión. La model card no documenta el número exacto de tokens de entrenamiento ni detalles de RLHF o DPO para esta variante. La innovación técnica de esta publicación es la conversión a Core AI con cuantización float8 y la verificación de que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers.

## Capacidades

- Reconocimiento automático del habla en inglés sobre ventanas de 30 segundos.
- Transcripción con marcas de tiempo mediante las cabezas de alineación expuestas en el decoder.
- Extracción de características log-mel integrada en el propio paquete Core AI.
- Inferencia en dispositivo con pesos float8, orientada a eficiencia en hardware Apple.
- No incluye traducción a otros idiomas (la variante `.en` está especializada en inglés).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento extendido ni capacidades de agente multi-paso.
- No se documentan capacidades de visión ni de audio más allá de la transcripción.

## Casos de uso

- Transcripción local de reuniones: el modelo procesa audio en ventanas de 30 segundos y puede encadenarse para cubrir grabaciones largas, manteniendo los datos en el dispositivo gracias al formato Core AI.
- Subtitulado de vídeo en inglés: las cabezas de alineación permiten obtener marcas de tiempo para sincronizar subtítulos en herramientas de edición o pipelines de publicación.
- Dictado por voz en aplicaciones Apple: al ejecutarse on-device con pesos float8, es adecuado para integrarse en apps de macOS o iOS que requieran baja dependencia de red.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de notas de voz o podcasts en inglés para generar índices de texto consultables.
- Asistentes de accesibilidad: conversión de voz a texto en tiempo real en entornos locales, sin enviar audio a servidores externos.
- Preprocesado de datasets de voz: generación de transcripciones preliminares en inglés para corpus de investigación antes de una revisión humana.
- Prototipado de pipelines ASR en Core AI: servir como referencia para validar la integración de modelos Whisper cuantizados en el ecosistema de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que, sobre `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers, lo que constituye una verificación de equivalencia funcional y no una medida de precisión (WER) ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,8 GB, lo que da una cota superior del peso de los artefactos en disco.
- Hardware objetivo: dispositivos Apple compatibles con Core AI (la model card no especifica modelos concretos de chip).
- GPU dedicadas (A100, H100, RTX 4090): no aplica, al estar empaquetado para Core AI y no para CUDA.
- Cabe en hardware de consumo Apple: sí, por el tamaño del paquete y el uso de float8, aunque no se documentan cifras de memoria en ejecución.
- Opciones de despliegue: Core AI en plataformas Apple; para otros entornos habría que recurrir al modelo base `openai/whisper-medium.en` con vLLM, llama.cpp, Ollama o TGI, no a este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-medium.en-fp8-CoreAI | no disponible (base ~769 M) | 30 s | en | MIT | Core AI, float8 |
| openai/whisper-medium.en | ~769 M | 30 s | en | MIT | PyTorch/safetensors |
| openai/whisper-small.en | ~244 M | 30 s | en | MIT | PyTorch/safetensors |
| openai/whisper-large-v3 | ~1550 M | 30 s | multilingue | MIT | PyTorch/safetensors |

La comparación relevante es frente al modelo base: misma arquitectura y mismos tokens de salida verificados, con menor huella de almacenamiento y orientación a Core AI. Frente a `whisper-small.en` ofrece presumiblemente mayor precisión por tamaño, y frente a `whisper-large-v3` pierde cobertura multilingüe. No se dispone de cifras de WER comparativas en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés; no transcribe ni traduce otros idiomas.
- Ventana de audio fija de 30 segundos: los audios más largos requieren segmentación y ensamblado externos.
- Riesgo de alucinación inherente a Whisper en segmentos con silencio, ruido o audio musical.
- Sesgos acústicos y léxicos heredados del entrenamiento con supervisión débil de OpenAI, no evaluados en esta conversión.
- La cuantización float8 puede degradar la precisión en dominios distintos al de la prueba `jfk.flac`; la equivalencia verificada es solo sobre esa grabación.
- Dependencia del ecosistema Core AI de Apple; no es directamente utilizable en CUDA, ROCm ni CPU genérica.
- El repositorio no está afiliado, respaldado ni patrocinado por Apple u OpenAI, según indica el autor.
- Licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright de OpenAI incluido en `LICENSE`.
- Sin descargas ni validación comunitaria en el momento de la ficha (0 descargas, 0 likes).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium.en-fp8-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
