# muhib-karim/shobdo-v3-asr-mobile

## Resumen

Shobdo-ASR-v3-Mobile (`muhib-karim/shobdo-v3-asr-mobile`, versión `3.0.0-alpha.1`) es un modelo de reconocimiento automático del habla (ASR) obtenido por ajuste fino completo de `openai/whisper-small` (241,7 millones de parámetros) para transcripción de bengalí hablado (`bn-BD`, `bn-IN`), dialectos regionales de Bangladés, habla code-mixed bengalí-inglés ("Banglish") y audio telefónico ruidoso (banda 300-3400 Hz, SNR de 5 dB). Lo desarrolla el autor `muhib-karim` y se distribuye con licencia Apache 2.0.

Su relevancia radica en que está diseñado para despliegue 100 % offline en móvil y escritorio, con conversiones listas para `whisper.cpp` (GGML/GGUF), `faster-whisper` (CTranslate2 INT8) y ONNX Runtime. Al ser un ajuste fino completo y no basado en adaptadores, las conversiones no requieren fusionar pesos adicionales. El artefacto cuantizado más pequeño (`q4_k`) ocupa 138,7 MB, lo que permite ejecutar dictado en bengalí en dispositivos iOS y Android sin conexión.

La model card reporta evaluaciones con fuga cero (hashes de texto normalizado excluidos del entrenamiento) sobre FLEURS `bn_in`, SUBAK.KO, Ben-10, Common Voice 17 y una condición telefónica a 5 dB SNR, con mejoras de entre 60 y 119 puntos porcentuales de WER respecto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino completo de `openai/whisper-small` |
| Parámetros totales | 241.734.912 (≈244 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper-small; no se especifica en la información) |
| Tipos de cuantización | `f16`, `q4_k`, `q5_0`, `q8_0` (GGML/GGUF) e `int8` (CTranslate2) |
| Idiomas soportados | Bengalí (`bn-BD`, `bn-IN`, dialectos regionales) e inglés en habla code-mixed |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGML/GGUF (whisper.cpp), CTranslate2 INT8, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder con 241,7 millones de parámetros, y se somete a ajuste fino completo de todos los pesos del encoder y del decoder (`--full-finetune --source-balanced --include-fleurs-train`). No se emplean adaptadores LoRA ni módulos adicionales, lo que simplifica la exportación a formatos de inferencia en dispositivo.

Los datos de entrenamiento provienen de `SUST-CSE-Speech/SUBAK.KO`, `SPRINGLab/IndicTTS_Bengali`, `bengaliAI/Ben-10`, `fsicoli/common_voice_17_0` y `google/fleurs`. La evaluación se realiza con fuga cero: los hashes de texto normalizado de los conjuntos de test de FLEURS `bn_in`, SUBAK.KO, Ben-10 (held-out) y Common Voice 17 `bn` se excluyen de todos los fragmentos de entrenamiento, incluido el split de YouTube de SUBAK.KO. El checkpoint más reciente es el paso 6000, aunque el mejor checkpoint según `fleurs_bn_test` es el paso 1250. No se detalla en la información disponible si hubo RLHF, DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Transcripción de voz a texto en bengalí estándar (`bn-BD`, `bn-IN`) y dialectos regionales de Bangladés.
- Reconocimiento de habla code-mixed bengalí-inglés ("Banglish") con salida en bengalí Unicode NFC.
- Transcripción robusta en audio telefónico de banda estrecha (300-3400 Hz) con relación señal-ruido de 5 dB.
- Ejecución 100 % offline en móvil y escritorio mediante `whisper.cpp`, `faster-whisper`, ONNX Runtime y CTranslate2.
- Conversión directa a GGML/GGUF, CTranslate2 INT8 y ONNX sin fusión de adaptadores.
- Tarea `transcribe` con `language="bn"`; no se documentan capacidades de traducción, diarización, timestamps ni tool calling.
- No se documentan capacidades de visión, audio más allá de ASR ni modo de razonamiento.

## Casos de uso

- Dictado offline en móvil: la variante `q4_k` (138,7 MB) se integra en apps iOS y Android con `whisper.cpp` para dictado en bengalí sin conexión, útil en zonas con conectividad intermitente.
- Transcripción de llamadas telefónicas: el modelo está entrenado para banda 300-3400 Hz y 5 dB SNR, por lo que es adecuado para centros de atención al cliente en Bangladés que necesiten transcribir grabaciones de call center.
- Subtitulado y actas de reuniones en bengalí: con `faster-whisper` CTranslate2 INT8 (233,3 MB) se puede desplegar en CPU de escritorio para transcribir audio de reuniones y generar actas.
- Procesamiento de voz code-mixed: en entornos bilingües bengalí-inglés, el modelo transcribe enunciados mezclados a Unicode NFC Bangla, útil para asistentes de voz locales.
- Investigación lingüística y dialectal: los checkpoints y métricas por paso permiten analizar el rendimiento en dialectos regionales (Ben-10) y comparar con el modelo base.
- Pipeline de datos para entrenamiento de ASR: al estar evaluado con fuga cero y publicar métricas por checkpoint, sirve como línea base reproducible para nuevos conjuntos de bengalí.
- Integración en dispositivos de bajo consumo: la variante `q5_0` (167,1 MB) y `q8_0` (252,2 MB) permiten despliegue en Raspberry Pi o dispositivos embebidos con ONNX Runtime.

## Benchmarks y rendimiento

Resultados reportados en la model card (WER / CER, evaluación con fuga cero, N=100 por split):

