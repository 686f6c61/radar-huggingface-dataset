# ghostwriter-app/parakeet-tdt_ctc-1.1b-gguf

## Resumen

parakeet-tdt_ctc-1.1b-gguf es una conversión al formato GGUF del modelo ASR `nvidia/parakeet-tdt_ctc-1.1b`, publicada por el usuario `ghostwriter-app` para su uso con `transcribe.cpp`, un runtime de inferencia en C++ orientado a reconocimiento automático del habla. El modelo original fue desarrollado conjuntamente por los equipos de NVIDIA NeMo y Suno.ai, y combina un encoder FastConformer-XL con un decodificador transducer TDT/RNNT, descartando la cabeza CTC auxiliar del checkpoint híbrido original durante la conversión.

La relevancia de esta ficha radica en que traslada un modelo de 1.070 millones de parámetros a un formato ejecutable fuera del ecosistema PyTorch/NeMo, con cuantizaciones que van desde F32 (4,28 GB) hasta Q4_K_M (825 MB), manteniendo el WER en LibriSpeech test-clean entre 1,87% y 1,91%. Esto permite desplegar transcripción de inglés con puntuación y capitalización en hardware de consumo, incluyendo aceleración por Metal y Vulkan.

El modelo está especializado en inglés, no soporta streaming ni traducción, y está pensado para transcripción offline de audio de hasta 11 horas en una sola pasada gracias al uso de atención local y tokens globales. La licencia CC-BY-4.0 se hereda del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-XL (encoder) + TDT/RNNT transducer (decoder); cabeza CTC descartada en la conversión |
| Parámetros totales | 1.070.516.870 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; soporta hasta 11 horas de audio en una sola pasada |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Librería de inferencia | transcribe.cpp |
| Modelo base | nvidia/parakeet-tdt_ctc-1.1b (commit 675e786, fijado 2026-05-10) |
| Streaming | no |
| Traducción | no |
| Detección de idioma | no |
| Timestamps | a nivel de token |
| Tamaño del repo | 10,5 GB |

## Arquitectura y entrenamiento

El modelo original es un FastConformer XXL de aproximadamente 1.100 millones de parámetros. El encoder FastConformer es una variante de Conformer con atención por bloques que reduce el coste computacional en secuencias largas. Sobre este encoder se monta un decodificador transducer TDT (Token-and-Duration Transducer), que predice tanto el token como su duración, lo que acelera la decodificación frente a un RNNT clásico. El checkpoint original es híbrido TDT-CTC, pero esta conversión GGUF elimina la cabeza CTC y conserva únicamente el camino TDT/RNNT.

El entrenamiento se realizó con atención local y tokens globales, lo que habilita la transcripción de hasta 11 horas de audio en una sola pasada. Según la model card upstream, el modelo puede transcribir 90 minutos de audio en menos de 16 segundos en una A100. La decodificación en esta conversión es greedy TDT/RNN-T sin modelo de lenguaje externo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables típicamente a ASR). La conversión fue validada numéricamente contra la referencia NeMo en el commit 42528dd de transcribe.cpp.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y capitalización automáticas.
- Procesamiento offline de audio de hasta 11 horas en una sola pasada.
- Emisión de timestamps a nivel de token.
- Decodificación greedy TDT/RNN-T sin LM externo.
- Ejecución en CPU, Metal (Apple Silicon) y Vulkan (GPU AMD/Intel) a través de transcribe.cpp.
- Entrada de audio en WAV mono a 16 kHz (se requiere conversión previa con ffmpeg para otros formatos).
- No soporta streaming.
- No soporta traducción.
- No soporta detección de idioma.
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo puede procesar grabaciones de varias horas en una sola pasada gracias a su ventana de audio de hasta 11 horas, generando texto con puntuación y capitalización listo para actas o resúmenes posteriores.
- Subtitulado offline de vídeo: los timestamps a nivel de token permiten alinear el texto con la pista de audio para generar ficheros de subtítulos, integrándose en pipelines de postproducción.
- Archivado y digitalización de audio histórico: la licencia CC-BY-4.0 y el formato GGUF permiten desplegar el modelo en servidores sin GPU dedicada usando la cuantización Q4_K_M (825 MB), abaratando el procesamiento por lotes de grandes volúmenes de grabaciones en inglés.
- Dictado y notas de voz en aplicaciones de escritorio: la ejecución vía transcribe.cpp con backend Metal en Apple Silicon (RTF 172,77 en M4 Max) o Vulkan en APUs AMD (RTF 17,04 en Ryzen 4750U) hace viable la transcripción local sin conexión.
- Análisis de llamadas de atención al cliente: el modelo transcribe conversaciones en inglés con puntuación, lo que facilita el análisis posterior de sentimiento, cumplimiento o calidad sobre el texto resultante.
- Investigación en ASR: sirve como referencia cuantizada para comparar implementaciones de decodificación TDT/RNNT fuera del ecosistema NeMo, con WER reproducible sobre LibriSpeech test-clean.
- Procesamiento por lotes en CPU: con un RTF de 24,27 en M4 Max y 9,31 en Ryzen 4750U, el modelo puede transcribir audio en servidores sin acelerador dedicado a un coste por hora competitivo.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| WER LibriSpeech test-clean (%) | 1,87 | 1,87 | 1,87 | 1,87 | 1,87 | 1,91 |
| WER FLEURS en (%) | no disponible | no disponible | 4,68 | no disponible | no disponible | no disponible |

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 24,27 |
| Apple M4 Max | Metal | 172,77 |
| AMD Ryzen 4750U | CPU | 9,31 |
| AMD Ryzen 4750U | Vulkan | 17,04 |

