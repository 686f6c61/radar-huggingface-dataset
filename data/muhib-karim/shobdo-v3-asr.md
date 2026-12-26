# muhib-karim/shobdo-v3-asr

## Resumen

Shobdo-ASR-v3 es un adaptador LoRA de PEFT sobre el modelo base openai/whisper-large-v3-turbo, desarrollado por muhib-karim, especializado en reconocimiento automático del habla (ASR) en bengalí. Cubre bengalí de Bangladés (bn-BD), bengalí de India (bn-IN), dialectos regionales bangladeshíes, habla code-mixed banglish (bengalí-inglés) y audio telefónico degradado (300-3400 Hz, relación señal-ruido de 5 dB). El objetivo es ofrecer transcripción precisa a Unicode NFC bengalí en escenarios donde el Whisper base tiene un rendimiento deficiente.

El modelo se distribuye con adaptadores LoRA, pesos combinados (merged) en GGUF/GGML, exportaciones CTranslate2 INT8 para faster-whisper y ONNX, lo que permite despliegue en escritorio, servidor y dispositivos móviles. El repositorio ocupa 34,4 GB e incluye artefactos cuantizados de entre 452 MB y 1549,3 MB, pensados para inferencia completamente offline en iOS, Android, macOS, Linux y Windows. La licencia Apache 2.0 facilita su integración en productos comerciales.

Con más de 791 descargas en su primera semana de publicación (creado el 17 de diciembre de 2026), el modelo resulta relevante para desarrolladores que necesitan ASR de bengalí en producción, especialmente en telefonía y dictado móvil, áreas donde los modelos multilingües generalistas no alcanzan la precisión necesaria en variantes dialectales y audio con ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) con adaptadores LoRA en proyecciones de atención y MLP (q_proj, k_proj, v_proj, out_proj, fc1, fc2) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado y no se infiere del tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper large-v3-turbo: 30 s por segmento) |
| Tipos de cuantizacion | GGML f16, q4_k, q5_0, q8_0; CTranslate2 INT8; ONNX |
| Idiomas soportados | Bengalí (bn-BD, bn-IN), dialectos regionales bangladeshíes, banglish (code-mixed bengalí-inglés); inglés (en) como idioma secundario en el código mixto |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA), GGUF/GGML, CTranslate2 INT8, ONNX |

## Arquitectura y entrenamiento

Shobdo-ASR-v3 adapta el modelo openai/whisper-large-v3-turbo mediante LoRA de PEFT, ajustando únicamente las proyecciones de atención (q_proj, k_proj, v_proj, out_proj) y de MLP (fc1, fc2). Esta configuración congela el resto de los pesos del modelo base y especializa la red en fonética bengalí, degradación telefónica y robustez frente a SpecAugment. El checkpoint más reciente corresponde al paso 2800, y el mejor checkpoint en FLEURS bn_in test fue el paso 2400.

El entrenamiento utiliza múltiples corpus: muhib-karim/shobdo-v3-asr-corpus, amithm3/shrutilipi, SUST-CSE-Speech/SUBAK.KO, fsicoli/common_voice_22_0, SPRINGLab/IndicTTS_Bengali, bengaliAI/Ben-10, fsicoli/common_voice_17_0 y google/fleurs. Para evitar fugas de datos, el autor excluye de todos los shards de entrenamiento los hashes de texto normalizado de FLEURS bn_in/test, SUBAK.KO test, Ben-10 held-out y Common Voice 17.0 bn/test, así como el split de YouTube de SUBAK.KO. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Transcripción de voz en bengalí (bn-BD y bn-IN) y dialectos regionales bangladeshíes a texto Unicode NFC.
- Reconocimiento de habla code-mixed banglish (bengalí-inglés).
- Robustez en audio telefónico degradado (rango 300-3400 Hz, SNR de 5 dB).
- Inferencia offline en dispositivos móviles y escritorio mediante artefactos GGML (q4_k, q5_0, q8_0, f16), CTranslate2 INT8 y ONNX.
- Compatibilidad con whisper.cpp (iOS, Android, MacWhisper), faster-whisper y librería PEFT.
- Ajuste especializado en fonética bengalí y robustez frente a SpecAugment.
- No es un reemplazo multilingüe de Whisper: para idiomas no relacionados se recomienda el modelo base sin modificar.

## Casos de uso

