# muhib-karim/shobdo-v3-asr-mobile

## Resumen

Shobdo-ASR-v3-Mobile es un modelo de reconocimiento automático del habla (ASR) especializado en bengalí, desarrollado por muhib-karim y publicado en Hugging Face. Se trata de un ajuste fino completo (*full fine-tuning*) de `openai/whisper-small`, con 241.734.912 parámetros según los metadatos del Hub, orientado a la transcripción offline de voz en bengalí (`bn-BD`, `bn-IN`), dialectos regionales de Bangladés, habla *code-mixed* bengalí-inglés (*Banglish*) y audio telefónico con ruido (banda 300-3400 Hz, SNR de 5 dB).

El modelo resuelve un problema práctico: desplegar dictado y transcripción en bengalí en dispositivos móviles y de escritorio sin conexión a Internet, mediante conversiones a `whisper.cpp` (GGML/GGUF), `faster-whisper` (CTranslate2 INT8) y ONNX Runtime. Su relevancia actual radica en que ofrece artefactos cuantizados listos para usar (desde 138,7 MB en `q4_k` hasta 465,0 MB en `f16`) con licencia Apache 2.0, lo que facilita la integración en aplicaciones de iOS, Android, macOS, Linux y Windows.

La versión declarada por el autor es `3.5.0`, y el repositorio incluye tanto los pesos en `safetensors` para `transformers` como los formatos optimizados para inferencia local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small de OpenAI, fine-tuning completo) |
| Parámetros totales | 241.734.912 (244M según el autor) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio típica de Whisper small; no se especifica en la información proporcionada) |
| Tipos de cuantización | f16, q4_k, q5_0, q8_0 (GGML/whisper.cpp) e int8 (CTranslate2) |
| Idiomas soportados | bengalí (`bn-BD`, `bn-IN`), dialectos regionales y habla code-mixed bengalí-inglés (Banglish); inglés (`en`) listado en metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGML/GGUF, CTranslate2, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para ASR y traducción de voz. Según la model card, se realizó un ajuste fino completo actualizando directamente todos los pesos del encoder y del decoder (sin adaptadores tipo LoRA), lo que permite generar conversiones a `whisper.cpp`, CTranslate2 y ONNX sin necesidad de fusionar adaptadores.

