# muhib-karim/shobdo-v3-asr

## Resumen

Shobdo-ASR-v3 (`muhib-karim/shobdo-v3-asr`) es un adaptador LoRA PEFT sobre `openai/whisper-large-v3-turbo` disenado especificamente para reconocimiento automatico del habla en bengali (bangla), incluyendo las variantes de Bangladesh (`bn-BD`) e India (`bn-IN`), dialectos regionales bangladesies, habla code-mixed bangla-ingles (banglish) y audio telefonico degradado (`300-3400 Hz`, relacion senal-ruido de 5 dB). El modelo lo desarrolla el autor independiente muhib-karim y se publica bajo licencia Apache 2.0.

La propuesta no es un Whisper generalista de 99 idiomas, sino una adaptacion de las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`) para la fonetica del bangla, la degradacion telefonica y la robustez frente a `SpecAugment`. El repositorio incluye, ademas del adaptador, exportaciones fusionadas en GGML/GGUF para whisper.cpp, CTranslate2 INT8 para faster-whisper y ONNX, lo que permite despliegue offline en movil y escritorio.

Su relevancia actual es practica: cubre un hueco poco atendido (ASR en bangla con enfasis en telefonia y dialectos) y ofrece artefactos cuantizados listos para produccion, con tamanos que van de 452 MB (q4_k) a 1,55 GB (f16), lo que hace viable la inferencia en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), adaptado mediante LoRA PEFT sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | No disponible (el recuento del adaptador no permite inferir el tamano del modelo fusionado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | `f16`, `q4_k`, `q5_0`, `q8_0` (GGML/GGUF) e `int8` (CTranslate2) |
| Idiomas soportados | `bn` (bn-BD, bn-IN, dialectos regionales), `en` (code-mixed banglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA), GGML/GGUF, CTranslate2 INT8, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de la familia Whisper, y aplica un adaptador LoRA PEFT (libreria `peft`) que modifica las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`). El autor indica que esta adaptacion se orienta a fonetica bangla, degradacion telefonica y robustez frente a `SpecAugment`. El checkpoint mas reciente corresponde al paso `2800`, y el mejor checkpoint en `fleurs_bn_test` es el paso `2400`.

El entrenamiento se ha realizado sobre una mezcla de corpus publicos y propios declarados en la model card: `muhib-karim/shobdo-v3-asr-corpus`, `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO`, `fsicoli/common_voice_22_0`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10`, `fsicoli/common_voice_17_0` y `google/fleurs`. El autor declara una evaluacion con "zero-leakage": los hashes normalizados de los splits de test de FLEURS (`bn_in/test`), SUBAK.KO (`test`), Ben-10 y Common Voice 17 (`bn/test`), asi como el split de YouTube de SUBAK.KO, se excluyeron de todos los shards de entrenamiento. No se especifican el numero total de tokens de audio, la composicion exacta del dataset ni si se aplico RLHF/DPO (en un modelo ASR no seria lo habitual).

## Capacidades

- Reconocimiento automatico del habla en bangla (`bn-BD`, `bn-IN`) y dialectos regionales bangladesies, con transcripcion a bangla Unicode NFC (`language="bn"`, `task="transcribe"`).
- Transcripcion de habla code-mixed bangla-ingles (banglish).
- Robusta frente a audio telefonico degradado (`300-3400 Hz`, SNR de 5 dB) y aumentacion tipo `SpecAugment`.
- Exportaciones para despliegue offline: whisper.cpp (GGML/GGUF), faster-whisper (CTranslate2 INT8) y ONNX.
- No es un reemplazo generalista de Whisper para otros idiomas: para lenguas no relacionadas debe usarse el modelo base sin modificar.
- Soporte de tool calling / function calling: no disponible (modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio generativo): no disponibles.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo esta entrenado especificamente para audio telefonico de banda estrecha (`300-3400 Hz`) y baja relacion senal-ruido (5 dB), por lo que puede transcribir llamadas de centros de contacto en bangla antes de pasarlas a un sistema de analisis o enrutado.
- Transcripcion de contenido audiovisual en bangla: videos, podcasts y programas de YouTube en bangla o banglish, usando la exportacion CTranslate2 INT8 para procesar grandes volumenes en CPU o GPU de forma economica.
- Subtitulado y accesibilidad: generacion de subtitulos para contenido en bangla (incluido code-mixed banglish) en plataformas educativas o medios locales.
- Dictado offline en movil y escritorio: con los artefactos GGML `q4_k` (452 MB) o `q5_0` (547 MB) se puede integrar dictado en bangla en iOS, Android, macOS, Linux y Windows mediante whisper.cpp, sin conexion a red.
- Analisis de llamadas para calidad y cumplimiento: transcripcion masiva de grabaciones telefonicas para auditoria, deteccion de fraude o analisis de sentimiento en mercados de Bangladesh.
- Investigacion linguistica y dialectologia: evaluacion y estudio de dialectos regionales bangladesies (el split Ben-10 mide rendimiento en dialectos, con WER de 73,31 %, lo que permite caracterizar donde falla el modelo).
- Sistemas de voz a texto en entornos con recursos limitados: despliegue en servidores CPU mediante faster-whisper INT8 (776,3 MB) para reducir costes de infraestructura frente a GPU.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`). El checkpoint mas reciente es el paso `2800`; el mejor checkpoint en `fleurs_bn_test` es el paso `2400`.

