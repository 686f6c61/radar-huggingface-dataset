# kumargulshan/wav2vec2-base-noise-robust-asr-seed7

## Resumen

El modelo `kumargulshan/wav2vec2-base-noise-robust-asr-seed7` es un sistema de reconocimiento automático del habla (ASR) en inglés, resultado del ajuste fino de `facebook/wav2vec2-base` (95 M de parámetros) con una cabeza CTC a nivel de carácter. Lo desarrolla el autor kumargulshan en el marco de un proyecto del DS & AI Lab (Group 9, noviembre de 2026) centrado en ASR robusto al ruido con marcado de errores a nivel de palabra. Este checkpoint concreto (semilla 7) replica la receta del modelo B960_rev y se concibe como segundo miembro de un sistema de combinación ROVER.

El problema que aborda es la degradación del reconocimiento cuando la señal de audio está contaminada por ruido ambiental, reverberación o limitaciones de ancho de banda telefónico. Para ello, el entrenamiento incorpora aumentación agresiva de datos (mezcla con ruido a distintos SNR, reverberación simulada, perturbación de velocidad y filtrado telefónico) sobre las 960 horas de LibriSpeech.

Es relevante para desarrolladores que necesitan un modelo ASR ligero (0,4 GB de repositorio, 94,4 M de parámetros) que mantenga un WER razonable en condiciones acústicas adversas, con licencia Apache-2.0 y compatibilidad con el ecosistema `transformers`. Su vocabulario de salida es el estándar de 32 símbolos de `wav2vec2-base-960h` (A–Z, apóstrofo y delimitador de palabra), lo que facilita su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder transformer) con cabeza CTC a nivel de carácter |
| Parametros totales | 94.396.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por la longitud del audio a 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización estándar de PyTorch, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es Wav2Vec2, un modelo de representación auto-supervisada del habla compuesto por un codificador convolucional de características (congelado durante el ajuste fino) seguido de un encoder transformer, sobre el que se añade una cabeza lineal CTC de 32 salidas. El modelo base `facebook/wav2vec2-base` aporta la representación preentrenada y el ajuste fino la especializa para transcripción.

El entrenamiento se realizó en dos etapas. La etapa 1 parte de `facebook/wav2vec2-base` y entrena sobre LibriSpeech train-clean-100 + train-clean-360 (464 h) durante 80.000 pasos con lr 1e-4. La etapa 2 (este modelo) continúa desde ese checkpoint sobre las 960 h completas de LibriSpeech durante 40.000 pasos (aproximadamente 6,8 épocas), con lr pico 5e-5, warm-up del 5 %, decaimiento lineal y semilla 7. La aumentación aplica a un 80 % de los enunciados mezcla con ruido a SNR 0–20 dB (ruido blanco, rosa, MUSAN noise y MUSAN music), reverberación de sala simulada (p 0,3), perturbación de velocidad 0,9/1,1 (p 0,3) y limitación de banda telefónica (p 0,1). La regularización incluye enmascaramiento estilo SpecAugment (tiempo p 0,4 / span 10, feature p 0,1 / span 64), LayerDrop 0,1 y encoder CNN congelado. Se usó AdamW (β 0,9/0,98, weight decay 0,005), clipping de gradiente 1,0, bf16 y batches agrupados por duración de hasta 640 s de audio, sobre una NVIDIA L40S. El checkpoint seleccionado fue el paso 40.000, con un WER medio de desarrollo del 9,95 %.

## Capacidades

- Transcripción de voz a texto en inglés mediante decodificación CTC (greedy o con modelo de lenguaje).
- Robustez frente a ruido blanco, rosa, marrón y sonidos ambientales (ESC-50) en un rango de SNR de 0 a 20 dB.
- Tolerancia a reverberación simulada y a limitación de banda telefónica, gracias a la aumentación de entrenamiento.
- Salida en mayúsculas con apóstrofo y delimitador de palabra `|`, sin puntuación ni distinción de mayúsculas/minúsculas.
- Decodificación con modelo de lenguaje externo (KenLM 4-gram de LibriSpeech vía `pyctcdecode`, alpha 0,8, beta 2,0, beam 50) para reducir el WER.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni razonamiento multi-paso.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Transcripción de audiolibros y pódcasts en inglés: el modelo está entrenado sobre LibriSpeech (habla de audiolibros) y ofrece un WER de 2,97 % en test-clean con LM de 4-gramas, adecuado para generar subtítulos automáticos de contenido narrado.
- Preprocesado de datos para pipelines de NLP: transcripción masiva de corpus de audio en inglés para alimentar sistemas de búsqueda, indexación o análisis de texto, aprovechando su tamaño reducido y su licencia permisiva.
- Sistemas de combinación ROVER: este checkpoint está diseñado como segundo miembro de una combinación ROVER junto a B960_rev, de modo que puede usarse para fusionar hipótesis de varios decodificadores y reducir el WER conjunto.
- Reconocimiento en entornos con ruido moderado: llamadas telefónicas o grabaciones con ruido de fondo (SNR 0–20 dB) donde un ASR entrenado solo con audio limpio fallaría; el modelo mantiene un WER agrupado del 9,22 % con LM en todas las condiciones ruidosas.
- Investigación en robustez acústica: como checkpoint reproducible (semilla 7) de un estudio comparativo de aumentación de datos, sirve para replicar experimentos y comparar recetas de entrenamiento.
- Despliegue en dispositivos con recursos limitados: con 94,4 M de parámetros y 0,4 GB de pesos, cabe en GPU de consumo y puede ejecutarse en CPU para transcripción por lotes de baja latencia.
- Evaluación de calidad de audio o monitorización: transcripción de muestras para detectar contenido o verificar la inteligibilidad de una señal en condiciones de ruido controladas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre LibriSpeech test-clean y test-other, con decodificación greedy y con LM de 4-gramas:

