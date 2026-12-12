# anusoft/funasr-nano-2512-zh-en-ja-4bit-mlx

## Resumen

Fun-ASR-Nano-2512 en versión MLX de 4 bits es una conversión cuantizada del modelo de reconocimiento automático del habla Fun-ASR-Nano-2512, desarrollado originalmente por FunAudioLLM (equipo de Alibaba). Esta variante, publicada por el usuario anusoft, reduce el peso de los pesos de 1,6 GB en bf16 a 781 MB mediante cuantización de 4 bits con tamaño de grupo 64, manteniendo la licencia Apache-2.0 del modelo original. El modelo resuelve la transcripción de audio a texto en chino, inglés y japonés, además de dialectos chinos.

La relevancia de esta conversión radica en que permite ejecutar un sistema ASR de calidad competitiva en hardware Apple Silicon con un consumo de memoria de tan solo 1,3 GB en pico, lo que lo hace viable en equipos de consumo como un MacBook con chip M1 o superior. El modelo base cuenta con 829.791.840 parámetros totales y se distribuye en formato safetensors para la librería MLX, lo que facilita su integración en el ecosistema de Apple mediante `mlx-audio`.

La conversión parte de la versión bf16 en MLX publicada por mlx-community y se centra exclusivamente en el cambio de precisión de los pesos, sin modificaciones arquitectónicas. El repositorio incluye la carpeta `Qwen3-0.6B/` con los ficheros de tokenizador necesarios para su funcionamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fun-ASR-Nano (modelo ASR basado en transformer, detalles internos no disponibles) |
| Parametros totales | 829.791.840 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (esta versión); bf16 disponible en el modelo base |
| Idiomas soportados | chino (zh), inglés (en), japonés (ja), dialectos chinos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Fun-ASR-Nano-2512 en la documentación proporcionada. Se trata de un modelo de reconocimiento automático del habla (ASR) del linaje FunAudioLLM, orientado a transcripción multilingüe. La versión aquí descrita es una conversión MLX de 4 bits con tamaño de grupo 64, generada a partir de la conversión bf16 de mlx-community mediante la herramienta `mlx_audio.convert` con el dominio `stt` y cuantización de 4 bits. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica principal de esta variante es la reducción de precisión a 4 bits manteniendo una degradación mínima en las métricas de error, como se detalla en la sección de benchmarks. El modelo incluye los ficheros de tokenizador de Qwen3-0.6B empaquetados en el repositorio.

## Capacidades

- Transcripción de voz a texto en chino, inglés y japonés.
- Soporte de dialectos chinos, según se indica en la model card.
- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Ejecución en Apple Silicon mediante MLX y la librería `mlx-audio` (cargador `fun_asr_nano`).
- Selección de idioma en la inferencia mediante el parámetro `language` (por ejemplo, `zh` o `en`).
- No soporta tailandés; para ese idioma se debe usar otro modelo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- Compatibilidad con `mlx-audio-swift` no verificada para esta build de 4 bits.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede procesar audio de reuniones en chino, inglés o japonés directamente en un Mac con Apple Silicon, con un consumo pico de 1,3 GB y sin enviar datos a servicios en la nube, lo que resulta adecuado por privacidad y por el bajo requisito de memoria.
- Subtitulado automático de vídeo: gracias a su velocidad de 55-75x tiempo real en un M1 Max, se pueden generar subtítulos para contenido audiovisual multilingüe en lotes, reduciendo el tiempo de procesado frente a la versión bf16 (42-54x).
- Dictado y notas de voz: integración en aplicaciones de productividad para convertir notas de voz en texto en dispositivos Apple, con un tamaño de solo 781 MB que permite empaquetarlo en apps de escritorio.
- Atención al cliente con transcripción de llamadas: procesamiento de grabaciones de llamadas en chino e inglés para su análisis posterior, aprovechando el soporte de ambos idiomas y los dialectos chinos.
- Investigación en ASR multilingüe: evaluación y experimentación con modelos cuantizados en 4 bits sobre hardware de consumo, comparando el impacto de la cuantización en CER/WER frente a bf16.
- Archivado y búsqueda de contenido audio: transcripción masiva de archivos de audio para indexación y búsqueda textual, beneficiándose de la velocidad de inferencia y del bajo uso de memoria para procesar colas largas en un solo equipo.
- Prototipado rápido en macOS: uso de `mlx-audio` para validar pipelines de transcripción en fase de desarrollo sin necesidad de GPUs dedicadas, gracias a la instalación sencilla vía pip y a la API de carga del modelo.

