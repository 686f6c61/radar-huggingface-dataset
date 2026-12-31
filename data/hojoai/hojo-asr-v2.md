# HojoAI/Hojo-ASR-V2

## Resumen

Hojo-ASR-V2 es un modelo de reconocimiento automático del habla (ASR) conversacional desarrollado por HojoAI. Emplea el marco clásico Encoder-Adapter-LLM, con un decodificador basado en el LLM Qwen3 y una arquitectura personalizada de fusión acústica multi-trama que combina características acústicas de grano fino con las capacidades semánticas del LLM. Está diseñado para escenarios reales complejos: entornos ruidosos, pronunciación informal, correcciones orales y cambio de código chino-inglés.

El modelo se ha optimizado mediante entrenamiento modular multi-etapa y aprendizaje por refuerzo, y soporta reconocimiento de mandarín, inglés, cantonés y dialecto de Sichuan. Respecto a Hojo-ASR-V1.5, incorpora normalización del texto de salida (puntuación y mayúsculas), un modo "clean" seleccionable mediante `transcript_mode=1`, y mejoras en grabaciones ruidosas y de campo lejano. El repositorio ocupa 12,0 GB y se distribuye bajo licencia Apache 2.0, lo que permite uso académico, personal y desarrollo comercial secundario.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-Adapter-LLM con fusión acústica multi-trama y decodificador Qwen3 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Mandarín, inglés, cantonés y dialecto de Sichuan (tags: zh, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Hojo-ASR-V2 sigue el esquema Encoder-Adapter-LLM: un encoder acústico procesa el audio, un adaptador lo proyecta al espacio del LLM y un decodificador Qwen3 genera la transcripción. La innovación principal es una arquitectura de fusión acústica multi-trama que explota características acústicas de grano fino junto con la capacidad semántica del LLM. El entrenamiento se realizó en múltiples etapas modulares seguido de aprendizaje por refuerzo (RL).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de RLHF o DPO más allá de la mención genérica a "reinforcement learning". El autor agradece el uso de WenetSpeech-Yue y WenetSpeech-Chuan como fuentes de datos para cantonés y dialecto de Sichuan.

## Capacidades

- Reconocimiento de voz conversacional en mandarín, inglés, cantonés y dialecto de Sichuan.
- Manejo de cambio de código chino-inglés (code-switching).
- Robustez en entornos ruidosos y grabaciones de campo lejano.
- Normalización del texto de salida: puntuación, mayúsculas y formato consistente.
- Modo "clean" opcional (`transcript_mode=1`) además de la transcripción estándar.
- Procesamiento por lotes (batch size configurable, por defecto 10) y entrada mediante rutas WAV, ficheros `.scp` o bytes en memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo está optimizado para habla conversacional y grabaciones ruidosas, por lo que resulta adecuado para actas automáticas de reuniones con múltiples hablantes y ruido de fondo.
- Atención al cliente: la combinación de mandarín, inglés y cambio de código permite transcribir conversaciones bilingües de soporte técnico con normalización de puntuación para su posterior análisis.
- Subtitulado y transcripción de medios: el throughput reportado (604,37× tiempo real en H200 con batch 64) permite procesar grandes volúmenes de audio de forma eficiente.
- Análisis de llamadas de centros de contacto: el modo "clean" y la normalización facilitan la generación de transcripciones listas para minería de texto y detección de intenciones.
- Sistemas de dictado en entornos ruidosos: el entrenamiento específico en escenarios ruidosos y de campo lejano lo hace apto para captura de voz en oficinas abiertas o exteriores.
- Reconocimiento de habla en dialectos chinos: el soporte de cantonés y dialecto de Sichuan permite desplegar transcripción en regiones donde esos dialectos son de uso habitual.
- Evaluación de asistentes de voz y benchmarks de código hablado: los resultados en VoiceCodeBench (CTEM 86,30 %) indican utilidad para transcribir dictado de código y comandos de programación.

## Benchmarks y rendimiento

Resultados de WER (%) en datasets públicos en inglés (↓ mejor):

| Dataset | Hojo-ASR-V1.5 WER (%) | Hojo-ASR-V2 WER (%) |
|---|---:|---:|
| AMI-Cleaned | 7,26 | 6,79 |
| Earnings22-Cleaned-AA-chunked | 5,90 | 5,24 |
| GigaSpeech-Cleaned | 7,33 | 6,96 |
| SPGISpeech | 1,70 | 1,78 |
| URGENT2024 | 9,89 | 8,81 |
| Voice Arena Monsoon | 3,47 | 3,34 |
| VoxPopuli-AA-Cleaned | 2,03 | 1,76 |
| **Mean WER** | 5,37 | 4,95 |

Benchmarks adicionales en inglés (excluidos de la media anterior):

| Dataset | Métrica | Hojo-ASR-V1.5 | Hojo-ASR-V2 |
|---|---|---:|---:|
| URGENT2024-Clean | WER (%) ↓ | 4,13 | 4,20 |
| VoiceCodeBench | WER (%) ↓ | 6,11 | 5,78 |
| VoiceCodeBench | CTEM (%) ↑ | 80,36 | 86,30 |
| LibriSpeech Clean | WER (%) ↓ | 1,15 | 1,18 |
| LibriSpeech Other | WER (%) ↓ | 2,62 | 2,63 |

Las evaluaciones se ejecutaron en GPU NVIDIA H200 mediante Hugging Face Jobs con batch size 64. El throughput agrupado fue de 644,64× tiempo real para V1.5 y 604,37× para V2. V2 usó el modo Clean únicamente en SPGISpeech.

## Requisitos de hardware

- GPU NVIDIA Ampere, Ada o Hopper recomendadas; el autor reporta tiempos en H200.
- CUDA toolkit 12.0 o superior y compilador de C++ para compilar Flash Attention.
- El repo pesa 12,0 GB en safetensors, por lo que se requiere VRAM suficiente para cargar los pesos completos (el número exacto de parámetros no está disponible para estimar la VRAM en otras precisiones).
- Las mediciones publicadas (604,37× tiempo real con batch 64) se obtuvieron en H200; no hay datos de latencia o throughput para GPU de consumo.
- Despliegue mediante el paquete Python `hojo_asr_fa==0.2.0`, PyTorch 2.9.1 y Flash Attention 2.8.3 sobre Linux. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Requiere FFmpeg con bibliotecas compartidas para la decodificación de audio.

## Comparativa con modelos similares

No se han proporcionado comparativas directas con modelos de ASR de terceros. La única referencia disponible es la comparación interna con Hojo-ASR-V1.5 y la mención a Hojo-ASR-Multi-V1 para multilingüe y multidialecto.

| Modelo | Parámetros | Contexto | Mean WER (7 datasets) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Hojo-ASR-V2 | no disponible | no disponible | 4,95 | Apache 2.0 | Hugging Face |
| Hojo-ASR-V1.5 | no disponible | no disponible | 5,37 | no disponible | Hugging Face |
| Hojo-ASR-Multi-V1 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El número de parámetros y la longitud de contexto no están publicados, lo que dificulta estimar requisitos de hardware y límites de audio por llamada.
- Solo se publican benchmarks en inglés; no hay resultados publicados para mandarín, cantonés ni dialecto de Sichuan.
- Riesgo de alucinación inherente a los modelos con decodificador LLM: el modelo puede generar texto plausible que no corresponde al audio.
- Limitaciones al procesar acentos no cubiertos (más allá de mandarín, inglés, cantonés y Sichuan) o códigos de idioma distintos.
- Los benchmarks se obtuvieron con H200 y batch 64; el rendimiento en GPU de menor capacidad no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor ofrece además soporte comercial y licencias empresariales cuyas condiciones no se detallan.
- Dependencia de hardware NVIDIA y CUDA; no se documenta ejecución en CPU ni en Apple Silicon.
- El paquete `hojo_asr_fa` está fijado a versiones concretas de PyTorch, TorchAudio y Flash Attention, lo que puede complicar la integración en entornos existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HojoAI/Hojo-ASR-V2
- Hojo-ASR-Multi-V1: https://huggingface.co/HojoAI/Hojo-ASR-Multi-V1
- Repositorio Qwen (decodificador base): https://huggingface.co/Qwen
- WenetSpeech-Yue: https://github.com/ASLP-lab/WenetSpeech-Yue
- WenetSpeech-Chuan: https://github.com/ASLP-lab/WenetSpeech-Chuan
