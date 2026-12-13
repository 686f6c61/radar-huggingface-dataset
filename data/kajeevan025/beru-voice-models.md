# kajeevan025/beru-voice-models

## Resumen

Bēru voice models es un repositorio agregado de modelos de voz (síntesis y reconocimiento) empleados por la aplicación Bēru para lectura en voz alta y dictado. No se trata de un modelo único entrenado por el autor, sino de un paquete de artefactos derivados de terceros: Kokoro-82M (hexgrad) para la voz inglesa, los modelos VITS de SYSPIN para las voces kannada, y las conversiones a ggml de whisper.cpp y whisper-kannada-small para el reconocimiento de voz. El autor (kajeevan025) se limita a exportar, cuantizar y empaquetar estos modelos, manteniendo la licencia original de cada archivo.

El repositorio ocupa 0,5 GB y contiene pesos en formato ONNX (fp16) para TTS y binarios ggml/GGUF para ASR. La voz inglesa se basa en Kokoro-82M, un modelo de síntesis de 82 millones de parámetros con salida de duraciones por token, mientras que las voces kannada son VITS de aproximadamente 58 MB cada una (fp16). El reconocimiento usa variantes de Whisper (base.en y small) cuantizadas a q5_1.

La relevancia del paquete es práctica: ofrece un conjunto coherente de modelos de voz para inglés y kannada, con checksums SHA-256 por archivo, pensado para descarga bajo demanda desde una app. No hay innovación arquitectónica propia ni datos de entrenamiento nuevos; el valor está en la integración, el empaquetado y la trazabilidad de licencias por archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (TTS inglés, ONNX), VITS (TTS kannada, ONNX), Whisper (ASR, ggml) |
| Parámetros totales | 82M (voz inglesa Kokoro); VITS kannada no disponible con precisión; Whisper base.en y small según sus arquitecturas originales |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de voz, no de texto) |
| Tipos de cuantización | fp16 (ONNX TTS); q5_1 (ASR ggml) |
| Idiomas soportados | inglés (en), kannada (kn) |
| Licencia | por archivo: MIT, Apache-2.0, BSD-2-Clause, CC BY 4.0 (corpus SYSPIN); ver tabla del repositorio |
| Formato de pesos | ONNX (fp16), ggml/GGUF (bin), JSON (vocab, lexicon, voices) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios. La voz inglesa es Kokoro-82M (hexgrad, Apache-2.0) en el commit `f3ff3571791e39611d31c381e3a41a3af07b4987`, exportada a ONNX fp16 con salida de duraciones por token; los vectores de estilo son los voicepacks originales sin modificar, reempaquetados como float32 little-endian (510x256). Las voces kannada son los modelos VITS `SYSPIN/vits_Kannada_Female` (commit `9929183c320cb35ddf3debf092b87a7f898e802d`) y `SYSPIN/vits_Kannada_Male` (commit `3e047eb738dbf8968efedeee13561568672f5895`), exportados a ONNX fp16 con duraciones por token; el corpus SYSPIN es de IISc Bangalore y ARTPARK bajo CC BY 4.0.

El reconocimiento de voz se compone de `ggml-base.en-q5_1.bin` (whisper.cpp, commit `5359861c739e955e79d9a303bcbc70fb988958b1`, MIT) para inglés y `vasista22/whisper-kannada-small` (commit `6f8e7b770513d941e4713b20adde26af32b2970b`, Apache-2.0) convertido a ggml y cuantizado a q5_1 para kannada. El lexicon inglés deriva de CMUdict (BSD-2-Clause), primera pronunciación, convertido al conjunto de fonemas de Kokoro. No se documentan datos de entrenamiento adicionales, RLHF ni innovaciones técnicas propias.

## Capacidades

- Síntesis de voz (TTS) en inglés con Kokoro-82M, con múltiples voces (af_bella, af_heart por defecto, am_michael).
- Salida de duraciones por token en los modelos TTS, útil para control de prosodia y alineación.
- Síntesis de voz en kannada con voces femenina y masculina (VITS).
- Reconocimiento automático de voz (ASR) en inglés con Whisper base.en q5_1.
- Reconocimiento automático de voz en kannada con whisper-kannada-small q5_1.
- Lexicon de pronunciación inglesa derivado de CMUdict y mapa fonema-token.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión ni audio de entrada más allá del ASR.
- Capacidades multilingües limitadas a inglés y kannada.

