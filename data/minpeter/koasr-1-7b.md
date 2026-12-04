# minpeter/koasr-1.7b

## Resumen

koasr-1.7b es un modelo de reconocimiento automatico del habla (ASR) especializado en coreano y en code-switching coreano-ingles, desarrollado por el usuario minpeter y publicado en Hugging Face. Se construye mediante fine-tuning supervisado sobre el modelo base Qwen/Qwen3-ASR-1.7B, un transformer encoder-decoder orientado a transcripcion de audio con aproximadamente 2.038 millones de parametros totales segun los pesos en safetensors.

La propuesta diferencial del modelo es su procedencia de datos "commercial-safe": el autor declara que el corpus de entrenamiento (209,66 horas, 78.355 enunciados) no contiene datos de AI Hub ni material con licencia CC-BY-NC, lo que elimina las restricciones de uso comercial que afectan a buena parte de los fine-tunes coreanos disponibles. Esto lo posiciona como alternativa para productos que necesitan ASR coreano con licencia Apache-2.0 limpia.

Tecnicamente, el modelo aplica una estrategia de model soup anclada al base (0,55 del trial T1 + 0,35 del trial T2 + 0,10 del modelo base) tras un proceso de fine-tuning multi-trial, y publica un benchmark reproducible de 4.409 clips con intervalos de confianza bootstrap. Su punto fuerte declarado es el manejo de code-switching coreano-ingles y la supresion de alucinaciones en silencios, con una tasa del 0,0 % frente al 33,3 % de un fine-tune comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (derivada de Qwen3-ASR) |
| Parametros totales | 2.038.052.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor reporta inferencia en bf16 y fp16) |
| Idiomas soportados | Coreano (ko), ingles (en); code-switching ko-en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Tamano del repo | 24,5 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-1.7B, un sistema de reconocimiento automatico del habla basado en transformer que procesa audio y genera transcripciones de texto. Sobre esta base, el autor aplica un fine-tuning supervisado con un corpus propio de 209,66 horas y 78.355 enunciados, estrictamente filtrado para seguridad comercial y sin fuga de datos de evaluacion (reserva el 5 % de los hashes, condicion `hash % 5 == 0`, para el split de SVQ).

La composicion del dataset incluye Emilia-YODAS KO, YODAS2 KO con code-switch, Google SVQ (solo split de entrenamiento), Zeroth-Korean (con limite de uso), FLEURS KO+EN (entrenamiento), MINDS-14 KO, negativos de silencio y ruido no verbal, y aumentacion con RIR de OpenSLR SLR26 y telefonia G.711 μ-law a 8 kHz. El proceso de entrenamiento combina multiples trials (N-Trial fine-tuning) y finaliza con un model soup anclado al base con pesos 0,55/0,35/0,10, una tecnica de interpolacion de pesos que busca estabilizar el rendimiento y preservar capacidades del modelo original.

## Capacidades

- Transcripcion de audio a texto en coreano e ingles, con deteccion automatica de idioma (`language=None`).
- Code-switching coreano-ingles: manejo de enunciados que alternan ambos idiomas dentro de la misma frase.
- Transcripcion de terminos latinos incrustados en coreano (nombres de marcas, siglas, extranjerismos).
- Robustez ante ruido real de smartphone y audio telefonico de banda estrecha (8 kHz, μ-law).
- Supresion de alucinaciones en segmentos de silencio o audio no verbal (0,0 % declarado en el benchmark del autor).
- Inferencia por lotes (batch) con throughput escalable en GPU.
- No se documentan capacidades de tool calling, agentes, vision ni audio multimodal mas alla del propio ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en coreano: el modelo procesa audio de reuniones con posibles incrustaciones en ingles, adecuado para equipos internacionales que operan en Corea del Sur.
- Subtitulado automatico de contenido audiovisual: genera transcripciones para plataformas de video con licencia Apache-2.0, sin las restricciones de uso comercial de datasets como AI Hub.
- Atencion al cliente por voz: integrable en sistemas IVR o call centers para transcribir llamadas telefonicas de 8 kHz, escenario para el que el autor reporta un CER del 3,050 % en su benchmark Gold 8kHz.
- Analisis de conversaciones con code-switching: util en entornos donde los hablantes mezclan coreano e ingles (soporte tecnico, comercio internacional), con un WER declarado del 24,35 % en el split especifico de code-switching.
- Generacion de actas y notas de voz: transcripcion de grabaciones de movil con ruido ambiente, respaldada por el 4,704 % de error en el split de ruido real SVQ.
- Pipelines de datos para entrenamiento de modelos de lenguaje en coreano: conversion de corpus de audio a texto con licencia limpia para uso comercial.
- Accesibilidad: subtitulado en tiempo real de eventos o clases en coreano, con throughput de 10,80x RTFx en A100 en modo batch 1.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark propio de 4.409 clips (metricas de error, menor es mejor; bootstrap de 1.000 remuestreos, IC 95 %):

