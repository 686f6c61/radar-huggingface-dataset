# Maxkuo/Breeze-ASR-25-ACFT-mlx-q8

## Resumen

Breeze-ASR-25-ACFT-mlx-q8 es un modelo de reconocimiento automático del habla (ASR) derivado de MediaTek-Research/Breeze-ASR-25, fine-tuneado mediante audio-context fine-tuning (ACFT) y convertido a formato MLX con cuantización de 8 bits por el usuario Maxkuo. Su propósito es permitir que el codificador (encoder) de Whisper procese únicamente una ventana corta (la duración del audio más 6 segundos, con un mínimo de 10 segundos) en lugar de rellenar siempre la entrada hasta los 30 segundos estándar, lo que reduce aproximadamente a la mitad la latencia de dictado en Apple Silicon y mejora la precisión en enunciados cortos.

El modelo está orientado a dictado y transcripción de enunciados breves en mandarín de Taiwán e inglés, ejecutándose localmente en hardware de Apple mediante la librería MLX. No está pensado para grabaciones largas ni reuniones: en ese caso debe usarse el modelo base original Breeze-ASR-25. La licencia es CC-BY-SA-4.0 y el repositorio ocupa 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptadores LoRA fusionados y fine-tuning ACFT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio variable: duración del audio + 6 s, mínimo 10 s, máximo 30 s (1500 posiciones de 20 ms) |
| Tipos de cuantizacion | 8 bits, group size 64 (MLX) |
| Idiomas soportados | zh (mandarín de Taiwán), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (MLX), 1.644.525.304 bytes |

## Arquitectura y entrenamiento

El modelo parte de MediaTek-Research/Breeze-ASR-25 (revisión `cffe7ccb404d`) y aplica ACFT (audio-context fine-tuning) mediante auto-destilación. El profesor es el mismo modelo con el adaptador desactivado y el codificador rellenado a 30 segundos; el estudiante ve solo el audio más un margen aleatorio (de 0 a max(320, 525 − audio) posiciones de 20 ms), y en un 25% de los casos la ventana completa de 30 segundos. La pérdida es el error cuadrático medio entre los estados ocultos del decodificador de cada capa, usando teacher forcing con las transcripciones propias de Breeze-ASR-25 (aproximadamente el 6% con timestamps), sin necesidad de etiquetas humanas.

El fine-tuning emplea LoRA de rango 32 y alpha 64 sobre las capas de self-attention, cross-attention y feed-forward del codificador y del decodificador, con learning rate 1e-4, 8 enunciados por actualización y una pasada sobre 9.140 enunciados: 7.982 enunciados cortos (6,6 h) procedentes de Common Voice 19 zh-TW, ASCEND y NTUML2021, más 1.158 segmentos de clase de NTUML2021 de 15 a 28 segundos (8,2 h). El entrenamiento se realizó en una RTX 5090. Posteriormente se fusionaron los adaptadores y se convirtió el modelo con `whisper/convert.py` de ml-explore/mlx-examples usando `-q --q-bits 8 --q-group-size 64`.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán y en inglés.
- Decodificación de enunciados cortos con ventana de codificador truncada (audio + 6 s, mínimo 10 s), sin timestamps.
- Modo de decodificación greedy con `language="zh"` o `language="en"` y temperatura 0.
- Ejecución local en Apple Silicon mediante MLX (mlx-whisper 0.4.3, mlx 0.32.4).
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción de voz.
- No está diseñado para transcripción de grabaciones largas ni reuniones.

## Casos de uso

- Dictado por voz en macOS/iOS: el modelo transcribe enunciados cortos con una latencia mediana de 0,31 s frente a 0,58 s del modelo original, lo que lo hace adecuado para entrada de texto por voz en aplicaciones nativas de Apple Silicon.
- Asistentes de voz de turno corto: integración en interfaces conversacionales donde cada intervención del usuario dura pocos segundos y se requiere respuesta inmediata sin esperar el procesamiento de una ventana completa de 30 s.
- Transcripción de notas de voz breves: mensajes de audio de mensajería o notas rápidas en mandarín de Taiwán, donde la ventana truncada reduce el coste computacional y mejora la precisión en enunciados de menos de 2 segundos (reducción de error de 2,11 puntos en ASCEND).
- Aplicaciones de accesibilidad en dispositivos Apple: entrada por voz para usuarios con movilidad reducida en equipos con memoria unificada de 16 GB o superior.
- Evaluación e investigación de ASR en mandarín de Taiwán: el modelo sirve como referencia cuantizada en 8 bits para experimentos con Common Voice 19 zh-TW, ASCEND o GigaSpeechBench Mandarin.
- Prototipado local sin GPU dedicada: al ejecutarse con MLX en un MacBook Air M5 de 16 GB, permite desarrollar pipelines de ASR sin infraestructura en la nube.
- No es adecuado para transcripción de reuniones, clases o podcasts largos; en esos casos debe usarse el modelo base Breeze-ASR-25 sin truncar.

## Benchmarks y rendimiento

