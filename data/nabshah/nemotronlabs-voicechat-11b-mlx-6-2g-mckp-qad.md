# nabshah/NemotronLabs-VoiceChat-11B-MLX-6.2G-MCKP-QAD

## Resumen

NemotronLabs-VoiceChat-11B-MLX-6.2G-MCKP-QAD es una cuantizacion mixta de precision en formato nativo MLX del modelo NVIDIA-NemotronLabs-VoiceChat-11B (11.000 millones de parametros) de NVIDIA, publicada por el usuario nabshah. El modelo original resuelve el problema de la conversacion de voz en tiempo real full-duplex (escucha, transcribe, razona, habla y permite interrupciones) sobre una arquitectura de columna vertebral Mamba. Esta version comprime los pesos a 6,43 GB (5,99 GiB), un 3,45x menos que el checkpoint BF16 original, mediante una cuantizacion guiada por sensibilidad sin capas de 2 bits combinada con destilacion posterior a la cuantizacion.

Es relevante porque demuestra que es posible ejecutar un modelo de voz a voz de 11B completamente en local en Macs con Apple Silicon de 16 GB de memoria unificada, con un pico de memoria GPU de 8,71 GiB, manteniendo la precision del modelo BF16 en VoiceBench (64,0%) y eliminando los bucles de repeticion que degradan otras cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (backbone de lenguaje) con modulo de voz full-duplex speech-to-speech; cuantizacion mixta por capa (group_size=64, sin capas de 2 bits) |
| Parametros totales | 11B (segun el nombre del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta guiada por sensibilidad en MLX (zero-2-bit, group_size=64); resultado de 6,43 GB (5,99 GiB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (OpenMDW License Agreement v1.1 de NVIDIA, heredada del modelo base) |
| Formato de pesos | safetensors nativo de MLX con config.json de precision mixta por capa |

## Arquitectura y entrenamiento

El modelo base NVIDIA-NemotronLabs-VoiceChat-11B emplea una arquitectura Mamba como columna vertebral de lenguaje, integrada en un pipeline de voz a voz full-duplex que gestiona escucha, transcripcion, razonamiento, sintesis de voz e interrupciones (barge-in) en una sola sesion. Esta variante de nabshah es un proceso de cuantizacion y destilacion, no un entrenamiento desde cero: aplica cuantizacion mixta guiada por sensibilidad (sin capas de 2 bits) y destilacion posterior a la cuantizacion frente al profesor BF16.

Los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el metodo de cuantizacion: la destilacion posterior reduce la divergencia KL sobre datos held-out de 0,1643 a 0,1536 y la perplejidad de WikiText-2 de 21,25 a 20,18, acercandose al baseline BF16 (18,89) con 6,43 GB de pesos. El informe tecnico con la metodologia completa y el estudio de ablacion esta anunciado como proximo.

## Capacidades

- Conversacion de voz full-duplex: escucha continua, transcripcion, razonamiento y respuesta hablada en una sola sesion.
- Gestion de interrupciones (barge-in) durante la respuesta del asistente.
- Soporte de tool calling y function calling durante sesiones de voz.
- Razonamiento multi-turno con cache de lenguaje opcional (`use_language_cache=True`).
- Generacion de audio de salida a partir de prompts de audio de 16 kHz (pipeline audio-to-audio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se declaran capacidades de vision ni de modos de pensamiento (thinking) en la informacion disponible.

## Casos de uso

- Asistentes de voz locales en Mac: el modelo ejecuta el ciclo completo escucha-razona-habla en Macs con Apple Silicon de 16 GB, con un pico de 8,71 GiB, lo que permite asistentes privados sin enviar audio a la nube.
- Atencion al cliente con interrupciones: el modo full-duplex permite que el usuario interrumpa al asistente y este responda al turno nuevo, gracias a la gestion de barge-in integrada.
- Automatizacion de tareas por voz con tool calling: el modelo puede invocar funciones (agenda, busqueda, control de dispositivos) mientras mantiene una conversacion hablada fluida.
- Sistemas de QA hablada sobre conocimiento abierto: en VoiceBench openbookqa obtiene un 64,0% en preguntas de opcion unica limpias, comparable al modelo BF16 de 22,19 GB.
- Despliegue en portatiles con cuantizacion MLX: la libreria mlx-audio carga el modelo directamente con `VoiceChatSession`, lo que simplifica prototipos de voz en entornos Apple Silicon y Linux CUDA (mlx-cuda-13).
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia Pareto (misma precision que BF16 con 0% de bucles y un 30% mas rapido que otras cuantizaciones mixtas comparables).
- Interfaces de voz offline con requisitos de privacidad: al ejecutarse localmente, el audio no sale del dispositivo, adecuado para entornos con datos sensibles.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre VoiceBench (hlt-lab/voicebench, 50 preguntas: 25 openbookqa y 25 sd-qa, seed=42, extra_decoding_seconds=2.5):

| Modelo | Tamano (GB / GiB) | Pico GPU GiB | OBQA opcion unica limpia | Tasa de bucles | sd-qa no vacios | RMS medio sd-qa | Tiempo medio (OBQA / SD-QA, H100) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (mlx-community) | 22,19 / 20,67 | 40,10 | 64,0% (16/25) | 0% | 25/25 | 0,0095 | 18,2 s / 8,4 s |
| 4-bit oficial (mlx-community) | 9,16 / 8,54 | 11,12 | 52,0% (13/25) | 52% (13/25) | 25/25 | 0,0114 | 12,6 s / 6,2 s |
| Mixta gptq-mlx (roman220220) | 6,43 / 5,99 | 8,71 | 64,0% (16/25) | 0% | 25/25 | 0,0102 | 15,8 s / 5,7 s |
| **Esta version (6.2G Zero-2bit QAD)** | **6,43 / 5,99** | **8,71** | **64,0% (16/25)** | **0%** | **25/25** | **0,0097** | **11,0 s / 5,8 s** |
| OsaurusAI/JANG_2 | 6,13 / 5,71 | 8,43 | 36,0% (9/25) | 0% | 18/25 | 0,0218 | 15,6 s / 6,1 s |
| v2 ultra-compact (del mismo autor) | 5,93 / 5,53 | 10,32 | 52,0% (13/25) | 0% | 25/25 | 0,0093 | 10,9 s / 5,7 s |

Fidelidad del backbone de lenguaje (Salesforce/wikitext WikiText-2):

| Metrica | BF16 | Pre-destilacion | Version final |
|---|---:|---:|---:|
| Perplejidad WikiText-2 | 18,89 | 21,25 | 20,18 |
| KLD sobre held-out vs BF16 | 0,0000 | 0,1643 | 0,1536 |

Nota del autor: el 80,0% bruto de la cuantizacion 4-bit oficial es un artefacto del evaluador causado por bucles de repeticion (52% de prompts con stuttering), y su precision limpia real es del 52,0%.

## Requisitos de hardware

- VRAM/memoria unificada: pico de 8,71 GiB de memoria GPU para el checkpoint de 6,43 GB (5,99 GiB); funciona en Macs con Apple Silicon de 16 GB.
- GPU recomendadas: Apple Silicon con Metal (16 GB o mas) para ejecucion local; tambien compatible con Linux CUDA via mlx-cuda-13.
- Cabe en GPU de consumo: si, en Macs de 16 GB con Apple Silicon; no se proporcionan datos para GPU NVIDIA de consumo.
- Opciones de despliegue: libreria mlx-audio (`mlx_audio.sts.models.nemotron_voicechat`, clase `VoiceChatSession`) con `huggingface_hub` para descarga; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: los tiempos de pared declarados son 11,0 s por consulta en openbookqa y 5,8 s en sd-qa (medidos en H100 segun la tabla comparativa, con seed=42 y 2,5 s de decodificacion extra); no se declaran latencias en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OBQA limpio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Este modelo (6.2G Zero-2bit QAD)** | 11B (no verificado) | no disponible | 64,0% | OpenMDW 1.1 | Hugging Face, MLX |
| mlx-community BF16 | 11B | no disponible | 64,0% | OpenMDW 1.1 | Hugging Face, MLX |
| mlx-community 4-bit oficial | 11B | no disponible | 52,0% (13/25) | OpenMDW 1.1 | Hugging Face, MLX |
| roman220220 gptq-mlx-mixed | 11B | no disponible | 64,0% (16/25) | no disponible | Hugging Face, MLX |
| OsaurusAI JANG_2 | 11B | no disponible | 36,0% (9/25) | no disponible | Hugging Face, MLX |

El modelo iguala la precision del BF16 (64,0% y 0% de bucles) con un 3,45x menos de espacio en disco, supera al 4-bit oficial en 12 puntos de precision limpia y es un 30% mas rapido que la cuantizacion mixta de roman220220 en openbookqa (11,0 s frente a 15,8 s).

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y estan marcados como no verificados; no hay reproduccion independiente publicada.
- Los tiempos de pared de la comparativa se midieron en H100, por lo que no reflejan el rendimiento real en Apple Silicon.
- La model card original del modelo base no esta incluida en la informacion disponible; los sesgos conocidos, la cobertura de idiomas y la longitud de contexto no se detallan.
- La licencia OpenMDW 1.1 impone restricciones de uso; deben revisarse los terminos del acuerdo antes de un uso comercial.
- El informe tecnico con la metodologia de cuantizacion y la ablacion esta pendiente de publicacion, lo que limita la evaluacion de la reproducibilidad del proceso.
- El modelo esta orientado a MLX y Apple Silicon; otros runtimes (vLLM, llama.cpp, Ollama) no estan soportados segun la informacion disponible.
- La variante v2 ultra-compact (5,93 GB) del mismo autor reduce precision a 52,0% y aumenta el pico de memoria a 10,32 GiB, por lo que no debe confundirse con la version recomendada de 6,43 GB.

## Enlaces

- Hugging Face: https://huggingface.co/nabshah/NemotronLabs-VoiceChat-11B-MLX-6.2G-MCKP-QAD
- Modelo base: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-VoiceChat-11B
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- Dataset VoiceBench: https://huggingface.co/datasets/hlt-lab/voicebench
