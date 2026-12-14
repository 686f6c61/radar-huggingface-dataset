# aman4014/whisper-large-v3-turbo-de-en-weights-20-50-30

## Resumen

Whisper Large v3 Turbo DE–EN (20/50/30) es un ajuste fino completo del modelo `openai/whisper-large-v3-turbo` realizado por el autor `aman4014`. Se trata de un experimento de ablación centrado en el optimizador AdEMAMix con una ponderación de tareas de 20/50/30, orientado a mejorar el reconocimiento automático del habla (ASR) y la traducción de voz en el par alemán-inglés. El modelo parte de la arquitectura Whisper large-v3-turbo, con 32 capas de codificador y 4 de decodificador y una dimensión de modelo de 1.280.

El modelo resuelve dos tareas principales sobre audio: transcripción ASR en alemán e inglés, y traducción directa de voz a texto entre ambos idiomas (alemán a inglés y inglés a alemán). Para la dirección inglés a alemán introduce un token de tarea personalizado, `<|en_to_de|>` con id 51866, que no existe en el Whisper original y que debe pasarse explícitamente como `decoder_input_ids`. Los pesos se distribuyen en `safetensors` en `bfloat16` y el repositorio ocupa 1,6 GB.

Es relevante porque demuestra que un ajuste fino de una sola fase con AdEMAMix y una ponderación de tareas concreta mejora la traducción inglés a alemán respecto a otra ablación del mismo autor (10-70-10-10), manteniendo un WER competitivo en ASR alemán (7,86 % en FLEURS). El modelo tiene licencia MIT y está pensado para experimentación e integración en pipelines de ASR y traducción de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder, 32 capas encoder / 4 capas decoder, d_model=1280) |
| Parametros totales | 808.879.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por llamada; `max_length=448` tokens de decodificacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | aleman (de) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16, 1.617,8 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Whisper, heredado de `openai/whisper-large-v3-turbo`. El codificador procesa espectrogramas de audio de hasta 30 segundos y el decodificador genera texto autoregresivamente con búsqueda por haces (`num_beams=4` por defecto en `generation_config.json`, `max_length=448`, `no_repeat_ngram_size=3`, `repetition_penalty=1.2`). El vocabulario tiene 51.867 tokens, ampliado con el token personalizado `<|en_to_de|>` (id 51866) para la tarea de traducción inglés a alemán.

El entrenamiento consistió en un ajuste fino completo de una sola fase con el optimizador AdEMAMix, `lr=2e-5`, batch efectivo de 12.288 (batch por dispositivo 32, acumulación de gradiente 96, 4 GPUs), `max_steps=2.022`, `label_smoothing=0.1` y schedule coseno. Los datos provienen del dataset `aman4014/translated-german-english-asr`. La ponderación de tareas 20/50/30 define el reparto de la señal de entrenamiento entre las tareas del modelo. El prompt multitarea se construye con tokens especiales: `<|startoftranscript|>`, token de idioma, token de tarea (`<|transcribe|>`, `<|translate|>` o `<|en_to_de|>`) y `<|notimestamps|>`.

## Capacidades

- Reconocimiento automático del habla (ASR) en alemán, con salida en texto alemán.
- Reconocimiento automático del habla en inglés, con salida en texto inglés.
- Traducción de voz alemán a inglés (speech translation) mediante `<|translate|>`.
- Traducción de voz inglés a alemán mediante el token personalizado `<|en_to_de|>`.
- Procesamiento de audio de hasta 30 segundos por llamada; para audio más largo es necesario trocear en ventanas.
- Generación con búsqueda por haces configurable (`num_beams`) y control de repetición.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de voz a texto.
- No dispone de capacidades de visión ni de audio generativo.

## Casos de uso

