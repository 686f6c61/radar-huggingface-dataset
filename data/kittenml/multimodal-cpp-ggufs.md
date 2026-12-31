# KittenML/multimodal.cpp-ggufs

## Resumen
`KittenML/multimodal.cpp-ggufs` es un repositorio de pesos GGUF publicado por KittenML que agrupa decenas de modelos convertidos y cuantizados para el runtime `multimodal.cpp`, una implementación nativa en C++ orientada a inferencia on-device sin dependencias de Python. No es un modelo individual, sino una colección de artefactos derivados de más de cuarenta modelos originales (Whisper, FLUX, Kokoro, Qwen, Wan, Cohere, NVIDIA, entre otros) que cubren síntesis de voz, reconocimiento de voz, clasificación de audio, generación de imagen, vídeo, música y texto-a-audio.

La relevancia reside en el formato: todos los modelos se distribuyen en GGUF con el backend `ggml`, lo que permite ejecutarlos con el CLI `multimodal` en hardware de consumo x86 y ARM. El repositorio ocupa 1.305,9 GB y acumula más de 314.000 descargas, y cada subcarpeta documenta su tarea, precisiones disponibles, tamaño y licencia original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Variada: incluye transformers (encoder-decoder, DiT, VAE), conformers y modelos de difusión según la carpeta (colección de GGUF, no un modelo único) |
| Parámetros totales | No disponible (el recuento del hub no está verificado y el repositorio agrupa varios modelos) |
| Parámetros activos | No aplica (no es un MoE único) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | f32, bf16, f16, fp8, nvfp4, q8_0, q6_k, q5_k, q5_1, q5_0, q4_k, q4_1, q4_0, q3_k, q2_k, iq3_xxs (según carpeta) |
| Idiomas soportados | No disponibles en la información del repositorio |
| Licencia | `other`, heterogénea por subcarpeta: MIT, Apache-2.0, BSD-3-Clause, FLUX Kommunity License, Ideogram Non-Commercial, Fish Audio Community License, BreezeBlue Research and Non-Commercial |
| Formato de pesos | GGUF (backend ggml) |

## Arquitectura y entrenamiento
El repositorio no entrena modelos: cuantiza y empaqueta pesos originales para `multimodal.cpp`. Cada carpeta corresponde a un modelo base distinto —desde `hexgrad/Kokoro-82M` y `fishaudio/drama-3` en TTS hasta `black-forest-labs/FLUX.2-klein-4B` en imagen, `Wan-AI/Wan2.2-TI2V-5B` en vídeo, `nvidia/parakeet-tdt-0.6b-v3` en ASR o `ACE-Music/Ace-Step1.5` en música— y ofrece distintas precisiones de cuantización para ajustar el compromiso entre calidad y tamaño.

La innovación práctica es de despliegue: el runtime `multimodal.cpp` ejecuta estos modelos en C++ y se distribuye mediante un script de instalación y un CLI (`multimodal pull`, `multimodal run`). No se documentan datos de entrenamiento, volúmenes de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones arquitectónicas propias, ya que hereda las del modelo base de cada carpeta.

## Capacidades
- Generación de texto a voz (TTS): Kokoro, kItten-tts-2 en sus variantes pico, nano, mini, micro, Breeze-TTS-2, Chatterbox-Turbo, Drama-3, Qwen3-TTS, kyutai/tts, VieNeu-TTS.
- Reconocimiento de voz (ASR): Whisper large-v3-turbo, Cohere Transcribe 2.0 y Nano, KittenASR tiny/small/medium, IndicConformer 600M, Moonshine streaming, Parakeet TDT, Nemotron ASR streaming, Qwen3-ASR, TinyASR.
- Clasificación de audio: AST AudioSet.
- Diarización de hablantes: Nemotron-3-Diarization y Wespeaker ResNet34.
- Generación de imagen: FLUX.2-klein-4B, FLUX.3-image-klein, Ideogram-4.6-dev, Qwen-Image-2.1 y Turbo, Z-Image-Turbo y su ControlNet Union.
- Generación de vídeo: Wan2.1-T2V-1.3B y Wan2.2-TI2V-5B, LTX-2.5.
- Generación de música: ACE-Step 1.5.
- Ejecución on-device en C++ mediante el backend ggml.