El WER de referencia publicado por NVIDIA sobre el mismo split es 1,82%, frente al 1,87% de esta conversión en F32. Las cifras de LibriSpeech corresponden al split completo test-clean (2.620 enunciados), batch size 1, sin timestamps. El RTF se expresa como múltiplo de tiempo real (mayor es mejor).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 825 MB (Q4_K_M), 936 MB (Q5_K_M), 1,04 GB (Q6_K), 1,27 GB (Q8_0), 2,15 GB (F16), 4,28 GB (F32).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; la model card upstream menciona una A100 para la cifra de 90 minutos en menos de 16 segundos.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de consumo con 2 GB o más de VRAM; incluso Q4_K_M y Q5_K_M caben en iGPU y APUs.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), con backends CPU, Metal y Vulkan. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 172,77 (Metal, M4 Max), 24,27 (CPU, M4 Max), 17,04 (Vulkan, Ryzen 4750U) y 9,31 (CPU, Ryzen 4750U). El modelo base transcribe 90 minutos de audio en menos de 16 segundos en A100 según NVIDIA.
- Requisito de entrada: audio WAV mono a 16 kHz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Idiomas | Licencia | Formato | WER LibriSpeech test-clean |
|---|---|---:|---|---|---|---:|
| parakeet-tdt_ctc-1.1b-gguf (esta ficha) | 1,07 B | hasta 11 h | en | CC-BY-4.0 | GGUF | 1,87% (F32) / 1,91% (Q4_K_M) |
| nvidia/parakeet-tdt_ctc-1.1b (original) | 1,1 B | hasta 11 h | en | CC-BY-4.0 | NeMo (.nemo) | 1,82% (reportado por NVIDIA) |
| Whisper large-v3 | no disponible en la información | no disponible | multilingüe | MIT (según conocimiento general, no verificado aquí) | múltiples | no disponible en la información |

La comparación con Whisper large-v3 u otros modelos ASR no puede completarse con los datos proporcionados; se indica como no disponible. La única comparación directa fiable es con el checkpoint original de NVIDIA, del que esta conversión difiere en 0,05 puntos porcentuales de WER en F32.

## Limitaciones y advertencias

- Solo inglés: no transcribe otros idiomas ni detecta el idioma de entrada.
- No es streaming: requiere el audio completo (o un segmento) antes de transcribir; no apto para dictado en tiempo real con latencia baja.
- No traduce: la salida es siempre texto en inglés.
- Riesgo de alucinación inherente a los modelos transducer en audio con ruido, silencios largos o habla solapada; no se documentan tasas específicas.
- Sesgos: no se documentan en la información disponible; al estar entrenado principalmente con datos en inglés, puede tener peor rendimiento con acentos no nativos o variedades dialectales.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es obligatorio conservar el aviso de copyright y el NOTICE del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: la conversión es reciente y no cuenta con validación comunitaria amplia.
- El WER de FLEURS solo está disponible para Q8_0 (4,68%), lo que limita la comparación entre cuantizaciones en condiciones menos limpias que LibriSpeech.
- Dependencia de transcribe.cpp: no hay soporte documentado para otros runtimes, lo que limita la portabilidad.
- La entrada debe convertirse previamente a WAV mono 16 kHz; no se aceptan directamente MP3, FLAC u otros formatos.
- El rendimiento en hardware distinto al reportado (M4 Max, Ryzen 4750U, A100) no está caracterizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/parakeet-tdt_ctc-1.1b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-tdt_ctc-1.1b
- Commit del modelo base fijado: https://huggingface.co/nvidia/parakeet-tdt_ctc-1.1b/commit/675e786
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-tdt_ctc-1.1b.md
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentación de FastConformer en NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Suno.ai: https://www.suno.ai/
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper TDT (arXiv:2304.06795): https://arxiv.org/abs/2304.06795
- Paper Conformer (arXiv:2104.02821): https://arxiv.org/abs/2104.02821
- Licencia en el repo: https://huggingface.co/handy-computer/parakeet-tdt_ctc-1.1b-gguf/blob/main/LICENSE
- NOTICE en el repo: https://huggingface.co/handy-computer/parakeet-tdt_ctc-1.1b-gguf/blob/main/NOTICE
