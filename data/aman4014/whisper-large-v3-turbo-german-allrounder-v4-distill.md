# aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill

## Resumen

Whisper large-v3-turbo german allrounder v4-distill es un ajuste fino multitarea del modelo openai/whisper-large-v3-turbo, publicado por el usuario aman4014 en Hugging Face. Resuelve un problema concreto: ofrecer en un único checkpoint de reconocimiento automático del habla (ASR) cuatro tareas sobre alemán e inglés, tanto transcripción como traducción de voz (de→de, en→en, de→en y en→de), sin cambiar de modelo entre ellas. Para la dirección inglés→alemán introduce un token de tarea personalizado (`<|en_to_de|>`, id 51866) que no existe en Whisper original.

El modelo se ha entrenado mediante destilación de conocimiento a nivel de secuencia, usando como profesor a Voxtral-Small-24B-2507 sobre el conjunto aman4014/translated-german-english-asr-distill (1.099 shards, 93,5 % de etiquetas del profesor). El checkpoint final conserva la arquitectura Whisper large-v3-turbo (32 capas de encoder, 4 de decoder, d_model=1280) con 808.879.360 parámetros y un vocabulario de 51.867 tokens.

Es relevante porque combina un modelo de ~809 M parámetros, licencia MIT y pesos en safetensors con métricas declaradas sobre FLEURS (WER 7,02 % en alemán, 9,23 % en inglés, BLEU 30,89 en de→en y 27,24 en en→de), lo que lo hace viable en hardware de consumo para pipelines bilingües alemán-inglés. Existe además una versión CTranslate2 publicada por el mismo autor para despliegue optimizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder), base openai/whisper-large-v3-turbo; 32 capas de encoder, 4 de decoder, d_model=1280 |
| Parametros totales | 808.879.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventana de audio de 30 s por llamada; max_length de decoder 448 tokens (sin timestamps) |
| Tipos de cuantizacion | Pesos publicados en float32; el autor no declara cuantizaciones precalculadas, aunque al ser Whisper son aplicables las habituales (int8, float16, bfloat16) mediante CTranslate2 o llama.cpp/whisper.cpp |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, 3.235,6 MB); contraparte en CTranslate2 como repo separado |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo, un transformer encoder-decoder de tipo Whisper con 32 capas de encoder y 4 de decoder y dimensión de modelo 1280. Se ha sometido a un ajuste fino multitarea con destilación de conocimiento a nivel de secuencia: las etiquetas objetivo provienen en un 93,5 % de Voxtral-Small-24B-2507, distribuidas en 1.099 shards del dataset aman4014/translated-german-english-asr-distill. El vocabulario mantiene los 51.867 tokens de Whisper y añade un token de tarea propio, `<|en_to_de|>`, con id 51866, para la traducción inglés→alemán.

El entrenamiento siguió un calendario en dos fases: una primera fase de 15.000 pasos con learning rate 5e-5 y encoder congelado, y una segunda de 80.000 pasos con learning rate 1e-5, de la que se seleccionó el checkpoint-65000. Se usó AdamW, batch efectivo de 32, label_smoothing=0.1, SpecAugment activado y precisión bf16. El formato de prompt multitarea exige pasar explícitamente las etiquetas de tarea como decoder_input_ids (`<|startoftranscript|>`, token de idioma, token de tarea, `<|notimestamps|>`), ya que los argumentos language= y task= de Hugging Face no mapean de forma nativa al token `<|en_to_de|>`.

## Capacidades

- Reconocimiento automático del habla en alemán (de→de) con modo de transcripción.
- Reconocimiento automático del habla en inglés (en→en).
- Traducción de voz alemán→inglés (de→en) mediante el token `<|translate|>` estándar de Whisper.
- Traducción de voz inglés→alemán (en→de) mediante el token personalizado `<|en_to_de|>` (id 51866).
- Procesamiento de clips de audio de hasta 30 s por llamada a partir de entradas de 16 kHz.
- Decodificación con búsqueda por haz (el autor evalúa con beam_size=5) y salida de texto sin timestamps.
- No dispone de soporte documentado de tool calling, agentes, visión ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en alemán: el modelo transcribe audio de hasta 30 s por fragmento con un WER declarado del 7,02 % en FLEURS alemán, adecuado para actas y subtítulos en entornos corporativos germanoparlantes.
- Subtitulado y doblaje de→en: la tarea de traducción de voz de alemán a inglés (BLEU 30,89, chrF 59,77, COMET 83,52) permite generar subtítulos en inglés directamente desde audio alemán sin pasar por una transcripción intermedia.
- Atención al cliente bilingüe alemán-inglés: un mismo checkpoint gestiona transcripción en ambos idiomas y traducción de voz, lo que simplifica el enrutado en centros de contacto con clientes alemanes e internacionales.
- Generación de actas de formación y eventos en inglés con salida en alemán: la dirección en→de (BLEU 27,24) permite transcribir material en inglés y entregar la versión alemana al mismo tiempo.
- Pipelines de ASR en producción con CTranslate2: la contraparte -ct2 del autor permite desplegar el modelo con cuantización y menor huella de memoria en servidores sin GPU de gran formato.
- Procesamiento por lotes de archivos de audio en investigación: el modelo, con licencia MIT, se puede integrar en scripts de evaluación o etiquetado de corpus de alemán e inglés sin restricciones comerciales.
- Prototipado local en estación de trabajo: al tener ~809 M parámetros, cabe en GPUs de consumo con cuantización y permite experimentar con las cuatro tareas mediante el mismo código de Transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre google/fleurs (split test; 347 IDs de frase compartidos, 3.006 decodificaciones; beam_size=5, max_length=448, without_timestamps=True). WER/CER con BasicTextNormalizer de Whisper y jiwer; BLEU/chrF con sacrebleu (13a); COMET con Unbabel/wmt22-comet-da en escala 0–100. Todos los valores figuran como no verificados (verified: false) en el model-index.

