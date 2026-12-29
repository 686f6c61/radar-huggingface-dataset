# muhib-karim/shobdo-v3-asr

## Resumen

Shobdo-ASR-v3 (`muhib-karim/shobdo-v3-asr`) es un adaptador LoRA PEFT sobre `openai/whisper-large-v3-turbo`, desarrollado por el usuario muhib-karim, especializado en reconocimiento automático de habla (ASR) en bengalí hablado (`bn-BD`, `bn-IN`, dialectos regionales de Bangladés y habla mixta bangla-inglés o "banglish"), con énfasis en audio telefónico degradado (300-3400 Hz, 5 dB de SNR).

El modelo resuelve el problema de la baja precisión de Whisper en banglés coloquial y en condiciones de telefonía. Para ello adapta las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`) con datos de múltiples corpus (FLEURS, SUBAK.KO, Common Voice, Shrutilipi, IndicTTS Bengali, Ben-10 y un corpus propio), aplicando `SpecAugment` para robustez frente a ruido.

Su relevancia actual radica en que se distribuye con exportaciones listas para producción: GGML/GGUF para whisper.cpp, CTranslate2 INT8 para faster-whisper y ONNX, lo que permite dictado 100 % offline en iOS, Android, macOS, Linux y Windows, además de despliegue en servidor con una ventana de contexto de audio acotada por la arquitectura Whisper (segmentos de 30 segundos, contexto de texto máximo de 448 tokens según el modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptador LoRA PEFT sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | No disponible (recuento de parámetros sin verificar; el autor no lo declara) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como dato del adaptador; hereda la ventana de audio de 30 s por segmento y el contexto de texto de Whisper large-v3-turbo |
| Tipos de cuantizacion | GGML f16, q4_k, q5_0, q8_0; CTranslate2 INT8; ONNX |
| Idiomas soportados | `bn` (bn-BD, bn-IN, dialectos regionales), habla mixta bangla-inglés (banglish); el autor indica que no es un reemplazo multilingüe de 99 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGML/GGUF, CTranslate2 (`model.bin`), ONNX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo` y aplica un adaptador LoRA PEFT que modifica únicamente las proyecciones `q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1` y `fc2`. El entrenamiento está orientado a fonética bangladesí, degradación telefónica y robustez ante `SpecAugment`. El checkpoing más reciente corresponde al paso `3180`, mientras que el mejor checkpoint en `fleurs_bn_test` es el paso `2400`.

