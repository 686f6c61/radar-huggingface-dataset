# muhib-karim/shobdo-v3-asr

## Resumen

Shobdo-ASR-v3 es un adaptador LoRA PEFT sobre `openai/whisper-large-v3-turbo` especializado en reconocimiento automático del habla (ASR) en bengalí hablado (`bn-BD`, `bn-IN`), dialectos regionales de Bangladés, habla code-mixed bangla-inglés ("banglish") y audio telefónico degradado (banda 300-3400 Hz, 5 dB de SNR). Lo desarrolla el autor de Hugging Face `muhib-karim` y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: el Whisper base no rinde bien en bengalí, en particular con acentos regionales y audio de telefonía. Shobdo-ASR-v3 adapta las proyecciones de atención y MLP (`q_proj, k_proj, v_proj, out_proj, fc1, fc2`) con LoRA para fonética bangla y robustez frente a `SpecAugment`. Se publica en múltiples formatos listos para despliegue: adaptador PEFT en safetensors, GGML/GGUF para whisper.cpp, CTranslate2 INT8 para faster-whisper y ONNX.

La relevancia práctica está en la disponibilidad de artefactos cuantizados muy compactos (desde 452 MB en `q4_k`) que permiten dictado offline en móvil y escritorio, algo poco habitual en un modelo derivado de Whisper large-v3-turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) con adaptador LoRA PEFT |
| Parametros totales | no disponible (el recuento del repo está sin verificar y no debe usarse para inferir tamaño) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper, no especificada en la información) |
| Tipos de cuantizacion | f16, q4_k, q5_0, q8_0 (GGML), int8 (CTranslate2) |
| Idiomas soportados | bn (bn-BD, bn-IN, dialectos regionales), en (code-mixed banglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGML/GGUF, CTranslate2, ONNX |
| Modelo base | openai/whisper-large-v3-turbo |
| Tamano del repo | 34,4 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo` y aplica un adaptador LoRA PEFT que modifica las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `out_proj`) y del MLP (`fc1`, `fc2`). El entrenamiento se orienta explícitamente a fonética bangla, degradación telefónica y robustez mediante `SpecAugment`. El checkpoint más reciente corresponde al paso 2800; el mejor checkpoint en `fleurs_bn_test` es el paso 2400.

Los datos de entrenamiento provienen de varios corpus: `muhib-karim/shobdo-v3-asr-corpus`, `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO`, `fsicoli/common_voice_22_0`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10`, `fsicoli/common_voice_17_0` y `google/fleurs`. La evaluación se declara con cero fuga de datos: los hashes de texto normalizado de los splits de test de FLEURS `bn_in`, SUBAK.KO, Ben-10 y Common Voice `bn` quedan excluidos de los shards de entrenamiento (también el split de YouTube de SUBAK.KO). El número total de tokens o de horas de audio de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en bengalí (`bn-BD`, `bn-IN`) con transcripción a bangla Unicode NFC (`language="bn"`, `task="transcribe"`).
- Transcripción de habla code-mixed bangla-inglés ("banglish").
- Reconocimiento de dialectos regionales de Bangladés.
- Robustez en audio telefónico degradado: banda 300-3400 Hz con 5 dB de SNR.
- Exportaciones listas para ejecución offline en móvil y escritorio (whisper.cpp, faster-whisper, ONNX).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo ASR, no un LLM generativo de propósito general.
- Capacidades multilingües limitadas a bengalí e inglés code-mixed; no es un sustituto general de Whisper para otros idiomas.

## Casos de uso

- Transcripción de llamadas de atención al cliente en Bangladés: el modelo está entrenado específicamente para telefonía de banda estrecha (300-3400 Hz) y 5 dB de SNR, lo que permite transcribir grabaciones de call center con WER declarado del 37,23 % en condiciones ruidosas.
- Dictado offline en dispositivos móviles: el artefacto `ggml-shobdo-asr-v3-q4_k.bin` (452 MB) y la versión `int8` de CTranslate2 (776,3 MB) permiten ejecutar dictado en iOS, Android, macOS, Linux y Windows sin conexión mediante whisper.cpp o faster-whisper.
- Subtitulado de contenido audiovisual en bengalí: la transcripción a Unicode NFC y el CER bajo en condiciones limpias (6,18 % en SUBAK.KO) son adecuados para generar subtítulos de vídeos y podcast en bangla.
- Anonimización y extracción de información en grabaciones de voz: al transcribir audio telefónico bangla se pueden extraer entidades o detectar palabras clave para cumplimiento normativo o análisis de calidad.
- Sistemas de accesibilidad para hablantes de bengalí: conversión de voz a texto en tiempo real en aplicaciones de asistencia, con soporte de dialectos regionales de Bangladés.
- Evaluación de calidad de audio y transcripción en pipelines de datos: el modelo puede servir como ASR de referencia para construir o depurar corpus bangla, dado que el autor documenta un protocolo de evaluación sin fuga de datos.
- Investigación en ASR de bajos recursos: el adaptador LoRA y los scripts de evaluación sobre FLEURS, SUBAK.KO, Ben-10 y Common Voice son un punto de partida reproducible para experimentos con bengalí.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Split de evaluación | WER | CER |
|---|---|---|
| FLEURS `bn_in` test | 24,54 | 7,63 |
| SUBAK.KO `bn-BD` test | 21,76 | 6,18 |
| SUBAK.KO Telephony 5 dB | 37,23 | 12,82 |
| Ben-10 Regional BD Dialect | 73,31 | 43,78 |
| Common Voice `bn` test | 31,84 | 8,26 |

La model card menciona además una comparación base vs. checkpoint: en FLEURS `bn_in` test (N=100, zero-shot), el WER base es 29,69 %; el mejor checkpoint (paso 2400) alcanza el 24,54 % indicado arriba. El resto de deltas por split no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; los artefactos publicados indican tamaños de 452 MB (`q4_k`), 547,4 MB (`q5_0`), 776,3 MB (CTranslate2 INT8), 833,7 MB (`q8_0`) y 1549,3 MB (`f16`). Con esos tamaños, la inferencia en GPU consumer es viable.
- GPU recomendadas: no especificadas por el autor. Por tamaño de los artefactos, cualquier GPU consumer con suficiente memoria para el artefacto elegido debería poder ejecutarlos; no hay datos oficiales de latencia ni throughput.
- Cabe en GPU consumer: sí, en función del artefacto (los formatos cuantizados de menos de 1 GB son los más adecuados).
- Opciones de despliegue: whisper.cpp (GGML), faster-whisper con CTranslate2 INT8, ONNX Runtime, y PEFT/safetensors con la librería `peft` sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3 | whisper-large-v3-turbo + LoRA | no disponible | no disponible | Apache 2.0 | HF (adaptador, GGML, CT2, ONNX) |
| openai/whisper-large-v3-turbo | — | no disponible en la información | no disponible | MIT/Apache (según repo de OpenAI, no confirmado aquí) | HF |
| Whisper large-v3 | — | no disponible en la información | no disponible | no disponible en la información | HF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Ámbito lingüístico restringido: está diseñado para bengalí y banglish; el propio autor advierte de que no es un sustituto general de Whisper para 99 idiomas y recomienda el modelo base para otros idiomas.
- Rendimiento bajo en dialectos regionales: WER del 73,31 % y CER del 43,78 % en Ben-10 Regional BD Dialect, lo que limita su uso en esos acentos.
- Degradación con ruido: el WER sube al 37,23 % en telefonía a 5 dB de SNR.
- Riesgo de alucinación: como todo modelo ASR basado en Whisper, puede generar texto plausible en segmentos de silencio o audio ininteligible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-large-v3-turbo` antes de producción.
- Los resultados de benchmarks están declarados por el autor y no verificados (`verified: false`).
- El recuento de parámetros del repo no está verificado; no debe usarse para estimar VRAM.
- No hay datos publicados de latencia, throughput ni requisitos mínimos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr
- Archivos del repositorio: https://huggingface.co/muhib-karim/shobdo-v3-asr/tree/main
- Demo (Shobdo v3 Bangla Studio): https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guía de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio GitHub: https://github.com/muhib-karim/shobdo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
