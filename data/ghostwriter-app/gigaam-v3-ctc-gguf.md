# ghostwriter-app/gigaam-v3-ctc-gguf

## Resumen

GigaAM-v3-ctc-gguf es una conversión al formato GGUF del modelo GigaAM-v3 en su variante CTC, un sistema de reconocimiento automático del habla (ASR) especializado en ruso desarrollado por ai-sage (SberDevices). El modelo original es un encoder Conformer de 16 capas con una cabeza CTC basada en Conv1d de 1×1, con 220,7 millones de parámetros, entrenado con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso. Esta conversión, publicada por ghostwriter-app, permite ejecutar el modelo de forma local y eficiente mediante la librería transcribe.cpp, sin depender de frameworks de deep learning pesados.

La relevancia de esta ficha radica en que ofrece una alternativa ligera (desde 182 MB en cuantización Q4_K_M) para transcripción offline de ruso, con una tasa de error de palabra (WER) del 8,42 % en el conjunto FLEURS ru, sin necesidad de GPU dedicada. El modelo está pensado para escenarios donde la privacidad, el coste o la latencia importan, y donde el audio es exclusivamente en ruso.

La conversión mantiene la licencia MIT del modelo base y proporciona cuantizaciones desde F32 hasta Q4_K_M, con métricas de rendimiento en CPU (Apple M4 Max y Ryzen 4750U) y aceleración Metal y Vulkan. No soporta streaming, traducción ni detección de idioma, y su salida es texto en minúsculas sin puntuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (16 capas) con cabeza CTC Conv1d 1×1 |
| Parametros totales | 220.718.498 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repo | 2,2 GB |
| Libreria | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Frecuencia de muestreo | 16 kHz mono WAV |
| Vocabulario de salida | 33 caracteres, minusculas, sin puntuacion |
| Timestamps | token |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | no |

## Arquitectura y entrenamiento

El modelo base GigaAM-v3 es un encoder Conformer de 16 capas entrenado con el objetivo HuBERT-CTC sobre 700.000 horas de audio en ruso. La variante CTC aquí convertida añade una cabeza CTC (Connectionist Temporal Classification) implementada como una convolución 1D de 1×1, que produce directamente la secuencia de caracteres sin necesidad de un modelo de lenguaje externo ni de decodificación beam search. La decodificación es greedy (argmax por frame), lo que simplifica la inferencia y reduce la latencia.

El entrenamiento del modelo original incorpora datasets internos nuevos: conversaciones de call center, habla con música de fondo, habla natural y habla con características atípicas. Según la model card upstream, esto mejora el rendimiento un 30 % de media en esos dominios manteniendo la calidad en benchmarks públicos. No se especifica en la información disponible el número exacto de tokens de audio ni la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La conversión a GGUF se realizó desde el commit upstream 15ef3b5 (fijado el 2026-05-12) y se validó contra el paquete de referencia del autor en transcribe.cpp commit 0fff13f8 el 2026-10-15.

## Capacidades

- Transcripción de voz a texto en ruso, offline, con decodificación CTC greedy.
- Salida en minúsculas, sin puntuación ni normalización de texto (la variante e2e del modelo base sí la incluye, pero esta conversión no).
- Generación de timestamps a nivel de token.
- Ejecución en CPU sin GPU, con aceleración opcional Metal (Apple) y Vulkan (AMD/Intel).
- No soporta streaming: requiere audio completo o segmentos previamente delimitados.
- No soporta traducción ni detección de idioma.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidad multilingüe limitada exclusivamente al ruso.
- No dispone de modo thinking ni capacidades de visión o audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y entrevistas en ruso: el modelo procesa audio de 16 kHz mono y genera texto con timestamps por token, adecuado para actas y búsqueda posterior. Su tamaño reducido (182 MB en Q4_K_M) permite ejecutarlo en portátiles sin GPU.
- Subtitulado offline de vídeos en ruso: integrado en un pipeline con ffmpeg para extraer audio y transcribe-cli para generar la transcripción, sin enviar datos a la nube, lo que preserva la privacidad.
- Análisis de llamadas de call center: el modelo base fue entrenado específicamente con conversaciones de call center, por lo que esta variante mantiene esa ventaja (WER del 10,3 % en el conjunto Callcenter según la model card upstream). Se usaría para transcribir grabaciones y alimentar sistemas de QA o análisis de sentimiento.
- Archivado y búsqueda de contenido audiovisual en ruso: transcripción masiva de archivos de audio para indexación y búsqueda full-text, aprovechando el bajo coste de CPU y la licencia MIT.
- Aplicaciones de accesibilidad para hablantes de ruso: dictado y transcripción en tiempo casi real (no streaming, pero con latencia baja en Metal: RTF 478,38 en M4 Max) para personas con discapacidad auditiva o para generar subtítulos en directo.
- Investigación en ASR para ruso: como baseline ligero y reproducible para experimentos, gracias a su licencia MIT, su formato GGUF y su integración con transcribe.cpp, que facilita la comparación con otros modelos.
- Procesamiento en dispositivos edge: el modelo cabe en 182 MB y se ejecuta en CPU con un RTF de 19,62 en Ryzen 4750U (CPU) y 37,49 con Vulkan, lo que permite desplegarlo en mini-PCs o dispositivos embebidos para transcripción local.

## Benchmarks y rendimiento

La model card proporciona el WER en el conjunto FLEURS ru (775 utterances) para cada cuantización, con decodificación greedy y sin LM externo:

