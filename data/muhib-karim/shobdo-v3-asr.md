# muhib-karim/shobdo-v3-asr

## Resumen

Shobdo-ASR-v3 es un adaptador LoRA (PEFT) sobre `openai/whisper-large-v3-turbo`, desarrollado por el usuario muhib-karim, especializado en reconocimiento automático del habla (ASR) para bangla (`bn-BD` y `bn-IN`), dialectos regionales de Bangladés, habla code-mixed bangla-inglés (banglish) y audio telefónico degradado (300-3400 Hz, 5 dB SNR). El modelo no es un Whisper generalista: ajusta las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`) para la fonética del bangla y la robustez frente a `SpecAugment` y ruido telefónico.

Se distribuye con exportaciones listas para producción: pesos GGML en cuantizaciones f16, q4_k, q5_0 y q8_0 (entre 452 MB y 1549 MB), un binario CTranslate2 INT8 de 776 MB para faster-whisper y exportaciones ONNX. El repositorio ocupa 55,1 GB y acumula 1142 descargas. Su relevancia actual radica en cubrir un hueco poco atendido por los modelos ASR occidentales: transcripción precisa de bangla real, incluyendo variantes dialectales y code-mixing.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptador LoRA PEFT sobre `openai/whisper-large-v3-turbo` |
| Parametros totales | No disponible (recuento no verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper, 30 s por segmento en la implementacion estandar) |
| Tipos de cuantizacion | GGML f16, q4_k, q5_0, q8_0; CTranslate2 INT8; ONNX |
| Idiomas soportados | bn (bn-BD, bn-IN, dialectos regionales, banglish); en (code-mixing) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGML/GGUF (whisper.cpp), CTranslate2 INT8, ONNX |

## Arquitectura y entrenamiento

Shobdo-ASR-v3 parte de `openai/whisper-large-v3-turbo` y le aplica un ajuste LoRA dirigido a las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `fc1`, `fc2`). El objetivo declarado es adaptar atencion y capas feed-forward a fonetica bangla, degradacion telefonica y robustez frente a `SpecAugment`, sin modificar el resto del backbone. El checkpoint final y el mejor checkpoint coinciden en el paso 7000.

El entrenamiento usa un corpus propio (`muhib-karim/shobdo-v3-asr-corpus`) junto con `amithm3/shrutilipi`, `SUST-CSE-Speech/SUBAK.KO`, `fsicoli/common_voice_22_0` y `fsicoli/common_voice_17_0`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10` y `google/fleurs`. El autor declara una evaluacion con fuga cero: los hashes normalizados de los splits de test de FLEURS `bn_in`, SUBAK.KO, Ben-10 retenido y Common Voice `bn` se excluyen de todos los shards de entrenamiento, y tambien se excluye el split de YouTube de SUBAK.KO.

## Capacidades

- Transcripcion ASR en unicodable NFC de bangla (`language="bn"`, `task="transcribe"`).
- Cobertura de bangla de Bangladés (`bn-BD`), India (`bn-IN`) y dialectos regionales.
- Manejo de habla code-mixed bangla-ingles (banglish).
- Robustez en telefono: audio de 300-3400 Hz con 5 dB SNR.
- Exportaciones cuantizadas orientadas a dispositivos moviles y escritorio (whisper.cpp, faster-whisper, ONNX).
- No es un reemplazo generalista de Whisper de 99 idiomas: fuera del dominio bangla/ingles debe usarse el modelo base sin modificar.

## Casos de uso

