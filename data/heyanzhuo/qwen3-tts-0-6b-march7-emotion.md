# heyanzhuo/qwen3-tts-0.6b-march7-emotion

## Resumen

`heyanzhuo/qwen3-tts-0.6b-march7-emotion` es un modelo de síntesis de voz (text-to-speech) derivado mediante fine-tuning de `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`, publicado por el usuario heyanzhuo. Su aportación principal es el control de emociones mediante instrucciones en lenguaje natural (`instruct`) sobre una arquitectura de 0,6B de parámetros con codec de audio a 12 Hz, algo que la librería oficial `qwen-tts==0.1.1` deshabilitaba por defecto para el tamaño 0,6B.

El modelo se entrenó con 52,09 horas de audio limpio en inglés y chino procedentes del dataset `heyanzhuo/march7-drama3-tts-clean`, que cubre 12 estados emocionales con 29.463 clips. Incluye una voz específica identificada como `speaker="march7"` (`spk_id=3000`) y se distribuye también en artefactos GGUF cuantizados pensados para despliegue en NPU Hexagon (Snapdragon 8 Gen 3, HTP v75).

Su relevancia actual radica en que demuestra que un modelo TTS de 0,6B puede ofrecer control emocional instruccional con una similitud de hablante (WavLM-SV) de 0,9604 y factores de tiempo real (RTF) de 0,42–0,45 en hardware móvil, lo que lo hace apto para aplicaciones de voz en el borde con latencia baja.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS con codec de audio a 12 Hz (arquitectura talker + code predictor, detalles internos no disponibles) |
| Parámetros totales | 905.788.672 (metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: IQ4_NL, IQ4_NL_M, IQ4_NL_H, Q8_0; pesos PyTorch en bfloat16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) y GGUF (edge NPU) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice` y mantiene su arquitectura de síntesis de voz con tokenizador de audio a 12 Hz. El fine-tuning se realizó sobre 52,09 horas de audio limpio en inglés y chino con 12 estados emocionales (29.463 clips), con sobremuestreo 2x de las emociones raras y del chino, resultando en 32.644 clips de entrenamiento y 1.539 de validación. Se aplicó una corrección sobre el `code_predictor` para evitar el bug de desplazamiento (`shift`) de `ForCausalLMLoss` presente en `qwen-tts==0.1.1`, junto con una alineación exacta del prefijo en modo `non_streaming_mode=True` compatible con `qwentts.cpp`.

El entrenamiento consistió en 3 épocas sobre 3 GPU A100 de 80 GB, con `eff_batch=48`, tasa de aprendizaje `6e-6`, calentamiento coseno del 5 % y `sub_talker_weight=0.3`, en 22,4 minutos. La validación bajó de 2,4981 a 1,5173 en `val_total` (talker de 1,2731 a 0,4829; sub de 4,0833 a 3,4481) y se reporta una similitud de hablante WavLM-SV media de 0,9604 frente a la referencia en pruebas de emoción en inglés y chino. Los GGUF se calibraron con 1.153 clips balanceados multitemoción y en chino (`march7_emotions.qimx`, 249/249 tensores lineales).

## Capacidades

- Síntesis de voz (TTS) en inglés y chino con la voz `march7` (`spk_id=3000`).
- Control de emoción mediante instrucciones en lenguaje natural (`instruct`), por ejemplo `"angry: sharp, angry, heated"` o `"tender: soft, tender, intimate and gentle"`.
- Soporte de 12 estados emocionales definidos en el dataset de entrenamiento.
- Decodificación de tokens de audio a 12 Hz a través del `speech_tokenizer`.
- Ejecución en modo no streaming (`non_streaming_mode=True`) y en modo streaming en el runtime `qwentts.cpp`.
- Despliegue en NPU Hexagon (Snapdragon 8 Gen 3, HTP v75) mediante los GGUF cuantizados.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- **Audiolibros y narración expresiva**: el modelo permite dirigir el tono de cada fragmento con instrucciones de emoción, lo que facilita producir narraciones con cambios de registro sin reentrenar ni cambiar de voz.
- **Doblaje y localización en inglés y chino**: al soportar ambos idiomas con la misma voz `march7`, se puede doblar contenido entre estos idiomas manteniendo consistencia de hablante (similitud WavLM-SV de 0,9604).
- **Asistentes de voz en dispositivos móviles**: los GGUF IQ4_NL_M (655 MB) con RTF de 0,43–0,45 en Snapdragon 8 Gen 3 permiten síntesis en tiempo real en el borde sin depender de la nube.
- **Videojuegos y personajes interactivos**: el control emocional instruccional permite que un personaje responda con emoción coherente al estado del diálogo, con latencia de primer audio de ~122 ms en NPU.
- **Atención al cliente con matiz emocional**: se puede modular la voz del asistente (empática, neutra, firme) según la instrucción del flujo conversacional, útil en respuestas automatizadas.
- **Generación de contenido para redes y publicidad**: producción rápida de locuciones con emociones específicas (enfado, ternura, entusiasmo) a partir de texto, sin necesidad de grabación humana.
- **Investigación en TTS emocional**: el modelo sirve como referencia reproducible de fine-tuning emocional sobre Qwen3-TTS 0,6B, con receta de entrenamiento y correcciones documentadas.

## Benchmarks y rendimiento

Rendimiento de los artefactos GGUF en Snapdragon 8 Gen 3 (QC8650, Hexagon HTP v75) con `qwentts.cpp` y `qwen-tokenizer-12hz-BF16.gguf`:

| Fichero | Tamaño | Política de cuantización | TTFA | RTF (HTP0) |
|---|---:|---|---:|---:|
| `gguf/qwen-talker-0.6b-march7-imatrix-IQ4_NL_M.gguf` (recomendado) | 655 MB | 249 capas imatrix `IQ4_NL` + `text_proj`/`codec_head`/`code_pred.lm_head`/embeddings de audio/primera y última capa `Q8_0` | ~122 ms | 0,43–0,45 |
| `gguf/qwen-talker-0.6b-march7-imatrix-IQ4_NL_H.gguf` | 692 MB | `IQ4_NL_M` + los 5 bloques `code_pred` en `Q8_0` | ~140 ms | 0,58 |
| `gguf/qwen-talker-0.6b-march7-imatrix-IQ4_NL.gguf` | 577 MB | 249 capas lineales imatrix `IQ4_NL` | ~112 ms | 0,42 |
| `gguf/qwen-talker-0.6b-march7-Q8_0.gguf` | 924 MB | `Q8_0` completo | ~156 ms | 0,62 |

Métricas de entrenamiento reportadas: `val_total` 2,4981 → 1,5173; `val_talker` 1,2731 → 0,4829; `val_sub` 4,0833 → 3,4481; similitud de hablante WavLM-SV media de 0,9604. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- **Inferencia en PyTorch (bfloat16)**: los pesos completos suman 905,8 M de parámetros; se recomienda GPU con al menos 8–12 GB de VRAM para cargar el modelo y el tokenizador de audio con margen.
- **GPU recomendadas**: A100 80 GB (usada en entrenamiento), H100, RTX 4090 o RTX 3090 para inferencia en bfloat16.
- **Consumer GPU**: sí, cabe en GPUs de gama alta (RTX 4090/3090) en bfloat16; en GPUs con menos VRAM conviene usar los GGUF cuantizados.
- **Edge NPU**: Snapdragon 8 Gen 3 (Hexagon HTP v75) con los GGUF IQ4_NL (577–692 MB) y Q8_0 (924 MB).
- **Opciones de despliegue**: `qwen-tts` (PyTorch), `qwentts.cpp` (GGUF en CPU/NPU Hexagon); no se documentan vLLM, Ollama ni TGI para este modelo.
- **Latencia y throughput**: TTFA de ~112–156 ms y RTF de 0,42–0,62 en Snapdragon 8 Gen 3 según la cuantización; en GPU no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `heyanzhuo/qwen3-tts-0.6b-march7-emotion` | ~0,91B | No disponible | en, zh | Apache 2.0 | Fine-tuning emocional con `instruct`; GGUF para NPU Hexagon |
| `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice` | ~0,6B | No disponible | en, zh | Apache 2.0 | Modelo base; `instruct` deshabilitado para 0,6B en `qwen-tts==0.1.1` |
| Otros modelos TTS open source de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación directa con el modelo base es la más relevante: el fine-tuning añade control emocional instruccional y artefactos GGUF calibrados para NPU, manteniendo la licencia Apache 2.0 y el soporte bilingüe inglés/chino.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no se documenta cobertura de otros idiomas.
- La voz está fijada a `speaker="march7"` (`spk_id=3000`); no se indica soporte para otras voces.
- El control emocional se limita a los 12 estados emocionales presentes en el dataset de entrenamiento; fuera de ese conjunto el comportamiento no está garantizado.
- En `qwen-tts==0.1.1`, `generate_custom_voice()` fuerza `instruct = None` para el tamaño 0,6B; es necesario llamar directamente a `tts.model.generate(...)` para activar las instrucciones de emoción.
- Riesgo de alucinación y artefactos de audio no cuantificado en la información disponible; no se reportan métricas de inteligibilidad (WER/CER) ni de naturalidad (MOS).
- Los benchmarks de rendimiento se limitan a Snapdragon 8 Gen 3 con `qwentts.cpp`; no hay datos de latencia o throughput en GPU.
- Aunque la licencia es Apache 2.0, el uso comercial de la voz `march7` y del dataset de origen debería revisarse por posibles derechos de imagen o voz de terceros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/qwen3-tts-0.6b-march7-emotion
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Dataset de entrenamiento: https://huggingface.co/datasets/heyanzhuo/march7-drama3-tts-clean
