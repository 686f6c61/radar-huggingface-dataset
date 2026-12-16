# aksabar/whisper-medium-odia-c1

## Resumen

`aksabar/whisper-medium-odia-c1` es un modelo de reconocimiento automático del habla (ASR) para odia hablado, desarrollado por el usuario de Hugging Face aksabar. Parte del checkpoint IndicWhisper Odia de AI4Bharat (`whisper-medium-or_alldata_multigpu`, licencia MIT) y se afina sobre 114,7 horas de audio abierto en odia: conversaciones y monólogos de SPRING-INX Odia R1 (73,6 h), lectura de Kathbath Odia (30,0 h, muestreado equilibrado entre 26 hablantes) y Common Voice 27.0 Odia (11,1 h). El checkpoint publicado corresponde a la ejecución C, paso 10.620 de 12.741 (época 2,5), seleccionado por el menor WER medio no ponderado (30,85 %) en tres conjuntos de desarrollo antes de evaluar en test.

El modelo emplea la arquitectura Whisper-medium de OpenAI, un transformer encoder-decoder de 763.857.920 parámetros con ventana de contexto de audio de 30 segundos, adaptado al odia mediante el tokenizador y el vocabulario del IndicWhisper de AI4Bharat. Su interés principal es que aborda un caso poco cubierto: odia conversacional con mezcla de inglés (code-switching), un escenario frecuente en habla real y mal resuelto por los modelos Whisper genéricos. En los conjuntos de test publicados reduce el WER de IndicWhisper Odia de 74,4 % a 40,5 % en SPRING-INX y de 35,6 % a 25,2 % en Common Voice 27.0, manteniendo una precisión equivalente en lectura de noticias (Kathbath).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, ASR) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (Whisper estándar); el autor recomienda trocear audios largos en fragmentos de ~10 s |
| Tipos de cuantizacion | no disponible (el autor usa fp16 en GPU y fp32 en CPU; el repo contiene safetensors) |
| Idiomas soportados | or (odia), en (inglés, en mezcla code-switching) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un Whisper-medium estándar: encoder-decoder con atención, 24 capas de encoder y 24 de decoder, 1.024 dimensiones de modelo y 16 cabezas de atención, con 763.857.920 parámetros. Se inicializa desde IndicWhisper Odia de AI4Bharat, que a su vez es Whisper-medium adaptado al odia con un vocabulario extendido. El ajuste fino se realizó sobre 114,7 horas: 73,6 h de SPRING-INX Odia R1 (conversaciones simuladas y monólogos), 30,0 h de Kathbath Odia (habla leída, equilibrada entre 26 hablantes) y 11,1 h de Common Voice 27.0 Odia.

El autor documenta tres ejecuciones comparadas: la ejecución A parte de Whisper-small, la B afina IndicWhisper sin Kathbath y la C (el checkpoint publicado) añade Kathbath. La selección del checkpoint se hizo por el WER medio no ponderado más bajo (30,85 %) en tres conjuntos de desarrollo de 150 clips cada uno (Common Voice, SPRING-INX y FLEURS), antes de cualquier evaluación en test. No se menciona el uso de RLHF, DPO ni decodificación especulativa. El `generation_config.json` guarda un prompt fijo (`<|startoftranscript|><|transcribe|><|notimestamps|>`) porque Whisper no dispone de token de idioma para el odia; el autor indica que no se debe pasar `language` ni `task` al pipeline.

## Capacidades

- Transcripción de voz a texto en odia, con normalización de signos vocálicos y virama del alfabeto odia.
- Reconocimiento de odia conversacional con palabras en inglés intercaladas (code-switching), evaluado en SPRING-INX.
- Transcripción de habla leída y de noticias (Kathbath), con rendimiento equivalente a IndicWhisper Odia.
- Transcripción de corpus de lectura (Common Voice 27.0), con WER de 25,2 % en test.
- Inferencia en GPU (fp16) y CPU (fp32) mediante el pipeline `automatic-speech-recognition` de transformers.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción; no se documenta modo de pensamiento ni etiquetas think.
- No hay detección de idioma ni token de idioma odia en el vocabulario: el prompt de generación está fijado por configuración.

## Casos de uso