| Split de evaluacion | WER | CER |
|---|---|---|
| FLEURS `bn_in` test | 24,54 % | 7,63 % |
| SUBAK.KO `bn-BD` test | 21,76 % | 6,18 % |
| SUBAK.KO Telephony 5 dB (`noisy_5db`) | 37,23 % | 12,82 % |
| Ben-10 Regional BD Dialect test | 73,31 % | 43,78 % |
| Common Voice `bn` test | 31,84 % | 8,26 % |

La model card menciona ademas un WER base (step 0) de 29,69 % en FLEURS `bn_in` test (N=100), frente al 24,54 % del mejor checkpoint, lo que supone una mejora de aproximadamente 5,15 puntos porcentuales en ese split. No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos splits.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; segun los tamanos de los artefactos publicados, las exportaciones GGML ocupan entre 452 MB (`q4_k`) y 1.549,3 MB (`f16`), y la exportacion CTranslate2 INT8 ocupa 776,3 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano de los artefactos, cabe en GPU de consumo (por ejemplo, tarjetas con 4-8 GB de VRAM) usando cuantizaciones `q4_k`/`q5_0`/`int8`; el modelo base `whisper-large-v3-turbo` sin cuantizar requiere mas memoria, pero no se da una cifra concreta.
- Cabe en GPU de consumo: si, con las exportaciones cuantizadas (GGML `q4_k`, `q5_0`, `q8_0` y CTranslate2 INT8). No se especifican modelos concretos de GPU.
- Opciones de despliegue: whisper.cpp (GGML/GGUF), faster-whisper (CTranslate2 INT8), ONNX, y el adaptador PEFT original con la libreria `peft`. El autor enlaza una guia de dictado offline para iOS, Android, macOS, Linux y Windows.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento en bangla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3 | No disponible (adaptador sobre whisper-large-v3-turbo) | No disponible | WER 21,76-73,31 % segun split (datos del autor) | Apache 2.0 | Hugging Face, GGUF/GGML, CTranslate2, ONNX |
| `openai/whisper-large-v3-turbo` (base) | No disponible en la informacion | No disponible | WER base 29,69 % en FLEURS `bn_in` test (segun el autor) | Apache 2.0 (modelo base de OpenAI) | Hugging Face |
| Otros modelos ASR en bangla | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos en los mismos splits, por lo que la comparativa se limita al modelo base declarado por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado con corpus de Bangladesh e India, el rendimiento puede degradarse en otras variantes del bangla.
- Riesgo de alucinacion: como todo modelo ASR basado en Whisper, puede generar transcripciones plausibles pero incorrectas en audio muy ruidoso o con vocabulario fuera de dominio; el WER de 37,23 % en telefono a 5 dB y de 73,31 % en dialectos regionales indica margen de error elevado en esos escenarios.
- Limitaciones de contexto o idioma: no es un reemplazo generalista de Whisper para 99 idiomas; para lenguas distintas del bangla debe usarse el modelo base sin modificar.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; el modelo base `openai/whisper-large-v3-turbo` tambien es Apache 2.0.
- Caveats para produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); el recuento de parametros del adaptador no permite inferir el tamano del modelo fusionado; el rendimiento en dialectos regionales (Ben-10, WER 73,31 %) es bajo y desaconseja su uso sin validacion en esos casos; no se especifican latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr
- Demo en vivo (Shobdo v3 Bangla Studio, HF Space): https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guia de dictado offline para movil y escritorio: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio GitHub: https://github.com/muhib-karim/shobdo
- Archivos del modelo: https://huggingface.co/muhib-karim/shobdo-v3-asr/tree/main
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset propio: https://huggingface.co/datasets/muhib-karim/shobdo-v3-asr-corpus
- Dataset Shrutilipi: https://huggingface.co/datasets/amithm3/shrutilipi
- Dataset SUBAK.KO: https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO
- Dataset Common Voice 22.0: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Dataset IndicTTS Bengali: https://huggingface.co/datasets/SPRINGLab/IndicTTS_Bengali
- Dataset Ben-10: https://huggingface.co/datasets/bengaliAI/Ben-10
- Dataset Common Voice 17.0: https://huggingface.co/datasets/fsicoli/common_voice_17_0
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
