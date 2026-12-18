# debdut/whisper-tiny-jpn-32768-fp16

## Resumen

`whisper-tiny-jpn-32768-fp16` es una conversión a MLX en precisión FP16 del modelo `alphaedge-ai/whisper-tiny-jpn-32768`, un Whisper tiny ajustado para reconocimiento automático del habla (ASR) en japonés con un vocabulario recortado de 32.768 tokens. Lo publica el usuario `debdut` en Hugging Face y está pensado para ejecutarse en hardware Apple mediante la librería MLX, con un peso total de 30,43 millones de parámetros y un fichero `model.safetensors` de 60,87 MB.

El modelo conserva las capacidades del Whisper tiny original adaptadas al japonés: segmentación automática en bloques de 30 segundos, marcas de tiempo con resolución de 0,02 s, prompts de contexto mediante la etiqueta `startofprev`, sesgo de logits por hotwords y modo streaming con troceado configurable. La conversión a FP16 en MLX busca reducir el tiempo de carga y aumentar el throughput respecto a la versión original en PyTorch sobre MPS o CPU.

Su relevancia es acotada: se trata de un modelo muy pequeño (tiny) orientado a transcripción de japonés en entornos locales con Apple Silicon, no a un modelo de propósito general. La licencia Apache 2.0 facilita su integración en productos, aunque la precisión medida en el benchmark incluido en la model card es muy baja (WER del 109,09 %), lo que limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato MLX |
| Parametros totales | 30.427.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | FP16 (sin cuantizar); no se documentan otras variantes |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 60,87 MB (`model.safetensors`), 65,11 MB totales en el repo |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint `alphaedge-ai/whisper-tiny-jpn-32768`, que a su vez deriva de la arquitectura Whisper tiny de OpenAI (encoder-decoder transformer con atención completa). El vocabulario se ha recortado a 32.768 tokens, lo que reduce el tamaño del embedding y de la cabeza de salida respecto al Whisper tiny estándar (51.865 tokens). La model card no documenta el proceso de entrenamiento, el volumen de datos, la composición del dataset ni si hubo ajuste fino supervisado, RLHF o DPO; tampoco detalla el proceso de recorte del vocabulario.

La innovación técnica destacable respecto al checkpoint original es la conversión a MLX en FP16, que según el benchmark del autor reduce el tiempo de carga de 0,448 s (PyTorch float16 en MPS) a 0,049 s y aumenta el RTFx de 48,73x a 61,16x, con un pico de memoria de 121,63 MB. El modelo conserva los IDs de configuración de generación para japonés (`<|ja|>`: 31169, `transcribe`: 31262, `translate`: 31261), el troceado automático de 30 s, el modo streaming con `Model.stream()` y `--chunk-sec` (5,0 s por defecto), marcas de tiempo con resolución de 0,02 s, condicionamiento por contexto con la etiqueta `startofprev` y sesgo de logits por hotwords.

## Capacidades

