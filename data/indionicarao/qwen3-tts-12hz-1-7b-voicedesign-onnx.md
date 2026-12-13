# iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX es un paquete de inferencia en formato ONNX Runtime del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign, desarrollado originalmente por el equipo Qwen de Alibaba y convertido y cuantizado por el usuario iNdioNicarao (QWEN TTS Studio). El paquete esta pensado para sintesis de voz offline en CPU sobre Windows x64 y Windows ARM64 (Snapdragon), sin dependencia de PyTorch en tiempo de ejecucion.

El modelo base es un sistema de text-to-speech con capacidad de "voice design": permite describir en lenguaje natural las caracteristicas de la voz deseada (tono, genero, estilo, acento) y sintetizar audio PCM a 24 kHz. La arquitectura combina un modulo Talker de 28 capas, un Code Predictor de 5 capas con 15 cabezas LM y un decoder de habla de 12 Hz.

La relevancia de esta version concreta reside en su empaquetado: cuantizacion Q8 con `MatMulNBits` (block_size=128), tablas de embeddings en BF16 mapeadas en memoria y tokenizador nativo en Rust, lo que reduce el tamano de descarga un 36% y el uso pico de RAM un 77% respecto a la version PyTorch FP32, con una mejora de velocidad de 2,84x en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS: Talker (28 capas) + Code Predictor (5 capas, 15 cabezas LM) + decoder de habla 12 Hz |
| Parametros totales | 1.7B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 `MatMulNBits` (block_size=128, accuracy_level=4); `codec_head` y decoder en FP32; embeddings en BF16 |
| Idiomas soportados | en, zh, es, fr, de, it, ja, ko, pt, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Q8), tablas `.npy` BF16, tokenizador Rust (`tokenizer.json`, `vocab.json`, `merges.txt`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign es un sistema de sintesis de voz autorregresivo compuesto por tres modulos. El Talker (28 capas) procesa la secuencia de entrada y genera los tokens de codec; el Code Predictor (5 capas, con una proyeccion `small_to_mtp_projection` de 2048 a 1024) refina la prediccion de codigos acusticos; y un decoder de habla de 12 Hz convierte los tokens en PCM a 24 kHz. La version ONNX preserva el `codec_head` en FP32 para mantener la fidelidad del codec y la deteccion de EOS.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada. La innovacion tecnica de este paquete es la conversion a ONNX Runtime con cuantizacion Q8 `MatMulNBits`, la eliminacion de la sobrecarga de subgrafos `If` de ORT mediante cabezas LM planas de una sola operacion, y el uso de tablas de embeddings BF16 mapeadas en memoria para minimizar el consumo de RAM.

## Capacidades

- Sintesis de voz (text-to-speech) con salida PCM a 24 kHz.
- Voice design: descripcion de la voz en lenguaje natural para controlar tono, genero, estilo y acento.
- Soporte multilingue en 10 idiomas: ingles, chino, espanol, frances, aleman, italiano, japones, coreano, portugués y ruso.
- Inferencia offline en CPU sin PyTorch (solo ONNX Runtime y tokenizador Rust).
- Ejecucion en Windows x64 y Windows ARM64 (Snapdragon).
- Generacion de audio de longitud dinamica mediante el decoder FP32.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Sintesis de voz offline en aplicaciones de escritorio: el paquete ONNX permite integrar TTS en apps Windows sin dependencias de PyTorch, usando solo ONNX Runtime y el tokenizador Rust incluido.
- Lectura de contenido en dispositivos ARM64: en portatiles Snapdragon se puede generar voz natural con un uso pico de RAM de aproximadamente 2,57 GiB, adecuado para equipos con memoria limitada.
- Audiolibros y locuciones multilingues: con soporte para 10 idiomas y voice design, se pueden generar narraciones con voces descritas en lenguaje natural para cada idioma.
- Asistentes de accesibilidad: conversion de texto a voz en tiempo de ejecucion en CPU para lectores de pantalla y sistemas de asistencia, con RTF medio de 2,39x.
- Prototipado de voces para videojuegos y animacion: el voice design permite iterar rapidamente sobre caracteristicas de voz sin entrenar modelos nuevos.
- Generacion de voz en entornos sin GPU: al ejecutarse en CPU con 2,87 GB de descarga, es viable en servidores sin acelerador o en entornos de CI para pruebas de audio.
- Doobla y localizacion de contenido: sintesis en varios idiomas para doblaje preliminar o generacion de pistas de voz en distintos idiomas a partir de un mismo guion.

## Benchmarks y rendimiento

Datos verificados por el autor en CPU x64 con `onnxruntime` y WER medido con `whisper-large-v3-turbo`:

| Metrica | PyTorch FP32 CPU | ONNX Q8 (`MatMulNBits`) | Mejora |
|---|---|---|---|
| Tamano de descarga | 4,52 GB | 2,87 GB | 36% menor |
| RTF medio (5 personas, EN/ES/RU/ZH) | 6,79x | 2,39x | 2,84x mas rapido |
| RAM pico (working set) | 11.404 MiB (11,14 GiB) | 2.632 MiB (2,57 GiB) | 4,33x menos RAM |
| WER (`whisper-large-v3-turbo`) | 0,00% (0/67) | 0,00% (0/67) | +0,00 pp |
| Degeneracion / artefactos | 0/5 | 0/5 | Limpio |

No se han publicado resultados de benchmarks estandar de TTS (MOS, CMOS, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (inferencia en CPU); uso pico de RAM de aproximadamente 2,57 GiB.
- GPU recomendadas: no disponible (el paquete esta orientado a CPU).
- Cabe en CPU consumer: si, en Windows x64 y Windows ARM64 (Snapdragon), con unos 2,87 GB de disco y 2,57 GiB de RAM pico.
- Opciones de despliegue: ONNX Runtime con los ficheros `talker_q8.onnx`, `cp_backbone_q8.onnx`, `cp_heads/head_{0..14}_q8.onnx` y `decoder_12hz_fp32.onnx`; tokenizador Rust con `tokenizer.json`.
- Latencia y throughput: RTF medio de 2,39x en CPU x64 (5 personas, EN/ES/RU/ZH); es decir, se necesita mas tiempo que la duracion del audio generado en CPU. No se dispone de datos de latencia absoluta ni de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX | 1.7B | no disponible | 10 | Apache 2.0 | ONNX Q8 | Optimizado para CPU, voice design |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1.7B | no disponible | 10 | Apache 2.0 | PyTorch FP32 | Referencia de calidad; 4,52 GB, RTF 6,79x en CPU |
| Otros TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El RTF medio de 2,39x en CPU implica que la sintesis es mas lenta que tiempo real en el hardware de referencia; no es adecuado para aplicaciones de baja latencia en CPU sin aceleracion.
- El paquete esta orientado a Windows x64 y Windows ARM64; no se documenta soporte para Linux ni macOS.
- No se dispone de informacion sobre sesgos de voz, calidad percibida (MOS) ni robustez ante textos largos o dominios especializados.
- Riesgo de alucinacion o artefactos acusticos: el autor reporta 0/5 casos de degeneracion en su evaluacion, pero no se documentan pruebas extensivas.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a Alibaba Qwen Team y a QWEN TTS Studio.
- El modelo base es de voz sintetica; su uso para suplantacion de identidad o deepfakes requiere consideraciones eticas y legales.
- La longitud de contexto y los limites de texto de entrada no estan documentados.

## Enlaces

- Hugging Face: https://huggingface.co/iNdioNicarao/Qwen3-TTS-12Hz-1.7B-VoiceDesign-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
