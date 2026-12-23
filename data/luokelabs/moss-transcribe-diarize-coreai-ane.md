# luokelabs/MOSS-Transcribe-Diarize-CoreAI-ANE

## Resumen

MOSS-Transcribe-Diarize-CoreAI-ANE es una conversión cuantizada a 8 bits del modelo OpenMOSS-Team/MOSS-Transcribe-Diarize (0,9 B parámetros), publicada por Luoke Labs para ejecutar transcripción automática de voz con diarización de hablantes en dispositivos Apple. El modelo original integra en una sola pasada la transcripción y la atribución de quién habla y cuándo, y esta versión lo adapta a Apple Neural Engine (Core AI + Core ML) y a GPU mediante MLX Swift, con pesos en int8 en todos los componentes.

La relevancia de esta ficha radica en que permite transcripción en directo completamente local en iPhone y Mac sin depender de la nube, con un pico de memoria medido de 1,6 GB en ANE sobre un iPhone 17 Pro Max. Es una publicación de investigación de Luoke Labs, sin garantías de soporte ni actualizaciones, y requiere macOS 27 o iOS 27 junto con el runtime Swift del repositorio, no siendo compatible con transformers, mlx-lm ni mlx-audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR con diarización; decoder basado en Qwen3-0.6B; encoder de 30 s (original) y encoder destilado para ventanas de 8 y 20 s; módulo de huellas de voz WeSpeaker ResNet34-LM |
| Parametros totales | 0,9 B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 8, 20 y 30 s) |
| Tipos de cuantizacion | int8 en decoder, tabla de embeddings (una escala por fila) y encoder |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 (speaker.mlmodelc bajo CC BY 4.0) |
| Formato de pesos | Core ML (`cai_i8_shared`, `enc.mlmodelc`, `enc_win.mlmodelc`, `speaker.mlmodelc`, `vocab.json`) y safetensors para MLX (`encoder.safetensors`, `decoder.safetensors`, `quant.json`) |

## Arquitectura y entrenamiento

El modelo base combina un encoder de audio con un decoder Qwen3-0.6B que genera la transcripción y las marcas de hablante en una única secuencia. En esta conversión, el encoder de 30 s conserva los pesos originales cuantizados a int8, mientras que el encoder para ventanas cortas de 8 y 20 s es una destilación de la misma arquitectura entrenada sobre audio de Common Voice zh-CN (CC0) y ASCEND (CC BY-SA 4.0), también en int8. La diarización se apoya en WeSpeaker ResNet34-LM convertido a Core ML sin reentrenamiento, que produce las huellas de voz (`speaker.mlmodelc`).

No se dispone de datos sobre el número de tokens de entrenamiento del modelo original, la composición completa del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable de esta versión es la doble ruta de ejecución (ANE mediante Core AI/Core ML y GPU mediante MLX Swift) con cuantización int8 uniforme y un encoder destilado que permite actualizaciones incrementales cada ~1 s en transcripción en directo.

## Capacidades

- Transcripción automática de voz (ASR) en chino e inglés.
- Diarización de hablantes integrada: identifica quién habla y en qué momento, hasta 8 personas.
- Transcripción en directo con actualizaciones incrementales (ventanas de 8, 20 y 30 s).
- Ejecución local en Apple Neural Engine y en GPU (MLX Swift) en iPhone y Mac.
- Huellas de voz mediante WeSpeaker ResNet34-LM para asignación de hablantes entre turnos.
- No se documenta soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Actas de reuniones en local en Mac: el modelo transcribe y separa hablantes en una sola pasada con ventanas de 30 s, lo que permite generar actas con atribución de intervenciones sin enviar audio a la nube.
- Grabación de entrevistas en iPhone: con 1,6 GB de pico de memoria en ANE, cabe en un iPhone 17 Pro Max y permite transcribir entrevistas de hasta 8 personas con actualizaciones cada ~1 s.
- Subtitulado y transcripción de contenido en chino e inglés: útil para material bilingüe zh/en donde se necesita identificar interlocutores.
- Investigación en ASR on-device: el repositorio incluye el benchmark `mossbench` y métricas reproducibles (WER, precisión de hablante, memoria), lo que facilita experimentos comparando ANE frente a GPU.
- Prototipos de asistentes de voz privados: al no requerir red, encaja en escenarios con requisitos de privacidad o entornos sin conectividad.
- Análisis de llamadas o reuniones cortas con pocos hablantes: adecuado para clips de hasta 8 personas, aunque no se ha probado en reuniones largas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un iPhone 17 Pro Max, en directo sobre 3 grabaciones sintéticas con 8 personas cada una:

