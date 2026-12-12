# BuilderHelm/Cohere-Transcribe-2-CoreML

## Resumen

Cohere Transcribe 2 CoreML es una conversión a formato Core ML del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 de Cohere Labs (2.150 millones de parámetros), realizada por BuilderHelm AI para su ejecución totalmente offline sobre Apple Silicon. El paquete ofrece dos builds: una versión INT8 por defecto, pensada para aprovechar el Neural Engine de Apple, y una versión FP16 de referencia para investigación y verificación de paridad numérica.

El modelo resuelve el problema de la transcripción multilingüe en local, sin enviar audio a servicios en la nube, sobre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino). La conversión INT8 reduce el peso del encoder de 4,25 GB a 2,28 GB, lo que permite que el encoder de 48 capas (1,98 GB) quede por debajo del límite aproximado de 2 GB por modelo del Neural Engine y se ejecute unas 3,5 veces más rápido bajo `CPU_AND_NE`, manteniendo una precisión prácticamente idéntica a FP16 en FLEURS (4,09 % frente a 4,13 %).

Es relevante ahora porque demuestra que un modelo ASR de más de 2.000 millones de parámetros puede ejecutarse en un Mac con macOS 15 o superior sin conexión, con latencia reducida y sin coste por inferencia, lo que abre la puerta a aplicaciones de dictado, subtitulado y transcripción de reuniones completamente privadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (encoder de 48 capas, decoder autorregresivo de 8 capas), convertida a Core ML |
| Parámetros totales | 2.150 millones (modelo base Cohere Transcribe 2.0) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 35 segundos (`WINDOW_FRAMES = 3501`, 128 bins mel); caché KV de 512 posiciones en el decoder, equivalente al límite de generación de 512 tokens de Cohere |
| Tipos de cuantización | INT8 simétrico por canal en el encoder (cómputo FP16) + decoder FP16; build FP16 sin cuantizar como referencia |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mlpackage` de Core ML (encoder INT8 o FP16 + decoder FP16), más `tokenizer.json`, `config.json`, `processor_config.json`, `generation_config.json` y `chat_template.jinja` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder-decoder para reconocimiento del habla: un encoder de 48 capas que procesa ventanas fijas de 35 segundos con 128 bins mel y un decoder autorregresivo de 8 capas que genera un token por paso, con una caché KV de 512 posiciones gestionada por el host. La conversión a Core ML introduce varias adaptaciones técnicas para funcionar en el Neural Engine: `ScaledRMSNorm` implementado como `x * x` más suma de cuadrados (sin operaciones `pow` ni `reduce_mean`), `ScaledFeedForward` con reescalado 1/32 del SwiGLU para evitar desbordamientos FP16 en capas profundas, y cuantización INT8 simétrica por canal en los pesos del encoder.

No se realizó reentrenamiento ni ajuste fino: el vocabulario, las plantillas de prompt y la configuración del procesador de audio (frontend a 16 kHz) son idénticos al checkpoint original de Cohere Labs. La evaluación de precisión se hizo sobre un subconjunto estratificado de 280 clips (20 por idioma, 0,89 horas) del split de test de `google/fleurs`, en modo `verbatim`, con idioma especificado y decodificación greedy, aplicando normalización NFKC, casefolding y eliminación de puntuación. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Transcripción de voz a texto multilingüe en 14 idiomas, con detección del idioma especificado por el usuario.
- Reconocimiento sobre ventanas de audio de hasta 35 segundos por pasada, con enmascaramiento explícito de longitud (`feature_length`).
- Ejecución totalmente offline en el dispositivo, sin llamadas a red ni servicios externos.
- Modo `verbatim` de transcripción literal, con plantillas de prompt configurables mediante `chat_template.jinja`.
- Cuantización INT8 del encoder con precisión equivalente a FP16 en el benchmark FLEURS.
- Aprovechamiento del Apple Neural Engine mediante el compute unit `CPU_AND_NE`.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la transcripción.

## Casos de uso

- Dictado por voz en aplicaciones de macOS: el modelo transcribe audio de hasta 35 segundos por pasada en local, lo que permite integrarlo en editores de texto o apps de notas sin enviar datos a la nube y con latencia baja gracias al Neural Engine.
- Subtitulado automático de vídeo y pódcast: la ventana fija de 35 segundos encaja con la segmentación habitual de subtítulos, y el soporte de 14 idiomas permite generar pistas en varios idiomas desde una misma herramienta.
- Transcripción de reuniones con privacidad: al ejecutarse offline en Apple Silicon, el audio confidencial de reuniones internas no sale del dispositivo, lo que facilita el cumplimiento de políticas de datos.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva, con despliegue en un Mac sin dependencia de conectividad.
- Investigación en ASR multilingüe: el build FP16 de referencia y los scripts de evaluación sobre FLEURS permiten reproducir métricas y comparar variantes de cuantización.
- Herramientas de transcripción para periodistas y trabajo de campo: grabaciones en zonas sin cobertura se pueden transcribir posteriormente en un portátil Apple Silicon sin conexión.
- Prototipado de pipelines de voz en local: integración con frameworks de audio de Apple mediante Core ML, usando el decoder FP16 compartido y la caché KV de 512 posiciones para generación controlada.

## Benchmarks y rendimiento

Evaluación sobre FLEURS (subconjunto estratificado de 280 clips, 20 por idioma, 0,89 horas, Apple M5 con `CPU_AND_NE`, modo `verbatim`, decodificación greedy):

| Idioma | Config | Métrica | Clips | Audio (h) | INT8 BuilderHelm | CER |
|---|---|---|---:|---:|---:|---:|
| Italiano | `it_it` | WER | 20 | 0,08 | 0,63 % | 0,12 % |
| Vietnamita | `vi_vn` | WER | 20 | 0,07 | 0,94 % | 0,78 % |
| Portugués | `pt_br` | WER | 20 | 0,07 | 2,00 % | 0,92 % |
| Japonés | `ja_jp` | CER | 20 | 0,07 | 2,19 % | 2,19 % |
| Español | `es_419` | WER | 20 | 0,07 | 2,21 % | 0,71 % |
| Francés | `fr_fr` | WER | 20 | 0,05 | 2,42 % | 1,11 % |
| Polaco | `pl_pl` | WER | 20 | 0,06 | 3,66 % | 0,84 % |
| Neerlandés | `nl_nl` | WER | 20 | no disponible | no disponible | no disponible |

Comparativa global indicada en la model card: precisión media INT8 del 4,09 % frente al 4,13 % de FP16 en los 14 idiomas. Rendimiento: el build INT8 es 3,5 veces más rápido bajo `CPU_AND_NE` que el FP16, y reduce el payload un 46,3 % (2,28 GB frente a 4,25 GB). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Macs con Apple Silicon y macOS 15 o superior; validado en un M5 físico con `CPU_AND_NE` y `ALL`.
- Almacenamiento: 2,28 GB para el build INT8 y 4,25 GB para el FP16, más el espacio adicional de la caché compilada de Core ML.
- Memoria: el encoder INT8 (1,98 GB) queda por debajo del límite aproximado de 2 GB por modelo del Neural Engine; el encoder FP16 (3,95 GB) y el decoder FP16 (302,8 MB) requieren más memoria.
- GPU: no aplica CUDA; la inferencia usa CPU, GPU integrada o Neural Engine mediante Core ML.
- Despliegue: Core ML en macOS; descarga vía `hf download` con inclusión selectiva de archivos; los paquetes se compilan localmente y no se distribuye un modelo compilado específico por dispositivo.
- Latencia y throughput: no se han publicado cifras absolutas de latencia o throughput; solo la mejora relativa de 3,5× del build INT8 frente a FP16 bajo `CPU_AND_NE`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Cohere Transcribe 2 CoreML (este) | 2,15 B | 35 s de audio, 512 tokens de generación | 14 | Apache 2.0 | Core ML, Apple Silicon |
| Cohere Transcribe 2.0 (base) | 2,15 B | no disponible | 14 | Apache 2.0 | Pesos originales de Cohere Labs |
| Whisper large-v3 (referencia ASR) | no disponible en la información proporcionada | no disponible | multilingüe | no disponible en la información proporcionada | no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Ventana de audio fija de 35 segundos por pasada; audios más largos requieren segmentación externa.
- Límite de generación de 512 tokens en el decoder, que puede truncar transcripciones de segmentos densos.
- Solo se ha validado en un Mac M5 físico; el rendimiento en otros chips Apple Silicon (M1, M2, M3, M4) no está documentado.
- Requiere macOS 15 o superior y compilación local de los paquetes Core ML; no se distribuyen modelos compilados por dispositivo.
- El build FP16 puede superar el límite de memoria del Neural Engine y degradar el rendimiento o requerir cómputo en CPU/GPU.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados o solapamiento de hablantes; no se documentan sesgos específicos.
- El idioma debe especificarse en la inferencia; no se documenta detección automática de idioma.
- La evaluación se limita a 280 clips de FLEURS (0,89 horas); las métricas pueden no generalizar a dominios reales.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Cohere Transcribe 2.0 y de los datos FLEURS utilizados en la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Cohere-Transcribe-2-CoreML
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio GitHub: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice (homepage): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
- Dataset de evaluación: https://huggingface.co/datasets/google/fleurs