Los datos de entrenamiento provienen de `muhib-karim/shobdo-v3-asr-corpus`, `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO`, `fsicoli/common_voice_22_0`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10`, `fsicoli/common_voice_17_0` y `google/fleurs`. El autor declara una evaluación con cero fuga de datos: los hashes normalizados de texto de FLEURS (`bn_in/test`), SUBAK.KO (`test`), el hold-out de Ben-10 y Common Voice (`bn/test`) se excluyeron de todos los shards de entrenamiento, incluido el split de YouTube de SUBAK.KO. No se indica número total de tokens ni composición porcentual del dataset, ni si hubo RLHF/DPO (procedimiento poco habitual en ASR).

## Capacidades

- Reconocimiento automático de habla en bengalí (`bn-BD`, `bn-IN`) y dialectos regionales de Bangladés.
- Transcripción de habla mixta bangla-inglés ("banglish") a banglés Unicode NFC.
- ASR en condiciones telefónicas degradadas (300-3400 Hz, SNR de 5 dB).
- Robustez ante ruido mediante `SpecAugment` durante el entrenamiento.
- Compatibilidad con `language="bn"` y `task="transcribe"` en la API de Whisper/PEFT.
- Exportaciones para inferencia offline: whisper.cpp (GGML f16, q4_k, q5_0, q8_0), faster-whisper (CTranslate2 INT8) y ONNX.
- No soporta vision, tool calling, agentes ni modo "thinking"; es un modelo exclusivamente de ASR.

## Casos de uso

- **Dictado offline en móvil (iOS/Android):** usando `ggml-shobdo-asr-v3-q4_k.bin` (452 MB) con whisper.cpp, el modelo permite transcripción local sin conexión en dispositivos con memoria limitada, adecuado por su tamaño reducido y por estar optimizado para banglés.
- **Transcripción de llamadas de atención al cliente:** con la variante CTranslate2 INT8 (776 MB) en faster-whisper sobre CPU, el modelo transcribe audio telefónico de 300-3400 Hz con un WER declarado del 37,23 % en SUBAK.KO a 5 dB, lo que permite generar actas de día en centros de contacto bangladesíes.
- **Subtitudes y transcripción de contenido en bangla:** para YouTube, pódcast y medios en `bn-BD`/`bn-IN`, el modelo ofrece un WER del 21,76 % en SUBAK.KO bn-BD test y del 24,54 % en FLEURS bn_in, suficiente para subtitulado asistido con revisión humana.
- **Procesamiento batch en servidor con GPU:** desplegando la versión CTranslate2 INT8 o la f16 GGML con faster-whisper en GPU, se pueden transcribir grandes volúmenes de audio con throughput superior a la inferencia en CPU.
- **Transcripción de habla mixta bangla-inglés:** el modelo está entrenado explícitamente para "banglish", útil en soporte técnico y entornos corporativos de Bangladés donde se mezclan términos ingleses.
- **Análisis de audio en dispositivos edge en ONNX:** la exportación ONNX permite integrar el modelo en aplicaciones Windows/Linux con runtime ONNX y sin dependencias de PyTorch, por ejemplo en quioscos de voz o sistemas de accesibilidad.
- **Pipelines de investigación en ASR bangalí:** al ser un adaptador PEFT, permite cargar el LoRA sobre `whisper-large-v3-turbo` para experimentos de fine-tuning adicional o comparación con el base sin modificar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros):

| Split de evaluación | Métrica | Valor |
|---|---|---|
| FLEURS `bn_in` test | WER | 24,54 % |
| FLEURS `bn_in` test | CER | 7,63 % |
| SUBAK.KO `bn-BD` test | WER | 21,76 % |
| SUBAK.KO `bn-BD` test | CER | 6,18 % |
| SUBAK.KO Telephony 5 dB | WER | 37,23 % |
| SUBAK.KO Telephony 5 dB | CER | 12,82 % |
| Ben-10 dialécto regional BD | WER | 73,31 % |
| Ben-10 dialécto regional BD | CER | 43,78 % |
| Common Voice `bn` test | WER | 31,84 % |
| Common Voice `bn` test | CER | 8,26 % |

La model card menciona además como baseline en FLEURS `bn_in` test un WER/CER de 29,69 % en el paso 0 (modelo base sin adaptar); la información disponible está truncada en ese punto.

## Requisitos de hardware

- No se declara un recuento de parámetros para el adaptador; los tamaños de inferencia indicados son: q4_k 452,0 MB, q5_0 547,4 MB, q8_0 833,7 MB, f16 1549,3 MB y CTranslate2 INT8 776,3 MB.
- Implementación en CPU: CTranslate2 INT8 (776,3 MB) o GGML q4_k/q5_0/q8_0 mediante whisper.cpp, viables en portátiles y servidores con CPU sin GPU dedicada.
- Implementación en GPU: no se especifican GPU recomendadas; el formato GGML f16 (1,5 GB) y CTranslate2 INT8 (776 MB) son compatibles con GPUs de consumo, aunque el autor no detalla modelos (A100, H100, RTX 4090 u otros).
- Rendimiento en dispositivos móviles: los binarios q4_k y q5_0 están pensados para iOS/Android por su tamaño.
- Opciones de despliegue: whisper.cpp, faster-whisper (CTranslate2), PEFT con PyTorch/transformers (`library_name: peft`), y ONNX runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3 | Whisper + LoRA PEFT | No disponible | `bn`, habla mixta bangla-inglés | Apache 2.0 | HF, GGML, CTranslate2, ONNX |
| OpenAI Whisper large-v3-turbo | Whisper | No disponible en esta ficha | Multilingüe (~99 idiomas) | Apache 2.0 (MIT en versiones anteriores) | HF, whisper.cpp, faster-whisper |
| Modelos ASR bangla específicos (IndicWav2Vec, etc.) | No disponible en la información proporcionada | No disponible | `bn` | No disponible | No disponible |

Nota: el autor advierte que Shobdo-ASR-v3 no es un reemplazo multilingüe de Whisper; para idiomas distintos del banglés debe utilizarse el modelo base sin adaptar.

## Limitaciones y advertencias

- Enfoque exclusivo en bengalí: no es adecuado para idiomas distintos de `bn` ni como reemplazo general de Whisper; el autor recomienda explícitamente usar `openai/whisper-large-v3-turbo` para otras lenguas.
- El WER en dialectos regionales es elevado (73,31 % WER y 43,78 % CER en Ben-10), lo que limita su uso en habla dialectal no estándar.
- En audio telefónico con 5 dB de SNR el WER sube al 37,23 %, por lo que la transcripción de llamadas requiere revisión humana o limpieza de audio.
- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false` en el model-index); no hay evaluación independiente.
- No se ha publicado información sobre sesgos de género, edad o acento, ni sobre riesgo de alucinación en segmentos de silencio o ruido, aunque son riesgos conocidos de la familia Whisper.
- El recuento de parámetros del adaptador no se ha verificado; el tamaño del repositorio (36,7 GB) incluye todas las exportaciones (GGML, CTranslate2, safetensors, ONNX) y no debe interpretarse como tamaño de un único checkpoint.
- El checkpoint final (paso 3180) no es el mejor en FLEURS `bn_in` (el mejor es el paso 2400), por lo que quien reproduzca debe elegir el checkpoint cuidadosamente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (algunos como Common Voice y FLEURS tienen sus propias condiciones).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr
- Archivos del repositorio: https://huggingface.co/muhib-karim/shobdo-v3-asr/tree/main
- Demo en Space: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Repositorio GitHub: https://github.com/muhib-karim/shobdo
- Guía de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Descarga GGML f16: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-f16.bin
- Descarga GGML q4_k: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-q4_k.bin
- Descarga GGML q5_0: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-q5_0.bin
- Descarga GGML q8_0: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-q8_0.bin
- Descarga CTranslate2 INT8: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/ct2-int8/model.bin
