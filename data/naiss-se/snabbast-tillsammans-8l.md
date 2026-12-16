# naiss-se/snabbast-tillsammans-8l

## Resumen

Snabbast Tillsammans 8L es un modelo de reconocimiento automático del habla (ASR) para sueco desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) dentro de la familia Tillsammans. Parte del encoder acústico de 32 capas de `KBLab/kb-whisper-large` (congelado) y poda el decoder de Whisper de 32 a 8 capas, destilando el modelo resultante mediante divergencia KL sobre logits del profesor.

El modelo está orientado a inferencia de baja latencia en clips individuales (`bs=1`) y a despliegues con VRAM limitada. Con 913,8 millones de parámetros totales, alcanza 63–71× RTFx en un solo clip y 323,7× RTFx en modo batched con VAD sobre una NVIDIA H100, procesando una hora de audio sueco en 11,1 segundos.

Su relevancia actual radica en que ofrece una alternativa estrictamente Apache 2.0 con mejor precisión en dialectos suecos (6,278 % WER en Klang Dialects) que `openai/whisper-large-v3-turbo` (12,604 %) a velocidad prácticamente idéntica, aunque sacrifica precisión en habla leída limpia frente al modelo base de 32 capas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con encoder de 32 capas congelado y decoder podado a 8 capas |
| Parámetros totales | 913.822.720 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s estándar de Whisper) |
| Tipos de cuantización | int8_float16 (CTranslate2), fp16, bfloat16 |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raíz del repo, transformers) y CTranslate2 (`ct2_fp16/`, faster-whisper) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper estándar pero con una poda agresiva del decoder: se conservan 8 de las 32 capas originales, inicializadas desde los índices `[0, 4, 9, 13, 18, 22, 27, 31]` del decoder de `KBLab/kb-whisper-large` (revisión "strict"). El encoder acústico de 32 capas permanece congelado durante todo el proceso.

El entrenamiento se realizó mediante destilación de conocimiento con encoder compartido y divergencia KL sobre soft logits en línea, con una función de pérdida combinada de `0.85 KL(T=2.0) + 0.15 CE` y un KL final de 0,246. Se utilizaron 252,4 horas de audio sueco con licencias abiertas: `KTH/nst` (CC0-1.0) y `KBLab/rixvox-v2` (CC-BY 4.0), empleando IDs de token exactos generados por el profesor. El entrenamiento se llevó a cabo en el supercomputador Berzelius de la Universidad de Linköping.

## Capacidades

- Transcripción de voz a texto en sueco, tanto en clips cortos como en grabaciones largas.
- Reconocimiento de dialectos regionales suecos con precisión superior a `openai/whisper-large-v3-turbo` (6,278 % vs 12,604 % WER en Klang Dialects).
- Inferencia batched con filtro VAD (Voice Activity Detection) para procesamiento de audio de larga duración.
- Decodificación con beam search (beam=5) y control de `condition_on_previous_text`.
- Compatible con dos stacks de inferencia: `transformers` (PyTorch) y `faster-whisper` (CTranslate2).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No soporta visión, audio generativo ni capacidades multimodales más allá de la transcripción.

## Casos de uso

- Transcripción de podcasts y grabaciones largas: con `BatchedInferencePipeline` y `vad_filter=True` a `batch_size=32`, una hora de audio se procesa en 11,1 segundos en H100, lo que permite indexar y buscar contenido de archivos de audio masivos.
- Subtitulado de vídeo en tiempo casi real: la latencia de 63–71× RTFx en clips individuales (`bs=1`) permite generar subtítulos suecos con retardo mínimo en flujos de streaming o edición.
- Atención al cliente telefónica: el modelo transcribe llamadas en sueco con un decoder de solo 8 capas, reduciendo coste de VRAM y latencia en despliegues con muchas instancias concurrentes en GPUs modestas.
- Investigación sociolingüística sobre dialectos: la precisión de 6,278 % WER en Klang Dialects lo hace adecuado para corpus de habla regional donde otros modelos Whisper fallan (12,604 % en whisper-large-v3-turbo).
- Despliegue en edge o VRAM limitada: al tener 913,8 M de parámetros y pesos CTranslate2 int8_float16, cabe en GPUs consumer y permite transcripción local en entornos sin acceso a la nube.
- Pipeline de accesibilidad para administración pública sueca: con licencia Apache 2.0 y datos de entrenamiento abiertos, es apto para generar transcripciones de actas, audiencias y documentos públicos sin restricciones de licencia.
- Anonimización y análisis de grabaciones médicas o legales: la transcripción rápida en local permite procesar audio sensible sin enviarlo a servicios externos.

## Benchmarks y rendimiento

Resultados publicados en la model card (NVIDIA H100, NAISS Berzelius):

