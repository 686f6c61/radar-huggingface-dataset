# gorilassss/opus-gold-hebrew-whisper-turbo

## Resumen

`gorilassss/opus-gold-hebrew-whisper-turbo` es un adaptador LoRA y un decodificador de 4 capas entrenados sobre `ivrit-ai/whisper-large-v3-turbo`, un modelo de reconocimiento automático del habla (ASR) especializado en hebreo. Lo desarrolla el usuario gorilassss y se publica bajo licencia Apache 2.0. El problema que aborda es la transcripción de hebreo espontáneo en condiciones de audio degradado, en particular audio que ha pasado por compresión VoIP con códecs libopus a tasas de 8, 12, 16 y 24 kbps.

El checkpoint combina un LoRA de rango 32 aplicado sobre las 8 capas superiores del encoder (con `split_l=24` y `lora_alpha=64.0`) y un decodificador completo de 4 capas, con un total de 809 millones de parámetros. El repositorio ocupa 0,2 GB y el archivo de pesos principal, `opus_gold_best.safetensors`, pesa 219 MB. Es relevante porque demuestra que un ajuste fino quirúrgico sobre un modelo base ya optimizado para hebreo puede mejorar la robustez frente a artefactos de compresión sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) con LoRA de rango 32 en las 8 capas superiores del encoder y decodificador completo de 4 capas |
| Parametros totales | 809 M (checkpoint del adaptador + decodificador de 4 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper large-v3-turbo, 30 s por segmento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`opus_gold_best.safetensors`, 219 MB) |

## Arquitectura y entrenamiento

El modelo parte de `ivrit-ai/whisper-large-v3-turbo`, un Whisper large-v3-turbo ajustado para hebreo. Sobre esa base se aplica un LoRA de rango 32 en las 8 capas superiores del encoder (`split_l=24`, `lora_alpha=64.0`) y se entrena por completo el decodificador de 4 capas (`dec_layers`). El entrenamiento utiliza hebreo espontáneo del conjunto `ivrit-ai/crowd-transcribe-v5`, junto con los dominios `coursera`, `campus` y `knesset`, y somete el audio a un ciclo real de ida y vuelta con el códec `libopus` a 8, 12, 16 y 24 kbps para simular condiciones de VoIP.

