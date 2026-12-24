# anyantudre/waxal-asr-challenge-models

## Resumen

`anyantudre/waxal-asr-challenge-models` es un repositorio de checkpoints de reconocimiento automático del habla (ASR) para lenguas africanas de bajos recursos: lingala (`ln`), shona (`sn`) y luganda (`lg`). Lo publica el desarrollador anyantudre y recoge la solución que quedó en segunda posición de 239 equipos en el Google WAXAL ASR Challenge, organizado en Zindi, con una puntuación de 0,772552 en la tabla privada y 0,766791 en la pública.

El repositorio no contiene un único modelo, sino una ensambladura de 11 ejecuciones de ajuste fino más 20 ejecuciones de desarrollo en la carpeta `archive/`. Diez de los miembros parten de `facebook/w2v-bert-2.0` con una cabeza CTC y uno de `openai/whisper-large-v3-turbo`. El entrenamiento se realizó en julio y agosto de 2026 sobre `google/WaxalNLP` y los corpus públicos de `anyantudre/waxal-linsna`.

Su relevancia radica en que demuestra una receta reproducible (destilación de conocimiento, model soup y votación a nivel de carácter) para ASR en lenguas con muy pocos datos, con licencia Apache 2.0 y pesos en formato safetensors compatibles con `transformers` y con la API de inferencia de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT con cabeza CTC (10 ejecuciones) y Whisper encoder-decoder (1 ejecución) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (audio a 16 kHz; longitud de contexto no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Lingala (`ln`), shona (`sn`) y luganda (`lg`, una ejecucion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 72,9 GB |
| Modelos base | `facebook/w2v-bert-2.0`, `openai/whisper-large-v3-turbo` |
| Datasets de entrenamiento | `google/WaxalNLP`, `anyantudre/waxal-linsna` |
| Tarea | Automatic speech recognition (ASR), audio mono a 16 kHz |

## Arquitectura y entrenamiento

La mayor parte de las ejecuciones son Wav2Vec2-BERT (arquitectura de codificador de audio con atención por bloques y preentrenamiento auto-supervisado) con una cabeza de clasificación CTC para transcripción greedy. Una de las ejecuciones usa `openai/whisper-large-v3-turbo` como modelo encoder-decoder. El repositorio se organiza en carpetas por ejecución, que se cargan indicando `subfolder`.

El entrenamiento parte de `google/WaxalNLP` y de los corpus públicos de `anyantudre/waxal-linsna`. La model card menciona explícitamente dos técnicas: destilación de conocimiento y model soup (promediado de pesos de varias ejecuciones). La solución final combina 11 ejecuciones más un modelo de terceros, genera 43 transcripciones por clip y aplica una votación a nivel de carácter seguida de una etapa de selección. Los modelos especialistas recomendados para audio nuevo son `w2vbert-lin-specialist` (lingala) y `w2vbert-sna-specialist` (shona); el primero se inicializa desde `w2vbert-linsnalug-raw` y se ajusta con WAXAL y AfriVoice en lingala y después con un epoch adicional solo sobre WAXAL.

## Capacidades

- Transcripcion de voz a texto en lingala, shona y luganda a partir de audio mono remuestreado a 16 kHz.
- Decodificacion greedy con CTC (ejecuciones Wav2Vec2-BERT) y decodificacion generativa con Whisper (ejecucion `whisper-turbo-linsna`).
- Procesamiento por lotes con `Wav2Vec2BertProcessor`; la model card advierte de que hay que pasar la máscara de atención a los modelos CTC para evitar que el relleno de ceros se interprete como audio.
- Ensamblado de transcripciones mediante votacion a nivel de caracter y etapa de seleccion para reducir el error combinado WER/CER.
- Soporte de la API de inferencia de Hugging Face (`endpoints_compatible`).
- No dispone de capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo puramente discriminativo de ASR.

## Casos de uso

- Subtitulado de contenido audiovisual en lingala y shona: el modelo transcribe audio a 16 kHz y puede integrarse en un pipeline de postproduccion para generar subtitulos automáticos en lenguas africanas poco representadas en los sistemas comerciales.
- Transcripcion de programas de radio y television locales: las ejecuciones especialistas en lingala y shona permiten convertir archivos de audio largos en texto para archivo y busqueda, con resolucion por segmentos.
- Construccion de corpus de texto para entrenar modelos de lenguaje en lenguas africanas: el ASR facilita la creacion de datos a partir de grabaciones orales, un recurso escaso para `ln`, `sn` y `lg`.
- Atencion ciudadana y servicios publicos por voz: transcripcion de llamadas o mensajes de voz en lingala o shona para su posterior clasificacion y enrutado.
- Investigacion en ASR de bajos recursos: el repositorio sirve como referencia reproducible (destilacion, model soup, votacion a nivel de caracter) para experimentar con WAXALNLP y comparar configuraciones.
- Evaluacion y benchmarking de sistemas ASR multilingues: los checkpoints permiten medir WER y CER en conjuntos de prueba controlados de 12 hablantes fuera de entrenamiento (964 clips de lingala y 173 de shona).
- Accesibilidad y documentacion de lenguas minorizadas: transcripcion de entrevistas, historias orales y material educativo para preservar y digitalizar contenido en estas lenguas.

## Benchmarks y rendimiento

La model card reporta el error como `0,5 * (WER + CER)` (menor es mejor) sobre 1.137 clips de WAXAL de 12 hablantes excluidos del entrenamiento (964 de lingala y 173 de shona), con decodificacion greedy. La puntuacion de la competicion es `1 - 0,5 * (WER + CER)`.

| Metrica | Valor |
|---|---|
| Puntuacion privada (leaderboard) | 0,772552 |
| Puntuacion publica (leaderboard) | 0,766791 |
| Puesto en la competicion | 2 de 239 equipos |
| Error de `w2vbert-lin-specialist` en lingala | 0,270 |
| Puntuacion publica de `w2vbert-lin-specialist` junto al especialista de shona | 0,744835 |

No se han publicado en la informacion disponible resultados completos de benchmarks estandar (MMLU, HumanEval, GSM8K) ni el desglose de WER y CER por separado para cada ejecución; la tabla de la model card aparece truncada en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repo completo ocupa 72,9 GB, pero cada ejecución se descarga por separado con `snapshot_download` y `allow_patterns`.
- GPU recomendadas: no disponible. Los modelos base (`facebook/w2v-bert-2.0` y `openai/whisper-large-v3-turbo`) son de escala media-grande y requieren GPU con memoria suficiente para inferencia en fp16/bf16; no se especifican modelos concretos.
- Encaje en GPU de consumo: no disponible; depende de la ejecución cargada y de la cuantizacion, que no se documenta.
- Opciones de despliegue: `transformers` (con `Wav2Vec2BertForCTC`/`Wav2Vec2BertProcessor` o `WhisperForConditionalGeneration`/`WhisperProcessor`), API de inferencia de Hugging Face (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anyantudre/waxal-asr-challenge-models` | No disponible | No aplica (audio 16 kHz) | ln, sn, lg | Apache 2.0 | Hugging Face, safetensors |
| `facebook/w2v-bert-2.0` | No disponible | No aplica | Multilingue (preentrenado) | No disponible en la informacion | Hugging Face |
| `openai/whisper-large-v3-turbo` | No disponible | No aplica | Multilingue | No disponible en la informacion | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada; el repositorio se presenta como ajuste fino de los dos ultimos para las lenguas del reto WAXAL.

## Limitaciones y advertencias

- Cobertura limitada a tres lenguas (`ln`, `sn`, `lg`); no es un modelo ASR generalista.
- El rendimiento se evaluo sobre 1.137 clips de 12 hablantes; la generalizacion a otros dominios, acentos o condiciones acusticas no esta documentada.
- En procesamiento por lotes, omitir la mascara de atencion en los modelos CTC altero aproximadamente la mitad de las transcripciones en la comprobacion del autor; es un caveat critico para produccion.
- El repositorio contiene 11 ejecuciones mas 20 de desarrollo; cargar la carpeta equivocada o no usar `subfolder` produce resultados incorrectos.
- No se documentan sesgos, tasas de alucinacion ni comportamiento con audio ruidoso o con mezcla de lenguas.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datasets de entrenamiento (`google/WaxalNLP`, `anyantudre/waxal-linsna`).
- El tamano del repo (72,9 GB) implica costes de almacenamiento y descarga elevados si se clona completo en lugar de descargar ejecuciones individuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anyantudre/waxal-asr-challenge-models
- Informe tecnico (PDF): https://anyantudre.github.io/files/waxal_technical_report.pdf
- Blog post: https://anyantudre.github.io/blog/posts/waxal-asr-challenge/
- Codigo en GitHub: https://github.com/anyantudre/google-waxal-asr-challenge-solution
- Dataset de entrenamiento: https://huggingface.co/datasets/anyantudre/waxal-linsna
- Competicion en Zindi: https://zindi.world/competitions/google-waxal-asr-challenge
- Dataset WAXALNLP: https://huggingface.co/datasets/google/WaxalNLP
- Modelo base Wav2Vec2-BERT: https://huggingface.co/facebook/w2v-bert-2.0
- Modelo base Whisper: https://huggingface.co/openai/whisper-large-v3-turbo