- Transcripción de conversaciones telefónicas y de atención al cliente en odia: el modelo está entrenado sobre SPRING-INX, que contiene diálogos simulados, y su WER de 40,5 % en ese dominio lo hace utilizable para generar borradores de transcripción que después se revisan; la mezcla de inglés intercalado se reconoce sin cambiar de modelo.
- Subtitulado y transcripción de contenido audiovisual en odia: para clips de hasta ~10 segundos (o troceados por pausas) el modelo produce texto en odia listo para revisión editorial, con un WER de 25,2 % en Common Voice.
- Dictado y accesibilidad para hablantes de odia: integrado en aplicaciones de escritorio o web mediante el pipeline de transformers, permite convertir voz en texto en tiempo casi real en una GPU consumer.
- Procesamiento de archivos de lectura para corpus ASR: con 24,0 % de WER en Kathbath test-unknown, es adecuado para preanotar audios de lectura de noticias y reducir el trabajo manual de etiquetado.
- Anonimización y análisis de llamadas: la transcripción previa permite aplicar búsqueda de entidades o palabras clave sobre audio en odia; la ventana de 30 s obliga a segmentar las llamadas antes de la inferencia.
- Aplicaciones de bajo coste en CPU: al ser un Whisper-medium de 764 M de parámetros, puede ejecutarse en fp32 en servidores sin GPU para transcripción por lotes de archivos cortos, con la latencia correspondiente.
- Investigación en ASR de bajos recursos: el repositorio de código asociado (`AmitSahoo45/odia-asr`) incluye scripts reproducibles de entrenamiento y evaluación que sirven de base para adaptar Whisper a otras lenguas índicas.

## Benchmarks y rendimiento

Resultados publicados por el autor (decodificación greedy, `num_beams=1`, fp16, `max_new_tokens=445`; WER y CER tras normalización segura para odia; la última columna usa `BasicTextNormalizer` de Whisper, que rompe los signos vocálicos del odia y por eso da cifras más bajas):

| Test set | Modelo | WER % (IC 95 %) | CER % (IC 95 %) | WER % tras BasicTextNormalizer |
|---|---|---:|---:|---:|
| Common Voice 27.0 test (479 clips) | **Run C (`whisper-medium-odia-c1`)** | **25,2 (21,7-29,2)** | **5,1 (4,1-6,4)** | **9,0** |
| Common Voice 27.0 test | Run B (sin Kathbath, paso 7.578) | 25,9 (22,3-30,3) | 5,4 (4,4-6,8) | 9,5 |
| Common Voice 27.0 test | Run A (Whisper-small afinado) | 32,6 (27,9-38,4) | 7,5 (5,9-9,5) | 12,7 |
| Common Voice 27.0 test | IndicWhisper Odia (AI4Bharat) | 35,6 (32,8-38,7) | 8,0 (7,1-9,1) | 13,2 |
| Common Voice 27.0 test | `auro/whisper-cli-small-or` | 59,7 (54,6-66,5) | 15,6 (13,2-19,0) | 26,4 |
| Kathbath test-unknown (1.862 clips) | **Run C** | **24,0 (20,9-25,9)** | **6,8 (5,4-7,6)** | **10,1** |
| Kathbath test-unknown | Run B | 31,4 (27,5-34,0) | 9,5 (7,6-10,7) | 14,1 |
| Kathbath test-unknown | Run A | 47,9 (41,6-52,2) | 15,7 (12,4-17,9) | 23,0 |
| Kathbath test-unknown | IndicWhisper Odia | 24,6 (21,5-26,5) | 6,9 (5,6-7,7) | 10,3 |
| Kathbath test-unknown | `auro/whisper-cli-small-or` | 80,1 (74,9-83,6) | 27,8 (23,1-31,0) | 43,4 |
| SPRING-INX test (2.476 clips) | **Run C** | **40,5 (39,5-41,6)** | **21,4 (20,6-22,0)** | **28,7** |
| SPRING-INX test | Run B | 39,9 (38,9-40,9) | 21,3 (20,6-22,0) | 28,2 |
| SPRING-INX test | Run A | 45,0 (43,9-46,0) | 24,4 (23,6-25,1) | 32,6 |
| SPRING-INX test | IndicWhisper Odia | 74,4 (73,3-75,6) | 46,8 (45,7-47,9) | 60,9 |
| SPRING-INX test | `auro/whisper-cli-small-or` | 98,0 (97,3-98,7) | 73,7 (72,3-75,2) | 84,2 |

Kathbath test-unknown sin clips con dígitos (1.506 clips, excluidos 356):

