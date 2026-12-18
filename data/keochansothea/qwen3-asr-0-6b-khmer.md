# keochansothea/Qwen3-ASR-0.6B-Khmer

## Resumen

Qwen3-ASR-0.6B-Khmer es un modelo de reconocimiento automatico del habla (ASR) para jemer (khmer, codigo `km`), obtenido mediante ajuste fino de Qwen/Qwen3-ASR-0.6B, el modelo base de la familia Qwen3-ASR de Alibaba. Lo publica el usuario keochansothea (firmado como Seanghay en la model card) y esta entrenado sobre aproximadamente 700 horas de audio en jemer procedentes del dataset DDD-Cambodia/khmer-speech-dataset, con unas 384.000 clips.

El modelo conserva el tamano compacto del base (782.426.112 parametros, repo de 1,6 GB en safetensors con precision bf16) y esta pensado para transcripcion de voz en jemer en entornos donde no se dispone de GPU de gran capacidad. Su relevancia actual radica en que el jemer es un idioma con escasa cobertura en sistemas ASR comerciales; este ajuste fino reporta un CER del 1,96 % en dominio y del 7,91 % fuera de dominio, lo que lo convierte en una opcion practica para pipelines de transcripcion en camboyano.

Se distribuye bajo licencia Apache-2.0, heredada del modelo base, y se integra en el ecosistema `transformers` mediante el paquete `qwen-asr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de la familia Qwen3-ASR, tarea automatic-speech-recognition, tipo `qwen3_asr`) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de audio no especificada; el modelo trocea grabaciones largas automaticamente) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | jemer (`km`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de entrada | 16 kHz mono (remuestreo interno) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | Qwen/Qwen3-ASR-0.6B |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo en la informacion disponible; el modelo pertenece a la familia Qwen3-ASR y se carga con la libreria `transformers` a traves de la clase `Qwen3ASRModel` del paquete `qwen-asr`. El modelo base es Qwen/Qwen3-ASR-0.6B, de 0,6B parametros (782 millones en los pesos publicados).

El ajuste fino se realizo sobre el dataset DDD-Cambodia/khmer-speech-dataset, con aproximadamente 700 horas y unas 384.000 clips de audio en jemer. El entrenamiento duro 3 epocas (35.997 pasos), con tamano de batch efectivo de 32 (4 por dispositivo x 8 de acumulacion de gradiente), tasa de aprendizaje 2e-5 con schedule lineal y warmup, precision bf16 y una unica NVIDIA RTX 3090 de 24 GB. La perdida de evaluacion final fue 0,040. El modelo se entrena para emitir una etiqueta de idioma seguida de la transcripcion (formato `language Khmer<asr_text>…`), que el paquete `qwen-asr` interpreta automaticamente.

## Capacidades

- Transcripcion de voz a texto en jemer (`km`) a partir de audio en 16 kHz mono.
- Acepta audio desde ruta local, URL, base64 o tupla (array numpy, frecuencia de muestreo).
- Troceado automatico de grabaciones largas; el parametro `max_new_tokens` debe aumentarse en clips largos para evitar truncamiento.
- Inferencia por lotes con `max_inference_batch_size` (hasta 32 en el ejemplo de la model card).
- Emision de etiqueta de idioma junto a la transcripcion, parseada automaticamente por `qwen-asr`.
- No se documentan capacidades de traduccion, vision, audio a audio ni tool calling.

## Casos de uso

- Transcripcion de grabaciones de reunion en jemer: el modelo admite audio local o remoto y trocea automaticamente clips largos, por lo que sirve para convertir actas de reuniones en texto con un unico proceso por GPU.
- Subtitulado de contenido audiovisual en jemer: con un CER del 1,96 % en dominio, la salida es lo bastante fiable para generar subtitulos en videos de habla leida y revisarlos manualmente.
- Atencion al cliente en centros de llamadas camboyanos: el modelo puede transcribir llamadas para analitica de calidad y busqueda de texto, aunque conviene prever revision humana en audio ruidoso o espontaneo.
- Archivo y digitalizacion de entrevistas o testimonios en jemer: el modelo permite indexar audio historico o periodistico en texto buscable con un despliegue ligero en una sola GPU de 24 GB.
- Pipelines de datos para entrenamiento de modelos de lenguaje en jemer: transcribir corpus de audio para construir datasets de texto en un idioma con escasez de recursos.
- Asistentes de accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conversaciones en jemer en entornos con habla clara y sin ruido.
- Investigacion linguistica y sociolinguistica: analisis de corpus orales en jemer, con la advertencia de que la salida no lleva puntuacion ni segmentacion completa.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER, menor es mejor; el CER se calcula sin espacios y, en el conjunto fuera de dominio, con normalizacion que elimina puntuacion). Los valores no estan verificados de forma independiente (`verified: false`).

| Conjunto de evaluacion | Clips | CER (corpus) | CER (media) | CER mediana | CER = 0 |
|---|---:|---:|---:|---:|---:|
| Dev en dominio | 1.000 | 1,96 % | 1,95 % | 0,65 % | 49,2 % |
| Fuera de dominio | 2.906 | 7,91 % | 8,26 % | 6,25 % | 26,4 % |

- CER (corpus): distancia de edicion total dividida entre el total de caracteres de referencia (micro-media).
- CER (media): media de los CER por clip (macro-media).

No se han publicado otros resultados de benchmarks (por ejemplo, comparativas con Whisper o modelos ASR multilingues) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 1,6 GB, por lo que la inferencia cabe holgadamente en GPUs de 8 GB o incluso menos, segun el tamano de lote y la duracion del audio.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) fue la GPU usada en entrenamiento; para inferencia basta una GPU consumer como RTX 3060, RTX 4060 o RTX 4090, asi que cabe en GPU consumer.
- Opciones de despliegue: `qwen-asr` con backend `transformers` (documentado en la model card); no se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La model card menciona `max_inference_batch_size=32` y `max_new_tokens=256` como valores de ejemplo, pero no publica cifras de latencia ni de throughput.

## Comparativa con modelos similares

No se han publicado comparativas con modelos ASR alternativos (Whisper, MMS, etc.) en la informacion disponible. A continuacion se comparan los datos conocidos del modelo con su base:

| Modelo | Parametros | Idioma | Datos de entrenamiento | Licencia | CER reportado |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Khmer | 782.426.112 | jemer (`km`) | ~700 h de jemer (DDD-Cambodia) | Apache-2.0 | 1,96 % (en dominio), 7,91 % (fuera de dominio) |
| Qwen/Qwen3-ASR-0.6B | no disponible | multilingue (no detallado) | no disponible | Apache-2.0 | no disponible |
| Otras alternativas ASR para jemer | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste fino esta orientado a habla leida y limpia en jemer; la precision se degrada en audio con ruido, habla espontanea o cambio de codigo intenso jemer-ingles, donde los terminos en ingles pueden transcribirse foneticamente en escritura jemer.
- La salida es texto en jemer sin puntuacion o con segmentacion minima.
- Como en la mayoria de modelos ASR, el habla muy larga, dubitativa o repetitiva puede generar frases repetidas.
- El CER fuera de dominio (7,91 %) es notablemente peor que en dominio (1,96 %), lo que aconseja validacion en el dominio concreto de despliegue.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento DDD-Cambodia/khmer-speech-dataset antes de un uso en produccion.
- La model card cita en el ejemplo de codigo el identificador `seanghay/Qwen3-ASR-0.6B-Khmer`, distinto del ID del repositorio (`keochansothea/Qwen3-ASR-0.6B-Khmer`); verificar cual es el repositorio activo antes de integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keochansothea/Qwen3-ASR-0.6B-Khmer
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/DDD-Cambodia/khmer-speech-dataset
- Paquete `qwen-asr`: https://pypi.org/project/qwen-asr/
- Repositorio Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Repositorio citado en la model card: https://huggingface.co/seanghay/Qwen3-ASR-0.6B-Khmer