| Cuantizacion | Tamano | WER FLEURS ru (%) |
|---|---:|---:|
| F32 | 883 MB | 8,42 |
| F16 | 449 MB | 8,42 |
| Q8_0 | 272 MB | 8,42 |
| Q6_K | 226 MB | 8,38 |
| Q5_K_M | 205 MB | 8,29 |
| Q4_K_M | 182 MB | 8,42 |

El paquete de referencia del autor (upstream `gigaam`) midió 9,81 % en el mismo manifiesto; la diferencia de 1,4 pp se debe a que upstream rechaza 5 utterances largas (>25 s) con el error "Too long wav file", contabilizadas como errores de deleción al 100 %. En el subconjunto de 770 utterances que ambos decodifican, transcribe.cpp coincide exactamente con upstream. ai-sage no publica un WER de FLEURS ru; este dato se ha medido en esta conversión.

Rendimiento (RTF, menor es mejor):

| Plataforma | CPU | Metal | Vulkan |
|---|---:|---:|---:|
| Apple M4 Max | 29,54 | 478,38 | no disponible |
| Ryzen 4750U | 19,62 | no disponible | 37,49 |

La model card upstream también reporta WER por dominio para el modelo base GigaAM-v3 (no específicamente para esta conversión GGUF):

| Conjunto | V3_CTC | V3_RNNT | T-One + LM | Whisper |
|---|---:|---:|---:|---:|
| Open Datasets | 3,0 | 2,6 | 5,7 | 12,0 |
| Golos Farfield | 4,5 | 3,9 | 12,2 | 16,7 |
| Natural Speech | 7,8 | 6,9 | 14,5 | 13,6 |
| Disordered Speech | 20,6 | 19,2 | 51,0 | 59,3 |
| Callcenter | 10,3 | 9,5 | 13,5 | 23,9 |
| **Media** | **9,2** | **8,4** | **19,4** | **25,1** |

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; en GPU, el modelo cabe holgadamente en cualquier GPU con más de 1 GB de VRAM (F32: 883 MB; Q4_K_M: 182 MB).
- GPU recomendadas: cualquier GPU compatible con Metal (Apple Silicon) o Vulkan (AMD/Intel/NVIDIA). No se requieren A100 ni H100; el modelo está diseñado para hardware consumer.
- Cabe en GPU consumer: sí, en cualquier GPU integrada o dedicada con soporte Metal o Vulkan, e incluso en CPU pura.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 19,62 (CPU Ryzen 4750U), 37,49 (Vulkan Ryzen 4750U), 29,54 (CPU M4 Max), 478,38 (Metal M4 Max). Un RTF mayor indica mayor velocidad de procesamiento respecto al tiempo real.
- Requisito de entrada: audio WAV mono a 16 kHz; conversión previa con ffmpeg si es necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | WER ruso (FLEURS ru) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| GigaAM-v3-ctc-gguf (esta ficha) | 220,7 M | no disponible | 8,42 % (medido aquí) | MIT | GGUF, transcribe.cpp |
| GigaAM-v3-ctc (upstream) | 220-240 M | no disponible | no publicado (9,81 % en manifiesto propio con rechazo de audios largos) | MIT | PyTorch, paquete `gigaam` |
| Whisper (large-v3) | 1.550 M | 30 s por ventana | 25,1 % (media en dominios de la tabla upstream) | MIT | Múltiples formatos (incl. GGUF vía whisper.cpp) |
| T-One + LM | no disponible | no disponible | 19,4 % (media en dominios de la tabla upstream) | no disponible | no disponible |

La comparación directa con Whisper no es del todo equivalente: Whisper es multilingüe y aquí se compara solo en ruso; GigaAM-v3 está especializado en ruso y obtiene mejor WER en todos los dominios reportados por upstream. T-One + LM también se incluye en la tabla upstream como referencia.

## Limitaciones y advertencias

- Solo ruso: no soporta otros idiomas ni detección de idioma; usar con audio en otro idioma produce resultados incorrectos.
- Salida sin puntuación ni mayúsculas: el texto generado es en minúsculas y sin normalización; para texto legible se requiere post-procesado externo.
- Sin streaming: el modelo requiere el audio completo o segmentos delimitados; no apto para transcripción en tiempo real continua sin segmentación manual.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible en segmentos con ruido o silencio; no se han publicado estudios específicos de sesgos para esta conversión.
- Sesgos: al estar entrenado con datos internos de SberDevices, puede presentar sesgos hacia determinados acentos o dominios; la model card upstream no detalla la composición del dataset.
- Audios largos: upstream rechaza utterances de más de 25 s con el error "Too long wav file"; en esta conversión se recomienda segmentar previamente para evitar deleciones.
- Licencia MIT: permite uso comercial, pero se debe conservar el texto de la licencia y el NOTICE incluidos en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.
- Fecha de creación futura (2026-12-07) en los metadatos: verificar la vigencia de los enlaces y la integridad de los archivos antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/gigaam-v3-ctc-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v3
- Commit upstream del modelo base: https://huggingface.co/ai-sage/GigaAM-v3/commit/15ef3b5
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0fff13f8
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/gigaam-v3-ctc.md
- Paper (arXiv:2506.01192): https://arxiv.org/abs/2506.01192
- Descarga F32: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-Q8_0.gguf
- Descarga Q6_K: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-Q6_K.gguf
- Descarga Q5_K_M: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-Q5_K_M.gguf
- Descarga Q4_K_M: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/resolve/main/gigaam-v3-ctc-Q4_K_M.gguf
- Licencia: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/gigaam-v3-ctc-gguf/blob/main/NOTICE
