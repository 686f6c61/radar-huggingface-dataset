# FermionResearch/Phonon-1

## Resumen

Phonon-1 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por FermionResearch, distribuido como una cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B. El repositorio ocupa 0,4 GB y el autor indica una descarga de 415 MB para la variante principal, lo que lo situa en la categoria de modelos ligeros ejecutables en portatil o en GPU de centro de datos. Resuelve la transcripcion de audio a texto en entornos con recursos limitados, incluido el modo on-device sobre Apple Silicon mediante la libreria MLX.

El modelo se publica bajo licencia Apache 2.0 y soporta unicamente ingles. Segun el autor, transcribe una hora de audio en aproximadamente dos minutos y medio y alcanza una mediana de 23,9x tiempo real en un MacBook Air con chip M5. La relevancia actual radica en que ofrece una alternativa compacta y de licencia permisiva frente a Whisper o wav2vec2, con soporte de streaming y despliegue tanto en macOS como en Linux y Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado de Qwen3-ASR-0.6B (arquitectura exacta no disponible); pesos en formato MLX |
| Parametros totales | 0.6B en el modelo base; parametros efectivos tras cuantizacion no disponibles |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Variante principal de 415 MB y variante Micro de 285 MB; esquema de cuantizacion exacto no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria mlx); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

Phonon-1 es una cuantizacion del modelo Qwen/Qwen3-ASR-0.6B, segun el campo `base_model_relation: quantized` de la model card. No se detalla en la informacion disponible el tipo de capa, el mecanismo de atencion ni el esquema de cuantizacion aplicado. El autor indica que los mismos pesos se ejecutan en Mac, en GPU NVIDIA o en CPU convencional, con un tiempo de compilacion inicial del runtime de unos 20 segundos en un entorno nuevo.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona metricas de WER y capacidad de streaming, pero no describe innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla en ingles (speech-to-text).
- Transcripcion en modo streaming.
- Ejecucion on-device sobre Apple Silicon mediante MLX.
- Despliegue en GPU NVIDIA y en CPU sin cambios de pesos.
- Interfaz de linea de comandos (`fermion transcribe`) y servidor HTTP compatible con el endpoint `/v1/audio/transcriptions`.
- Metricas de calidad medidas con WER sobre ocho corpus publicos.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y notas de voz en portatil: el modelo se ejecuta on-device en Apple Silicon con MLX y procesa una hora de audio en unos 2,5 minutos, lo que permite transcribir grabaciones locales sin enviar audio a la nube.
- Subtitulado y accesibilidad en tiempo real: el soporte de streaming permite alimentar el modelo con fragmentos de audio de hasta 30 segundos y emitir texto incremental para subtitulos en ingles.
- Procesamiento por lotes de archivos de audio en servidor: el servidor `fermion serve` expone un endpoint compatible con `/v1/audio/transcriptions`, util para integrar la transcripcion en pipelines existentes de OpenAI-compatible APIs.
- Investigacion en ASR de bajo coste: con 415 MB de descarga y licencia Apache 2.0, resulta adecuado como linea base reproducible en experimentos academicos sobre LibriSpeech, TED-LIUM, VoxPopuli o GigaSpeech.
- Analisis de llamadas de atencion al cliente: con un WER de 12,571 en Earnings-22 y 13,084 en AMI, el modelo puede transcribir audio conversacional en ingles para extraer temas y metricas de calidad.
- Prototipado en entornos sin GPU: la ejecucion en CPU permite validar flujos de transcripcion en portatiles o servidores modestos antes de escalar a infraestructura dedicada.
- Integracion en aplicaciones de escritorio para macOS: el paquete `fermion-research[mlx]` y el formato MLX facilitan la inclusion del modelo en apps nativas de Apple Silicon.

## Benchmarks y rendimiento

WER (menor es mejor). Celdas sin marca: medido por el autor sobre los conjuntos de test completos, normalizador de texto ingles de Whisper y decodificacion greedy. †: cifra publicada en model card, paper o Open ASR Leaderboard. Guion: sin medicion comparable.

