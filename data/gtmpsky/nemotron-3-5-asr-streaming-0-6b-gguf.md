# gtmpsky/nemotron-3.5-asr-streaming-0.6b-gguf

## Resumen
`gtmpsky/nemotron-3.5-asr-streaming-0.6b-gguf` es una conversión a GGUF del modelo de reconocimiento automático del habla `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA, publicada por el usuario `gtmpsky` para su uso con `transcribe.cpp` (fork o proyecto derivado de whisper.cpp de handy-computer). Resuelve transcripción de voz a texto multilingüe en local, con un tamaño reducido de 637,99 millones de parámetros que cabe en hardware de consumo. El modelo está específicamente diseñado para streaming: un codificador FastConformer con caché y ventana de atención partitionada (`att_context_size`) más un decodificador RNN-T acondicionado por prompt de idioma. Ahora es relevante porque permite ASR de alta calidad (WER del 7,9 % en FLEURS inglés con cuantización Q8_0, 3,05 % en LibriSpeech test-clean) en 32 localizaciones lingüísticas con un único fichero de 751 MB, y porque la conversión hereda las ventajas de `transcribe.cpp` frente a NeMo: inferencia CPU y Metal sin dependencias pesadas, y decodificación incremental en tiempo real con chunks configurables de 1120 ms.

Además, el modelo declara detección automática de idioma (etiqueta `<lang-XX>` en salida automática) y marcas de tiempo a nivel de token, lo cual amplía su aplicabilidad a pipelines donde no se conoce a priori el idioma del audio o se requiere alineación temporal. Es una quantización de terceros, no la oficial de NVIDIA, y el autor indica que ha sido validada contra la referencia NeMo en un commit concreto de `transcribe.cpp` (909e94e, 8 de junio de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con codificador cache-aware + decodificador RNN-T (transducer) acondicionado por prompt de idioma |
| Parámetros totales | 637.991.968 (~0,64 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido textual; ventana de atención de audio `att_context_size=[56, 13]` en modo offline y chunks de 1120 ms con `att_right` seleccionable entre 0, 3, 6 y 13 en streaming |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (formato GGUF) |
| Idiomas soportados | 32 localizaciones: en-US/en-GB, es-US/es-ES, fr-FR/fr-CA, it-IT, pt-BR/pt-PT, nl-NL, de-DE, tr-TR, ru-RU, ar-AR, hi-IN, ja-JP, ko-KR, vi-VN, uk-UA, pl-PL, sv-SE, cs-CZ, nb-NO, da-DK, bg-BG, fi-FI, hr-HR, sk-SK, zh-CN, hu-HU, ro-RO, et-EE (el tokenizador reconoce 40 y 8 son "adaptation-ready", requieren ajuste fino) |
| Licencia | OpenMDW-1.1, heredada del modelo base |
| Formato de pesos | GGUF (un único fichero por cuantización) |
| Librería / runtime | transcribe.cpp (requiere compilación desde fuente) |
| Tamaño del repositorio | 0,8 GB (0,8 GiB aprox. informado por el Hub) |
| Entrada de audio | WAV mono 16 kHz (convertible con `ffmpeg -ar 16000 -ac 1`) |
| Streaming | Sí, chunked con `--stream-chunk-ms 1120 --stream-att-right {0,3,6,13}` |
| Traducción | No (`translate: false`); solo transcripción al idioma hablado |
| Detección de idioma | Sí (`lang_detect: true`), emite etiqueta `<lang-XX>` en modo automático |
| Timestamps | Sí, a nivel de token |

## Arquitectura y entrenamiento
El modelo sigue la familia Parakeet/FastConformer de NVIDIA. El codificador es un FastConformer (Conformer con downsampleado por capas y atención cache-aware) que particiona la ventana de atención del audio en bloques con `att_context_size=[56, 13]`. Esto permite, por un lado, un modo offline que procesa el audio completo con una resolución temporal efectiva de 1,12 s por chunk y máxima precisión, y por otro lado un modo streaming seleccionable en tiempo de ejecución con chunks de 1120 ms y un `att_right` de 0, 3, 6 o 13 frames (0, 3, 6 o 13 posiciones hacia el futuro), que controla el equilibrio latencia/calidad. El decodificador es un RNN-T (transducer) acondicionado por prompt de idioma: cada decodificación recibe un prompt que especifica el idioma objetivo (por ejemplo `--language fr-FR`), y en modo automático el modelo emite una etiqueta `<lang-XX>` indicando el idioma detectado.

Los detalles concretos de datos de entrenamiento (número de tokens de audio/horas, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada. La model card cita dos artículos de referencia asociados al ecosistema: arXiv:2312.17279 y arXiv:2305.05084. La decodificación recomendada en las evaluaciones es greedy RNN-T con normalización tipo `whisper-normalizer`. La cuantización GGUF ha sido validada numéricamente contra la referencia NeMo (commit 24b151a del modelo original) en el commit 909e94e de `transcribe.cpp`; los resultados de WER por cuantización se muestran en la sección de benchmarks, con degradación mínima hasta Q8_0 y algo mayor hasta Q4_K_M (de 7,97 % a 8,49 % en FLEURS inglés).

## Capacidades
- Transcripción de voz a texto multilingüe en 32 variantes de idioma con puntuación y uso de mayúsculas.
- Modo streaming con latencia configurable (chunks de 1120 ms; ventana de lookahead `att_right` de 0, 3, 6 o 13).
- Modo offline de máxima precisión (ventana completa `att_context_size=[56, 13]`).
- Detección automática de idioma en modo automático mediante etiqueta `<lang-XX>`.
- Marcas de tiempo a nivel de token (`timestamps: token`), útiles para subtitulado y alineación.
- Selección explícita del idioma por llamada (`--language en-US`, `es-ES`, etc.).
- No soporta traducción (`translate: false`): transcribe en el idioma hablado, no traduce.
- No es un modelo de lenguaje generativo: no hace razonamiento, código, matemáticas, tool calling ni agentes. Es exclusivamente ASR (speech-to-text).
- Soporte nativo de audio mono 16 kHz en WAV; el usuario debe convertir otros formatos/muestreos con `ffmpeg`.

## Casos de uso
- Subtitulado y transcripción de vídeos en tiempo real: el modo streaming con chunks de 1120 ms permite emitir texto parcial mientras se reproduce el audio, y las marcas de tiempo por token facilitan la generación de subtítulos alineados.
- Asistentes de voz locales y privacidad por diseño: al ejecutarse con `transcribe.cpp` en CPU o Metal sin llamadas a la nube, encaja en pipelines que exigen que el audio no salga del dispositivo (domótica, wearables, aplicaciones de salud).
- Atención al cliente y centros de contacto: con 32 localizaciones y detección automática de idioma, un único modelo sirve para grabaciones y llamadas en varios países; su reducido tamaño permite desplegar en servidores modestos y procesar en lotes de forma económica.
- Actas y notas de reuniones multilingües: detección automática de idioma por intervención más timestamps por token permiten segmentar la transcripción y atribuir cada segmento a un idioma.
- Indexación y búsqueda de archivos de audio (podcasts, archivos periodísticos): transcripción masiva offline con Q4_K_M (496 MB) y WER aceptable para búsqueda; la salida con puntuación facilita la indexación full-text.
- Pipelines de accesibilidad en dispositivos de gama baja: Q4_K_M y Q5_K_M caben en cualquier portátil; acelera la generación de transcripciones para personas con discapacidad auditiva en contextos de embedded, Raspberry Pi o portátiles con GPU integrada.
- Evaluación y benchmarking de ASR en idiomas con pocos recursos: los idiomas de la lista con WER más alto (p. ej. estonio 31,84 %, húngaro 32,12 %, danés 28,51 %, rumano 28,28 % en FLEURS) pueden servir como línea base para estudiar mejoras o fine-tuning en esos idiomas.
- Análisis de grabaciones de campo (entrevistas, entrevistas clínicas): el modelo no requiere internet ni GPU potente; en una CPU moderna RTF de 30,25 (M4, CPU) implica decenas de veces tiempo real, útil para transcripción en diferido.

## Benchmarks y rendimiento

WER (o CER para japonés, coreano y chino) en FLEURS test, cuantización Q8_0, decodificación greedy RNN-T con normalización tipo whisper, modo offline:

| Idioma | Métrica | Q8_0 |
|---|---|---|
| it | WER | 5,78 |
| es | WER | 6,30 |
| en | WER | 7,90 |
| pt | WER | 8,52 |
| hi | WER | 8,61 |
| ko | CER | 8,89 |
| de | WER | 10,33 |
| fr | WER | 10,78 |
| ru | WER | 12,61 |
| nl | WER | 13,61 |
| ja | CER | 13,52 |
| vi | WER | 13,96 |
| uk | WER | 14,88 |
| tr | WER | 15,40 |
| ar | WER | 15,93 |
| pl | WER | 17,54 |
| zh | CER | 18,87 |
| nb | WER | 19,24 |
| fi | WER | 21,91 |
| bg | WER | 22,02 |
| cs | WER | 23,00 |
| sk | WER | 23,25 |
| sv | WER | 24,32 |
| hr | WER | 26,21 |
| ro | WER | 28,28 |
| da | WER | 28,51 |
| et | WER | 31,84 |
| hu | WER | 32,12 |

Degradación por cuantización (FLEURS en-US completo, 647 enunciados; batch 1 y 8; sin timestamps; grep greedy RNN-T):

| Cuantización | Tamaño | WER FLEURS en |
|---|---:|---:|
| F32 | 2,55 GB | 7,97 |
| F16 | 1,28 GB | 7,97 |
| Q8_0 | 751 MB | 7,90 |
| Q6_K | 621 MB | 8,02 |
| Q5_K_M | 560 MB | 8,15 |
| Q4_K_M | 496 MB | 8,49 |

Referencia NeMo sobre el mismo manifiesto: 7,99 % (NVIDIA reporta 7,91 % para en-US).

LibriSpeech test-clean (2620 enunciados):

| Cuantización | WER LibriSpeech test-clean |
|---|---:|
| F32 | 3,04 |
| F16 | 3,03 |
| Q8_0 | 3,06 |
| Q6_K | 3,07 |
| Q5_K_M | 3,10 |
| Q4_K_M | 3,28 |
| Referencia NeMo | 3,03 |

Velocidad (RTF, factor de tiempo real; valores más altos están reportados como media de proceso; no se aclara unidad exacta, interpretación habitual: número mayor = más rápido que tiempo real):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 30,25 |
| Apple M4 Max | Metal | 141,1 |
| AMD Ryzen 7 4750U | CPU | 10,59 |
| AMD Ryzen 7 4750U | Vulkan | 17,13 |

Los datos de streaming (WER con distintos `att_right`) no están publicados en la información proporcionada.

## Requisitos de hardware
- VRAM en inferencia: muy baja por el tamaño del modelo. Estimaciones razonables para GGUF en `transcribe.cpp`:
  - Q8_0: ~0,9-1,1 GB de memoria (751 MB de pesos + búferes de atención/KV y activaciones del Conformer).
  - Q4_K_M: ~0,6-0,8 GB.
  - F32: ~2,8-3,2 GB.
  - Para streaming, el estado de caché del codificador está acotado por `att_context_size` y `att_right`, así que el consumo adicional es pequeño.
- GPU recomendadas: cualquier GPU moderna. En GPU dedicada, RTX 3060/4060 en adelante; A100 y H100 no aportan ganancia sustancial frente a GPUs de consumo dado el tamaño. En Apple Silicon, la aceleración Metal (RTF 141 en M4 Max) es muy superior a CPU (30,25).
- ¿Cabe en consumer GPU? Sí, con holgura en GPUs con 4 GB o más, y también en GPU integrada (Vulkan en Ryzen 7 4750U ofrece RTF 17,13).
- CPU: cabe en cualquier CPU moderna; el Ryzen 7 4750U (8 hilos, portátil) alcanza RTF 10,59, es decir, ~10 veces más rápido que tiempo real. Un M4 Max llega a RTF 30,25.
- Opciones de despliegue: requiere compilar `transcribe.cpp` desde fuente (`cmake -B build && cmake --build build`) y ejecutar `transcribe-cli -m <modelo>.gguf input.wav`. No se indica soporte en vLLM, TGI, Ollama ni llama.cpp; la librería declarada es `transcribe.cpp`. Se puede usar Metal (Mac) y Vulkan (Linux/Windows), además de CPU.
- Latencia en streaming: con `--stream-chunk-ms 1120`, la latencia mínima teórica es de un chunk (~1,12 s) más el tiempo de cómputo del chunk; no se han publicado cifras concretas de latencia extremo a extremo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| gtmpsky/nemotron-3.5-asr-streaming-0.6b-gguf (este) | ~0,64 B | 32 localizaciones (40 en tokenizer) | Sí (cache-aware, chunks 1120 ms) | OpenMDW-1.1 | GGUF en Hugging Face, ejecución con transcribe.cpp |
| nvidia/nemotron-3.5-asr-streaming-0.6b (modelo base) | ~0,64 B | idem | Sí | OpenMDW-1.1 | Pesos originales en Hugging Face (probablemente NeMo) |
| OpenAI Whisper (large-v3) | ~1,55 B | ~99 | No (segmentado, no streaming real) | MIT | ampliamente disponible (whisper.cpp, faster-whisper) |
| OpenAI Whisper (small) | ~0,24 B | ~99 | No | MIT | ampliamente disponible |
| NVIDIA Parakeet TDT 0.6B v2/v3 | ~0,6 B | en (v2), multilingual (v3) | Depende del runtime | CC-BY-4.0 (v2) | Hugging Face, NeMo |

La comparación con Whisper small/large-v3 es orientativa: Whisper tiene una cobertura lingüística mayor y soporta traducción, pero no ofrece streaming nativo con la misma latencia y su WER en muchos idiomas es inferior al del nemotron-3.5 en modo offline (p. ej. FLEURS en 7,9 % con Q8_0 frente a valores típicos de Whisper large-v3 en el rango 4-7 % y Whisper small en el rango 10-15 %, cifras no proporcionadas en esta ficha). Parakeet TDT 0.6B es el hermano de NVIDIA más cercano y comparte familia arquitectónica. No se dispone de tabla comparativa oficial publicada por el autor en la información proporcionada.

## Limitaciones y advertencias
- Es una cuantización de terceros (`gtmpsky`) del modelo de NVIDIA, no la versión oficial; el autor indica que valida contra NeMo en un commit concreto, pero no se ha publicado una validación exhaustiva en todos los idiomas y cuantizaciones (solo hay WER por cuantización agregado para inglés y LibriSpeech test-clean).
- No soporta traducción (`translate: false`): no puede sustituir a Whisper en pipelines de "audio en idioma X → texto en idioma Y".
- Cobertura lingüística declarada de 32 localizaciones en la práctica, aunque el tokenizador reconozca 40 etiquetas; 8 idiomas están marcados como "adaptation-ready" y requieren fine-tuning.
- Existe una variabilidad de calidad muy grande entre idiomas: en FLEURS Q8_0, del 5,78 % (italiano) al 32,12 % (húngaro) o 31,84 % (estonio). En idiomas con WER superior al 25 %, la calidad puede no ser aceptable para producción sin revisión humana.
- Con cuantización Q4_K_M la degradación es de ~0,5 puntos de WER sobre Q8_0 en FLEURS y ~0,2 en LibriSpeech; en aplicaciones sensibles conviene Q6_K o superior.
- Los modos streaming con `att_right` pequeño (0 o 3) introducen más errores que el modo offline; no hay cifras públicas de WER en streaming en la información disponible.
- No hay cálculo de puntuación de confianza ni de "no-speech" documentado en la model card; los falsos positivos en silencio o ruido no están caracterizados.
- Licencia OpenMDW-1.1: es una licencia de modelo que debe revisarse antes de uso comercial (incluye términos específicos; no es equivalente a Apache-2.0 ni MIT). Se debe comprobar la versión exacta (1-1) y cumplir las condiciones del modelo base de NVIDIA.
- La ejecución requiere compilar `transcribe.cpp` desde fuente (no hay paquetes precompilados oficiales en la información proporcionada); esto implica un paso extra de despliegue y dependencia de un proyecto de terceros (handy-computer) con menor base instalada que whisper.cpp.
- Render de audio: la entrada debe ser WAV mono a 16 kHz; cualquier otro formato o tasa de muestreo requiere conversión previa con ffmpeg, lo que introduce un paso adicional en productos de usuario final.
- Riesgo de alucinación en pasajes con música, ruido fuerte o hablantes no nativos; aunque menor en modelos RNN-T que en decoder-LLM, no está cuantificado en la información disponible.
- Sesgos: no se han publicado evaluaciones de sesgo por acento, género o dialecto en la información proporcionada; la cobertura por países (en-US vs en-GB, es-US vs es-ES, fr-FR vs fr-CA, pt-BR vs pt-PT) sugiere que el modelo distingue variantes, pero no hay WER desglosado por acento o variante.
- No usar este modelo para usos prohibidos por OpenMDW-1.1 (ver términos exactos en el enlace de la licencia); comprobar en particular restricciones de redistribución de cuantizaciones derivadas.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/gtmpsky/nemotron-3.5-asr-streaming-0.6b-gguf
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Commit del modelo base usado para la conversión: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/commit/24b151a
- Repositorio transcribe.cpp (handy-computer): https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/909e94e
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/nemotron-3.5-asr-streaming-0.6b.md
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Artículo de referencia (Conformer/FastConformer): https://arxiv.org/abs/2312.17279
- Artículo de referencia (Parakeet / ASR): https://arxiv.org/abs/2305.05084
- Conversiones originales referenciadas en la model card (handy-computer): https://huggingface.co/handy-computer/nemotron-3.5-asr-streaming-0.6b-gguf