| Modelo | Capas decoder | Tiempo por 1 hora | RTFx H100 (`bs=1` / 30m VAD) | FLEURS `sv_se` WER (CER) | Klang Dialects WER (CER) |
|---|---|---|---|---|---|
| `naiss-se/tillsammans` | 32L | 17,6 s | 24–28× / 204,5× | 4,815 % / 4,977 % | 2,288 % / 2,427 % |
| `naiss-se/snabbast-tillsammans-16l` | 16L | 13,6 s | 44–63× / 263,9× | 7,589 % (2,526 %) | 3,926 % (1,379 %) |
| **`naiss-se/snabbast-tillsammans-8l`** | **8L** | **11,1 s** | **63–71× / 323,7×** | 10,149 % (3,285 %) | **6,278 %** (2,041 %) |
| `openai/whisper-large-v3-turbo` (zero-shot) | 4L | 10,6 s | 67–79× / 340,0× | 8,778 % (2,561 %) | 12,604 % (4,456 %) |
| `KlangAI/pianissimo-sv` (0,6B FastConformer-TDT) | TDT | 5,0 s | 710–737× | 6,498 % (2,303 %) | 4,892 % (1,737 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en fp16/bf16 (913,8 M de parámetros × 2 bytes) más overhead de activaciones y buffers de audio; alrededor de 1 GB en int8_float16 con CTranslate2.
- GPU recomendadas: NVIDIA H100 para máximo throughput (323,7× RTFx en batched VAD); A100, L40S o RTX 4090 para producción; cualquier GPU con ≥2 GB de VRAM para inferencia en fp16.
- Cabe en GPUs consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria; también es viable en CPU con CTranslate2 int8.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (`ct2_fp16/`), `transformers` con `pipeline("automatic-speech-recognition")`, y en general cualquier runtime compatible con Whisper (WhisperX, whisper.cpp con conversión previa).
- Latencia y throughput: 11,1 s por hora de audio en H100 con `bs=32`, beam=5 y VAD; 63–71× RTFx en clips individuales (`bs=1`); 2,7× más rápido en latencia single-clip que el modelo base de 32 capas.

## Comparativa con modelos similares

| Modelo | Parámetros | Decoder | Contexto audio | WER FLEURS sv_se | WER Klang Dialects | Licencia |
|---|---|---|---|---|---|---|
| `naiss-se/snabbast-tillsammans-8l` | 913,8 M | 8L | 30 s | 10,149 % | 6,278 % | Apache 2.0 |
| `naiss-se/snabbast-tillsammans-16l` | no disponible | 16L | 30 s | 7,589 % | 3,926 % | Apache 2.0 |
| `naiss-se/tillsammans` | no disponible | 32L | 30 s | 4,815 % | 2,288 % | Apache 2.0 |
| `openai/whisper-large-v3-turbo` | 809 M | 4L | 30 s | 8,778 % | 12,604 % | MIT |
| `KlangAI/pianissimo-sv` | 0,6 B | TDT | no disponible | 6,498 % | 4,892 % | no disponible |

Frente a `openai/whisper-large-v3-turbo`, el modelo de NAISS mejora la precisión en dialectos suecos (6,278 % vs 12,604 % WER) con velocidad casi idéntica, pero es menos preciso en habla leída limpia (10,149 % vs 8,778 %). Frente a `KlangAI/pianissimo-sv`, el modelo de NAISS es más lento (11,1 s vs 5,0 s por hora) y menos preciso en FLEURS, aunque con licencia Apache 2.0 explícita y stack Whisper estándar.

## Limitaciones y advertencias

- Solo soporta sueco; no está entrenado ni evaluado para otros idiomas.
- La poda de 32 a 8 capas degrada el WER en habla leída limpia (10,149 % en FLEURS frente a 4,815 % del modelo base de 32 capas).
- En cargas batched en servidor H100 queda por debajo de la frontera empírica velocidad-calidad de `naiss-se/tillsammans` (20,8 s/h, 3,70 % WER medio) y de `KlangAI/pianissimo-sv` (6,4 s/h, 5,70 % WER medio).
- La evaluación se limita a FLEURS y Klang Dialects; no hay datos publicados sobre otros dominios (ruido, solapamiento de hablantes, audio telefónico de baja calidad).
- El entrenamiento se hizo con 252,4 horas de audio, un volumen reducido que puede limitar la generalización a acentos o dominios no representados.
- Riesgo de alucinación típico de Whisper en segmentos con silencio o ruido; se recomienda usar `vad_filter=True` y `condition_on_previous_text=False`.
- No dispone de datos de sesgo publicados más allá de la evaluación por dialectos.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero los datasets de entrenamiento (`KBLab/rixvox-v2` CC-BY 4.0) requieren atribución si se redistribuyen derivados del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/snabbast-tillsammans-8l
- Colección Tillsammans Swedish Speech Recognition: https://huggingface.co/collections/naiss-se/tillsammans-swedish-speech-recognition-6b15f0404e5f1f493787fd24
- Modelo base: https://huggingface.co/KBLab/kb-whisper-large
- Modelo de 32 capas de la familia: https://huggingface.co/naiss-se/tillsammans
- Modelo de 16 capas de la familia: https://huggingface.co/naiss-se/snabbast-tillsammans-16l
- Informe técnico: https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Dataset KTH/nst: https://huggingface.co/datasets/KTH/nst
- Dataset KBLab/rixvox-v2: https://huggingface.co/datasets/KBLab/rixvox-v2
- Modelo comparable de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