| Conjunto / condición | WER greedy (%) | WER + 4-gram LM (%) |
|---|---|---|
| test-clean | 4,64 | 2,97 |
| test-other | 10,07 | 7,06 |
| todas las condiciones ruidosas (agrupadas) | – | 9,22 |
| ruido blanco, 0–5 dB | 23,50 | 18,62 |
| ruido rosa, 0–5 dB | 18,27 | 14,07 |
| ruido marrón, 0–5 dB (tipo no visto) | 7,57 | 5,13 |
| sonidos ESC-50, 0–5 dB (tipo no visto) | 15,52 | 11,81 |

La evaluación cubrió 5.559 enunciados bajo 17 condiciones (limpio y ruido blanco, rosa, marrón y ESC-50 a 0, 5, 10, 15 y 20 dB SNR), con un total de 94.503 condiciones-enunciado y 182,7 h de audio. El ruido marrón y ESC-50 no se usaron en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 94,4 M de parámetros; en la práctica, el consumo depende de la longitud del audio y del tamaño de batch.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el autor entrenó con una NVIDIA L40S, pero la inferencia es viable en GPUs mucho menores.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (Wav2Vec2ForCTC + Wav2Vec2Processor), con decodificación opcional vía `pyctcdecode`; también puede exportarse a ONNX o ejecutarse en servidores de inferencia compatibles con la librería.
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | WER test-clean (greedy / LM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (seed 7) | 94,4 M | audio 16 kHz | 4,64 / 2,97 | Apache-2.0 | Hugging Face |
| `facebook/wav2vec2-base-960h` | 94,4 M | audio 16 kHz | no disponible en la información | Apache-2.0 | Hugging Face |
| `kumargulshan/wav2vec2-base-ls960-noise-robust` (B960_rev) | 94,4 M | audio 16 kHz | no disponible en la información (descrito como mejor modelo individual del estudio) | Apache-2.0 | Hugging Face |
| `kumargulshan/wav2vec2-base-ls460-noise-aug` (B460) | 94,4 M | audio 16 kHz | no disponible en la información | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada; solo se indica que B960_rev es el mejor modelo individual del estudio y que este checkpoint (seed 7) es su réplica con otra semilla para combinación ROVER.

## Limitaciones y advertencias

- Solo transcribe habla de audiolibros en inglés (LibriSpeech); el habla conversacional, con acento marcado o de campo lejano no está evaluada.
- El ruido se añade de forma sintética; no se evaluaron grabaciones con hablantes solapados.
- El ruido de banda ancha a SNR muy bajo (≤ 0 dB) sigue siendo difícil: el WER con ruido blanco a 0–5 dB alcanza el 23,50 % en greedy.
- La salida no incluye puntuación ni distinción de mayúsculas/minúsculas.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo CTC sobre LibriSpeech, puede heredar sesgos del corpus (habla de audiolibros, principalmente locutores nativos).
- Licencia Apache-2.0 permisiva para uso comercial; los datos de entrenamiento son LibriSpeech (CC BY 4.0) y MUSAN, cuyas condiciones deben respetarse.
- Para producción se recomienda decodificar con LM de 4-gramas, ya que la decodificación greedy degrada notablemente el WER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumargulshan/wav2vec2-base-noise-robust-asr-seed7
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- B960_rev (mejor modelo individual del estudio): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust
- B460 (etapa 1): https://huggingface.co/kumargulshan/wav2vec2-base-ls460-noise-aug
- B_noisy (100 h + aumentación de ruido): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
- B2_lr1e-4 (100 h + aumentación, lr 1e-4): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4
- A_clean (línea base con audio limpio): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-clean
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset MUSAN: no disponible
- Paper de Wav2Vec2: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible
