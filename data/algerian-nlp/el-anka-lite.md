# algerian-nlp/EL-ANKA-Lite

## Resumen
EL-ANKA-Lite es un adaptador LoRA para reconocimiento automático del habla (ASR) especializado en dariya argelina (`arq`). Lo desarrolla el colectivo Algerian NLP (Kamel Touati) y se publica como adaptador PEFT sobre el backbone Whisper-small de OpenAI, con 241,7 M de parámetros congelados y 26,0 M entrenables (rango 64), lo que suma 267,7 M de parámetros totales.

El modelo resuelve la transcripción de audio en árabe dialectal argelino, un idioma de bajos recursos donde los sistemas ASR multilingües genéricos rinden mal. Se entrenó con un currículo de tres fases sobre 77.150 enunciados argelinos y 15.829 pasos acumulados. Su interés actual es que ofrece una huella reducida (repo de 0,1 GB) frente al adaptador insignia EL-ANKA, con un WER declarado de 14,87 % en narración expresiva, 27,54 % en folclore oral y 34,85 % en pódcasts conversacionales.

La entrada es audio mono a 16 kHz en fragmentos de 30 s, y la inferencia se realiza a través de `transformers` + `peft` con `language="arabic"` y `task="transcribe"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small encoder-decoder + adaptador LoRA (r=64, alpha=128) |
| Parametros totales | 267,7 M (241,7 M congelados + 26,0 M entrenables, 9,70 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por fragmento; contexto de texto no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Dariya argelina (`arq`); inferencia forzada como `arabic` |
| Licencia | algerian-nlp-community-model-1.0 (aplican términos del modelo upstream Whisper) |
| Formato de pesos | Safetensors (adaptador PEFT), librería `peft` |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 64 y alpha 128 acoplado a un backbone Whisper-small de 241,7 M de parámetros que permanece congelado. El adaptador añade 26,0 M de parámetros entrenables, un 9,70 % del total de 267,7 M. La extracción de características usa `WhisperFeatureExtractor` con mel-spectrogramas de 80 canales y entrada de audio de 16 kHz mono, con fragmentación de 30 segundos.

El entrenamiento siguió un currículo de tres fases sobre 77.150 enunciados de habla argelina, con 15.829 pasos acumulados y particiones de entrenamiento de 23.264, 48.590 y 5.296 filas correspondientes a los tres dominios evaluados. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa. La evaluación declarada se realizó con una única ejecución, sin semilla registrada y sin línea base no adaptada medida en el mismo entorno.

## Capacidades
- Reconocimiento automático del habla en dariya argelina (`arq`) sobre audio mono a 16 kHz.
- Transcripción de fragmentos de hasta 30 segundos, extensible a audio largo mediante la fragmentación del `pipeline` con `chunk_length_s=30`.
- Normalización de texto específica para dariya: eliminación de diacríticos árabes, tatweel, unificación de formas de alif y ya, y eliminación de puntuación.
- Integración con el ecosistema `transformers` y `peft` mediante `pipeline(task="automatic-speech-recognition")`.
- No soporta síntesis de voz ni generación de audio (fuera de alcance según el autor).
- No hay capacidades declaradas de tool calling, razonamiento multi-paso, visión o modo de pensamiento.

## Casos de uso
- Transcripción de pódcasts argelinos: maneja conversaciones con múltiples hablantes en dariya; es el dominio con mayor error (34,85 % WER), por lo que conviene revisión humana posterior.
- Digitalización de patrimonio oral y folclore: transcripción de relatos tradicionales con un WER declarado de 27,54 %, útil para archivística y catalogación lingüística.
- Subtitulado de contenido audiovisual en dariya: generación de subtítulos para vídeo social, series o entrevistas, con edición manual de los segmentos de mayor error.
- Sistema de atención al cliente en dialecto argelino: transcripción de llamadas para análisis posterior de sentimiento o clasificación de tickets, aprovechando el bajo consumo de memoria del adaptador.
- Punto de partida para adaptación de dominio: el adaptador LoRA puede continuarse con datos de un dominio concreto (sanitario, legal, call center) sin reentrenar el backbone.
- Evaluación y corpus lingüístico: generación de transcripciones preliminares de audio en dariya para construir corpus etiquetados y medir variantes dialectales regionales.
- Despliegue en entornos con recursos limitados: con 267,7 M de parámetros totales y un repo de 0,1 GB, cabe en GPUs de consumo y en despliegues en edge o CPU para tareas por lotes.

## Benchmarks y rendimiento
Resultados declarados por el autor (WER de una sola ejecución, semilla no registrada, normalizador de dariya aplicado):

| Sistema | Pódcasts conversacionales | Narración expresiva | Folclore oral |
|---|---:|---:|---:|
| EL-ANKA-Lite (LoRA) | 34,85 % | 14,87 % | 27,54 % |
| `openai/whisper-small` sin adaptar | no medido | no medido | no medido |

No hay línea base emparejada en el mismo arnés de evaluación. Los benchmarks de texto `DZ-Eval`, `DZ-MMLU` y `MADAR` no cubren reconocimiento del habla y no aplican aquí.

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,6-1,2 GB en fp32/fp16 para los 267,7 M de parámetros, más el buffer de activaciones de Whisper-small para fragmentos de 30 s (del orden de 1-2 GB adicionales en inferencia por lotes pequeños).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 sobran para esta carga.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con 4 GB o más; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` + `peft` (vía oficial documentada), `pipeline` de `transformers`; vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EL-ANKA-Lite | 267,7 M (241,7 M + 26,0 M LoRA) | 30 s por fragmento | algerian-nlp-community-model-1.0 | Hugging Face (`algerian-nlp/EL-ANKA-Lite`) | WER 34,85 / 14,87 / 27,54 % |
| EL-ANKA (flagship) | Mayor capacidad (no detallado) | No disponible | No disponible | Hugging Face (`algerian-nlp/EL-ANKA`) | Mismo currículo de tres fases; mayor huella |
| `openai/whisper-small` | 244 M | 30 s por fragmento | MIT (upstream) | Hugging Face | No medido en los conjuntos argelinos del autor |

