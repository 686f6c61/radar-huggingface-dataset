# muhib-karim/shobdo-v3-asr-mobile

## Resumen

Shobdo-ASR-v3-Mobile es un modelo de reconocimiento automático de voz (ASR) especializado en bengalí (bn-BD, bn-IN), dialectos regionales de Bangladés, habla code-mixed bangla-inglés (banglish) y audio telefónico con ruido. Lo desarrolla el autor independiente muhib-karim y parte de un ajuste completo (full fine-tuning) de openai/whisper-small, con 241.734.912 parámetros totales según los metadatos del Hub.

El modelo está pensado para dictado 100 % offline en móvil y escritorio, y por eso distribuye conversiones listas para whisper.cpp (GGML/GGUF en f16, q4_k, q5_0 y q8_0), faster-whisper (CTranslate2 INT8) y ONNX Runtime. Su relevancia actual radica en cubrir un nicho poco atendido: ASR bengalí de calidad razonable en dispositivos con pocos recursos, con artefactos cuantizados de entre 138,7 MB y 465,0 MB.

La evaluación declarada por el autor incluye WER y CER sobre FLEURS bn_in, SUBAK.KO (limpio y con 5 dB de SNR), Ben-10 (dialectos) y Common Voice bn, con exclusión declarada de hashes de texto normalizado para evitar fugas entre entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (base: openai/whisper-small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | f16, q4_k, q5_0, q8_0 (whisper.cpp GGML/GGUF); INT8 (CTranslate2); ONNX |
| Idiomas soportados | bn (bn-BD, bn-IN, dialectos regionales), en (code-mixed banglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGML/GGUF (whisper.cpp), CTranslate2 INT8, ONNX |
| Modelo base | openai/whisper-small |
| Version declarada | 3.5.0 |
| Tamano del repositorio | 32,7 GB |
| Descargas / likes | 1.294 / 1 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper small, con 241,7 M de parámetros. Según la model card, se realizó un ajuste completo de todos los pesos del encoder y del decoder de openai/whisper-small (`--full-finetune --source-balanced --include-fleurs-train`), sin adaptadores LoRA ni módulos adicionales, de modo que las conversiones a whisper.cpp, CTranslate2 y ONNX funcionan sin fusionar adaptadores.

El entrenamiento combina varios corpus: muhib-karim/shobdo-v3-asr-corpus, amithm3/shrutilipi, SUST-CSE-Speech/SUBAK.KO, fsicoli/common_voice_22_0, SPRINGLab/IndicTTS_Bengali, bengaliAI/Ben-10, fsicoli/common_voice_17_0 y google/fleurs. La model card declara evaluación sin fugas: los hashes de texto normalizado de FLEURS bn_in/test, SUBAK.KO test, Ben-10 held-out y Common Voice 17 bn/test se excluyeron de todos los shards de entrenamiento, y también se excluyó el split de YouTube de SUBAK.KO. El checkpoint más reciente es el paso 13956, y el mejor checkpoint según fleurs_bn_test es el paso 11427. No se detalla el número total de tokens de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripción de voz en bengalí estándar (bn-BD, bn-IN) a texto Unicode NFC en bengalí.
- Reconocimiento de habla code-mixed bangla-inglés (banglish).
- Transcripción de audio telefónico de banda estrecha (300-3400 Hz) con ruido, con evaluación específica a 5 dB de SNR.
- Dictado offline en móvil y escritorio mediante whisper.cpp (GGML/GGUF), faster-whisper (CTranslate2 INT8) y ONNX Runtime.
- Soporte de dialectos regionales de Bangladés, con rendimiento degradado según los benchmarks del autor.
- Ejecución en CPU y GPU mediante los runtimes anteriores; no requiere conexión a red.
- No es un modelo de propósito general: la model card recomienda usar openai/whisper-small sin modificar para idiomas distintos del bengalí.
- No se declaran capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado offline en aplicaciones móviles: con el artefacto q4_k (138,7 MB) o q5_0 (167,1 MB) y whisper.cpp, la app puede transcribir voz a bengalí en iOS y Android sin enviar audio a servidores, lo que encaja con requisitos de privacidad y conectividad intermitente.
- Atención al cliente telefónica en Bangladés: el modelo está evaluado sobre SUBAK.KO en condiciones limpias (WER 14,47) y con 5 dB de SNR (WER 32,50), por lo que puede alimentar transcripción de llamadas de centro de contacto para analítica posterior, con revisión humana en audio ruidoso.
- Subtitulado y actas de reuniones en bengalí: la conversión CTranslate2 INT8 (233,3 MB) permite transcripción por lotes en CPU de escritorio con faster-whisper, útil para generar actas o subtítulos de contenido hablado en bengalí.
- Procesamiento de contenido en banglish: al soportar habla code-mixed bangla-inglés, sirve para transcribir pódcasts, vídeos y streams de creadores bangladesíes que alternan ambos idiomas.
- Sistemas de accesibilidad: integración en teclados o asistentes de voz para usuarios bengalíes con dificultades motoras, ejecutando el modelo localmente en el dispositivo con el artefacto q8_0 (252,2 MB) para mayor fidelidad.
- Pipeline de datos para entrenamiento de ASR: el modelo puede usarse para pre-etiquetar audio bengalí no anotado antes de una revisión humana, acelerando la construcción de corpus en un idioma con recursos limitados.
- Verificación de calidad en teleasistencia: transcripción de llamadas grabadas en banda telefónica para búsqueda de palabras clave y auditoría, asumiendo el aumento de errores en condiciones de bajo SNR.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Dataset / condicion | WER | CER |
|---|---|---|
| FLEURS bn_in test | 19,49 | 6,26 |
| SUBAK.KO bn-BD test | 14,47 | 4,57 |
| SUBAK.KO telephony 5 dB SNR | 32,50 | 13,64 |
| Ben-10 dialectos regionales BD | 71,06 | 44,19 |
| Common Voice bn test | 24,63 | 7,02 |

El checkpoint más reciente es el paso 13956 y el mejor checkpoint según fleurs_bn_test es el paso 11427. No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de pesos, el artefacto q4_k (138,7 MB) y el q5_0 (167,1 MB) caben en cualquier dispositivo móvil actual, y el f16 (465,0 MB) o CTranslate2 INT8 (233,3 MB) requieren menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en CPU y dispositivos móviles, y puede ejecutarse en GPU de escritorio mediante faster-whisper.
- Cabe en GPU consumer: sí, cualquier GPU consumer moderna puede ejecutarlo con holgura; también en CPU de escritorio y en móviles iOS/Android.
- Opciones de despliegue: whisper.cpp (GGML/GGUF), faster-whisper (CTranslate2 INT8), ONNX Runtime, y la librería transformers con safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 32,7 GB, aunque cada artefacto individual pesa entre 138,7 MB y 465,0 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shobdo-ASR-v3-Mobile | 241,7 M | Ventana Whisper de 30 s | ASR bengalí + banglish + telefonía, offline | Apache 2.0 | Hugging Face, GGUF/GGML, CTranslate2, ONNX |
| openai/whisper-small | 244 M | Ventana Whisper de 30 s | ASR multilingüe general | MIT (según el repositorio original) | Hugging Face, whisper.cpp, faster-whisper |
| whisper-small ajustado a bengalí (otros fine-tunes comunitarios) | ~244 M | Ventana Whisper de 30 s | ASR bengalí | variable | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación numérica directa. La ventaja diferencial de Shobdo-ASR-v3-Mobile es la distribución de artefactos cuantizados listos para móvil y la evaluación específica en telefonía con ruido y dialectos.

## Limitaciones y advertencias

- Ámbito lingüístico restringido: está ajustado para bengalí y banglish; para otros idiomas debe usarse openai/whisper-small sin modificar, según la propia model card.
- Rendimiento pobre en dialectos regionales: WER de 71,06 y CER de 44,19 en Ben-10, lo que desaconseja su uso en producción para habla dialectal sin revisión humana.
- Degradación con ruido: el WER sube de 14,47 a 32,50 al pasar de audio limpio a 5 dB de SNR en SUBAK.KO; en entornos telefónicos reales puede ser peor.
- Riesgo de alucinación propio de Whisper: en silencios, música o audio muy degradado el modelo puede generar texto inventado; conviene aplicar detección de actividad de voz y filtros de salida.
- Sesgos: no se documentan análisis de sesgo por género, acento o clase social en la información disponible; el entrenamiento con corpus comunitarios (Common Voice, FLEURS) puede infrarrepresentar variedades menos grabadas.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false`; son cifras declaradas por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Whisper tiene su propia licencia y condiciones que conviene revisar antes de redistribuir.
- Repositorio de gran tamaño (32,7 GB): descargar el repositorio completo es costoso; conviene descargar solo el artefacto necesario.
- No se documentan requisitos de memoria ni latencias medidas, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile
- Archivos del repositorio: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/tree/main
- Demo (Shobdo v3 Bangla Studio, Space estático): https://huggingface.co/spaces/muhib-karim/shobdo-v3-studio
- Guía de dictado offline móvil y escritorio: https://github.com/muhib-karim/shobdo/blob/main/docs/OFFLINE_MOBILE_DICTATION.md
- Repositorio GitHub del proyecto: https://github.com/muhib-karim/shobdo
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset propio: https://huggingface.co/datasets/muhib-karim/shobdo-v3-asr-corpus
- Datasets de entrenamiento: https://huggingface.co/datasets/amithm3/shrutilipi, https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO, https://huggingface.co/datasets/fsicoli/common_voice_22_0, https://huggingface.co/datasets/SPRINGLab/IndicTTS_Bengali, https://huggingface.co/datasets/bengaliAI/Ben-10, https://huggingface.co/datasets/fsicoli/common_voice_17_0, https://huggingface.co/datasets/google/fleurs
- Artefactos cuantizados: https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-f16.bin, https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-q4_k.bin, https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-q5_0.bin, https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/gguf/ggml-shobdo-asr-v3-mobile-q8_0.bin, https://huggingface.co/muhib-karim/shobdo-v3-asr-mobile/resolve/main/ct2-int8/model.bin
