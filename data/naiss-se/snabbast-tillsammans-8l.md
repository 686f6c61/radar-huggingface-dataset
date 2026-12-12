# naiss-se/snabbast-tillsammans-8l

## Resumen

Snabbast Tillsammans 8L es un modelo de reconocimiento automático del habla (ASR) especializado en sueco, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) dentro de la familia Tillsammans. Se construye a partir de `KBLab/kb-whisper-large` congelando su codificador acústico de 32 capas y podando el decodificador de 32 a 8 capas, lo que reduce drásticamente el coste computacional manteniendo una calidad competitiva en dialectos regionales suecos.

El modelo resuelve el problema de la transcripción de audio sueco de baja latencia en entornos con recursos limitados. Con 913,8 millones de parámetros y licencia Apache 2.0, ofrece una alternativa estrictamente abierta a `openai/whisper-large-v3-turbo`, superándolo en precisión sobre dialectos (6,278 % WER frente a 12,604 %) a velocidad prácticamente idéntica.

Es relevante ahora porque combina destilación por divergencia KL sobre un codificador compartido con una poda agresiva del decodificador, y porque distribuye pesos tanto en formato `transformers` como en CTranslate2 listo para `faster-whisper`. Está pensado para inferencia de un solo clip y despliegues con VRAM ajustada, no para cargas por lotes en servidores de altas prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con decodificador podado a 8 capas |
| Parametros totales | 913.822.720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio Whisper de 30 s por segmento) |
| Tipos de cuantizacion | int8_float16 (CTranslate2), fp16, bfloat16 |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 en `ct2_fp16/` |

## Arquitectura y entrenamiento

El modelo parte de `KBLab/kb-whisper-large` (revision "strict") y congela su codificador acústico de 32 capas. El decodificador se poda 4× (de 32 a 8 capas), inicializadas a partir de las capas `[0, 4, 9, 13, 18, 22, 27, 31]` del profesor. El entrenamiento se realiza mediante destilación con divergencia KL sobre logits suavizados con codificador compartido en línea, combinando `0.85 · KL(T=2.0) + 0.15 · CE`, alcanzando un KL final de 0,246. Se usan los IDs de token exactos generados por el profesor.

El conjunto de destilación comprende 252,4 horas de habla sueca con licencia abierta: `KTH/nst` (CC0-1.0) y `KBLab/rixvox-v2` (CC-BY 4.0). No se menciona RLHF ni DPO. La innovación principal es la combinación de congelación del codificador con poda severa del decodificador y destilación KL, que permite conservar la representación acústica del profesor mientras se reduce el coste de decodificación. El modelo se ha ejecutado en el sistema Berzelius (NSC, Universidad de Linköping) con financiación de la Knut and Alice Wallenberg Foundation.

## Capacidades

- Transcripción de voz a texto en sueco (`automatic-speech-recognition`).
- Reconocimiento robusto de dialectos regionales suecos (evaluado en Klang Dialects).
- Inferencia de un solo clip de baja latencia (63–71× RTFx en H100 con `bs=1`).
- Procesamiento por lotes de audio largo con VAD (323,7× RTFx, 1 hora en 11,1 s en H100).
- Compatible con `faster-whisper` (CTranslate2) y con el pipeline `transformers`.
- Soporte de `beam_size` configurable y `condition_on_previous_text`.
- No soporta tool calling, agentes, visión, audio de entrada más allá de ASR ni modo thinking.
- Capacidad multilingüe limitada al sueco.

## Casos de uso

- Transcripción de podcasts y programas de radio suecos: con `BatchedInferencePipeline` y `vad_filter=True` se procesa una hora de audio en torno a 11 s en una H100, lo que permite indexar archivos completos de forma casi interactiva.
- Subtitulado en directo de baja latencia: la inferencia `bs=1` a 63–71× RTFx en H100 permite generar subtítulos con retardo de pocos segundos en retransmisiones suecas.
- Despliegue en GPU de consumo con VRAM limitada: al tener 913,8 M de parámetros y pesos CTranslate2 `int8_float16`, cabe en tarjetas de gama media y permite transcripción local sin depender de la nube.
- Atención al cliente y centros de contacto en sueco: transcripción de llamadas grabadas para análisis de calidad, cumplimiento y búsqueda, con buena tolerancia a acentos regionales gracias a su rendimiento en Klang Dialects.
- Investigación lingüística y dialectología: la mejora frente a `whisper-large-v3-turbo` en dialectos (6,278 % frente a 12,604 % WER) lo hace útil para corpus de habla regional sueca.
- Accesibilidad y documentación médica o administrativa: dictado y transcripción de notas de voz en sueco con un modelo de licencia Apache 2.0 que puede integrarse en productos comerciales sin restricciones de licencia.
- Preprocesado de pipelines de NLP en sueco: conversión de archivos de audio a texto para alimentar sistemas de búsqueda, resumen o clasificación.

## Benchmarks y rendimiento

Resultados publicados por el autor en NVIDIA H100 (sistema Berzelius):

