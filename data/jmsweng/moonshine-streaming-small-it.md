# jmsweng/moonshine-streaming-small-it

## Resumen

moonshine-streaming-small-it es un ajuste fino en italiano del modelo de reconocimiento automatico del habla (ASR) moonshine-ai/moonshine-streaming-small, desarrollado por el usuario jmsweng. Se trata de un modelo de aproximadamente 140 millones de parametros orientado a la transcripcion de voz en tiempo real sobre hardware de borde (edge), con especial enfasis en su despliegue en dispositivos de bajos recursos como Raspberry Pi mediante el runtime cuantizado moonshine-voice en formato `.ort`.

El modelo parte de la familia Moonshine Streaming, disenada para decodificacion por streaming con baja latencia, y se ha reentrenado especificamente para italiano utilizando una combinacion de corpus publicos (Common Voice, VoxPopuli, FLEURS, YODAS2, MLS) y datos sinteticos generados con Kokoro y Piper. El resultado es un modelo compacto que logra un WER normalizado del 10,50% en FLEURS italiano y del 15,62% en Common Voice italiano, manteniendo el tokenizador base de 32k del modelo original.

Su relevancia actual radica en que ofrece ASR italiano de calidad razonable con un coste computacional minimo (0,7 GB de repo, ~138 MB en formato cuantizado), lo que lo hace adecuado para aplicaciones de voz embebidas, kioscos y asistentes locales sin dependencia de la nube. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine Streaming (encoder-decoder para ASR por streaming) |
| Parametros totales | 140.135.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Exportacion cuantizada en formato `.ort` (runtime moonshine-voice); pesos originales en safetensors |
| Idiomas soportados | Italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y `.ort` (moonshine-voice) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Moonshine Streaming del modelo base, un diseno encoder-decoder optimizado para transcripcion incremental de audio con baja latencia, pensado para ejecucion en dispositivos de borde. Conserva el tokenizador base de 32k del modelo original, lo que permite reutilizar el vocabulario y simplifica el ajuste fino. El modelo resultante tiene 140.135.224 parametros y se distribuye tanto en safetensors para `transformers` como en un runtime cuantizado `.ort` de aproximadamente 138 MB para `moonshine-voice`.

El entrenamiento se realizo en tres etapas segun la model card. La etapa 1 y el cooldown inicial usaron Common Voice italiano, VoxPopuli italiano, MLS y datos sinteticos de viaje/kiosco generados con Kokoro y Piper. La etapa 2 (`v2_small`, 25.000 pasos) empleo aproximadamente 1.648 horas de audio, incluyendo 1.000 horas de italiano espontaneo de `espnet/yodas2` pseudo-etiquetadas con `openai/whisper-large-v3-turbo` y filtradas por CER, junto con Common Voice, VoxPopuli, MLS ligero y voz sintetica de kiosco, aplicando normalizacion de numeros y aumentacion de ruido y sala. La etapa 3 (`v2_cooldown_small`, 3.000 pasos con learning rate 1e-5) fue un cooldown limpio de aproximadamente 888 horas que elimino MLS y redujo la aumentacion (400 h YODAS2, ~295 h Common Voice, ~52 h VoxPopuli, 140 h Kokoro/Piper).

## Capacidades

- Reconocimiento automatico del habla (ASR) en italiano, con soporte de decodificacion por streaming.
- Transcripcion de audio a 16 kHz con procesamiento via `AutoProcessor` y `MoonshineStreamingForConditionalGeneration`.
- Normalizacion de numeros (ITN) opcional que mejora ligeramente las metricas (WER 10,46% frente a 10,50% en FLEURS).
- Ejecucion en dispositivos de borde mediante el runtime `moonshine-voice` con pesos cuantizados `.ort`.
- Robustez ante ruido y condiciones de sala gracias a la aumentacion aplicada durante el entrenamiento.
- Capacidad de manejar habla espontanea (entrenado con 1.000 h de YODAS2 pseudo-etiquetado).
- No soporta tool calling, agentes, vision ni audio de entrada mas alla de la transcripcion; es un modelo puramente ASR.

## Casos de uso

