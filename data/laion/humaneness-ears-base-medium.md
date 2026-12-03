# laion/humaneness-ears-base-medium

## Resumen

Humaneness Ears es una familia de modelos de comprensión de audio desarrollada por LAION, publicada el 7 de octubre de 2026 bajo licencia CC BY 4.0. Se trata de dos fine-tunes multitarea de los codificadores de Whisper: Humaneness Ears Base (sobre el backbone de Whisper Base) y Humaneness Ears Medium (sobre el backbone de Whisper Small). A diferencia de los modelos Whisper originales, estos son exclusivamente codificadores con cabezas de tarea: no incluyen decodificador de texto, no hacen ASR y no generan transcripciones ni subtítulos.

El modelo resuelve un problema concreto: extraer en una sola pasada hacia delante un vector denso de atributos de una grabación de voz. Concretamente predice emociones finas (40 escalares de EmoNet), dimensiones de estilo y timbre (57 escalares de VoiceNet), genuinidad percibida, calidad de audio (AudioBox Aesthetics y DNSMOS), atributos de VoiceCLAP, embeddings de timbre e identidad del hablante (vectores de 128D y 250D), y la localización temporal y el tipo de eventos vocales no léxicos como risas o llantos.

La relevancia actual reside en que unifica en un solo modelo tareas que normalmente requieren pipelines separados (detección de emociones, evaluación de calidad, diarización aproximada, detección de vocal bursts) y lo hace con un backbone pequeño y eficiente. Los pesos están disponibles en formato safetensors y el repositorio ocupa 2,0 GB, incluyendo ambos modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only basado en Whisper (Base y Small) con cabezas de regresión multitarea |
| Parametros totales | no disponible (backbone Whisper Base y Whisper Small; el repo pesa 2,0 GB con ambos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | multilingue |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

El modelo parte de los codificadores de Whisper Base y Whisper Small, a los que se añaden cabezas de regresión multitarea sobre la representación del encoder. No hay decodificador autoregresivo ni objetivo de generación de texto: todas las salidas son escalares o vectores obtenidos en una sola pasada hacia delante. Las cabezas cubren 192 objetivos de puntuación en total, incluyendo 40 emociones de EmoNet (escala 0–4), 57 dimensiones de VoiceNet (mayoritariamente 0–6), genuinidad (0–6), mezcla de vocal burst (0–10), 19 extras de Empathic Insight Plus, 4 dimensiones de AudioBox Aesthetics, 7 métricas DNSMOS, 61 atributos de VoiceCLAP, conteo de bursts (entrenado en espacio log1p), caracteres por segundo (CPS), un embedding de timbre de 128D, un embedding de identidad de 250D, ocupación de burst por frames de 20 ms y detección de eventos de burst independientes con inicio y fin.

El entrenamiento se realizó durante dos épocas sobre datos anotados con ayuda de Gemini (destilación de anotaciones), usando los datasets laion/tts-scaling-ladder-de-en, laion/laions_got_talent_raw, mitermix/balanced_audio_snippets_40x3k y mitermix/voice-annotation-poc. Los checkpoints de partida son laion/whisper-base-small-layered-audio-scores (Base S4 y Small S3 originales). Las transcripciones y subtítulos de Gemini se usaron solo para preparar anotaciones, no como entrada del modelo ni como objetivo autoregresivo. Los LoRAs de subtitulado MOSS solicitados no forman parte de esta release y no se entrenaron en estas dos ejecuciones.

## Capacidades

- Reconocimiento de emociones finas: 40 intensidades simultáneas de EmoNet, no clases mutuamente excluyentes.
- Caracterización de estilo y timbre: 57 dimensiones de VoiceNet (entrega, registro, timbre, estilo).
- Evaluación de calidad de audio: AudioBox Aesthetics (CE, CU, PC, PQ) y DNSMOS (SIG, BAK, OVRL, P808 MOS).
- Embeddings de hablante: vector de timbre de 128D y vector de identidad de 250D (no es identificación nominal ni garantía de identidad).
- Localización de vocal bursts: probabilidad por frame de 20 ms, conteo de eventos y propuestas de inicio y fin (hasta 32 eventos, con solapamiento posible).
- Atributos adicionales: 61 escalares de VoiceCLAP, 19 extras de Empathic Insight Plus (rasgos de voz, arousal/valence, calidad de grabación y disfrute del contenido).
- Métrica de ritmo: caracteres por segundo (CPS) calculado sobre transcripción Unicode, sin placeholders no léxicos.
- Multilingüe: el backbone Whisper es multilingüe y la model card declara soporte multilingüe.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de audio, no un modelo de lenguaje.
- No soporta ASR, transcripción, subtitulado ni generación de texto.

## Casos de uso

- Moderación y análisis de contenido en plataformas de audio: una sola pasada permite etiquetar emoción, genuinidad y calidad de miles de clips, filtrando por intensidad emocional o presencia de risas y llantos.
- Evaluación automática de calidad en pipelines de TTS: DNSMOS y AudioBox Aesthetics permiten puntuar síntesis de voz y detectar artefactos (SIG, BAK, OVRL) sin un evaluador humano por muestra.
- Búsqueda y recomendación por similitud de voz: los embeddings de timbre (128D) e identidad (250D) permiten construir índices vectoriales para recuperar hablantes o estilos similares en catálogos grandes.
- Analítica de contact center: CPS, arousal/valence y dimensiones de VoiceNet permiten medir ritmo, carga emocional y estilo de entrega de agentes y clientes en grabaciones de llamadas.
- Investigación en prosodia y paralingüística: los 192 objetivos de puntuación permiten estudiar correlaciones entre emoción, timbre y calidad en corpus anotados sin entrenar modelos ad hoc.
- Detección de eventos vocales en audio real: la localización de vocal bursts con frames de 20 ms sirve para segmentar risas o llantos en podcasts, entrevistas o grabaciones de campo.
- Filtrado de datos para entrenamiento de modelos de voz: puntuar calidad y genuinidad de clips antes de incluirlos en datasets de TTS o ASR.

## Benchmarks y rendimiento

La model card remite a un informe de benchmark completo (36 sondas de embedding congelado, comparación con dos fine-tunes de CLAPv2, resultados sobre etiquetas humanas, 192 objetivos, vectores de hablante, validación y timing de bursts). En la información proporcionada no se incluyen los valores numéricos de ese informe, por lo que no se presentan cifras.

Cualitativamente, la model card indica que Medium tiene mejor coseno de vectores de hablante Orange y menor error en objetivos AudioBox/DNSMOS que Base, y mayor correlación de intensidad EmoNet. Base tiene ligeramente mejor error de CPS, F1 de frames Flash y correlación de rango medio de VoiceNet-Emo. Una sonda congelada puede superar a ambos en otras tareas. La release no reclama un mejor modelo universal ni significación estadística para diferencias numéricas pequeñas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de backbones Whisper Base y Small con cabezas de regresión, la huella es reducida y cabe holgadamente en GPUs de consumo, aunque no se publican cifras.
- GPU recomendadas: no especificadas en la información. Por tamaño del backbone, una RTX 4090 o incluso GPUs de gama media serían suficientes; A100/H100 solo tendrían sentido para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: previsiblemente sí (backbone Whisper Base/Small), aunque el dato no está confirmado en la model card.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un encoder con cabezas personalizadas, el despliegue requiere cargar los pesos con PyTorch y ejecutar el forward del encoder más las cabezas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Ears Base/Medium | Whisper encoder + cabezas multitarea | no disponible | 192 objetivos, embeddings, bursts | CC BY 4.0 | Hugging Face |
| CLAPv2 XS/M (fine-tunes comparados) | Audio-texto (contrastivo) | no disponible | Embeddings audio-texto | no disponible | no disponible |
| Whisper Base/Small originales | Encoder-decoder ASR | no disponible | Transcripción | MIT (Whisper) | Hugging Face |

La model card compara explícitamente con CLAPv2 XS y M en el benchmark publicado, pero no se ofrecen los valores numéricos en la información disponible. Frente a Whisper original, la diferencia clave es que Humaneness Ears elimina el decodificador y sustituye la salida de texto por regresión multitarea.

## Limitaciones y advertencias

- No es un modelo de ASR: no genera transcripciones, subtítulos ni texto. Cualquier expectativa de reconocimiento de voz queda fuera de su alcance.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un encoder de audio puro.
- El embedding de identidad de 250D no identifica personas por nombre ni garantiza identificación; es una regresión a un embedding profesor.
- La mezcla de vocal burst solo tiene sentido cuando hay un burst presente; interpretarla en su ausencia produce valores sin significado.
- El conteo de bursts se entrena en espacio log1p y la inferencia reporta expm1 de la predicción no negativa; hay que aplicar esa transformación correctamente.
- Las diferencias entre Base y Medium son pequeñas y la propia model card advierte que no reclama significación estadística; elegir modelo por tarea requiere consultar el informe completo.
- Riesgo de sesgo: los datos de anotación provienen de Gemini y de datasets concretos (TTS sintético, talent shows, snippets balanceados), lo que puede introducir sesgos de dominio, idioma y estilo de grabación.
- Riesgo de alucinación en las puntuaciones: al ser regresión sobre anotaciones automáticas, los valores pueden ser plausibles pero incorrectos en dominios alejados del entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datasets de entrenamiento y de los modelos base (Whisper) antes de producción.
- No se documentan cuantizaciones ni formatos optimizados (GGUF, ONNX), lo que puede complicar el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/humaneness-ears-base-medium
- Atlas de ejemplos de audio real: https://laion-humaneness-ears-atlas.static.hf.space/
- Dataset de anotaciones Gemini: https://huggingface.co/datasets/laion/whisper-gemini-voice-annotations
- Benchmark completo Base/Medium vs CLAPv2: https://laion-whisper-base-small-emotion-voice-burst.static.hf.space/benchmark.html
- Comparación con CLAPv2: https://laion-whisper-base-small-emotion-voice-burst.static.hf.space/benchmark.html#clap-v2-full-ft
- Resumen del estudio y mejores modelos por tarea: https://laion-whisper-base-small-emotion-voice-burst.static.hf.space/benchmark.html#study-overview
- Todos los objetivos y validación: https://laion-whisper-base-small-emotion-voice-burst.static.hf.space/benchmark.html#study-targets
- Pesos Whisper por capas originales: https://huggingface.co/laion/whisper-base-small-layered-audio-scores