| Split held-out | Base (step 0) WER / CER | Último checkpoint (step 6000) WER / CER | Mejor checkpoint (step 1250) WER / CER | Delta mejor vs base |
|---|---|---|---|---|
| FLEURS `bn_in` test (zero-shot) | 115,83 % / 128,66 % | 83,59 % / 47,66 % | 26,87 % / 8,29 % | -88,96 pp / -120,37 pp |
| SUBAK.KO `bn-BD` test | 128,17 % / 120,42 % | 83,98 % / 56,17 % | 22,35 % / 7,51 % | -105,82 pp / -112,91 pp |
| SUBAK.KO telefonía 5 dB SNR | 131,09 % / 126,77 % | 86,98 % / 58,29 % | 45,93 % / 18,26 % | -85,16 pp / -108,51 pp |
| Ben-10 dialecto regional BD held-out | 141,53 % / 124,61 % | 93,54 % / 71,60 % | 80,74 % / 49,10 % | -60,79 pp / -75,51 pp |
| Common Voice 17 `bn` held-out | 155,64 % / 179,25 % | 77,14 % / 33,48 % | 36,22 % / 10,64 % | -119,42 pp / -168,61 pp |

Evolución por checkpoint (WER / CER):

| Checkpoint | FLEURS `bn` | SUBAK.KO BD | SUBAK.KO 5 dB | Ben-10 dialecto | Common Voice `bn` |
|---|---|---|---|---|---|
| Step 0 (base) | 115,83 % / 128,66 % | 128,17 % / 120,42 % | 131,09 % / 126,77 % | 141,53 % / 124,61 % | 155,64 % / 179,25 % |
| Step 250 | 42,27 % / 15,64 % | 43,10 % / 15,03 % | 67,41 % / 29,64 % | 91,85 % / 56,87 % | 58,25 % / 18,59 % |
| Step 500 | 36,33 % / 11,66 % | 34,14 % / 10,76 % | 61,08 % / 25,42 % | 89,73 % / 57,43 % | 54,59 % / 19,25 % |
| Step 750 | 30,22 % / 9,88 % | 29,45 % / 11,51 % | 49,29 % / 20,81 % | 86,05 % / 52,97 % | 41,65 % / 12,54 % |
| Step 1000 | 29,37 % / 9,41 % | 26,90 % / 10,16 % | 45,70 % / 19,61 % | 81,05 % / 51,41 % | 40,92 % / 12,22 % |
| Step 1250 (mejor) | 26,87 % / 8,29 % | 22,35 % / 7,51 % | 45,93 % / 18,26 % | 80,74 % / 49,10 % | 36,22 % / 10,64 % |
| Step 1500 | 27,08 % / 8,45 % | 25,53 % / 10,71 % | 42,06 % / 17,46 % | 83,35 % / 51,33 % | 32,99 % / 9,41 % |

Nota: el checkpoint publicado como "latest" (step 6000) tiene peor WER que el mejor checkpoint (step 1250) en la mayoría de splits, por lo que conviene evaluar qué checkpoint usar en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos, la variante `f16` (465 MB) requiere aproximadamente 1 GB de VRAM o RAM, y las cuantizadas (`q4_k`, 138,7 MB) caben en menos de 0,5 GB.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y móvil, por lo que no requiere GPU dedicada. En escritorio puede ejecutarse en CPU con `faster-whisper` CTranslate2 INT8.
- Cabe en GPU de consumo: sí, cualquier GPU con más de 1 GB de VRAM, aunque el caso de uso principal es CPU/móvil.
- Opciones de despliegue: `whisper.cpp` (GGML/GGUF), `faster-whisper` (CTranslate2 INT8), ONNX Runtime, y `transformers` con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3-Mobile | 241,7 M | No disponible (Whisper-small) | bn, en (code-mixed) | Apache 2.0 | Hugging Face, GGUF/GGML, CTranslate2, ONNX |
| `openai/whisper-small` (base) | 241,7 M | No disponible (Whisper-small) | Multilingüe (99 idiomas) | MIT | Hugging Face, whisper.cpp |
| `openai/whisper-medium` | 769 M | No disponible (Whisper-medium) | Multilingüe | MIT | Hugging Face |
| Modelos ASR bengalí específicos | No disponible | No disponible | bn | No disponible | No disponible |

El modelo base `openai/whisper-small` obtiene WER de 115,83 % en FLEURS `bn_in` según la propia model card, frente al 26,87 % del mejor checkpoint de Shobdo-ASR-v3-Mobile, lo que muestra la mejora del ajuste fino específico para bengalí. No se dispone de datos comparativos con otros modelos ASR bengalí en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado como "latest" (step 6000) rinde peor que el mejor checkpoint (step 1250) en la mayoría de splits; debe verificarse qué checkpoint se descarga y usarse el mejor si el objetivo es precisión.
- El rendimiento en dialectos regionales (Ben-10) es notablemente inferior (80,74 % WER) que en bengalí estándar (22,35 % WER); no es adecuado para dialectos muy alejados sin evaluación previa.
- En condiciones telefónicas a 5 dB SNR el WER sube a 45,93 %, por lo que en audio muy ruidoso la precisión es limitada.
- El alcance es bengalí y code-mixed bengalí-inglés; para otros idiomas debe usarse el modelo base `openai/whisper-small` sin modificar.
- La versión es `3.0.0-alpha.1`, lo que indica estado alfa; no se garantiza estabilidad de API ni de artefactos.
- No se documentan sesgos específicos, pero al estar entrenado con datasets de Bangladés y Bengala Occidental puede presentar sesgos dialectales y de dominio.
- Riesgo de alucinación en ASR: no se documenta explícitamente, pero es un riesgo inherente a modelos Whisper en audio de baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los datasets de entrenamiento (no verificadas en la información disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile
- Archivos del modelo: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/tree/main
- Demo en HF Space: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guía de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio GitHub: https://github.com/muhib-karim/shobdo
- Modelo base: https://huggingface.co/openai/whisper-small