- Transcripcion en tiempo real en dispositivos embebidos: el modelo puede ejecutarse en Raspberry Pi u otros dispositivos de borde con el runtime `.ort` (~138 MB), permitiendo subtitulado o dictado local sin conexion a la nube.
- Kioscos interactivos en italiano: los datos sinteticos de kiosco y viaje incluidos en el entrenamiento lo hacen adecuado para asistentes de atencion en espacios publicos con vocabulario acotado.
- Subtitulado de reuniones y videollamadas: su modo streaming y baja latencia permiten generar subtitulos incrementales en italiano durante conversaciones multi-turno.
- Transcripcion de audio de dominio publico: con WER del 15,62% en Common Voice, es util para indexar y buscar contenido hablado en italiano (podcasts, archivos de radio).
- Asistentes de voz locales con privacidad: al ejecutarse en local, evita enviar audio a servicios externos, adecuado para entornos sanitarios o legales.
- Preprocesamiento de datos de voz: puede usarse para pseudo-etiquetar o transcribir grandes volumenes de audio italiano en pipelines de datos, dado su bajo coste computacional.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en aplicaciones moviles o de escritorio con recursos limitados.

## Benchmarks y rendimiento

| Split / formato | WER normalizado | CER normalizado | WER bruto (mayusculas/puntuacion) |
|---|---:|---:|---:|
| FLEURS `it_it` test (857 clips) | 10,50% | 3,25% | 17,50% |
| FLEURS `it_it` test (+ ITN) | 10,46% | 3,23% | 17,49% |
| Common Voice `it` test (15.183 clips) | 15,62% | 5,49% | 20,18% |
| Common Voice `it` test (+ ITN) | 15,58% | 5,48% | 20,13% |
| `.ort` cuantizado en CPU (100 clips FLEURS) | 12,38% | 4,51% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (140 M de parametros); aproximadamente 138 MB en formato cuantizado `.ort`.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) para inferencia en `transformers`; el modelo tambien funciona en CPU.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos de borde como Raspberry Pi mediante `moonshine-voice`.
- Opciones de despliegue: `transformers` (PyTorch) con `MoonshineStreamingForConditionalGeneration`, runtime `moonshine-voice` con `Transcriber` y `ModelArch.SMALL_STREAMING` para `.ort`.
- Latencia y throughput: no disponibles de forma explicita; el diseno streaming y el tamano reducido sugieren baja latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER italiano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-streaming-small-it | 140 M | no disponible | 10,50% (FLEURS) / 15,62% (CV) | Apache 2.0 | Hugging Face |
| moonshine-ai/moonshine-streaming-small (base) | ~140 M | no disponible | no disponible (no afinado a italiano) | no disponible en la informacion | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otros modelos ASR italianos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta italiano; no es multilingue.
- El WER bruto con mayusculas y puntuacion es notablemente superior (17,50% en FLEURS, 20,18% en Common Voice), por lo que la salida sin normalizar puede requerir postprocesado.
- El modelo cuantizado `.ort` degrada el rendimiento (WER 12,38% frente a 10,50% en FLEURS).
- Riesgo de alucinacion y errores en audio con ruido extremo, acentos no representados o vocabulario tecnico fuera del dominio de entrenamiento.
- Parte del entrenamiento usa pseudo-etiquetado con Whisper large-v3-turbo, lo que puede propagar sesgos y errores sistematicos de ese modelo.
- La licencia Apache 2.0 aplica a los pesos afinados "where permitted"; deben revisarse las licencias de los datasets (FLEURS CC BY 4.0, Common Voice CC0, VoxPopuli CC0, YODAS2, Kokoro Apache 2.0, Piper por voz) para uso comercial.
- No es un modelo de proposito general: carece de capacidades de generacion de texto, codigo, vision o tool calling.
- No se publican datos sobre longitud de contexto ni limites de duracion de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmsweng/moonshine-streaming-small-it
- Modelo base: https://huggingface.co/moonshine-ai/moonshine-streaming-small
- Repositorio del pipeline de entrenamiento: https://github.com/jmsweng/moonshine_itialian_stt
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