## Benchmarks y rendimiento

Resultados medidos sobre 100 clips de test muestreados aleatoriamente por conjunto (semilla fija), en Apple M1 Max con mlx-audio 0.6.10 / mlx 0.32.5. Chino en CER (character error rate) y inglés en WER (word error rate), en porcentaje, menor es mejor. Muestras pequeñas, solo indicativas.

| Modelo | Tamano | FLEURS zh CER | Common Voice zh-CN CER | FLEURS en WER | Memoria pico |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B 4-bit | 680 MB | 6,96 | 19,95 | 5,85 | 1,8 GB |
| Fun-ASR-Nano bf16 | 1,6 GB | 6,01 | 13,99 | 5,67 | 2,2 GB |
| Fun-ASR-Nano 4-bit (este) | 781 MB | 6,29 | 15,09 | 6,07 | 1,3 GB |
| Cohere Transcribe 2 Nano 4-bit | 348 MB | 8,78 | 20,53 | 4,92 | 0,5 GB |
| SenseVoiceSmall | 893 MB | 8,33 | 18,26 | 9,93 | 1,5 GB |

Velocidad medida en el mismo equipo: aproximadamente 55-75x tiempo real para esta versión de 4 bits, frente a 42-54x para bf16.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1,3 GB en pico para esta versión de 4 bits (2,2 GB para bf16).
- Hardware objetivo: Apple Silicon (M1 Max usado en las mediciones); no se han medido resultados en iPhone.
- Cabe en GPUs de consumo y en equipos Apple con memoria unificada; el modelo base bf16 requiere 1,6 GB en disco y 2,2 GB en pico.
- Despliegue mediante `mlx-audio` (cargador `fun_asr_nano`); instalación con `pip install mlx-audio`.
- Compatibilidad con `mlx-audio-swift` no verificada para esta build de 4 bits.
- Throughput: aproximadamente 55-75x tiempo real en Apple M1 Max.
- No se dispone de datos de latencia para otras plataformas ni para GPUs NVIDIA en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Memoria pico | FLEURS zh CER | FLEURS en WER |
|---|---|---|---|---|---|---|
| Fun-ASR-Nano 4-bit (este) | 829,8 M / 781 MB | zh, en, ja | Apache-2.0 | 1,3 GB | 6,29 | 6,07 |
| Fun-ASR-Nano bf16 | 829,8 M / 1,6 GB | zh, en, ja | Apache-2.0 | 2,2 GB | 6,01 | 5,67 |
| Qwen3-ASR-0.6B 4-bit | 0,6 B / 680 MB | no disponible | no disponible | 1,8 GB | 6,96 | 5,85 |
| Cohere Transcribe 2 Nano 4-bit | no disponible / 348 MB | no disponible | no disponible | 0,5 GB | 8,78 | 4,92 |
| SenseVoiceSmall | no disponible / 893 MB | no disponible | no disponible | 1,5 GB | 8,33 | 9,93 |

## Limitaciones y advertencias

- Los benchmarks se basan en 100 clips por conjunto, por lo que son solo indicativos y no concluyentes.
- Se desconoce si el modelo original incluyó Common Voice o FLEURS en su entrenamiento, lo que puede sesgar la comparación.
- No soporta tailandés; para ese idioma es necesario otro modelo.
- La cuantización a 4 bits introduce una degradación medible frente a bf16 (por ejemplo, CER en Common Voice zh-CN sube de 13,99 a 15,09).
- No se han medido resultados en iPhone ni en otras plataformas distintas de Apple M1 Max.
- La compatibilidad con `mlx-audio-swift` no ha sido probada para esta build.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni limitaciones de contexto del modelo base en la documentación proporcionada.
- Licencia Apache-2.0, que permite uso comercial, pero se recomienda revisar los términos del modelo base FunAudioLLM/Fun-ASR-Nano-2512 por si hubiera condiciones adicionales.
- Al ser una conversión de pesos, cualquier problema de calidad del modelo original se hereda en esta versión.

## Enlaces

- Repositorio Hugging Face de esta versión: https://huggingface.co/anusoft/funasr-nano-2512-zh-en-ja-4bit-mlx
- Modelo base original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Conversión bf16 en MLX: https://huggingface.co/mlx-community/Fun-ASR-Nano-2512
- Librería mlx-audio: https://github.com/Blaizzy/mlx-audio (referenciada como `mlx-audio` en la model card)