La función de pérdida es entropía cruzada pura sobre las etiquetas de referencia (`KD_ALPHA=0.0`, sin destilación de conocimiento) con un peso de EOS de 0,30 (`EOS_W=0.30`). Tras el entrenamiento se aplica un weight soup con `alpha=0.25` para promediar checkpoints. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en hebreo (transcripción de audio a texto).
- Transcripción robusta de audio comprimido con libopus a 8, 12, 16 y 24 kbps, orientada a escenarios VoIP.
- Manejo de hebreo espontáneo y de dominios específicos: conversacional (`crowd-transcribe-v5`), educativo (`coursera`, `campus`) y parlamentario (`knesset`).
- Modo de inferencia sin modelo de lenguaje (`b1` no LM) y modo con modelo de lenguaje de contexto (`+ 32L + 7B-Inst ctx=96`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de llamadas VoIP en hebreo: el modelo se entrenó con audio sometido a compresión libopus a 8-24 kbps, por lo que es adecuado para transcribir conversaciones telefónicas o de mensajería de voz con calidad degradada.
- Subtitulado de contenido educativo en hebreo: el entrenamiento incluye los dominios `coursera` y `campus`, lo que lo hace apto para transcribir clases y vídeos formativos.
- Actas de sesiones parlamentarias: el dominio `knesset` del entrenamiento permite transcribir grabaciones de debates con vocabulario institucional.
- Atención al cliente automatizada en hebreo: la transcripción de audio de entrada puede alimentar un pipeline posterior de comprensión y respuesta, con el modo `+ 32L + 7B-Inst ctx=96` para mejorar la coherencia del texto.
- Análisis de mensajes de voz en aplicaciones de mensajería: el benchmark `ivrit-ai/eval-whatsapp` evalúa precisamente este escenario, con un 6,52 % de error sin modelo de lenguaje.
- Despliegue en infraestructura de bajo coste: con 35,0× de tiempo real en una NVIDIA T4 en PyTorch eager fp16, es viable para transcripción en servidores con GPU de gama media.

## Benchmarks y rendimiento

| Benchmark | OPUS-GOLD-CE b1 (no LM) | + 32L + 7B-Inst ctx=96 | yoob-asr-pro-v1 (live LB) | stock turbo b1 |
|---|---:|---:|---:|---:|
| `ivrit-ai/eval-whatsapp` | 6,52 % (380/131/71) | 5,96 % (5F OOF = 6,15 %) | 6,6 % | 7,27 % |
| `ivrit-ai/eval-d1` | 4,68 % (a=1.0) | 4,33 % (225/172/38) | 4,4 % | 4,82 % |
| `google/fleurs/he` (792 clips) | 18,32 % (1785/462/271) | — | 15,9 % | 18,53 % |

Velocidad en modo `b1` sin modelo de lenguaje: 1.594× y 1.787× tiempo real en TPU v5p-8; 35,0× tiempo real en NVIDIA T4 con PyTorch eager fp16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa 219 MB en safetensors, pero requiere cargar el modelo base `ivrit-ai/whisper-large-v3-turbo` (809 M de parámetros) para funcionar.
- GPU recomendadas: NVIDIA T4 verificada (35,0× tiempo real en fp16 eager); TPU v5p-8 verificada (1.594×-1.787× tiempo real).
- Cabe en GPU de consumo: no se documenta, pero por tamaño (809 M de parámetros) es previsible que sí; no hay datos verificados en la información disponible.
- Opciones de despliegue: no se documentan explícitamente; el checkpoint es un safetensors de adaptador que requiere el modelo base Whisper, por lo que el despliegue pasa por cargarlo con la librería de Whisper o un runtime compatible con safetensors.
- Latencia y throughput: 35,0× tiempo real en T4 (fp16 eager PyTorch) y 1.594×-1.787× tiempo real en TPU v5p-8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval-whatsapp / eval-d1 / fleurs-he) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPUS-GOLD-CE (este modelo) | 809 M | No disponible | 6,52 % / 4,68 % / 18,32 % | Apache 2.0 | Hugging Face |
| yoob-asr-pro-v1 | No disponible | No disponible | 6,6 % / 4,4 % / 15,9 % | No disponible | Live leaderboard |
| stock turbo (`ivrit-ai/whisper-large-v3-turbo`) | 809 M | No disponible | 7,27 % / 4,82 % / 18,53 % | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: inherente a los modelos Whisper en segmentos de silencio o audio muy degradado; no se documenta mitigación específica.
- Limitaciones de idioma: el modelo está entrenado exclusivamente para hebreo (`he`); no se garantiza su funcionamiento en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `ivrit-ai/whisper-large-v3-turbo` y de los datasets de entrenamiento.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el 23 de diciembre de 2026; no hay evidencia de validación externa ni de mantenimiento continuado. El modo con modelo de lenguaje (`+ 32L + 7B-Inst ctx=96`) requiere un modelo adicional de 7B, lo que incrementa los requisitos de hardware. En `google/fleurs/he` el resultado (18,32 %) es peor que el de yoob-asr-pro-v1 (15,9 %).

## Enlaces

- Hugging Face: https://huggingface.co/gorilassss/opus-gold-hebrew-whisper-turbo
- Modelo base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/ivrit-ai/crowd-transcribe-v5
- Benchmark eval-whatsapp: https://huggingface.co/datasets/ivrit-ai/eval-whatsapp
- Benchmark eval-d1: https://huggingface.co/datasets/ivrit-ai/eval-d1
- Benchmark FLEURS: https://huggingface.co/datasets/google/fleurs
