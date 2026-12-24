# Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2

## Resumen

Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2 es un modelo de reconocimiento automático del habla (ASR) derivado de openai/whisper-large-v3-turbo y afinado por el usuario Bretagne para transcribir bretón (br) y francés (fr). El modelo parte de los 784.432.640 parámetros del checkpoint base de OpenAI y se ha entrenado con aproximadamente 300 horas de audio en bretón (procedentes de corpus como Komzeras, Komzou, Treuzskrivyarduriou_30s, Banque_Sonore_Dialectes_Bretons y Common Voice) más 12 horas de FLEURS en francés y 6 horas de música instrumental MUSAN (MUSAN), acumulando unas 1.500 horas efectivas de entrenamiento en 5 épocas.

La motivación principal es cubrir la transcripción de bretón estándar, una lengua de bajos recursos, con un modelo de calidad cercana a Whisper large-v3-turbo pero con el vocabulario reducido al bretón y al francés mediante la técnica de trimming. La versión v2 añade unos 40 horas de audio etiquetado, aumenta la robustez frente a ruido de fondo y amplía el conocimiento temático con 120 horas de audio sintético generado a partir de Wikipedia en bretón. Es una versión intermedia según el propio autor; se lanzan además cuantizaciones de 8 bits para faster-whisper/CTranslate2 y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer con atención bidireccional y autoregresiva) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento; expansión mediante segmentación y `return_timestamps` para audio largo |
| Tipos de cuantizacion | fp32 (maestro), bf16/fp16, cuantización de 8 bits en formato CTranslate2/faster-whisper y ONNX |
| Idiomas soportados | br (bretón) y fr (francés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX (con versiones cuantizadas en 8 bits) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo, con decodificador autoregresivo y ventana fija de 30 segundos por segmento. El vocabulario se reduce (trimming) para conservar únicamente los tokens relacionados con bretón y francés, manteniendo los padres de fusión BPE para que ningún token quede inalcanzable; la versión actual del vocabulario se actualizó el 22/12/2026. Respecto al Whisper base se aplica un pipeline de entrenamiento: preentrenamiento/calentamiento con galés y córnico (3,6 h de Common Voice brythonic, token `<|cy|>`), 4 épocas con el conjunto completo mezclado (bretón dialectal, estándar y sintético, francés y música) y una quinta época en formato currículum (dialectal → sintético → estándar). La tasa de aprendizaje máxima es 1e-5 con decaimiento coseno hasta 1e-6 y calentamiento de 66 pasos; optimizador AdamW con `(0,9; 0,98)`, `eps=1e-6`, weight decay 0,01, gradient clipping 1,0, batch efectivo 32, precisión bf16 con pesos maestros fp32 y semilla 42.

En datos se aplican concatenaciones de clips cortos hasta 20-30 s con silencios de 0,2-0,8 s, 5 % de clips cortos aislados (un tercio de los corpus de frases), música y ruido siempre aislados, etiquetado temporal en aproximadamente el 35 % de los ejemplos (60 % en frases aisladas) para habilitar `return_timestamps=True`, texto previo como prompt (`<|startofprev|>`, 200 tokens máx.) en el 40 % de ejemplos de fuentes continuas y SpecAugment ligero (máscaras de 0,05 × 10 en tiempo y frecuencia) a partir de la segunda época.

## Capacidades

- Reconocimiento de voz en bretón estándar y francés, con transcripción, cambio de idioma entre ambos y robustez frente a audio con ruido de fondo.
- Transcripción de audio corto (≤ 30 s) y audio largo mediante segmentación y marcas temporales (`return_timestamps=True` para segmentos y `"word"` para timestamps por palabra).
- Detección y evitación de alucinaciones sobre música instrumental gracias a la inclusión de MUSAN y a la opción `repetition_penalty=1.2` sugerida.
- Gestión de prompts con `condition_on_prev_tokens` y etiquetas de idioma (`<|br|>`, `<|fr|>`), con soporte de la etiqueta de cierres BPE.
- No dispone de capacidades de visión, tool calling, agentes ni reasoning multietapa; es un modelo específicamente ASR.
- Salida con timestamps a nivel de segmento y a nivel de palabra.

## Casos de uso

- Transcripción de archivos de radio o televisión en bretón emitidos por France 3 Bretagne o Sunday Times; el modelo transcribe audio largo con marcas temporales y ofrece robustez frente a ruido de fondo.
- Subtitulado y accesibilidad de vídeos culturales bretón-francés: con `return_timestamps=True` y `return_timestamps="word"` se generan subtítulos SRT/VTT sincronizados para contenido con alternancia de idioma.
- Archivos orales y corpus lingüísticos: digitalización de grabaciones dialectales de Banque_Sonore_Dialectes_Bretons con transcripción normalizada (números, horas, puntuación estándar), útil para corpus de investigación.
- Atención al cliente multilingüe br/fr en servicios públicos bretón-francés, con transcripción en tiempo casi real en GPU o CPU con cuantización de 8 bits.
- Herramientas de accesibilidad para personas sordas en medios bretones: combinación con un TTS francés o bretón para generar transcripciones y subtítulos automáticos.
- Procesamiento off-line en entornos sin GPU: la versión cuantizada en 8 bits (CTranslate2/ONNX) permite desplegar transcripción en portátiles o servidores de bajo coste.
- Evaluación comparativa de ASR para lenguas regionales: sirve como baseline reentrenable con Whisper large-v3-turbo y recetas reproducibles (curriculum, pruning de vocabulario) para otras lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB a fp16/bf16 para el checkpoint completo (784 M parámetros); entre 0,9 y 1,2 GB con cuantización de 8 bits (CTranslate2/ONNX).
- GPU recomendadas: NVIDIA A100, H100 o L40S para throughput alto en lotes; RTX 4090/3090 con precisión fp16 son suficientes para streaming de un solo canal.
- Cabe en GPU consumer modestas (GTX 1660 de 6 GB, RTX 3060 de 8/12 GB) incluso en fp16, y en GPUs de 4 GB con cuantización de 8 bits; también ejecutable en CPU con ONNX/faster-whisper, con mayor latencia.
- Opciones de despliegue: transformers (`pipeline("automatic-speech-recognition", …)`), faster-whisper/CTranslate2 (versión cuantizada de 8 bits), ONNX Runtime y servidores compatibles con Whisper (por ejemplo WhisperX, whisper.cpp) siempre que admitan el modelo convertido.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, del tamaño de segmento (30 s fijos) y de si se usa decodificación con `temperature` múltiple.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2 | 784 M | br, fr | 30 s por segmento + expansión | apache-2.0 | Ajuste específico bretón estándar con currículum y robustez a ruido |
| openai/whisper-large-v3-turbo | 784 M | 100+ idiomas | 30 s por segmento | apache-2.0 | Modelo base multilingüe de OpenAI; cobertura de bretón inferior |
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v1 | 784 M | br, fr | 30 s por segmento | apache-2.0 | Versión anterior de agosto de 2025; v2 añade ~40 h y más robustez |
| openai/whisper-large-v3 | 1.550 M | 100+ idiomas | 30 s por segmento | apache-2.0 | Mayor tamaño, mayor coste de inferencia y rendimiento general superior en tareas multilingües am-plias |

## Limitaciones y advertencias

- El modelo está optimizado para bretón estándar; puede rendir peor en variantes dialectales de bretón.
- Es una versión intermedia según el autor; no se aplicó la receta completa prevista y los benchmarks no están publicados.
- Riesgo de alucinación en audio muy ruidoso o música; el autor recomienda `repetition_penalty=1.2` en la generación.
- Entrenamiento predominante en bretón con solo 12 h de francés FLEURS; la calidad en francés puede ser inferior a la de un modelo nativo francés.
- El vocabulario se ha reducido a bretón y francés, por lo que no cubre otros idiomas aunque Whisper los soporte en su versión base.
- La licencia Apache 2.0 permite uso comercial, pero no existe evaluación formal publicada de sesgos ni de cobertura de dominio.
- La ventana fija de 30 s exige segmentación manual para audio largo y puede introducir errores en fronteras de segmento.
- No dispone de soporte de streaming nativo ni de diarización de hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Versión anterior v1: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v1
- Datasets del autor: https://huggingface.co/datasets/Bretagne/Komzeras, https://huggingface.co/datasets/Bretagne/Komzou, https://huggingface.co/datasets/Bretagne/Treuzskrivyarduriou_30s, https://huggingface.co/datasets/Bretagne/Banque_Sonore_Dialectes_Bretons, https://huggingface.co/datasets/Bretagne/commonvoice_brythonic
- HF Jobs: https://huggingface.co/docs/hub/jobs
- Introducción al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Resultados de búsqueda web devueltos: Bretagne (Wikipedia FR), Tourismebretagne, Région Bretagne y Brittany (Wikipedia EN); no son relevantes para el modelo y no se listan como fuentes técnicas.