- Atención al cliente telefónica en Bangladés: transcripción de llamadas de centro de contactos con audio de 300-3400 Hz y 5 dB de SNR, usando el artefacto CTranslate2 INT8 para servir en CPU o GPU con baja latencia y texto Unicode NFC listo para indexar.
- Dictado offline en móviles: integración del GGML q4_k (452 MB) en aplicaciones iOS o Android para transcripción local sin conexión, orientada a usuarios bengalíes que trabajan con banglish en entornos sin red.
- Generación de subtítulos para contenido en bengalí: procesado por lotes de vídeos y pódcast con dialectos regionales, empleando GGML f16 (1549,3 MB) en escritorio para máxima fidelidad.
- Sistemas de voz a texto en centros de emergencia: captura de llamadas ruidosas con un WER de 37,23% en el split de telefonía a 5 dB, adecuado como entrada a pipelines de ticketing que toleran corrección posterior.
- Investigación en ASR de lenguas de bajos recursos: punto de partida reproducible para evaluar adaptaciones LoRA sobre bengalí, con artefactos ONNX para exportar a entornos de producción heterogéneos.
- Análisis de conversaciones de call center para cumplimiento normativo: transcripción por lotes con faster-whisper en servidor para auditar calidad y detección de temas, aprovechando la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) para Shobdo-ASR-v3. La información disponible no incluye los resultados del baseline step-0 del Whisper large-v3-turbo para algunos splits, por lo que no se muestran deltas completos.

| Split de evaluacion | WER | CER |
|---|---:|---:|
| FLEURS bn_in test | 24,54% | 7,63% |
| SUBAK.KO bn-BD test | 21,76% | 6,18% |
| SUBAK.KO Telephony 5 dB | 37,23% | 12,82% |
| Ben-10 Regional BD Dialect | 73,31% | 43,78% |
| Common Voice bn test | 31,84% | 8,26% |

El autor indica que el mejor checkpoint en FLEURS bn_in test corresponde al paso 2400 y que el baseline step-0 del modelo base obtuvo un WER de 29,69% en ese split (el CER del baseline no está disponible). No se han publicado datos adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño de los artefactos cuantizados permite estimar el consumo en disco y memoria, pero no se ofrecen cifras de VRAM.
- GPU recomendadas: no especificadas por el autor; el modelo base whisper-large-v3-turbo y los artefactos CTranslate2 INT8 son compatibles con GPU de escritorio y servidor.
- Compatibilidad con GPU de consumo: los artefactos GGML q4_k (452 MB), q5_0 (547,4 MB), q8_0 (833,7 MB) y f16 (1549,3 MB) están diseñados para whisper.cpp en iOS, Android, macOS y escritorio, lo que indica viabilidad en hardware de consumo.
- Opciones de despliegue: whisper.cpp (iOS, Android, MacWhisper), faster-whisper con CTranslate2 INT8, librería PEFT con el modelo base, y exportaciones ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Enfoque |
|---|---|---|---|---|
| Shobdo-ASR-v3 | Whisper large-v3-turbo + LoRA | PEFT, GGML, CTranslate2 INT8, ONNX | Apache 2.0 | ASR bengalí (bn-BD, bn-IN, dialectos, banglish, telefonía) |
| openai/whisper-large-v3-turbo (base) | — | Safetensors | Apache 2.0 | ASR multilingüe general; no especializado en bengalí ni telefonía |
| whisper-large-v3 (original) | — | Safetensors | Apache 2.0 | ASR multilingüe de mayor tamaño; no incluye adaptación a dialectos bengalíes |

No se dispone en la información proporcionada de modelos especializados comparables en ASR bengalí con datos de rendimiento verificables.

## Limitaciones y advertencias

- El modelo está especializado en bengalí y banglish; no debe usarse como reemplazo multilingüe de Whisper para idiomas no relacionados.
- El rendimiento en dialectos regionales bangladeshíes es bajo: WER de 73,31% y CER de 43,78% en Ben-10, por lo que no es fiable para transcripción precisa de esas variantes.
- En audio telefónico a 5 dB de SNR el WER sube al 37,23%, aceptable solo en flujos que toleran corrección o revisión humana.
- Riesgo de alucinación inherente a modelos Whisper en segmentos sin voz o con ruido extremo; requiere detección de voz previa en producción.
- La longitud de contexto (ventana de audio) no está documentada explícitamente; Whisper large-v3-turbo procesa segmentos de 30 s, pero no se confirma en la ficha.
- Los resultados de benchmarks son datos declarados por el autor y no están verificados de forma independiente.
- Los sesgos de género, dialecto y clase social inherentes a los corpus de entrenamiento (Common Voice, FLEURS, SUBAK.KO) pueden trasladarse a las transcripciones.
- Licencia Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos de los corpus de entrenamiento si se redistribuye contenido derivado.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr
- Árbol de archivos: https://huggingface.co/muhib-karim/shobdo-v3-asr/tree/main
- Demo: https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guía de dictado offline: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio: https://github.com/muhib-karim/shobdo
- GGML f16: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-f16.bin
- GGML q4_k: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-q4_k.bin
- GGML q5_0: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-q5_0.bin
- GGML q8_0: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/gguf/ggml-shobdo-asr-v3-q8_0.bin
- CTranslate2 INT8: https://huggingface.co/muhib-karim/shobdo-v3-asr/resolve/main/ct2-int8/model.bin