No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias
- Las métricas de WER provienen de una única ejecución sin semilla registrada y sin línea base no adaptada; el autor indica que la reproducción independiente está pendiente.
- Los tamaños de las particiones de test no están documentados, lo que dificulta validar la significación de los resultados.
- Incompatibilidad conocida: en `transformers 4.57.6`, `WhisperProcessor.from_pretrained` y `pipeline(...)` lanzan `AttributeError: 'list' object has no attribute 'keys'` porque `tokenizer_config.json` guarda `extra_special_tokens` como lista en lugar de diccionario; el extractor de características y los pesos del adaptador no se ven afectados.
- El rendimiento cae notablemente en habla conversacional con múltiples hablantes (34,85 % WER), por lo que la revisión humana es necesaria en ese dominio.
- Licencia comunitaria `algerian-nlp-community-model-1.0` con términos del modelo upstream; es obligatorio revisar las restricciones de uso comercial antes de producción.
- Fuera de alcance: síntesis de voz, generación de audio y otras modalidades.
- Solo está cubierta la dariya argelina; no hay garantía de rendimiento en otros dialectos árabes ni en árabe estándar.
- No se documentan sesgos específicos, pero al entrenar sobre 77.150 enunciados de origen limitado puede haber sesgo hacia determinados acentos, géneros o regiones argelinas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/algerian-nlp/EL-ANKA-Lite
- Adaptador insignia EL-ANKA: https://huggingface.co/algerian-nlp/EL-ANKA
- Licencia del modelo: https://huggingface.co/algerian-nlp/EL-ANKA-Lite/resolve/main/LICENSE-MODEL
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Modelo base `openai/whisper-small`: https://huggingface.co/openai/whisper-small
