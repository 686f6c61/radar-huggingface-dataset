# arata-ae/negen-archive

## Resumen

negen-archive es un repositorio de modelos empaquetados por el usuario arata-ae para las aplicaciones de Negen, con el objetivo de ejecutar inferencia en el dispositivo (on-device) en plataformas Apple y Windows. No es un modelo único, sino una colección de diez carpetas, cada una con un modelo convertido o cuantizado para una tarea concreta de voz: síntesis de voz (TTS), reconocimiento automático de voz (ASR) y detección de actividad de voz/atención conversacional (VAP).

El repositorio agrupa conversiones a Core ML, ONNX y GGUF de modelos de terceros como Irodori-TTS-v5-Small (DeNA y Aratako), Qwen3-ASR-0.6B, Qwen3-TTS-12Hz (0.6B y 1.7B), Cohere-Transcribe-2.0-Nano y los modelos VAP de maai-kyoto. El total de parámetros declarados en los metadatos del Hub es de 456.018.823, y el tamaño completo del repositorio es de 9,4 GB.

Su relevancia radica en que ofrece artefactos listos para producción en dispositivos con Neural Engine (macOS 15+/iOS 18+), Metal (macOS 26+) o runtime GGUF/ONNX en Windows, con verificación de integridad por SHA-256 y licencias especificadas por carpeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: transformers de difusión (Irodori-TTS), modelos ASR/TTS tipo transformer (Qwen3, Cohere Transcribe) y modelos VAP; conversiones Core ML, ONNX y GGUF |
| Parámetros totales | 456.018.823 (metadatos del Hub, agregado del repositorio) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 16-bit (Neural Engine), 8-bit (palettized, Q8_0), 4-bit (decoder de Cohere Transcribe), 32-bit (VAP) |
| Idiomas soportados | ja, en, ko, zh, ar, de, el, es, fr, it, nl, pl, pt, vi (según metadatos; el pipeline declarado es ja) |
| Licencia | per-folder (MIT, Apache-2.0 y componentes mixtos según carpeta) |
| Formato de pesos | Core ML, ONNX, GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: distribuye conversiones y cuantizaciones de modelos base de terceros. Las carpetas de TTS (Irodori-TTS-v5-Small-PDD-4step y MF) emplean un transformer de difusión destilado a cuatro pasos, con pesos de 16-bit para el transformer de difusión, el decoder y las claves/valores de texto en Neural Engine, y 8-bit para el resto. Las variantes Qwen3-TTS-12Hz (0.6B y 1.7B) usan pesos de 8-bit y soportan clonación de voz en diez idiomas.

Las carpetas de ASR incluyen Qwen3-ASR-0.6B con pesos palettizados de 8-bit (30 idiomas, con identificación del idioma detectado) y Cohere-Transcribe-2.0-Nano con encoder de 8-bit y decoder de 4-bit (14 idiomas). Los modelos VAP de maai-kyoto (10 Hz, 32-bit) predicen el turno del interlocutor y señales de atención conversacional escuchando dos voces. No se dispone de detalles sobre datasets de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Síntesis de voz (TTS) en japonés con clonación de voz en cuatro pasos (Irodori-TTS-v5-Small).
- TTS multilingüe en diez idiomas con clonación de voz (Qwen3-TTS-12Hz, versiones 0.6B y 1.7B).
- Reconocimiento automático de voz en 30 idiomas con detección e identificación del idioma hablado (Qwen3-ASR-0.6B).
- Reconocimiento automático de voz en 14 idiomas (Cohere-Transcribe-2.0-Nano).
- Detección de actividad de voz y predicción de turno conversacional a 10 Hz, incluyendo señales de asentimiento o respuesta ("mm-hm") escuchando dos voces (MaAI-VAP).
- Ejecución on-device en Apple Neural Engine, Metal y runtimes GGUF/ONNX.
- Verificación de integridad de descargas mediante SHA-256 por archivo.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso (no son modelos de propósito general).

## Casos de uso