Medido en un Apple M5 MacBook Air (16 GB), mlx 0.32.4, mlx-whisper 0.4.3, pesos de 8 bits, atención fusionada, `language="zh"`, decodificación greedy. La línea base es el Breeze-ASR-25 original en 8 bits decodificado de forma estándar con relleno a 30 s. Las tasas de error cuentan un carácter chino o una palabra inglesa como token; las diferencias incluyen intervalo bootstrap del 95%.

| Conjunto de prueba | Original, relleno a 30 s | Este modelo, truncado, sin timestamps | Diferencia (IC 95%) |
|---|---|---|---|
| 20 frases de dictado leídas, latencia mediana | 0,58 s | 0,31 s | — |
| 20 frases de dictado leídas, tasa de error | 4,91% | 4,65% | — |
| ASCEND test, cada tercera locución (439) | 17,19 | 16,99 | −0,20 (−0,90 a +0,48) |
| de las cuales menores de 2 s (223) | 25,76 | 23,65 | −2,11 (−4,14 a −0,39) |
| Common Voice 19 zh-TW (400) | 7,38 | 6,60 | −0,78 (−1,55 a −0,19) |
| GigaSpeechBench Mandarin (400) | 10,46 | 10,42 | −0,04 (−0,35 a +0,27) |
| Legislative Yuan IVOD, sustituciones + deleciones (289) | 5,05 | 5,15 | +0,10 (−0,11 a +0,32) |
| Inglés, media de Common Voice, speechocean762, AMI (3 × 200) | 20,09 | 20,20 | +0,11 |

Truncar el Breeze-ASR-25 original de la misma forma no funciona: sin timestamps repite frases completas (tasa de error del 19,1% en 20 frases); con timestamps necesita una regla de parada adicional y los enunciados cortos empeoran.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,6 GB en pesos de 8 bits; en inferencia se requiere memoria adicional para el grafo de MLX y el audio procesado, por lo que un equipo con 8 GB de memoria unificada es el mínimo práctico y 16 GB es el entorno medido.
- GPU recomendadas: Apple Silicon (M1 en adelante); el rendimiento reportado se midió en un Apple M5 MacBook Air de 16 GB. No hay soporte nativo para GPU NVIDIA, AMD o Intel en este formato MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada de 8 GB o superior.
- Opciones de despliegue: mlx-whisper 0.4.3 sobre MLX 0.32.4; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que no cargan pesos MLX.
- Latencia y throughput: latencia mediana de 0,31 s para frases de dictado leídas (frente a 0,58 s del original con relleno a 30 s). No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Maxkuo/Breeze-ASR-25-ACFT-mlx-q8 | no disponible | Variable: audio + 6 s, mínimo 10 s, máximo 30 s | cc-by-sa-4.0 | Hugging Face, 33 descargas | Fine-tune ACFT en 8 bits para MLX; latencia de dictado 0,31 s |
| MediaTek-Research/Breeze-ASR-25 | no disponible | 30 s fijos | no disponible en la información | Hugging Face | Modelo base; mejor para grabaciones largas y reuniones |
| Maxkuo/Breeze-ASR-25-mlx-q8 | no disponible | 30 s fijos | no disponible en la información | Hugging Face | Versión MLX 8 bits del original sin ACFT; línea base de la comparativa |

## Limitaciones y advertencias

- No usar para grabaciones largas ni reuniones: en la ruta estándar de 30 s el inglés empeora respecto al original (Common Voice English +1,19, speechocean762 +1,25 puntos, ambos significativos); el mandarín se mantiene cercano (sesión AliMeeting de 27,6 min: 16,18 → 15,92 CER).
- Con ventana truncada, los enunciados más largos que el límite de 30 s no pueden procesarse; la model card está cortada en ese punto y no detalla el comportamiento exacto.
- El modelo está pensado para decodificación sin timestamps; no genera marcas temporales.
- Riesgo de alucinación y repetición si se usa fuera del régimen previsto (enunciados cortos con ventana truncada); el original truncado sin timestamps repite frases completas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia CC-BY-SA-4.0 exige atribución y compartir igual; para uso comercial debe revisarse el cumplimiento de la cláusula share-alike.
- La cuantización de 8 bits introduce pérdida de precisión frente a los pesos originales; no se han publicado métricas comparativas con el modelo en fp16.
- El modelo solo soporta zh (mandarín de Taiwán) e inglés; no hay soporte para otros idiomas.
- La API de uso requiere invocar el codificador manualmente con `mlx_whisper.transcribe` no aplica la ventana truncada; además, cada enunciado tiene una forma distinta y es necesario llamar a `mx.clear_cache()` para evitar el crecimiento de la caché de MLX.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Breeze-ASR-25-ACFT-mlx-q8
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Versión MLX 8 bits del original: https://huggingface.co/Maxkuo/Breeze-ASR-25-mlx-q8
- Repositorio ACFT: https://github.com/futo-org/whisper-acft
- ml-explore/mlx-examples: https://github.com/ml-explore/mlx-examples