## Casos de uso

- Lectura en voz alta en aplicaciones móviles: la voz Kokoro-82M en ONNX fp16 permite sintetizar texto en inglés en el dispositivo, con selección entre voces masculinas y femeninas y control de duración por token.
- Accesibilidad para personas con discapacidad visual: integración del TTS inglés y kannada para narrar contenido de la app, con descarga bajo demanda desde commits fijados y verificación SHA-256.
- Dictado por voz en inglés: el ASR Whisper base.en q5_1 (59,7 MB) es adecuado para transcripción en tiempo real en dispositivos con recursos limitados.
- Dictado por voz en kannada: whisper-kannada-small q5_1 (190 MB) permite transcripción en kannada en la app, con licencia Apache-2.0.
- Asistentes conversacionales bilingües: combinación de ASR y TTS para flujos de voz en inglés y kannada dentro de una misma aplicación.
- Aprendizaje de idiomas: síntesis de pronunciación inglesa con lexicon CMUdict y voces Kokoro para práctica de lectura, y síntesis kannada para hablantes que aprenden el idioma.
- Prototipado de interfaces de voz: los artefactos ONNX y ggml se pueden integrar en pipelines de inferencia locales sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para TTS inglés (Kokoro-82M ONNX fp16): aproximadamente 0,5-1 GB, apto para CPU y GPU de gama baja.
- VRAM estimada para TTS kannada (VITS fp16, ~58 MB por voz): inferior a 0,5 GB, ejecutable en CPU.
- VRAM estimada para ASR inglés (Whisper base.en q5_1, 59,7 MB): inferior a 1 GB, apto para CPU.
- VRAM estimada para ASR kannada (Whisper small q5_1, 190 MB): aproximadamente 1-2 GB, apto para GPU consumer y CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es suficiente; también A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en todas las mencionadas.
- Opciones de despliegue: ONNX Runtime (TTS), whisper.cpp (ASR), llama.cpp no aplica; no se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bēru voice models (este repo) | 82M (TTS en), VITS kannada, Whisper base/small | no aplica | en, kn | por archivo (MIT, Apache-2.0, BSD-2-Clause, CC BY 4.0) | ONNX, ggml |
| Kokoro-82M (hexgrad) | 82M | no aplica | en (principalmente) | Apache-2.0 | safetensors, ONNX |
| Whisper (OpenAI) | 39M-1,55B según variante | no aplica | multilingüe | MIT | PyTorch, ggml |
| VITS SYSPIN (IISc/ARTPARK) | no disponible | no aplica | kn | MIT (pesos), CC BY 4.0 (corpus) | PyTorch, ONNX |

## Limitaciones y advertencias

- El repositorio no tiene una licencia única; cada archivo conserva la de su fuente y el uso comercial debe verificarse archivo por archivo (MIT, Apache-2.0, BSD-2-Clause, CC BY 4.0 con atribución).
- Las voces kannada requieren atribución al corpus SYSPIN (IISc Bangalore y ARTPARK, CC BY 4.0).
- Riesgo de uso indebido para suplantación de identidad: la model card prohíbe explícitamente impersonar personas reales o presentar el audio como dicho por alguien que no lo dijo.
- Cobertura lingüística limitada a inglés y kannada; no hay soporte para otros idiomas.
- El ASR inglés usa Whisper base.en, con precisión limitada en comparación con variantes mayores; el kannada usa Whisper small, con posibles errores en dominios específicos.
- No se documentan sesgos concretos ni tasas de alucinación; al ser modelos de voz, el riesgo principal es la calidad de síntesis y transcripción, no la generación de texto libre.
- Los archivos `speakers.json` de kannada listan variantes fp32/int8 que no están incluidas en el repositorio.
- No hay benchmarks publicados que permitan evaluar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kajeevan025/beru-voice-models
- Kokoro-82M (hexgrad): https://huggingface.co/hexgrad/Kokoro-82M
- SYSPIN VITS Kannada Female: https://huggingface.co/SYSPIN/vits_Kannada_Female
- SYSPIN VITS Kannada Male: https://huggingface.co/SYSPIN/vits_Kannada_Male
- whisper-kannada-small (vasista22): https://huggingface.co/vasista22/whisper-kannada-small
- whisper.cpp (ggerganov): https://github.com/ggerganov/whisper.cpp
- CMUdict: https://github.com/cmusphinx/cmudict