## Casos de uso
- **Narración por lotes en servidores sin Python**: usar cualquiera de los paquetes TTS (por ejemplo, Kokoro o Kitten-TTS-2) con el CLI de `multimodal.cpp` para convertir guiones a audio en pipelines de CI, sin gestionar un entorno Python ni dependencias de CUDA.
- **Transcripción local sensible a la privacidad**: desplegar Whisper large-v3-turbo o Cohere Transcribe 2.0 en un equipo de consumo y transcribir reuniones en local, evitando enviar audio a servicios externos.
- **Subtitulado y accesibilidad en directo**: combinar los modelos ASR (Parakeet, Nemotron streaming, Moonshine streaming) con los TTS para generar subtítulos y voz sintética sobre hardware ARM en dispositivos periféricos.
- **Etiquetado automático de librerías de audio**: emplear AST AudioSet para clasificar eventos sonoros y construir metadatos de un catálogo musical o de efectos sin API externas.
- **Prototipos de generación de imagen en estación de trabajo**: usar las cuantizaciones Q4/Q5 de FLUX.2-klein-4B o Z-Image-Turbo con el runtime de `multimodal.cpp` para iterar prompts desde una máquina con una única GPU de consumo.
- **Diarización de entrevistas**: procesar el audio con Wespeaker y Nemotron-3-Diarization para asignar turnos a cada hablante antes de aplicar ASR, obteniendo transcripciones ya segmentadas.
- **Generación de clips de vídeo cortos**: probar Wan2.1-T2V-1.3B o Wan2.2-TI2V-5B en formato GGUF para clips experimentales de unos pocos segundos en local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: depende íntegramente de la carpeta elegida. Los modelos pequeños (AST AudioSet 0,8 GB, Cohere Transcribe 2.0 Nano 1,8 GB, IndicConformer 600M 6,4 GB) caben en GPU de 8 GB con cuantizaciones Q4/Q8.
- **Carpetas medianas**: Chatterbox-Turbo (6,6 GB), KittenASR Medium (7,7 GB) o Cohere Transcribe 2.0 (8,5 GB) requieren 12-16 GB de VRAM para mantener pesos y búferes en memoria.
- **Modelos grandes**: FLUX, Ideogram y Ace-Step superan los 38-72 GB en f32/bf16 y necesitan GPU profesionales (A100 80 GB, H100) o cuantizaciones Q4/Q8 con offload a RAM/VRAM combinada.
- **Compatibilidad con GPU de consumo**: plausible en RTX 3060 12 GB/4060 Ti 16 GB/4090 para TTS y ASR; las carpetas de imagen de gran tamaño sólo caben en 4090 con cuantizaciones agresivas.
- **Opciones de despliegue**: el runtime oficial `multimodal.cpp` (CLI `multimodal pull`/`multimodal run`). Al ser GGUF también pueden consumirse con herramientas basadas en ggml, aunque la compatibilidad no está documentada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares
No disponible: el repositorio agrupa modelos heterogéneos y no existe un modelo único comparable.

## Limitaciones y advertencias
- Las licencias son heterogéneas por subcarpeta: algunas son permisivas (MIT, Apache-2.0, BSD-3-Clause), pero otras prohíben uso comercial (Ideogram Non-Commercial, BreezeBlue Research and Non-Commercial, Fish Audio Community License, FLUX Kommunity License). Es obligatorio revisar el `README.md` de cada carpeta antes de producción.
- `KittenASR-Medium-Enhanced-GGUF` aparece sin licencia declarada, lo cual bloquea el uso comercial en condiciones jurídicas seguras.
- El tamaño del repositorio (1.305,9 GB) obliga a descargar subcarpetas individuales mediante `multimodal pull`, no el repo completo.
- No hay información sobre idiomas soportados en el repositorio; hay que consultar el modelo base correspondiente.
- Los riesgos de sesgo y alucinación heredan las limitaciones del modelo base de cada carpeta y no se documentan aquí.
- El recuento de parámetros del hub no está verificado; no debe usarse para estimar VRAM.

## Enlaces
- Repositorio: https://huggingface.co/KittenML/multimodal.cpp-ggufs
- Repositorio del runtime: https://github.com/KittenML/multimodal.cpp
- Script de instalación: https://raw.githubusercontent.com/KittenML/multimodal.cpp/main/install.sh
- Modelos base destacados:
  - https://huggingface.co/ACE-Music/Ace-Step1.5
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
  - https://huggingface.co/black-forest-labs/flux-3-image-klein
  - https://huggingface.co/ideogram-ai/Ideogram-4.6-dev
  - https://huggingface.co/hexgrad/Kokoro-82M
  - https://huggingface.co/openai/whisper-large-v3-turbo
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0
  - https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
