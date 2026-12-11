# Hashira-Sz/Qwen3-ASR-1.7B-gguf

## Resumen

Qwen3-ASR-1.7B-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) Qwen3-ASR-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión la publica el usuario Hashira-Sz y está pensada para su uso con transcribe.cpp, un runtime de inferencia en C/C++ orientado a modelos de transcripción. El modelo resuelve el problema de la transcripción multilingüe offline: recibe audio WAV mono a 16 kHz y devuelve la transcripción en el idioma detectado, sin necesidad de conexión ni servicios en la nube.

La arquitectura es de tipo audio-LLM: un codificador de audio bidireccional que alimenta un modelo de lenguaje causal Qwen3 con inyección de tokens de audio. La variante de 1,7B amplía el codificador respecto a la de 0,6B (d_model=1024, 16 cabezas) y el LM (hidden_size=2048, intermediate_size=6144). El modelo base declara soporte para 52 idiomas y dialectos, aunque esta conversión documenta métricas para 30.

Su relevancia práctica radica en que ofrece una alternativa de transcripción multilingüe de alta calidad (WER de 1,62 % en LibriSpeech test-clean) que cabe en hardware de consumo gracias a las cuantizaciones GGUF, con licencia Apache-2.0 que permite uso comercial. El repositorio ocupa 14,9 GB e incluye varias cuantizaciones (BF16, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-LLM: codificador de audio bidireccional + LM causal Qwen3 con inyección de tokens de audio |
| Parametros totales | 2.038.078.608 (según safetensors del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 30 documentados en esta conversión (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk); el modelo base declara 52 idiomas y dialectos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de audio-LLM en la que un codificador de audio bidireccional procesa la señal de entrada y proyecta sus representaciones como tokens de audio que se inyectan en un modelo de lenguaje causal Qwen3. En la variante de 1,7B, el codificador tiene d_model=1024 con 16 cabezas de atención, y el LM tiene hidden_size=2048 e intermediate_size=6144. El modelo base se entrenó con datos de habla a gran escala, según indica la model card original, aunque esta conversión no detalla el número de tokens ni la composición exacta del dataset.

La conversión GGUF se realizó a partir del commit 7278e1e del modelo base (fijado el 2026-04-19) y se validó contra la referencia qwen_asr 0.0.6 en el commit 3f61df7 de transcribe.cpp el 2026-04-20. El modelo realiza detección automática de idioma y emite la transcripción en ese idioma; no soporta streaming ni traducción según los metadatos de la conversión. No se documentan innovaciones como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Transcripción de voz a texto multilingüe con detección automática de idioma entre 30 idiomas documentados.
- Reconocimiento de variedades dialectales como cantonés (yue) y chino mandarín (zh), con métricas CER específicas.
- Entrada de audio WAV mono a 16 kHz; requiere conversión previa de otros formatos con ffmpeg.
- Soporte de idiomas con escritura no latina (árabe, hindi, tailandés, coreano, japonés, ruso, griego, entre otros).
- Detección de idioma activada (lang_detect: true).
- Sin soporte de streaming (streaming: false).
- Sin soporte de traducción (translate: false).
- Sin marcas de tiempo en la salida (timestamps: none).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo especializado en ASR.

## Casos de uso

- Transcripción de reuniones y videoconferencias: el modelo procesa audio mono a 16 kHz y genera actas o resúmenes posteriores, adecuado para entornos donde no se puede enviar audio a la nube por privacidad.
- Subtitulado offline de contenido audiovisual: útil para creadores que necesitan transcribir vídeos en varios idiomas sin depender de servicios externos, con la limitación de que no genera marcas de tiempo.
- Atención al cliente con análisis de llamadas: permite transcribir grabaciones de soporte telefónico en múltiples idiomas para su posterior análisis de calidad o extracción de temas.
- Investigación lingüística y sociolingüística: la detección automática de idioma y el soporte de 30 idiomas facilitan corpus multilingües, con WER documentado por idioma para calibrar la calidad esperada.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en entornos locales o embebidos, gracias a que las cuantizaciones Q4_K_M (1,32 GB) caben en hardware modesto.
- Documentación clínica o legal dictada: transcripción de notas de voz en entornos con requisitos de confidencialidad, ejecutando el modelo íntegramente en local.
- Procesamiento por lotes en servidores sin GPU: el modelo puede ejecutarse en CPU con transcribe.cpp; los datos de RTF en Ryzen 4750U (2,47 en CPU) indican que es viable para volúmenes moderados.

## Benchmarks y rendimiento

Resultados de WER (%) en FLEURS con cuantización Q8_0, y CER (%) para idiomas sin espacio entre palabras, según los metadatos de la conversión:

| Idioma | Metrica | Q8_0 |
|---|---|---|
| Italiano | WER | 2,68 |
| Inglés | WER | 3,23 |
| Español | WER | 3,31 |
| Alemán | WER | 4,25 |
| Portugués | WER | 4,37 |
| Francés | WER | 4,52 |
| Japonés | CER | 5,29 |
| Indonesio | WER | 5,37 |
| Cantonés | CER | 6,13 |
| Vietnamita | WER | 6,15 |
| Ruso | WER | 6,25 |
| Tailandés | CER | 6,89 |
| Chino | CER | 7,14 |
| Neerlandés | WER | 7,43 |
| Hindi | WER | 7,84 |
| Turco | WER | 9,46 |
| Malayo | WER | 10,42 |
| Polaco | WER | 12,50 |
| Árabe | WER | 14,91 |
| Macedonio | WER | 18,22 |
| Sueco | WER | 19,68 |
| Rumano | WER | 20,46 |
| Danés | WER | 21,23 |
| Checo | WER | 22,97 |
| Filipino | WER | 24,29 |
| Finés | WER | 25,48 |
| Persa | WER | 28,29 |
| Griego | WER | 29,22 |
| Húngaro | WER | 32,84 |

Resultados en LibriSpeech test-clean (2.620 enunciados, batch size 1) por cuantización:

| Cuantizacion | WER (%) | Tamano (GB) |
|---|---|---|
| BF16 | 1,62 | 4,08 |
| F16 | 1,62 | 4,09 |
| Q8_0 | 1,62 | 2,19 |
| Q6_K | 1,65 | 1,69 |
| Q5_K_M | 1,65 | 1,52 |
| Q4_K_M | 1,81 | 1,32 |

Rendimiento en tiempo real (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 9,59 |
| Apple M4 Max | Metal | 41,08 |
| AMD Ryzen 4750U | CPU | 2,47 |
| AMD Ryzen 4750U | Vulkan | 4,08 |

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del fichero GGUF más overhead. Q4_K_M requiere unos 1,3 GB de pesos; Q8_0 unos 2,2 GB; BF16/F16 unos 4,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas. Funciona en Apple Silicon vía Metal y en GPUs AMD/Intel vía Vulkan.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) usando Q4_K_M o Q8_0.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de audio con runtime específico.
- Latencia y throughput: los RTF indican que en Ryzen 4750U con CPU el procesamiento es más rápido que tiempo real (RTF 2,47), mientras que en M4 Max con Metal el RTF de 41,08 sugiere un procesamiento muy por encima de tiempo real. La interpretación exacta depende de la definición de RTF en transcribe.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B (este) | ~2,04 B | 30 documentados (52 declarados en base) | Apache-2.0 | GGUF | WER 1,62 % en LibriSpeech test-clean |
| Qwen3-ASR-0.6B | no disponible | no disponible | Apache-2.0 | GGUF | Variante menor de la misma familia; menor calidad según la model card |
| Whisper large-v3 | no disponible | ~99 | MIT | varios | Referencia habitual en ASR multilingüe; no se dispone de comparación directa en la información |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada, por lo que la comparativa se limita a la familia Qwen3-ASR y a la referencia cualitativa de Whisper.

## Limitaciones y advertencias

- El modelo no soporta streaming: debe procesar el audio completo antes de emitir la transcripción.
- No genera marcas de tiempo, lo que limita su uso para subtitulado sincronizado.
- No soporta traducción: transcribe en el idioma detectado, no traduce a otro.
- El rendimiento varía mucho por idioma: el WER va del 2,68 % en italiano al 32,84 % en húngaro, y supera el 20 % en varios idiomas (danés, checo, filipino, finés, persa, griego, húngaro, rumano).
- Riesgo de alucinación en audio con ruido, acentos no vistos o dominios especializados; la model card no documenta mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse con datos a gran escala puede heredar sesgos de esos corpus.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y el fichero NOTICE del repositorio.
- Requiere audio WAV mono a 16 kHz; es necesario convertir otros formatos con ffmpeg.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación (2026-12-11) es posterior a la de validación documentada (2026-04-20), lo que conviene verificar antes de usarlo en producción.
- La model card cita un paper con identificador arxiv:2601.21337 que no se ha podido verificar en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Hashira-Sz/Qwen3-ASR-1.7B-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B/commit/7278e1e
- transcribe.cpp (repositorio): https://github.com/handy-computer/transcribe.cpp
- transcribe.cpp commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/3f61df7
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/qwen3-asr-1.7b.md
- Repositorio GGUF de referencia: https://huggingface.co/handy-computer/Qwen3-ASR-1.7B-gguf
- Paper citado (no verificado): arxiv:2601.21337
