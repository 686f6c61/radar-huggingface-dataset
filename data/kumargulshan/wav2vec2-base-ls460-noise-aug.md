# kumargulshan/wav2vec2-base-ls460-noise-aug

## Resumen

`wav2vec2-base-ls460-noise-aug` es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por kumargulshan como parte de un estudio sobre ASR robusto al ruido con marcado de errores a nivel de palabra (proyecto del DS & AI Lab, noviembre de 2026). Se construye mediante fine-tuning de `facebook/wav2vec2-base` (95 M de parametros) con una cabeza CTC a nivel de caracter, sobre 464 horas de LibriSpeech (train-clean-100 + train-clean-360) con aumento de datos por ruido.

El modelo aborda un problema concreto: el rendimiento de los sistemas ASR cae drasticamente cuando la senal de audio presenta ruido de fondo. Para mitigarlo, el autor mezcla el 80 % de los enunciados de entrenamiento con ruido (blanco, rosa, MUSAN noise y MUSAN music) a relaciones senal-ruido de 0 a 20 dB, manteniendo el 20 % limpio. Esto produce un modelo que, sin cambiar el numero de parametros, mantiene un WER razonable en condiciones adversas no vistas durante el entrenamiento (ruido marron y sonidos ambientales ESC-50).

Es relevante ahora porque demuestra que el aumento por ruido sobre un backbone pequeno y bien conocido (wav2vec2-base) ofrece una alternativa ligera y de bajo coste computacional frente a modelos ASR mucho mayores, con licencia Apache-2.0 y un repo de solo 0,4 GB. Sirve ademas como punto de partida de la familia de modelos de 960 h del mismo estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer convolucional + encoder Transformer) con cabeza CTC a nivel de caracter |
| Parametros totales | 94.396.320 (~95 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; entrenado con batches de hasta 640 s de audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 16 kHz, mono |
| Vocabulario de salida | 32 simbolos (A-Z, apostrofo, delimitador de palabra `|`) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-base: un extractor de caracteristicas convolucional (CNN feature encoder, congelado durante el fine-tuning) seguido de un encoder Transformer y una cabeza lineal CTC que proyecta a 32 simbolos. La decodificacion greedy produce texto en mayusculas sin puntuacion ni casing; para maxima precision se recomienda decodificar los logits con un KenLM de 4-gramas de LibriSpeech via `pyctcdecode` (alpha 0,8, beta 2,0, beam 50).

El entrenamiento parte de `facebook/wav2vec2-base` y usa LibriSpeech train-clean-100 + train-clean-360 (464 h) durante 80.000 pasos (~28 epocas), con learning rate pico de 1e-4, warm-up del 5 %, decaimiento lineal y semilla 42. El aumento de datos mezcla el 80 % de los enunciados con ruido a SNR 0-20 dB (blanco, rosa, MUSAN noise, MUSAN music) y deja el 20 % limpio. La regularizacion incluye masking estilo SpecAugment (tiempo p 0,4 / span 10; feature p 0,1 / span 64), LayerDrop 0,1 y encoder CNN congelado. Se optimiza con AdamW (beta 0,9/0,98, weight decay 0,005), clipping de gradiente 1,0, bf16 y batches agrupados por duracion de hasta 640 s de audio. El checkpoint se selecciona por el menor WER medio de dev (dev-clean + dev-other, limpio y ruidoso), alcanzando un dev WER del 10,71 % en el paso 80.000. Todo el entrenamiento se ejecuto en una unica NVIDIA L40S.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono a 16 kHz.
- Salida CTC a nivel de caracter en mayusculas, con apostrofo y delimitador de palabra.
- Robustez al ruido: entrenado con ruido blanco, rosa y MUSAN a SNR 0-20 dB.
- Generalizacion a tipos de ruido no vistos (ruido marron, sonidos ambientales ESC-50) evaluada por el autor.
- Decodificacion mejorada con modelo de lenguaje externo (KenLM 4-gramas de LibriSpeech).
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de ASR ni modo de razonamiento.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Transcripcion de audiolibros y podcasts en ingles: el modelo esta entrenado sobre LibriSpeech (voz de audiolibro), por lo que es adecuado para narracion leida con ruido de fondo moderado; conviene decodificar con el KenLM de 4-gramas para reducir el WER.
- Preprocesado de pipelines de datos de voz: al ser un modelo de 95 M con repo de 0,4 GB, puede desplegarse en CPU o GPU consumer para generar transcripciones masivas de bajo coste antes de un paso de post-proceso.
- Subtitulado automatico en entornos con ruido: su entrenamiento con ruido blanco, rosa y MUSAN lo hace util para grabaciones con ruido de fondo estacionario (ventiladores, trafico, musica de fondo a SNR moderada).
- Prototipado e investigacion en ASR robusto: sirve como baseline reproducible (semilla 42, hiperparametros documentados) para comparar tecnicas de aumento de datos o decodificacion.
- Marcado de errores a nivel de palabra: el estudio del que forma parte se centra en la deteccion de errores de palabra, por lo que encaja en sistemas que necesitan senalar transcripciones de baja confianza para revision humana.
- Evaluacion comparativa de decodificadores: permite medir la ganancia de un LM externo (de 4,70 % a 2,97 % en test-clean) en un modelo pequeno, como referencia para experimentos con `pyctcdecode` o `ctcdecode`.
- Filtrado de audio en herramientas de accesibilidad: transcripcion de notas de voz o grabaciones de reuniones en ingles con ruido ambiental leve, aceptando la ausencia de puntuacion y casing.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card; no verificados de forma independiente). Evaluacion sobre LibriSpeech test-clean + test-other (5.559 enunciados) en 17 condiciones: limpio y ruido blanco, rosa, marron y sonidos ESC-50 a SNR 0, 5, 10, 15 y 20 dB (94.503 pares enunciado-condicion, 182,7 h).