| Tarea | Clips | WER ↓ | CER ↓ | BLEU ↑ | chrF ↑ | COMET ↑ |
|---|---:|---:|---:|---:|---:|---:|
| ASR alemán (de→de) | 862 | 7,02 % | 3,64 % | — | — | — |
| ASR inglés (en→en) | 641 | 9,23 % | 5,82 % | — | — | — |
| Traducción de voz de→en | 862 | — | — | 30,89 | 59,77 | 83,52 |
| Traducción de voz en→de | 641 | — | — | 27,24 | 58,33 | 78,53 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estas mismas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32 el checkpoint ocupa unos 3,24 GB, por lo que se necesitan en torno a 4–5 GB de VRAM sumando activaciones y el decoder; en float16 o bfloat16 baja a aproximadamente 1,6–2,5 GB; con int8 mediante CTranslate2 o cuantizaciones de whisper.cpp puede situarse cerca de 1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060/4060/4090, A100, H100 o L4 son válidas, siendo estas últimas más apropiadas para servicio concurrente.
- Cabe en GPU de consumo: sí, en GPUs de 4–8 GB con float16 o cuantización; el autor proporciona una versión CTranslate2 para optimizar memoria y latencia.
- Opciones de despliegue: Transformers con WhisperForConditionalGeneration (código de ejemplo en la model card), CTranslate2 a través del repo aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2 y, al ser una arquitectura Whisper estándar, herramientas basadas en whisper.cpp como llama.cpp/whisper.cpp o servidores compatibles tipo faster-whisper, aunque el autor no documenta explícitamente estas últimas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas / tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill | 808.879.360 | 30 s por llamada | de, en; ASR y traducción de voz en ambos sentidos | MIT | Hugging Face (safetensors + CTranslate2) |
| openai/whisper-large-v3-turbo (modelo base) | ~809 M (misma arquitectura) | 30 s por llamada | Multilingüe; ASR y traducción a inglés | MIT | Hugging Face |
| Whisper large-v3 | ~1.550 M | 30 s por llamada | Multilingüe; ASR y traducción a inglés | MIT | Hugging Face |
| Voxtral-Small-24B-2507 (profesor de destilación) | ~24 B | no disponible | Multilingüe; ASR y traducción | no disponible | no disponible |

El valor diferencial frente al base es la dirección inglés→alemán con token propio y el ajuste específico en alemán, con licencia MIT en todos los casos.

## Limitaciones y advertencias

- Las métricas declaradas por el autor no están verificadas (verified: false en el model-index); conviene reproducirlas antes de tomar decisiones de producción.
- Solo cubre alemán e inglés; cualquier otro idioma queda fuera del ajuste y puede degradarse respecto al modelo base.
- La ventana de audio es de 30 s por llamada: los audios largos requieren segmentación externa, con el riesgo de cortar frases y perder contexto entre fragmentos.
- El token `<|en_to_de|>` no está integrado en los argumentos estándar de Hugging Face; hay que pasar el prompt como decoder_input_ids e incluir `<|notimestamps|>`, lo que añade fragilidad en integraciones.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; como todo modelo Whisper, puede generar texto plausible en segmentos con ruido o silencio.
- El entrenamiento con etiquetas de profesor (93,5 % Voxtral-Small-24B) puede heredar errores sistemáticos del profesor en ambas direcciones de traducción.
- No se documenta soporte de timestamps, diarización ni tool calling.
- Licencia MIT: permite uso comercial, pero sin garantías del autor sobre idoneidad o exactitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill
- Versión CTranslate2: https://huggingface.co/aman4014/whisper-large-v3-turbo-german-allrounder-v4-distill-ct2
- Dataset de destilación: https://huggingface.co/datasets/aman4014/translated-german-english-asr-distill
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