Los datos de entrenamiento provienen de una combinación de corpus: `muhib-karim/shobdo-v3-asr-corpus`, `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO` (incluyendo su split de YouTube), `fsicoli/common_voice_22_0`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10`, `fsicoli/common_voice_17_0` y `google/fleurs`. El autor indica un muestreo *source-balanced* con inclusión de datos de entrenamiento de FLEURS y una evaluación sin fuga de datos (*zero-leakage*): se excluyeron los hashes de texto normalizado de los conjuntos de test de FLEURS `bn_in/test`, SUBAK.KO `test`, el split retenido de Ben-10 y Common Voice 17 `bn/test`. No se especifica el número total de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Transcripción automática de voz en bengalí estándar (`bn-BD`, `bn-IN`) con salida en Unicode NFC.
- Reconocimiento de dialectos regionales de Bangladés (con rendimiento reducido, ver benchmarks).
- Transcripción de habla *code-mixed* bengalí-inglés (Banglish).
- ASR robusto en condiciones de telefonía: banda 300-3400 Hz y SNR de 5 dB.
- Ejecución 100% offline en móvil y escritorio mediante whisper.cpp, faster-whisper y ONNX Runtime.
- Inferencia en CPU y GPU con cuantizaciones de baja precisión (int8, q4_k).
- Compatible con el pipeline `automatic-speech-recognition` de `transformers` y con endpoints compatibles.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado offline en aplicaciones móviles: integración en apps de iOS y Android mediante los artefactos GGML `q4_k` (138,7 MB) o `q5_0` (167,1 MB) con whisper.cpp, permitiendo transcripción en bengalí sin conexión y sin latencia de red.
- Transcripción de llamadas telefónicas: el modelo está ajustado para audio en banda telefónica (300-3400 Hz) con SNR de 5 dB, lo que lo hace adecuado para equipos de *call centers* en Bangladés que necesitan transcribir conversaciones para control de calidad o análisis posterior.
- Atención al cliente con voz en bengalí: puede servir como capa de ASR en sistemas de IVR o *chatbots* de voz, convirtiendo las intervenciones del usuario en texto antes de pasarlas a un LLM.
- Subtitulado y accesibilidad: generación de transcripciones para vídeos y contenidos en bengalí, con despliegue en servidor usando faster-whisper con CTranslate2 INT8 (233,3 MB) para procesamiento por lotes.
- Aplicaciones de campo sin conectividad: uso en zonas rurales de Bangladés con cobertura limitada, donde el modelo GGML cuantizado puede ejecutarse en portátiles y dispositivos de borde.
- Investigación lingüística y análisis de dialectos: aunque el WER en dialectos regionales es alto (71,06 en Ben-10), el modelo puede usarse como base para estudios exploratorios o para fine-tuning adicional sobre variedades regionales.
- Transcripción de contenido TTS y corpus de voz: validación de pipelines de datos de voz en bengalí, con salida en Unicode NFC que facilita el procesamiento posterior.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Dataset | WER | CER |
|---|---|---|
| FLEURS `bn_in/test` | 19,49 | 6,26 |
| SUBAK.KO `bn-BD` test | 14,47 | 4,57 |
| SUBAK.KO telephony 5 dB | 32,50 | 13,64 |
| Ben-10 dialecto regional BD | 71,06 | 44,19 |
| Common Voice `bn/test` | 24,63 | 7,02 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en `f16` (pesos de ~465 MB): aproximadamente 1-2 GB incluyendo overhead de runtime en GPU.
- Cuantización `q4_k` (138,7 MB): cabe con holgura en cualquier GPU de consumo y en la memoria de dispositivos móviles; uso estimado inferior a 500 MB de RAM.
- Cuantización `q5_0` (167,1 MB) y `q8_0` (252,2 MB): aptas para GPU de consumo (RTX 3060 y superiores) y para ejecución en CPU.
- CTranslate2 INT8 (233,3 MB): pensado para CPU y GPU de escritorio; funciona en procesadores sin GPU dedicada.
- Cabe en GPU de consumo (RTX 3060, RTX 4090, etc.) y en Apple Silicon (M1 y superiores) mediante whisper.cpp.
- Opciones de despliegue: whisper.cpp (GGML/GGUF), faster-whisper (CTranslate2), ONNX Runtime y la librería `transformers`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (FLEURS `bn` test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3-Mobile | 241.734.912 (244M) | No disponible | 19,49 (declarado por el autor) | Apache 2.0 | Hugging Face, artefactos GGML/CT2/ONNX |
| openai/whisper-small | 244M | No disponible | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| openai/whisper-small (modelo base) | 244M | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada para evaluar frente a otras alternativas en bengalí (por ejemplo, modelos específicos de ASR para idiomas índicos). La tabla se limita a las alternativas documentadas en la ficha.

## Limitaciones y advertencias

- El rendimiento en dialectos regionales de Bangladés es notablemente bajo (WER de 71,06 y CER de 44,19 en Ben-10), por lo que no se recomienda para transcripción de dialectos sin fine-tuning adicional.
- El rendimiento cae en condiciones de telefonía ruidosa: WER de 32,50 en SUBAK.KO 5 dB, frente a 14,47 en audio limpio.
- El modelo está ajustado principalmente para bengalí; el autor recomienda usar `openai/whisper-small` sin modificar para otros idiomas. No debe asumirse buen rendimiento en inglés o en otros idiomas índicos.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`); no hay evaluación independiente disponible.
- Riesgo de alucinación típico de modelos Whisper en silencios o audio de baja calidad, especialmente en segmentos cortos o ruidosos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; revisar los términos de los datasets de entrenamiento (Common Voice, FLEURS, etc.) si se realiza redistribución derivada.
- El repositorio ocupa 25,9 GB, aunque los artefactos de inferencia individuales son mucho más pequeños; prever espacio de almacenamiento si se clonan todos los pesos.
- La longitud de contexto de audio no está documentada explícitamente en la ficha; asumir la ventana por defecto de Whisper small (30 s por segmento) hasta confirmar en la documentación del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile
- Archivos del modelo: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/tree/main
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guía de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio GitHub: https://github.com/muhib-karim/shobdo
- Modelo base: https://huggingface.co/openai/whisper-small
- Descarga GGML f16: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-f16.bin
- Descarga GGML q4_k: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-q4_k.bin
- Descarga GGML q5_0: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-q5_0.bin
- Descarga GGML q8_0: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-q8_0.bin
- Descarga CTranslate2 INT8: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/ct2-int8/model.bin