| Condicion | WER greedy (%) | WER + LM 4-gramas (%) |
|---|---|---|
| test-clean | 4,70 | 2,97 |
| test-other | 11,09 | 7,58 |
| Todas las condiciones ruidosas (agregado) | no disponible | 9,85 |
| Ruido blanco, 0-5 dB | 24,84 | 19,60 |
| Ruido rosa, 0-5 dB | 19,44 | 15,01 |
| Ruido marron, 0-5 dB (tipo no visto) | 8,22 | 5,56 |
| Sonidos ESC-50, 0-5 dB (tipo no visto) | 16,66 | 12,66 |

No se han publicado en la informacion disponible resultados de benchmarks de otros modelos comparables (MMLU, HumanEval, GSM8K no aplican a una tarea ASR).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,4 GB de pesos; en bf16/fp16: ~0,2 GB. Con overhead de activaciones y procesador, cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100, L40S). El autor entreno en una unica L40S.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (Wav2Vec2ForCTC + Wav2Vec2Processor), `pyctcdecode` con KenLM para decodificacion con LM, y servidores de inferencia compatibles con pipelines de transformers (el tag `endpoints_compatible` indica compatibilidad con Hugging Face Inference Endpoints). No se documenta soporte explicito para vLLM, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (95 M) se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER test-clean (greedy) | WER test-other (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wav2vec2-base-ls460-noise-aug (este) | 95 M | 16 kHz, batches hasta 640 s | 4,70 % | 11,09 % | Apache-2.0 | Hugging Face |
| facebook/wav2vec2-base-960h | 95 M | 16 kHz | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| kumargulshan/wav2vec2-base-ls960-noise-robust (B960_rev) | 95 M | 16 kHz | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |
| kumargulshan/wav2vec2-base-ls100-noise-aug (B_noisy) | 95 M | 16 kHz | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Hugging Face |

Los modelos de la misma familia del estudio (B960_rev, B960_rev_s2, B_noisy, B2_lr1e-4, A_clean) comparten backbone y licencia; el autor los presenta como alternativas con mas datos (960 h) o con y sin aumento de ruido, pero no se aportan sus cifras de WER en la informacion disponible. No se dispone de datos de benchmarks de `facebook/wav2vec2-base-960h` en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce ingles de audiolibro (LibriSpeech); habla conversacional, con acento marcado o de campo lejano no ha sido evaluada.
- El ruido se anade de forma sintetica; no se evaluaron grabaciones con hablantes solapados (overlapping speakers).
- El ruido de banda ancha a SNR muy baja (<= 0 dB) sigue siendo dificil: WER de 24,84 % en ruido blanco a 0-5 dB sin LM.
- La salida no tiene puntuacion ni casing; solo mayusculas y apostrofo.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo no realiza marcado de errores por si mismo: forma parte de un estudio sobre esa tecnica, pero la funcionalidad de flagging no esta incluida en los pesos publicados.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (LibriSpeech CC BY 4.0 y MUSAN) deben tenerse en cuenta segun el uso previsto.
- Riesgo de alucinacion inherente a los modelos CTC: en audio muy degradado puede producir transcripciones plausibles pero incorrectas; conviene umbral de confianza y revision humana en produccion.
- Sesgos: al entrenarse solo con LibriSpeech (audiolibros en ingles), puede tener sesgo hacia vocabulario y estilos de locucion de audiolibro y peor rendimiento en dominios conversacionales o tecnicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kumargulshan/wav2vec2-base-ls460-noise-aug
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- B960_rev (mejor modelo del estudio, 960 h): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust
- B960_rev_s2 (miembro del ensemble, semilla 7): https://huggingface.co/kumargulshan/wav2vec2-base-ls960-noise-robust-seed7
- B_noisy (100 h + aumento de ruido): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug
- B2_lr1e-4 (100 h + aumento de ruido, lr 1e-4): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-noise-aug-lr1e-4
- A_clean (100 h, baseline limpio): https://huggingface.co/kumargulshan/wav2vec2-base-ls100-clean
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Paper original de wav2vec 2.0: https://arxiv.org/abs/2006.11477
- pyctcdecode (decodificacion CTC con LM): https://github.com/kensho-technologies/pyctcdecode