| Modelo | Capas decodificador | Tiempo por 1 hora | RTFx H100 (`bs=1` / VAD 30m) | FLEURS `sv_se` WER (CER) | Klang Dialects WER (CER) |
|---|---|---|---|---|---|
| `naiss-se/tillsammans` | 32L | 17,6 s | 24–28× / 204,5× | 4,815 % / 4,977 % | 2,288 % / 2,427 % |
| `naiss-se/snabbast-tillsammans-16l` | 16L | 13,6 s | 44–63× / 263,9× | 7,589 % (2,526 %) | 3,926 % (1,379 %) |
| `naiss-se/snabbast-tillsammans-8l` | 8L | 11,1 s | 63–71× / 323,7× | 10,149 % (3,285 %) | 6,278 % (2,041 %) |
| `openai/whisper-large-v3-turbo` (zero-shot) | 4L | 10,6 s | 67–79× / 340,0× | 8,778 % (2,561 %) | 12,604 % (4,456 %) |
| `KlangAI/pianissimo-sv` (0,6B FastConformer-TDT) | TDT | 5,0 s | 710–737× | 6,498 % (2,303 %) | 4,892 % (1,737 %) |

## Requisitos de hardware

- VRAM estimada: en torno a 2 GB con CTranslate2 `int8_float16` (913,8 M de parámetros), aproximadamente 1,8 GB en fp16 y cerca de 3,7 GB en bfloat16 con `transformers`.
- GPU recomendadas: NVIDIA H100 para máximas prestaciones (323,7× RTFx con VAD y `bs=32`); A100 válida para producción; RTX 4090 y RTX 3090 sobradas para inferencia de un solo clip.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070 y superiores; también en GPUs con 4–6 GB usando `int8_float16`.
- Opciones de despliegue: `faster-whisper` con CTranslate2 (recomendado, carpeta `ct2_fp16/`), `transformers` con `pipeline("automatic-speech-recognition")`, y potencialmente servidores compatibles con CTranslate2. No se menciona soporte explícito de vLLM, Ollama o TGI.
- Latencia y throughput: 63–71× RTFx con `bs=1` y beam 5; 323,7× RTFx con VAD y `bs=32` en H100 (1 hora de audio en 11,1 s). En `transformers` con bfloat16 la latencia será mayor que en CTranslate2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER Klang Dialects | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/snabbast-tillsammans-8l` | 913,8 M | 30 s por segmento | 6,278 % | Apache 2.0 | Hugging Face (safetensors + CTranslate2) |
| `openai/whisper-large-v3-turbo` | ~809 M | 30 s por segmento | 12,604 % | MIT | Hugging Face, OpenAI |
| `naiss-se/snabbast-tillsammans-16l` | no disponible | 30 s por segmento | 3,926 % | Apache 2.0 | Hugging Face |
| `KlangAI/pianissimo-sv` | 0,6 B | no disponible | 4,892 % | no disponible | Hugging Face |

Frente a `whisper-large-v3-turbo`, el modelo ofrece menos de la mitad de WER en dialectos a velocidad similar. Frente a la variante de 16 capas de la misma familia, pierde precisión (6,278 % frente a 3,926 % en dialectos; 10,149 % frente a 7,589 % en FLEURS) pero gana velocidad. Frente a `pianissimo-sv`, es más lento pero con licencia Apache 2.0 explícita y pesos Whisper estándar.

## Limitaciones y advertencias

- Solo soporta sueco; no debe usarse para otros idiomas.
- La poda de 32 a 8 capas degrada el WER en habla leída limpia: 10,149 % en FLEURS frente a 4,815 % del modelo de 32 capas `kb-whisper@strict`.
- En cargas por lotes en H100 queda por debajo de la frontera empírica velocidad-calidad de `naiss-se/tillsammans` (32 capas) y de `KlangAI/pianissimo-sv`; no es la mejor opción para servidores de altas prestaciones.
- La evaluación se limita a FLEURS y Klang Dialects; no se han publicado resultados en otros conjuntos.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en segmentos con silencio o ruido; se recomienda usar VAD y `condition_on_previous_text=False`.
- Sesgos no documentados en la model card; el entrenamiento usa `KTH/nst` y `KBLab/rixvox-v2`, con posibles sesgos de dominio y de hablantes.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar las licencias de los datasets de destilación (CC0-1.0 y CC-BY 4.0) si se redistribuye el modelo.
- No dispone de tool calling, agentes, visión ni modo thinking; es exclusivamente ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/snabbast-tillsammans-8l
- Colección Tillsammans Swedish Speech Recognition: https://huggingface.co/collections/naiss-se/tillsammans-swedish-speech-recognition-6b15f0404e5f1f493787fd24
- Modelo de 32 capas: https://huggingface.co/naiss-se/tillsammans
- Modelo de 16 capas: https://huggingface.co/naiss-se/snabbast-tillsammans-16l
- Modelo base: https://huggingface.co/KBLab/kb-whisper-large
- Informe técnico: https://huggingface.co/naiss-se/tillsammans/blob/main/paper/tillsammans_paper.pdf
- Dataset KTH/nst: https://huggingface.co/datasets/KTH/nst
- Dataset KBLab/rixvox-v2: https://huggingface.co/datasets/KBLab/rixvox-v2
- Modelo de referencia OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo comparado KlangAI: https://huggingface.co/KlangAI/pianissimo-sv
