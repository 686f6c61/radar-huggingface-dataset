# ConwayResearch/Underdog-Bark-3.0-Pro

## Resumen

Underdog Bark 3.0 Pro es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por ConwayResearch (bajo la marca Loyal AI), obtenido mediante fine-tuning del modelo NVIDIA Parakeet TDT 0.6B v3. Con 627 millones de parámetros y un peso en bf16 de aproximadamente 1,25 GB, el modelo se presenta como el más preciso entre los modelos abiertos de ASR en los siete conjuntos en inglés del Open ASR Leaderboard, con un error de palabra medio del 4,29 % (4,286 % con tres decimales según la métrica oficial del leaderboard).

Su relevancia actual radica en que supera en precisión a modelos abiertos mucho más grandes (Qwen3-ASR-1.7B, Canary-Qwen 2.5B, Whisper large-v3) y también a varias API comerciales de transcripción, con una fracción del tamaño de descarga. Además, se carga como un modelo estándar de `transformers` sin código personalizado y dispone de un runtime nativo en Swift con Core ML para Apple Silicon, lo que permite inferencia local en Mac, iPhone y iPad sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer), familia `parakeet_tdt` |
| Parametros totales | 627.057.286 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors (raíz del repo), Core ML (`coreml/`), MLX (consumo de `model.safetensors` en Apple silicon) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `nvidia/parakeet-tdt-0.6b-v3`, un transductor TDT (Token-and-Duration Transducer), una variante de arquitectura transducer para ASR que predice conjuntamente tokens y su duración, lo que permite emitir varios tokens por paso de decodificación y mejora la eficiencia frente a CTC o attention encoder-decoder clásicos. El pipeline declarado en el Hub es `automatic-speech-recognition` y la librería es `transformers`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La model card sí indica que el modelo está afinado para transcribir habla disfluente de forma literal: escribe lo que se dijo, incluyendo muletillas como "um" y "uh", reinicios y repeticiones, sin limpiar el texto. El repo ocupa 2,5 GB e incluye pesos safetensors en bf16, un paquete Core ML y un runtime Swift.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en inglés, con salida literal del habla disfluente.
- Métrica declarada de evaluación: WER (word error rate) sobre el Open ASR Leaderboard.
- Carga directa como modelo estándar de `transformers`, sin código personalizado.
- Runtime nativo en Swift con Core ML para Apple Silicon (GPU y ANE), con preprocesado y decodificación en CPU.
- Ejecución en iPhone y iPad mediante el runtime Core ML (sección iOS de la model card).
- Integración con MLX en Apple silicon, manteniendo los pesos en bf16 y leyendo el vocabulario de `mlx/config.json`.
- Inferencia local con privacidad: el audio no sale del dispositivo en el runtime de Loyal.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y llamadas: con un WER del 7,16 % en AMI, el modelo es adecuado para generar actas y búsquedas sobre grabaciones de reuniones, donde los modelos abiertos suelen degradarse notablemente.
- Actas parlamentarias y discurso público: obtiene el mejor WER entre modelos abiertos en VoxPopuli (1,70 %), lo que lo hace idóneo para transcripción de sesiones parlamentarias y archivos de discurso formal.
- Transcripción de earnings calls y audio financiero: con 5,65 % en Earnings-22, el mejor de los modelos abiertos, encaja en pipelines de análisis de llamadas de resultados y compliance.
- Subtitulado y transcripción de podcasts o contenido divulgativo: con 7,46 % en GigaSpeech y 3,54 % en SPGISpeech, es utilizable para generar subtítulos y transcripciones indexables de audio de dominio general.
- Aplicaciones locales en Apple silicon: el runtime Swift con Core ML permite integrar transcripción en apps de Mac, iPhone y iPad sin enviar audio a la nube, útil para notas de voz, diarios o apps de accesibilidad.
- Análisis de entrevistas y conversación no guionizada: su WER del 2,95 % en DisfluencySpeech, con muletillas contadas, lo hace adecuado para investigación cualitativa que necesita transcripción verbatim.
- Dictado y entrada de voz en herramientas de productividad: el tamaño de 1,25 GB en bf16 y la ejecución en ANE/GPU lo hacen viable como motor de dictado en dispositivo.

## Benchmarks y rendimiento