| Dataset | Phonon-1 (415 MB) | Phonon-1 Micro (285 MB) | Parakeet-0.6B 4-bit (637 MB) | Moonshine base (248 MB) | Whisper large-v3-turbo (1.619 MB) | Whisper small (967 MB) | wav2vec2-large (1.262 MB) | Qwen3-ASR-0.6B base (1.569 MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 2.640 | 3.002 | 2.186 | 3.417 | 2.10 | 3.4† | 2.8† | 2.235 |
| LibriSpeech test-other | 5.699 | 6.511 | 3.937 | 8.262 | 4.07 | 7.6† | 6.3† | 4.618 |
| TED-LIUM | 3.421 | 3.878 | 2.829 | 5.272 | — | — | — | 2.889 |
| SPGISpeech | 4.163 | 4.858 | 4.104 | 5.731 | 2.79† | — | 13.31† | 3.074 |
| VoxPopuli | 8.394 | 9.177 | 6.345 | 10.470 | 11.22† | — | — | 7.151 |
| GigaSpeech | 11.396 | 11.882 | 9.614 | 12.114 | 8.52† | — | — | 9.321 |
| Earnings-22 | 12.571 | 14.771 | 11.190 | 17.872 | 11.07† | — | 36.28† | 11.188 |
| AMI | 13.084 | 14.094 | 12.723 | 17.790 | 15.16† | — | — | 12.560 |
| Macro (ocho benchmarks) | 7.67 | 8.52 | 6.62 | 10.1 | — | — | — | 6.63 |

Throughput declarado por el autor: mediana de 23,9x tiempo real en nueve corpus sobre un MacBook Air con chip M5, midiendo solo tiempo de decodificacion sobre enunciados de hasta 30 segundos con el modelo ya cargado. La primera ejecucion en un entorno nuevo compila el runtime una vez (unos 20 segundos).

## Requisitos de hardware

- Huella de pesos: 415 MB en la variante principal y 285 MB en la variante Micro, lo que permite ejecucion en GPU de consumo y en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con Apple Silicon (MLX), GPU NVIDIA y CPU.
- Cabe en GPU de consumo: si, por el tamano de pesos (415 MB); el autor no detalla modelos concretos como RTX 4090, A100 o H100.
- Opciones de despliegue: paquete `fermion-research` con extras `[mlx]` (Apple Silicon) y `[speech]` (Linux con indice CPU de PyTorch y Windows); CLI `fermion transcribe` y servidor `fermion serve` con endpoint `/v1/audio/transcriptions`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 23,9x tiempo real en MacBook Air M5; unos 2,5 minutos por hora de audio; compilacion inicial del runtime de unos 20 segundos.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Macro WER (8 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Phonon-1 | 415 MB | Ingles | 7.67 | Apache 2.0 | Hugging Face, formato MLX |
| Phonon-1 Micro | 285 MB | Ingles | 8.52 | Apache 2.0 | Hugging Face, formato MLX |
| Parakeet-0.6B 4-bit | 637 MB | no disponible | 6.62 | no disponible | no disponible |
| Moonshine base | 248 MB | no disponible | 10.1 | no disponible | no disponible |
| Qwen3-ASR-0.6B (base) | 1.569 MB | no disponible | 6.63 | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo | 1.619 MB | no disponible | no disponible | no disponible | no disponible |
| wav2vec2-large | 1.262 MB | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta transcripcion multilingue.
- Al ser una cuantizacion del modelo base Qwen3-ASR-0.6B, el WER empeora respecto al base en todos los corpus medidos (macro 7.67 frente a 6.63) y tambien frente a Parakeet-0.6B 4-bit (6.62).
- La variante Micro (285 MB) incrementa el WER de forma notable (macro 8.52), con pasos de hasta 2,2 puntos en Earnings-22.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o con acentos no representados; el peor resultado publicado es 13.084 WER en AMI.
- La longitud de contexto y el maximo de audio por fragmento no estan documentados mas alla de la medicion sobre enunciados de hasta 30 segundos.
- El despliegue en macOS depende de MLX; el soporte en Linux y Windows requiere el extra `[speech]`, con ejecucion en CPU por defecto en el indice indicado.
- La primera ejecucion en un entorno nuevo incurre en unos 20 segundos de compilacion del runtime.
- Repositorio con 87 descargas y 9 likes en el momento de la consulta: adopcion limitada y poca validacion comunitaria independiente.
- Licencia Apache 2.0 permisiva para uso comercial, tanto en pesos como en la CLI, aunque conviene revisar las condiciones del modelo base Qwen3-ASR-0.6B.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Phonon-1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion de CLI y servidor: https://www.fermionresearch.com/docs/speech/
- Paquete PyPI: https://pypi.org/project/fermion-research/
- Indice CPU de PyTorch: https://download.pytorch.org/whl/cpu