- Reconocimiento automático del habla en japonés (kanji, hiragana, katakana y romaji).
- Transcripción y traducción (IDs de tarea `transcribe` y `translate` presentes en `generation_config.json`).
- Segmentación automática de audio largo en bloques de 30 s.
- Marcas de tiempo por segmento con resolución de 0,02 s (`--timestamps`).
- Modo streaming con troceado configurable (`--stream`, `--chunk-sec`).
- Condicionamiento por prompt de contexto (`--context`, etiqueta `startofprev`).
- Sesgo de logits mediante hotwords (`--hotwords`).
- Interfaz CLI (`infer_mlx.py`) y API Python (`Model.load`, `Model.transcribe`, `Model.stream`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local de notas de voz en japonés en macOS con Apple Silicon: el modelo cabe en 121,63 MB de pico de memoria y carga en 0,049 s, lo que permite procesar clips cortos de forma interactiva sin GPU dedicada.
- Subtitulado de vídeo en japonés con marcas de tiempo: la resolución de 0,02 s por segmento permite generar ficheros de subtítulos sincronizados a partir de audio de hasta 30 s por bloque.
- Dictado en aplicaciones de escritorio: la API Python (`Model.transcribe`) se integra en un pipeline de captura de micrófono con troceado de 5 s en modo streaming.
- Preprocesado de audio para búsqueda o indexación: transcripción por lotes de grabaciones en japonés para alimentar un índice de texto, aceptando la baja precisión como coste de un modelo de 30 M de parámetros.
- Sesgo de vocabulario en dominios concretos: el uso de `--hotwords` y `--context` permite priorizar términos técnicos o nombres propios en transcripciones de reuniones o soporte.
- Prototipado y evaluación de pipelines ASR: el benchmark incluido (8 muestras de FLEURS en japonés, 90,90 s de audio) sirve como referencia reproducible para comparar conversiones MLX frente a PyTorch en MPS y CPU.
- Traducción aproximada de audio japonés a texto en otro idioma: la tarea `translate` está configurada en `generation_config.json`, aunque la calidad no está medida en la información disponible.

## Benchmarks y rendimiento

Datos del benchmark incluido en la model card (8 muestras `ja` de FLEURS, 90,90 s de audio):

| Variante | Carga (s) | Memoria pico (MB) | RTFx | WER % | CER % |
|---|---:|---:|---:|---:|---:|
| Original HF (`float16`, MPS) | 0,448 | no disponible | 48,73x | 109,09 % | 142,89 % |
| Original HF (`float32`, CPU) | 0,282 | no disponible | 16,36x | 109,09 % | 142,37 % |
| MLX FP16 | 0,049 | 121,63 | 61,16x | 109,09 % | 142,63 % |

El WER del 109,09 % y el CER del 142,63 % indican que la salida del modelo es prácticamente inutilizable para transcripción fiable en ese conjunto de evaluación: un WER superior al 100 % implica más errores que palabras de referencia. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el pico de memoria medido en el benchmark es de 121,63 MB en MLX FP16.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3 y superiores) con soporte MLX; no se documentan GPU NVIDIA ni AMD.
- Cabe en cualquier GPU de consumo con creces por tamaño (30,43 M de parámetros, 60,87 MB de pesos), pero el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: librería MLX con `infer_mlx.py` (CLI y API Python); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx de 61,16x en MLX FP16, 48,73x en PyTorch float16 sobre MPS y 16,36x en PyTorch float32 sobre CPU, según el benchmark del autor.
- Tiempo de carga: 0,049 s en MLX FP16 frente a 0,448 s en PyTorch float16/MPS y 0,282 s en PyTorch float32/CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `debdut/whisper-tiny-jpn-32768-fp16` | 30,43 M | Ventanas de audio de 30 s | WER 109,09 %, CER 142,63 % (FLEURS ja) | Apache 2.0 | Hugging Face, formato MLX |
| `alphaedge-ai/whisper-tiny-jpn-32768` | 30,43 M | Ventanas de audio de 30 s | WER 109,09 %, CER 142,89 % (float16/MPS) | no disponible en la información | Hugging Face |
| Whisper tiny original (OpenAI) | ~39 M | Ventanas de audio de 30 s | no disponible en la información | MIT | Hugging Face, múltiples formatos |
| Whisper small / medium (OpenAI) | 244 M / 769 M | Ventanas de audio de 30 s | no disponible en la información | MIT | Hugging Face, múltiples formatos |

La comparativa se limita a los datos disponibles: no se han publicado cifras de rendimiento de los modelos de OpenAI en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Precisión muy baja: WER del 109,09 % y CER del 142,63 % en el benchmark del autor sobre FLEURS en japonés, lo que desaconseja su uso en producción sin una evaluación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado en la model card; en modelos Whisper tiny es habitual en audio con ruido o silencios, pero no hay datos específicos para esta conversión.
- Limitaciones de idioma: solo japonés (`ja`); no se documenta soporte multilingüe.
- Limitaciones de contexto: ventanas de audio de 30 s; el audio más largo se trocea automáticamente, con posible pérdida de coherencia entre bloques.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Dependencia de plataforma: el formato MLX está orientado a Apple Silicon; para otros entornos habría que usar el checkpoint original en PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.
- El proceso de recorte del vocabulario a 32.768 tokens y su impacto en la calidad no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/whisper-tiny-jpn-32768-fp16
- Checkpoint original: https://huggingface.co/alphaedge-ai/whisper-tiny-jpn-32768
