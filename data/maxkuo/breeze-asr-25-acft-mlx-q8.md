# Maxkuo/Breeze-ASR-25-ACFT-mlx-q8

## Resumen

Breeze-ASR-25-ACFT-mlx-q8 es una adaptación del modelo de reconocimiento automático del habla (ASR) Breeze-ASR-25 de MediaTek Research, desarrollada por Maxkuo y publicada en Hugging Face. Se trata de un fine-tuning con la técnica ACFT (audio-context fine-tuning) que permite al codificador de audio operar sobre una ventana corta (longitud del audio más 6 segundos, con un mínimo de 10 segundos) en lugar de rellenar siempre hasta los 30 segundos que exige la arquitectura Whisper estándar. El objetivo es reducir la latencia de dictado en Apple Silicon y mejorar la precisión en enunciados cortos.

El modelo parte de Breeze-ASR-25, un modelo basado en la arquitectura Whisper de OpenAI orientado a mandarín de Taiwán e inglés, y se distribuye en formato MLX cuantizado a 8 bits para su ejecución en hardware de Apple (chips M-series). El repositorio ocupa 1,6 GB e incluye únicamente los pesos en `weights.safetensors` y el `config.json` con los parámetros de cuantización.

Es relevante ahora porque aborda un problema práctico concreto: la decodificación de Whisper siempre rellena la entrada hasta 30 segundos, lo que penaliza la latencia en dictados cortos. Esta variante demuestra que es posible truncar el codificador sin degradar la precisión en mandarín, a costa de sacrificar rendimiento en inglés y en grabaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (Breeze-ASR-25) con codificador truncable vía ACFT |
| Parametros totales | no disponible (pesos de 1.644.525.304 bytes en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio truncada: audio + 6 s, mínimo 10 s (frente a 30 s estándar); máximo 1500 posiciones de 20 ms |
| Tipos de cuantizacion | 8 bits, group size 64, atención fusionada |
| Idiomas soportados | zh (mandarín de Taiwán), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado a 8 bits |
| Libreria | mlx, mlx-whisper 0.4.3 |
| Modelo base | MediaTek-Research/Breeze-ASR-25 (revision cffe7ccb404d) |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper empleada por Breeze-ASR-25. La innovación principal es el fine-tuning ACFT (audio-context fine-tuning), implementado mediante destilación automática (self-distillation): el profesor son los mismos pesos con el adaptador desactivado y el codificador rellenado a 30 segundos, mientras que el estudiante ve solo el audio más un margen aleatorio (de 0 a max(320, 525 − audio) posiciones de 20 ms), y el 100% del tiempo completo en un 25% de los casos. La pérdida es el error cuadrático medio entre los estados ocultos del decodificador de cada capa. El teacher forcing utiliza las transcripciones propias de Breeze-ASR-25 (aproximadamente un 6% con timestamps), por lo que no se requieren etiquetas humanas.

El ajuste se realizó con LoRA de rango 32 y alpha 64 sobre las capas de self-attention, cross-attention y feed-forward del codificador y el decodificador, con learning rate 1e-4, 8 enunciados por actualización y una pasada sobre 9.140 enunciados: 7.982 enunciados cortos (6,6 h) de Common Voice 19 zh-TW, ASCEND y NTUML2021, más 1.158 segmentos de clase de NTUML2021 de 15 a 28 segundos (8,2 h). El entrenamiento se llevó a cabo en una única RTX 5090. Posteriormente, el modelo se fusionó con Breeze-ASR-25 y se convirtió con `whisper/convert.py` de ml-explore/mlx-examples usando `-q --q-bits 8 --q-group-size 64`.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán (zh-TW) e inglés.
- Decodificación de enunciados cortos con ventana de codificador truncada, sin timestamps.
- Reducción de latencia en dictado: mediana de 0,31 s frente a 0,58 s del original en 20 frases de dictado leídas.
- Mejora de precisión en enunciados cortos: en ASCEND, enunciados menores de 2 s bajan de 29,40 a 25,32 de tasa de error.
- Ejecución nativa en Apple Silicon mediante MLX con pesos de 8 bits y atención fusionada.
- No soporta timestamps en el modo truncado; el pipeline estándar `mlx_whisper.transcribe` siempre rellena a 30 s, por lo que se requiere invocar el codificador manualmente.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del ASR.

## Casos de uso

- Dictado por voz en aplicaciones de macOS/iOS: el modelo procesa enunciados cortos con una ventana de audio + 6 s (mínimo 10 s), reduciendo la latencia a aproximadamente la mitad (0,31 s de mediana) frente al Whisper estándar, lo que mejora la experiencia en entrada de texto por voz.
- Transcripción de comandos de voz cortos en asistentes locales: al no requerir relleno a 30 s, el consumo de cómputo y la latencia se ajustan a la duración real del comando, adecuado para interacciones de una sola frase.
- Subtitulado en tiempo real de intervenciones breves en mandarín de Taiwán: útil en herramientas de accesibilidad o kioscos donde las locuciones son de pocos segundos y se necesita respuesta inmediata.
- Procesamiento por lotes de audios cortos en local: para pipelines que transcriben miles de clips de menos de 5 s en un Mac con chip M-series, el truncado reduce el coste computacional por clip.
- Prototipado de ASR en investigación sobre Apple Silicon: sirve como referencia para estudiar el efecto del truncado del codificador en la precisión, con métricas publicadas sobre ASCEND, Common Voice 19 zh-TW y GigaSpeechBench.
- Evaluación comparativa de técnicas ACFT: el modelo y su código de uso permiten reproducir el experimento de destilación y medir la degradación en inglés o en grabaciones largas frente al modelo base.

## Benchmarks y rendimiento

Resultados medidos en un Apple M5 MacBook Air (16 GB), mlx 0.32.4, mlx-whisper 0.4.3, pesos de 8 bits, atención fusionada, `language="zh"`, decodificación greedy. La tasa de error cuenta un carácter chino o una palabra inglesa como un token. El intervalo de confianza es del 95% por bootstrap.

| Conjunto de prueba | Original, rellenado a 30 s | Este modelo, truncado, sin timestamps | Diferencia (IC 95%) |
|---|---|---|---|
| 20 frases de dictado leídas, latencia (mediana) | 0,58 s | 0,31 s | no disponible |
| 20 frases de dictado leídas, tasa de error | 4,91% | 4,65% | no disponible |
| ASCEND test, cada tercer enunciado (439) | 16,23 | 15,55 | −0,68 (−1,65 a +0,25) |
| de los cuales menores de 2 s (223) | 29,40 | 25,32 | −4,08 (−7,74 a −0,93) |
| Common Voice 19 zh-TW (400) | 8,04 | 7,13 | −0,91 (−1,96 a −0,06) |
| GigaSpeechBench Mandarin (400) | 10,60 | 10,51 | −0,09 (−0,44 a +0,24) |
| Legislative Yuan IVOD, sustituciones + eliminaciones (289) | 4,95 | 5,09 | +0,14 (−0,08 a +0,37) |
| Inglés, media de Common Voice, speechocean762, AMI (3 × 200) | 20,09 | 20,20 | +0,11 |

El truncado del Breeze-ASR-25 original de la misma forma no funciona: sin timestamps repite frases completas (tasa de error de 19,1% en 20 frases); con timestamps requiere una regla de parada adicional y los enunciados cortos empeoran.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1,6 GB para los pesos de 8 bits; el modelo cabe holgadamente en la memoria unificada de cualquier Mac con chip M-series.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4, M5) mediante MLX; el autor midió en un M5 MacBook Air de 16 GB.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon; no está pensado para GPU NVIDIA/AMD en este formato MLX.
- Opciones de despliegue: MLX y mlx-whisper 0.4.3; el pipeline `mlx_whisper.transcribe` no permite la ventana truncada, por lo que hay que invocar el codificador manualmente según el código de la model card.
- Latencia: mediana de 0,31 s en 20 frases de dictado leídas (frente a 0,58 s del original a 30 s). Throughput no disponible.
- Entrenamiento: una RTX 5090 (no es requisito de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breeze-ASR-25-ACFT-mlx-q8 (este) | no disponible | audio + 6 s (mín. 10 s), sin timestamps | zh, en | Apache 2.0 | Hugging Face, formato MLX 8 bits |
| MediaTek-Research/Breeze-ASR-25 | no disponible | 30 s estándar | zh, en | Apache 2.0 | Hugging Face |
| Maxkuo/Breeze-ASR-25-mlx-q8 | no disponible | 30 s estándar | zh, en | Apache 2.0 | Hugging Face, MLX 8 bits |
| Whisper (OpenAI) | variable según variante | 30 s estándar | multilingüe | MIT | Hugging Face, múltiples formatos |

La comparativa se limita a las variantes derivadas del mismo modelo base y a Whisper, ya que no se dispone de datos de benchmarks frente a otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse para grabaciones largas ni reuniones: en la ruta estándar de 30 s el inglés empeora respecto al original (Common Voice English +1,19, speechocean762 +1,25 puntos, ambos significativos); el mandarín se mantiene cercano (una sesión de AliMeeting de 27,6 min: 16,18 → 15,92 CER).
- Con la ventana truncada, los enunciados de más de 5 s pueden perder una palabra al inicio o al final (ASCEND ≥ 5 s: +1,02, no significativo).
- Las 20 frases de dictado fueron leídas por un solo hablante con un solo micrófono; no se probaron habla espontánea ni otros Macs.
- El pipeline estándar `mlx_whisper.transcribe` siempre rellena a 30 s; usar la ventana corta exige código manual y gestión explícita de la caché MLX (`mx.clear_cache()`) para evitar crecimiento de memoria.
- No soporta timestamps en el modo truncado.
- Riesgo de alucinación y repetición de frases si se trunca sin el fine-tuning ACFT (el original truncado repite frases completas con tasa de error del 19,1%).
- Licencia Apache 2.0, igual que el modelo base; permite uso comercial con las condiciones de dicha licencia.
- Solo cubre zh (mandarín de Taiwán) e inglés; no hay soporte para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Breeze-ASR-25-ACFT-mlx-q8
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Variante MLX del modelo base: https://huggingface.co/Maxkuo/Breeze-ASR-25-mlx-q8
- Repositorio ACFT: https://github.com/futo-org/whisper-acft
- Repositorio MLX Examples (script de conversión): https://github.com/ml-explore/mlx-examples