| Metrica | ANE | GPU |
|---|---|---|
| Memoria pico de la app | 1,6 GB | 2,6–2,9 GB |
| Actualizacion tipica | 0,85–1,05 s | 1,0–1,1 s |
| Hablante correcto, primer turno | 22/24 | 22/24 |
| Hablante correcto, turnos posteriores | 38/40 | 38/40 |
| WER (3 grabaciones) | 5,2 / 4,2 / 8,8 % | 3,9 / 1,6 / 7,8 % |
| 10 min en bateria, actualizacion tipica inicio → fin | 1,0 → 1,05 s | 1,0 → 2,45 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Almacenamiento: 1,4 GB para la carpeta `ane/` y 1,3 GB para `gpu/` (repo de 2,7 GB).
- Memoria en inferencia: pico medido de 1,6 GB en ANE y 2,6–2,9 GB en GPU sobre iPhone 17 Pro Max.
- Dispositivos: Apple Neural Engine (Core AI + Core ML) o GPU vía MLX Swift; requiere macOS 27 o iOS 27.
- Primera ejecución en ANE: compilación de 1 a 2,5 minutos en iPhone 17 Pro Max; arranques posteriores ~1 s.
- Despliegue: runtime Swift propio del repositorio (`mossbench`), no compatible con vLLM, llama.cpp, Ollama, TGI, transformers, mlx-lm ni mlx-audio.
- No se han probado los ficheros ANE en Mac según el autor; latencia y throughput fuera de iPhone 17 Pro Max no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Ejecucion |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize-CoreAI-ANE | 0,9 B | Ventanas de 8, 20 y 30 s | zh, en | Apache-2.0 | ANE / GPU Apple (Core ML, MLX Swift) |
| OpenMOSS-Team/MOSS-Transcribe-Diarize | 0,9 B | no disponible | zh, en | Apache-2.0 | Framework original (no especificado) |
| Whisper (variantes small/medium) | 244 M–769 M | Ventana de 30 s | multilingue | MIT | CPU/GPU generico, sin diarizacion integrada |

La ventaja diferencial de esta conversión frente a Whisper es la diarización integrada y la ejecución nativa en ANE; su limitación es el ecosistema restringido a Apple y a un runtime propio.

## Limitaciones y advertencias

- Máximo 8 hablantes por grabación.
- Mayor tasa de errores de palabra en ANE que en GPU, especialmente con muchos idiomas.
- No probado en reuniones largas, en segundo plano ni en Mac con los ficheros ANE.
- Solo chino e inglés; no hay soporte multilingüe amplio.
- Publicación de investigación sin garantías de soporte ni actualizaciones.
- Dependencia de macOS 27 / iOS 27 y de un runtime Swift propio; no funciona con herramientas estándar de Hugging Face.
- Riesgo de alucinación en transcripciones con audio ruidoso o solapamiento de voces no cuantificado en la documentación.
- `speaker.mlmodelc` deriva de WeSpeaker bajo CC BY 4.0, con obligaciones de atribución distintas de la licencia Apache-2.0 del resto.

## Enlaces

- Hugging Face: https://huggingface.co/luokelabs/MOSS-Transcribe-Diarize-CoreAI-ANE
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- Repositorio y runtime: https://github.com/luokelabs/moss-transcribe-diarize-ane
- Metodología y resultados: https://github.com/luokelabs/moss-transcribe-diarize-ane/blob/main/docs/results.md
- WeSpeaker ResNet34-LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