WER (%) en los siete conjuntos en inglés del Open ASR Leaderboard (menor es mejor). Las filas de Bark usan el código de puntuación del leaderboard pero aún no están publicadas en él; las filas marcadas con † son las publicadas por el leaderboard a fecha de 9 de octubre de 2026.

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Bark 3.0 Pro | 1.254 MB | 1,38 | 3,11 | 7,16 | 5,65 | 7,46 | 3,54 | 1,70 | 4,29 |
| Bark 3.0 Plus | 180 MB | 1,71 | 3,82 | 7,76 | 6,70 | 7,77 | 3,64 | 1,92 | 4,76 |
| Bark 3.0 | 163 MB | 1,89 | 4,08 | 7,82 | 7,05 | 7,95 | 3,72 | 2,05 | 4,94 |
| Phonon-2† | 164 MB | 1,73 | 3,92 | 9,32 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Hojo-ASR-V1† | 11.957 MB | 1,30 | 3,24 | 7,54 | 6,97 | 6,14 | 1,74 | 3,11 | 4,29 |
| Qwen3-ASR-1.7B† | 4.699 MB | 1,26 | 2,94 | 8,31 | 5,84 | 7,22 | 2,57 | 2,85 | 4,43 |
| higgs-audio-v3-stt† | 5.351 MB | 1,08 | 2,61 | 7,19 | 7,04 | 7,45 | 2,07 | 3,73 | 4,45 |
| Canary-Qwen 2.5B† | 5.119 MB | 1,23 | 2,63 | 7,91 | 6,41 | 7,80 | 1,70 | 4,14 | 4,55 |
| Granite Speech 4.1 2B† | 4.832 MB | 1,03 | 2,19 | 7,06 | 6,69 | 8,18 | 3,47 | 4,18 | 4,69 |
| Cohere Transcribe† | 4.132 MB | 0,97 | 2,05 | 7,02 | 7,88 | 7,88 | 2,74 | 5,38 | 4,85 |
| Granite Speech 5.0 470M (NC)† | 946 MB | 1,45 | 2,67 | 7,31 | 8,23 | 8,37 | 1,75 | 4,67 | 4,92 |
| Parakeet TDT 0.6B v3† | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,05 | 4,94 |
| Granite Speech 5.0 470M† | 946 MB | 1,48 | 2,71 | 7,71 | 6,75 | 8,74 | 3,22 | 4,90 | 5,07 |
| Qwen3-ASR-0.6B† | 1.876 MB | 1,70 | 4,01 | 9,33 | 7,83 | 7,62 | 2,74 | 2,90 | 5,16 |
| Whisper large-v3† | 9.261 MB | 1,56 | 3,52 | 13,63 | 7,99 | 8,35 | 2,71 | 4,53 | 6,04 |
| Whisper large-v3-turbo† | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |

Con tres decimales y la media oficial del leaderboard, Bark 3.0 Pro obtiene 4,286 frente a 4,291 de Hojo-ASR-V1. La model card también compara con API de pago: OpenAI GPT-Transcribe (4,70 %), AssemblyAI Universal-3.5 Pro (4,46 %), Gladia Solaria-3 (4,70 %), Smallest.ai Pulse (4,54 %) y Meta Muse Voice Transcribe (4,93 %).

DisfluencySpeech (250 clips de conversación no guionizada, transcripción verbatim con muletillas contadas):

| Modelo | WER (%) |
|---|--:|
| Bark 3.0 Pro | 2,95 |
| Bark 3.0 | 3,15 |
| Bark 3.0 Plus | 3,21 |
| Phonon-2 | 3,39 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,25 GB en bf16 para los pesos; el consumo real depende del runtime (en transformers se añade memoria de activaciones y del encoder de audio).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM libre debería poder cargar los pesos en bf16.
- Compatibilidad con GPU de consumo: sí, por tamaño cabe en GPU de consumo (RTX 4090 y similares); la model card no publica mediciones concretas en estas tarjetas.
- Apple silicon: runtime nativo en Swift con Core ML usando GPU o ANE, probado en un M5 Max; requiere macOS 15 o posterior y Swift 6.2 o posterior.
- Opciones de despliegue: `transformers` (Windows CUDA usa los safetensors bf16 de la raíz del repo), Core ML en Mac y dispositivos iOS, MLX en Apple silicon para el runtime de Loyal. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / descarga | Idioma | Media WER (7 sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Underdog Bark 3.0 Pro | 627 M / 1.254 MB | en | 4,29 | CC BY-NC 4.0 | Hugging Face, Core ML, MLX |
| Qwen3-ASR-1.7B | no disponible / 4.699 MB | no disponible | 4,43 | no disponible | Hugging Face (leaderboard) |
| Canary-Qwen 2.5B | no disponible / 5.119 MB | no disponible | 4,55 | no disponible | Hugging Face (leaderboard) |
| Whisper large-v3 | no disponible / 9.261 MB | multilingüe | 6,04 | no disponible | Hugging Face (leaderboard) |
| Parakeet TDT 0.6B v3 | no disponible / 2.508 MB | no disponible | 4,94 | no disponible | Hugging Face (modelo base) |

Bark 3.0 Pro logra la mejor media de los modelos abiertos listados con la menor descarga del grupo (salvo los modelos más pequeños de su propia familia), a costa de estar limitado al inglés y de una licencia no comercial.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial sin permiso adicional; es un caveat crítico para producción.
- Solo inglés: no hay soporte multilingüe declarado.
- Transcripción literal: incluye muletillas y disfluencias tal cual se dijeron; si se necesita texto limpio, hay que postprocesar.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede producir errores en audio ruidoso, con acentos no representados o en dominios alejados de los datos de entrenamiento; no se documentan tasas de alucinación específicas.
- Sesgos: no se documentan análisis de sesgo por acento, género o dialecto en la información disponible.
- Los resultados de Bark 3.0 Pro en el leaderboard son autoinformados con el código de puntuación oficial, pero aún no están publicados en el leaderboard; conviene verificarlos de forma independiente.
- No se documentan requisitos de memoria, latencia ni throughput para producción.
- El soporte de cuantizaciones más allá de bf16 no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Pro
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Model overview (Loyal AI): https://loyal.ai/bark
- Loyal AI: https://loyal.ai/
- Open ASR Leaderboard: no disponible (referenciado en la model card sin URL explícita)