| Modelo | Licencia / datos | Gold 16k (1.395) | Gold 8kHz tel. (1.395) | SVQ ruido real (800) | Code-switch ko-en (120) | Latin en coreano (49) | Retencion EN (350) | Alucinacion en silencio (150) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| koasr-1.7b v3 | Apache-2.0, 0 % AI Hub | 2,617 % | 3,050 % | 4,704 % | 24,35 % | 9,11 % | 2,508 % | 0,0 % |
| TeamUNIVA/qwen3_asr_1.7b_ko | Fine-tune con AI Hub | 2,573 % | 2,884 % | 6,043 % | 58,17 % | 11,17 % | 2,692 % | 33,3 % |
| openai/whisper-large-v3-turbo | MIT | 2,888 % | 3,338 % | 6,815 % | 75,78 % | no disponible | 2,446 % | 74,0 % |
| Qwen/Qwen3-ASR-1.7B (base) | Apache-2.0 | 3,154 % | 3,581 % | 5,121 % | 41,15 % | 9,95 % | 1,843 % | 0,0 % |

Desglose del split Gold 16k por subconjunto (CER con `kocer`): Zeroth (449 clips) 1,425 %; CommonVoice KO 26.0 (564 clips) 6,319 %; FLEURS KO (382 clips) 1,508 %.

Rendimiento de inferencia declarado:

| GPU | Precision | Batch | Latencia media | Throughput (RTFx) | VRAM pico |
|---|---|---:|---:|---:|---:|
| NVIDIA A100-80GB | bf16 | 1 | 1.048,7 ms | 10,80x | no disponible |
| NVIDIA A100-80GB | bf16 | 16 | no disponible | 67,8x | no disponible |
| NVIDIA Tesla T4 (16GB) | fp16 | 1 | 1.722,0 ms | 6,50x | 4,89 GB |
| NVIDIA Tesla T4 (16GB) | fp16 | 8 | no disponible | 32,29x | 4,89 GB |

## Requisitos de hardware

- VRAM estimada: 4,89 GB en fp16 con batch 8 sobre Tesla T4, segun datos verificados del autor. En bf16 el consumo es comparable.
- GPU recomendadas: A100-80GB para maximo throughput (67,8x RTFx con batch 16); T4 de 16 GB valida para produccion con lotes pequenos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante). No se publican medidas especificas para estas GPU.
- Despliegue: el quickstart oficial usa la libreria `qwen_asr` con `Qwen3ASRModel.from_pretrained` y `device_map="cuda:0"`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: 1.048,7 ms por clip en A100 bf16 batch 1; 1.722,0 ms en T4 fp16 batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| koasr-1.7b | 2.038 M | no disponible | Apache-2.0 | ko, en | 0 % AI Hub; mejor code-switching y 0 % alucinacion en silencio |
| TeamUNIVA/qwen3_asr_1.7b_ko | ~2.000 M (Qwen3-ASR 1.7B) | no disponible | no disponible | ko | Fine-tune con AI Hub; mejor CER en Gold 16k (2,573 %) pero 33,3 % de alucinacion en silencio |
| openai/whisper-large-v3-turbo | ~809 M | 30 s de audio | MIT | multilingue | Menor en coreano que los fine-tunes de Qwen3-ASR; 74 % de alucinacion en silencio en el benchmark del autor |
| Qwen/Qwen3-ASR-1.7B (base) | 2.038 M | no disponible | Apache-2.0 | multilingue | Base sin fine-tune; mejor retencion de ingles (1,843 %) pero peor en el resto de splits coreanos |

## Limitaciones y advertencias

- Los benchmarks proceden del autor del modelo y de su propio dataset de evaluacion (`koasr-wildbench`); no hay validacion independiente publicada.
- El CER en CommonVoice KO 26.0 (6,319 %) es notablemente superior al de otros splits, lo que sugiere menor robustez ante audio de dominio abierto o de hablantes diversos.
- El WER en code-switching (24,35 %) sigue siendo alto en terminos absolutos, aunque mejora ampliamente a los competidores.
- Solo cubre coreano e ingles; no es un modelo multilingue general.
- No se documentan sesgos demograficos ni evaluaciones por acento, genero o edad.
- Riesgo de alucinacion bajo en silencios segun el autor, pero no se han publicado pruebas con audio musical, ruido extremo o habla solapada.
- Licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar la procedencia de los datos subyacentes (YODAS, Emilia, FLEURS, Zeroth, MINDS-14) para su propio cumplimiento normativo.
- El repo ocupa 24,5 GB, lo que puede ser un inconveniente para despliegues con almacenamiento limitado.
- No se dispone de informacion sobre cuantizaciones GGUF/ONNX ni soporte en runtimes de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-1.7b
- Dataset de benchmark: https://huggingface.co/datasets/minpeter/koasr-wildbench
- Demo interactiva: https://huggingface.co/spaces/minpeter/koasr-showcase
- Coleccion de la suite KoASR: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo comparable: https://huggingface.co/TeamUNIVA/qwen3_asr_1.7b_ko
- Modelo comparable: https://huggingface.co/openai/whisper-large-v3-turbo
