# kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4

## Resumen

wav2vec2-base-ls100-noise-aug-lr1e-4 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por kumargulshan en el marco de un proyecto del DS & AI Lab (noviembre de 2026) sobre ASR robusto al ruido con marcado de errores a nivel de palabra. Se trata de un fine-tuning de facebook/wav2vec2-base (95 M de parametros) con una cabeza CTC a nivel de caracter, entrenado sobre las 100,6 horas de LibriSpeech train-clean-100 con aumento de datos por ruido sintetico.

El modelo corresponde a la variante B2 del estudio: identico a su Model B (wav2vec2-base-ls100-noise-aug) pero con una tasa de aprendizaje maxima de 1e-4, el mejor valor de su barrido de hiperparametros. La relevancia practica esta en que mantiene un WER competitivo en condiciones limpias (5,89 % greedy en test-clean) y degrada de forma controlada en ruido no visto durante el entrenamiento, lo que lo hace util como linea base ligera para pipelines ASR en entornos con ruido de fondo.

Al ser un modelo de 95 M de parametros con licencia Apache-2.0 y pesos en safetensors, es desplegable en hardware modesto (incluso GPU de consumo) y encaja en aplicaciones de transcripcion de audio en ingles donde no se requiere puntuacion ni mayusculas/minusculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer, cabeza CTC) |
| Parametros totales | 94.396.320 (~95 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada; el modelo procesa segmentos de audio, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/wav2vec2-base, un encoder convolucional de extraccion de caracteristicas seguido de un encoder Transformer, con una cabeza CTC a nivel de caracter anadida para la tarea de reconocimiento. El encoder CNN se mantiene congelado durante el fine-tuning. El vocabulario de salida es el mismo de facebook/wav2vec2-base-960h: 32 simbolos (A-Z, apostrofo y `|` como delimitador de palabra), sin puntuacion ni distincion de mayusculas.

El entrenamiento se realizo sobre LibriSpeech train-clean-100 (100,6 h) durante 36.000 pasos (aproximadamente 59,5 epocas), con tasa de aprendizaje maxima 1e-4, 8 % de warm-up, decaimiento lineal y semilla 42. El aumento de datos mezcla el 80 % de los enunciados con ruido a SNR de 0 a 20 dB (ruido blanco, rosa, MUSAN noise y MUSAN music), dejando el 20 % limpio. La regularizacion incluye enmascaramiento estilo SpecAugment (tiempo p 0,4 / span 10; caracteristicas p 0,1 / span 64), LayerDrop 0,1 y encoder CNN congelado. Se uso AdamW (beta 0,9/0,98, weight decay 0,005), recorte de gradiente 1,0, bf16 y lotes agrupados por duracion de hasta 640 s de audio. El checkpoint se selecciono por el menor WER medio de desarrollo (dev-clean + dev-other, limpio y con ruido): paso 36.000, WER de desarrollo 13,06 %. El entrenamiento se ejecuto en una NVIDIA L40S.

## Capacidades

- Reconocimiento automatico del habla en ingles con salida CTC a nivel de caracter (mayusculas, apostrofo, espacios).
- Robustez a ruido sintetico: entrenado con ruido blanco, rosa, MUSAN noise y MUSAN music a SNR 0-20 dB.
- Decodificacion con modelo de lenguaje externo: compatible con un KenLM 4-gram de LibriSpeech via pyctcdecode (alpha 0,8, beta 2,0, beam 50) para reducir el WER.
- Transcripcion de audio mono a 16 kHz (requiere remuestreo previo si la fuente no es 16 kHz).
- No soporta tool calling, function calling, agentes, vision, audio multimodal ni modo de razonamiento (es un modelo ASR puro).
- Capacidad multilingue limitada al ingles.
- No genera puntuacion ni distincion de mayusculas/minusculas.

## Casos de uso

- Transcripcion de audiolibros y narraciones en ingles: el modelo se entreno sobre LibriSpeech (voz de audiolibro), por lo que es adecuado para transcribir narraciones limpias con un WER de 5,89 % greedy en test-clean y 3,67 % con LM de 4-gram.
- Preprocesado de corpus de voz para investigacion: al ser ligero (95 M) y Apache-2.0, sirve para generar transcripciones a gran escala de audio en ingles con coste computacional bajo.
- Linea base para estudios de robustez al ruido: el autor lo publica como parte de un estudio comparativo de aumento de datos; util para replicar experimentos de ASR ruidoso con condiciones de ruido controladas.
- Transcripcion en entornos con ruido de fondo moderado: el entrenamiento con ruido a 0-20 dB permite usarlo en grabaciones con ruido blanco o rosa, con WER de 22,57 % y 17,44 % respectivamente a 0-5 dB SNR usando LM.
- Deteccion y marcado de errores a nivel de palabra: el proyecto del autor lo orienta al flagging de errores; el modelo puede integrarse en un pipeline que compare transcripciones con un LM para senalar palabras de baja confianza.
- Prototipado rapido de aplicaciones ASR en ingles: desplegable con transformers en una sola GPU de consumo, adecuado para demos y validacion de producto antes de escalar a modelos mayores.
- Evaluacion comparativa de checkpoints: sirve como miembro de un conjunto de modelos del mismo estudio (B960_rev, B460, B_noisy, A_clean) para comparar estrategias de aumento de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Condicion | WER greedy (%) | WER con LM 4-gram (%) |
|---|---|---|
| LibriSpeech test-clean | 5,89 | 3,67 |
| LibriSpeech test-other | 13,11 | 9,18 |
| Todas las condiciones ruidosas (agregado) | no disponible | 11,61 |
| Ruido blanco, 0-5 dB | 28,56 | 22,57 |
| Ruido rosa, 0-5 dB | 22,81 | 17,44 |
| Ruido marron, 0-5 dB (tipo no visto) | 9,99 | 6,70 |
| Sonidos ESC-50, 0-5 dB (tipo no visto) | 19,56 | 14,82 |

La evaluacion cubre 5.559 enunciados de test-clean y test-other bajo 17 condiciones (limpio, ruido blanco/rosa/marron y sonidos ambientales ESC-50 a 0, 5, 10, 15 y 20 dB SNR), con 94.503 pares enunciado-condicion (182,7 h). El ruido marron y ESC-50 no se usaron en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,4 GB de pesos, mas activaciones; cabe holgadamente en cualquier GPU moderna.
- VRAM en bf16/fp16: aproximadamente 0,2 GB de pesos; el cuello de botella es el procesado de audio por lotes, no el modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una NVIDIA L40S, pero para inferencia basta una RTX 3060, RTX 4090 o similar.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer actual e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (Wav2Vec2Processor + Wav2Vec2ForCTC), con decodificacion opcional via pyctcdecode + KenLM. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER test-clean (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-base-ls100-noise-aug-lr1e-4 (este) | ~95 M | audio 16 kHz | 5,89 % | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-base-960h | ~95 M | audio 16 kHz | no disponible en la informacion | Apache-2.0 | Hugging Face |
| kumargulshan/wav2vec2-base-ls100-noise-aug (Model B) | ~95 M | audio 16 kHz | no disponible en la informacion | Apache-2.0 | Hugging Face |
| kumargulshan/wav2vec2-base-ls960-noise-robust (B960_rev) | ~95 M | audio 16 kHz | no disponible en la informacion | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo reconoce ingles y unicamente voz de audiolibro (LibriSpeech); el habla conversacional, con acento marcado o de campo lejano no ha sido evaluada.
- El ruido se anade de forma sintetica; no se evaluaron grabaciones con hablantes solapados.
- El ruido de banda ancha a SNR muy bajo (≤ 0 dB) sigue siendo dificil (WER de 28,56 % greedy en ruido blanco a 0-5 dB).
- La salida no incluye puntuacion ni distincion de mayusculas/minusculas.
- Riesgo de alucinacion en la transcripcion: como todo modelo CTC, puede producir palabras plausibles pero incorrectas, especialmente en segmentos ruidosos o silencios.
- Sesgos: al entrenarse solo con LibriSpeech, puede rendir peor con variedades dialectales, hablantes no nativos o voces infantiles no representadas en el corpus.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento (LibriSpeech CC BY 4.0 y MUSAN) imponen sus propias condiciones de atribucion.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Model B (variante con lr por defecto): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
- Modelo B960_rev (mejor modelo del estudio): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust
- Modelo B960_rev_s2 (miembro del ensemble): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust-seed7
- Modelo B460: https://huggingface.co/kumargulshan/wav2vec2-base-ls460-noise-aug
- Modelo A_clean (linea base limpia): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-clean
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