- **Dictado offline en movil (iOS/Android)**: usar el binario GGML q4_k (452 MB) con whisper.cpp, que cabe en memoria de dispositivo sin conexion; el tamano y la cuantizacion lo hacen viable para dictado en tiempo real sin red.
- **Transcripcion de llamadas telefonicas**: el modelo se ha ajustado para audio 300-3400 Hz y 5 dB SNR, asi que es adecuado para centros de atencion y analisis de llamadas con ruido alto; el WER empeora a 37,37 en el split telefonico ruidoso, por lo que conviene combinar con post-procesado o confianza.
- **Subtitulado de contenido en bengali**: digitalizacion y transcripcion de videos y podcasts en bangla y banglish para plataformas regionales; el soporte de code-mixing lo hace adecuado para creadores que mezclan ingles.
- **Analisis de dialectos regionales**: evaluar o investigar habla de Bangladés regional usando el checkpoint sobre Ben-10, aunque con la limitacion de un WER de 74,02 en ese split.
- **Backend de ASR para aplicaciones de servicios publicos**: integracion en sistemas de atencion ciudadana en bengali sobre infraestructura CPU con faster-whisper (CTranslate2 INT8, 776 MB).
- **Pipelines de datos de voz**: generar transcripciones para construir datasets etiquetados en bangla y banglish, dado el ajuste especifico a la fonetica bangla.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false` en todos los casos). Faltan datos para la mayoria de splits (la model card estaba truncada); se muestran los disponibles.

| Split | Metrica | Valor |
|---|---|---|
| FLEURS bn_in test | WER / CER | 24,06 / 7,49 |
| SUBAK.KO bn-BD test | WER / CER | 21,21 / 6,04 |
| SUBAK.KO Telephony 5 dB | WER / CER | 37,37 / 13,06 |
| Ben-10 regional BD dialect test | WER / CER | 74,02 / 44,87 |
| Common Voice bn test | WER / CER | 32,05 / 8,52 |

La model card menciona tambien un WER base zero-shot de 29,69 en FLEURS `bn_in` test (N=100), frente al mejor checkpoint, pero el dato se truncaba en la informacion disponible y no se completa.

## Requisitos de hardware

- **VRAM estimada**: no hay recuento de parametros verificado; como orientacion, el backbone `whisper-large-v3-turbo` ronda los 800 M de parametros, lo que implica aproximadamente 1,6 GB en fp16, ~0,8 GB en int8 y 0,45-0,55 GB en GGML q4_k/q5_0. Estas cifras son estimaciones basadas en el modelo base y no en pesos del adaptador.
- **GPU recomendadas**: no se indican; el modelo es pequeno para GPU de consumo, compatible con RTX 3060/4070/4090 y A100/H100 si se reescala.
- **GPU de consumo**: si, el binario q4_k (452 MB) y el INT8 (776 MB) caben en portatiles y moviles.
- **Despliegue**: whisper.cpp (GGML), faster-whisper (CTranslate2 INT8), ONNX Runtime; no se declara soporte para vLLM, TGI u Ollama.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3 | no disponible (LoRA sobre Whisper turbo) | Whisper (30 s/segmento) | WER 21-74 segun split | Apache-2.0 | HF + GGML/INT8/ONNX |
| whisper-large-v3-turbo (base) | ~800 M (no verificado) | Whisper | WER 29,69 en FLEURS bn_in (base zero-shot) | MIT / Apache-2.0 | HF |
| whisper-large-v3-turbo + LoRA generico (orientado a bangla) | no disponible | Whisper | no disponible | no disponible | no disponible |
| Seamless M4T / otros ASR multilingues | no disponible | variable | no disponible | variable | HF |

No se dispone de modelos comparables con las mismas metricas en la informacion proporcionada.

## Limitaciones y advertencias

- **Sesgo de dominio**: el modelo esta afinado para bangla; no es un reemplazo generalista de Whisper y las transcripciones de otros idiomas degradaran.
- **Rendimiento en dialectos**: el WER de 74,02 en Ben-10 sugiere una precision baja para dialectos regionales, muy por debajo de los splits estandar.
- **Alucinaciones y ruido**: el autor no reporta analisis de alucinaciones; en audio con 5 dB SNR el WER sube a 37,37, asi que conviene revisar transcripciones de llamadas.
- **Benchmarks no verificados**: todos los resultados de model-index tienen `verified: false`.
- **Licencia**: Apache-2.0, compatible con uso comercial, pero el modelo base condiciona los terminos; revisar la licencia de `openai/whisper-large-v3-turbo`.
- **Formato**: el repositorio es grande (55,1 GB) por las multiples exportaciones; no descargar el repo completo, usar los archivos individuales.
- **Datos faltantes**: no hay cifras de parametros verificadas, ni latencia, ni contexto, ni evaluacion en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr
- Demo: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guia de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Archivos del modelo: https://huggingface.co/muhib-karim/shobdo-v3-asr/tree/main
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