| Modelo | WER % (IC 95 %) | CER % (IC 95 %) | WER % tras BasicTextNormalizer |
|---|---:|---:|---:|
| **Run C** | **20,9 (18,1-22,6)** | **4,5 (3,3-5,2)** | **7,5** |
| Run B | 28,5 (24,4-31,0) | 7,4 (5,5-8,4) | 11,6 |
| Run A | 45,4 (38,9-49,8) | 13,5 (10,1-15,7) | 20,5 |
| IndicWhisper Odia | 21,6 (18,7-23,5) | 4,5 (3,4-5,2) | 7,6 |
| `auro/whisper-cli-small-or` | 78,9 (72,9-82,6) | 26,1 (21,2-29,2) | 41,3 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,5-2 GB para los pesos (el repo ocupa 1,5 GB en safetensors) más el overhead de activaciones y del pipeline de transformers, aproximadamente 2-3 GB en total.
- GPU recomendadas: cualquier GPU con al menos ~3 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y similares. En CPU es viable en fp32 para transcripción por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con 4 GB o más; también en Apple Silicon.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de transformers (documentado por el autor), Space de ZeroGPU (`aksabar/odia-speech-to-text`). No se documentan conversiones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda trocear el audio en fragmentos de ~10 segundos antes de pasarlo al pipeline.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER Common Voice 27.0 test | WER Kathbath test-unknown | WER SPRING-INX test | Licencia |
|---|---|---:|---:|---:|---:|---|
| `aksabar/whisper-medium-odia-c1` | 764 M | 30 s | 25,2 % | 24,0 % | 40,5 % | MIT |
| IndicWhisper Odia (AI4Bharat) | ~764 M (Whisper-medium) | 30 s | 35,6 % | 24,6 % | 74,4 % | MIT |
| `auro/whisper-cli-small-or` | ~244 M (Whisper-small) | 30 s | 59,7 % | 80,1 % | 98,0 % | no disponible en la información proporcionada |
| Run A (Whisper-small afinado, no publicado como checkpoint) | ~244 M | 30 s | 32,6 % | 47,9 % | 45,0 % | no disponible |

La comparativa se limita a los modelos evaluados por el autor en la misma configuración de decodificación. Frente a IndicWhisper Odia, la mejora es clara en Common Voice y muy grande en SPRING-INX (habla conversacional), mientras que en Kathbath (lectura de noticias) el resultado es un empate estadístico según el propio autor. Frente a `auro/whisper-cli-small-or`, la diferencia es de 20 a 60 puntos de WER en todos los conjuntos.

## Limitaciones y advertencias

- En habla leída de noticias (Kathbath test-unknown) el modelo iguala a IndicWhisper Odia, no lo supera: 24,0 % frente a 24,6 %, con diferencia bootstrap pareada de -0,6 puntos (IC 95 % -1,0 a +0,0), considerado empate por el autor.
- El WER en SPRING-INX es alto en términos absolutos (40,5 %), por lo que las transcripciones de conversaciones reales requieren revisión humana antes de usarse en producción.
- Whisper no tiene token de idioma para el odia: hay que respetar el prompt guardado en `generation_config.json` y no pasar `language` ni `task` al pipeline; hacerlo puede degradar la salida.
- Ventana de audio de 30 segundos: los audios más largos deben trocearse en fragmentos de ~10 segundos por pausas; no se documenta soporte de segmentación automática de audio largo.
- Diferencia de formato numérico: los modelos afinados suelen escribir los números como palabras mientras las referencias de Kathbath usan dígitos odia; al excluir los clips con dígitos, el WER de Kathbath baja de 24,0 % a 20,9 %.
- La métrica con `BasicTextNormalizer` de Whisper no es fiable para odia (rompe signos vocálicos y virama); solo debe usarse para comparar con cifras publicadas que emplearon `--do_normalize_eval`.
- El modelo está entrenado únicamente para odia e inglés intercalado; no se documenta comportamiento en otras lenguas.
- Licencia MIT: permite uso comercial con atribución; no se documentan restricciones adicionales.
- El modelo tiene 35 descargas y 1 like en el Hub en el momento de la consulta; es un checkpoint reciente con validación externa limitada.
- No se documentan sesgos específicos ni tasas de alucinación más allá de las métricas de error de palabra y carácter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aksabar/whisper-medium-odia-c1
- Demo en ZeroGPU Space: https://huggingface.co/spaces/aksabar/odia-speech-to-text
- Código y scripts reproducibles: https://github.com/AmitSahoo45/odia-asr
- Checkpoint base IndicWhisper Odia (AI4Bharat): `whisper-medium-or_alldata_multigpu` (referenciado en la model card; no se proporciona URL directa)
- Modelo comparado `auro/whisper-cli-small-or`: referenciado en la model card; no se proporciona URL directa
