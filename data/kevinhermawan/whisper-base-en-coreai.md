# kevinhermawan/whisper-base.en-CoreAI

## Resumen

Whisper base.en para Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper base.en de OpenAI al formato Core AI de Apple, orientado a inferencia en dispositivo (on-device). El autor de la conversión es Kevin Hermawan, mientras que el modelo original es de OpenAI. El repositorio no está afiliado ni respaldado por Apple ni por OpenAI.

El modelo resuelve la transcripción de audio en inglés a texto. Al estar empaquetado en formato Core AI y cuantizado a float16, está pensado para ejecutarse localmente en hardware Apple sin depender de servicios en la nube, lo que reduce latencia y evita el envío de audio a servidores externos.

Se trata de una variante base (no large) del modelo Whisper, con aproximadamente 74 millones de parámetros en su versión original, y una ventana de audio de 30 segundos por inferencia. Su relevancia actual radica en la posibilidad de integrar ASR en aplicaciones nativas de Apple con un consumo de recursos reducido y una huella de almacenamiento de 0,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a formato Core AI |
| Parámetros totales | no disponible (el modelo base Whisper base.en tiene aproximadamente 74 millones) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada por inferencia (ventana fija de Whisper) |
| Tipos de cuantización | float16 en encoder y decoder; el modelo de features calcula en float32 |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`), más `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper base.en de OpenAI, un transformer encoder-decoder entrenado con supervisión débil a gran escala para reconocimiento del habla, según el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). La entrada es audio mono a 16 kHz, del que se extraen características log-mel; el encoder procesa esas características y el decoder genera tokens de texto autorregresivamente.

La conversión a Core AI divide el modelo en tres artefactos: un modelo de features que convierte 30 segundos de muestras a 16 kHz en características log-mel en float16 (cálculo interno en float32), un encoder que recibe las características log-mel y emite las claves y valores de cross-attention de cada capa del decoder, y un decoder que recibe tokens y emite logits junto con las puntuaciones de cross-attention de las cabezas de alineación. Según la model card, en la grabación de prueba `jfk.flac` de OpenAI los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers. No se dispone de información sobre el proceso de entrenamiento adicional ni sobre ajustes de RLHF/DPO en esta conversión.

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción de audio a texto).
- Procesamiento de ventanas de 30 segundos de audio mono a 16 kHz.
- Extracción de características log-mel integrada en el pipeline Core AI.
- Salida de logits y puntuaciones de cross-attention de las cabezas de alineación, lo que permite marcas de tiempo a nivel de token.
- Ejecución en dispositivo (on-device) en hardware Apple compatible con Core AI.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta otros idiomas distintos del inglés.
- No dispone de modo thinking, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de notas de voz en aplicaciones iOS o macOS: el modelo procesa fragmentos de hasta 30 segundos en local, sin enviar audio a la nube, lo que es adecuado para aplicaciones con requisitos de privacidad.
- Subtitulado automático de contenido en inglés: la salida de puntuaciones de cross-attention de las cabezas de alineación permite generar marcas de tiempo por token para sincronizar subtítulos.
- Dictado por voz en editores de texto: la baja huella (0,1 GB) y el formato float16 permiten integrarlo como componente de dictado en aplicaciones nativas de Apple con latencia reducida.
- Búsqueda y indexación de audio: transcripción por lotes de archivos de audio en inglés para hacerlos buscables en sistemas de gestión documental.
- Asistentes de accesibilidad: conversión de voz a texto en tiempo real para personas con dificultades auditivas en entornos presenciales, ejecutándose en el propio dispositivo.
- Preprocesado de pipelines de datos: generación de transcripciones en inglés como paso previo a tareas de análisis de texto, resumen o clasificación, aprovechando la ejecución local para reducir costes de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y los pesos están en float16, por lo que la huella de memoria es reducida.
- GPU recomendadas: hardware Apple compatible con el formato Core AI (el repositorio no especifica modelos concretos de chip).
- Cabe en GPU de consumo: el modelo está orientado a hardware Apple en dispositivo; no se detalla compatibilidad con GPU de consumo convencionales.
- Opciones de despliegue: formato Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-base.en-CoreAI | no disponible (base.en original ~74 M) | 30 s de audio | en | MIT | Core AI |
| openai/whisper-base.en | ~74 M | 30 s de audio | en | MIT | safetensors / PyTorch |
| openai/whisper-base | ~74 M | 30 s de audio | multilingüe | MIT | safetensors / PyTorch |

La comparativa se limita a las variantes de Whisper base, ya que no se dispone de datos de rendimiento de esta conversión frente a otras alternativas.

## Limitaciones y advertencias

- Solo reconoce inglés; no soporta otros idiomas.
- Ventana de audio fija de 30 segundos por inferencia, lo que requiere segmentar audios más largos.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario técnico, inherente al tamaño base del modelo.
- Puede generar alucinaciones en pasajes de silencio o audio ininteligible, comportamiento conocido en modelos Whisper.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI incluido en `LICENSE`.
- El repositorio no está afiliado ni respaldado por Apple ni por OpenAI; el soporte depende del autor de la conversión.
- No se han publicado benchmarks específicos de esta conversión, por lo que el rendimiento debe validarse en el caso de uso concreto.
- Depende del formato Core AI y del hardware Apple compatible; no es portable directamente a otros runtimes sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-base.en-CoreAI
- Modelo base original: https://huggingface.co/openai/whisper-base.en
- Paper de Whisper: https://arxiv.org/abs/2212.04356