- Subtitulación y transcripción local en apps de notas de voz: Qwen3-ASR-0.6B-CoreML-8bit (0,90 GB) permite transcribir en 30 idiomas sin conexión en iPhone o Mac, identificando el idioma automáticamente.
- Lectura de texto en japonés con voz personalizada: Irodori-TTS-v5-Small-MF-CoreML (1,13 GB) sintetiza voz en cuatro pasos con clonación, adecuado para audiolibros o accesibilidad en macOS 15+.
- Asistentes de voz multilingües en el dispositivo: Qwen3-TTS-12Hz-0.6B-Base-CoreML-8bit (0,82 GB) cabe en un teléfono iOS 18 y ofrece TTS en diez idiomas con clonación de voz.
- Transcripción en Windows sin GPU dedicada: Cohere-Transcribe-2.0-Nano-GGUF-8bit (0,53 GB) se ejecuta con transcribe.cpp en CPU, útil para herramientas de dictado de escritorio.
- Detección de turno en conversaciones manos libres: MaAI-VAP-10Hz-CoreML (39 MB) predice cuándo el interlocutor va a hablar y cuándo conviene asentir, mejorando la naturalidad de asistentes de voz.
- Pipelines híbridos de ASR + VAP + TTS en una misma app: combinar Qwen3-ASR, MaAI-VAP y Qwen3-TTS permite construir un agente conversacional completamente local con latencia baja y sin enviar audio a la nube.
- Prototipado multiplataforma: las variantes ONNX de MaAI-VAP (41 MB) y GGUF de Irodori/Cohere permiten validar el mismo modelo en Windows, Linux y Apple antes de empaquetar la versión Core ML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada por carpeta: Irodori-TTS-v5-Small-PDD-4step-CoreML 1,15 GB; Irodori-TTS-v5-Small-MF-CoreML 1,13 GB; Irodori-TTS-v5-Small-MF-GGUF-8bit 1,65 GB; Qwen3-ASR-0.6B-CoreML-8bit 0,90 GB; Qwen3-TTS-12Hz-0.6B-Base-CoreML-8bit 0,82 GB; Qwen3-TTS-12Hz-1.7B-Base-CoreML-8bit 1,91 GB; Cohere-Transcribe-2.0-Nano-Metal-8bit 0,49 GB; Cohere-Transcribe-2.0-Nano-GGUF-8bit 0,53 GB; MaAI-VAP-10Hz-CoreML 39 MB; MaAI-VAP-10Hz-ONNX 41 MB.
- GPU recomendadas: Apple Neural Engine (macOS 15+/iOS 18+), Apple silicon con Metal (macOS 26+ para Cohere Transcribe), CPU en Windows para las variantes GGUF.
- Cabe en hardware de consumo: sí; todas las carpetas son inferiores a 2 GB y están diseñadas para dispositivos móviles y portátiles.
- Opciones de despliegue: Core ML (Neural Engine/Metal), ONNX Runtime, speech.cpp (GGUF), transcribe.cpp (GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| negen-archive (esta colección) | 456 M agregados | No disponible | No disponible | per-folder | Hugging Face, on-device |
| Aratako/Irodori-TTS-v5-Small-MF | No disponible | No disponible | No disponible | MIT y Apache-2.0 (componentes) | Hugging Face |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | No disponible | No disponible | No disponible | MIT y Apache-2.0 (componentes) | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6 B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La licencia no es única: cada carpeta tiene su propia licencia (MIT, Apache-2.0 o componentes mixtos) y es obligatorio revisar el README de cada carpeta antes de uso comercial.
- El repositorio es una recopilación de conversiones de terceros; no implica afiliación ni respaldo por parte de los autores originales.
- El pipeline declarado en el Hub es text-to-speech y el idioma principal es japonés; aunque los metadatos listan 14 idiomas, el soporte real varía por carpeta (por ejemplo, Irodori-TTS es solo japonés).
- Los modelos Core ML requieren versiones específicas de sistema operativo: macOS 15+/iOS 18+ para TTS, macOS 26+ para Cohere Transcribe Metal, iOS 17+/macOS 14+ para VAP.
- No se han publicado benchmarks, por lo que la calidad de síntesis y transcripción no puede compararse objetivamente con los modelos base.
- El tamaño del repositorio (9,4 GB) y la descarga por carpeta con revisión fijada implican que las apps deben gestionar versionado y SHA-256 para evitar artefactos obsoletos.
- Riesgo de alucinación en ASR y TTS no cuantificado en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arata-ae/negen-archive
- Sitio de Negen: https://negen.ai
- Modelo base dena-ai/Irodori-TTS-v5-Small-PDD-4step: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Modelo base Aratako/Irodori-TTS-v5-Small-MF: https://huggingface.co/Aratako/Irodori-TTS-v5-Small-MF
- Modelo base sakasegawa/Irodori-TTS-v5-Small-MF-GGUF: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-MF-GGUF
- Modelo base aufklarer/Qwen3-ASR-CoreML: https://huggingface.co/aufklarer/Qwen3-ASR-CoreML
- Modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Modelo base CohereLabs/cohere-transcribe-2.0-nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base handy-computer/cohere-transcribe-2.0-nano-gguf: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Modelo base maai-kyoto/vap_tri_kyoto: https://huggingface.co/maai-kyoto/vap_tri_kyoto
- Modelo base maai-kyoto/vap_bc_tri: https://huggingface.co/maai-kyoto/vap_bc_tri