- Transcripción de reuniones en alemán: el modelo convierte grabaciones de hasta 30 s por fragmento en texto alemán con un WER del 7,86 % en FLEURS; para reuniones largas se trocea el audio y se concatenan las salidas.
- Subtitulado de contenido audiovisual alemán-inglés: usando la tarea de traducción de voz, se generan subtítulos en inglés a partir de audio alemán sin pasar por un sistema de traducción de texto separado.
- Atención al cliente en centros de contacto bilingües: transcripción en tiempo real de llamadas en alemán o inglés y traducción de la conversación al idioma del operador.
- Generación de actas y resúmenes a partir de notas de voz: el ASR en alemán alimenta un pipeline posterior de resumen; el modelo se encarga solo de la transcripción precisa.
- Localización de pódcasts y vídeos: traducción directa de voz inglés a alemán para doblaje o subtitulado, con métricas de calidad de traducción razonables (25,33 BLEU / 75,82 COMET en FLEURS).
- Investigación en ASR y traducción de voz: el modelo sirve como punto de comparación de ablaciones de optimizador (AdEMAMix) y ponderación de tareas, con licencia MIT que facilita su reutilización.
- Prototipado de asistentes de voz bilingües: integración en pipelines con `transformers` o `faster-whisper` para experimentar con transcripción y traducción en un único modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre `google/fleurs` test (`de_de` y `en_us`, 347 IDs de frase compartidos, 3.006 decodificaciones, `beam_size=5`, `max_length=448`, sin timestamps). WER/CER con `BasicTextNormalizer` de Whisper y `jiwer`; BLEU/chrF con `sacrebleu` (13a); COMET con `Unbabel/wmt22-comet-da` en escala 0–100. Ninguno de los resultados está verificado de forma independiente.

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR aleman (de → de) | 862 | 7,86 % | 3,85 % | — | — | — |
| ASR ingles (en → en) | 641 | 8,85 % | 5,63 % | — | — | — |
| Traduccion de voz de → en | 862 | — | — | 28,05 | 57,44 | 81,11 |
| Traduccion de voz en → de | 641 | — | — | 25,33 | 56,68 | 75,82 |

El autor indica que esta configuración mejora la traducción inglés a alemán frente a la ablación 10-70-10-10 (23,80 BLEU / 73,57 COMET), manteniendo un ASR alemán similar (7,86 % WER) y una traducción de alemán a inglés de 28,05 BLEU.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,7 GB solo para los pesos, más memoria para activaciones y caché del decodificador; en la práctica unos 3–4 GB en GPU.
- En cuantización de 8 bits o 4 bits la huella se reduce, aunque el autor no publica variantes cuantizadas; sería necesario convertir los pesos.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100, H100 o L40S.
- Cabe en GPUs de consumo: sí, en RTX 3060/4060/4090 y equivalentes.
- Opciones de despliegue: `transformers` (WhisperForConditionalGeneration), `faster-whisper` (gestiona el troceado automático de audio largo), y servidores de inferencia compatibles con modelos Whisper. `llama.cpp` y Ollama no son aplicables a este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-de-en-weights-20-50-30 | 808,9 M | 30 s por llamada | de, en | MIT | Ajuste fino con AdEMAMix y token `<|en_to_de|>` |
| openai/whisper-large-v3-turbo | 809 M | 30 s por llamada | multilingue (99 idiomas) | MIT | Modelo base; sin token de traduccion en→de dedicado |
| openai/whisper-large-v3 | 1.550 M | 30 s por llamada | multilingue | MIT | Mayor tamano y mayor coste de inferencia; mejor ASR multilingue en general |
| Ablacion 10-70-10-10 del mismo autor | 808,9 M | 30 s por llamada | de, en | MIT | Peor traduccion en→de segun el autor (23,80 BLEU / 73,57 COMET) |

## Limitaciones y advertencias

- Solo cubre alemán e inglés; no es un modelo multilingüe como el Whisper base.
- El audio debe trocearse en ventanas de 30 s o menos; el manejo de audio largo depende de herramientas externas como `faster-whisper`.
- El token `<|en_to_de|>` debe pasarse explícitamente como `decoder_input_ids`; los parámetros `language=` y `task=` de Hugging Face no lo mapean de forma nativa.
- Siempre hay que incluir `<|notimestamps|>` en el prompt; omitirlo puede degradar la salida.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla solapada, como en cualquier modelo Whisper.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- No se documentan sesgos específicos ni evaluación de robustez ante acentos o dialectos.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- Modelo con muy pocas descargas (19) y sin likes: no hay evidencia de uso en producción ni validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-de-en-weights-20-50-30
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/aman4014/translated-german-english-asr
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio de `faster-whisper`: https://github.com/SYSTRAN/faster-whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Paper de AdEMAMix: https://arxiv.org/abs/2409.11321
