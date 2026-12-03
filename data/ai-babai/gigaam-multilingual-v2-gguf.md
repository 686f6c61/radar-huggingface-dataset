# ai-babai/gigaam-multilingual-v2-gguf

## Resumen

GigaAM Multilingual-v2 GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por el usuario ai-babai. El modelo original emplea una arquitectura Zapformer (encoder conformer con atención por bloques) combinada con una cabeza RNN-T end-to-end, y está diseñado para transcribir audio en 21 idiomas, con especial énfasis en ruso y lenguas de la Comunidad de Estados Independientes. Esta conversión preserva la cabeza E2E RNN-T y el tokenizador SentencePiece del checkpoint oficial, produciendo texto con mayúsculas y puntuación.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR multilingüe de casi 776 millones de parámetros de forma totalmente offline mediante transcribe.cpp, sin depender de PyTorch ni de infraestructura GPU. El repositorio ofrece cuatro cuantizaciones (F32, F16, Q8_0 y Q4_K_M), con la variante Q4_K_M ocupando solo 466 MB, lo que la hace viable en hardware de consumo.

El modelo resuelve el problema de la transcripción multilingüe en entornos con recursos limitados o sin conectividad, manteniendo una calidad cercana a la referencia en F32 según las mediciones del autor (WER de aproximadamente 4,6-5,1 % en FLEURS). Es una opción práctica para pipelines de subtitulado, archivado de audio y aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder) + cabeza RNN-T end-to-end |
| Parametros totales | 776.083.099 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de encoder de hasta 25 segundos; segmentos de audio de hasta 25 s recomendados |
| Tipos de cuantizacion | F32, F16, Q8_0, Q4_K_M |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt (21 idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base GigaAM-Multilingual-v2 utiliza una arquitectura Zapformer como encoder acústico, que procesa ventanas de audio de hasta 25 segundos, junto con una cabeza RNN-T (Recurrent Neural Network Transducer) para la decodificación end-to-end. Esta cabeza genera directamente texto con mayúsculas y puntuación, a diferencia de cabeceras CTC más simples. El tokenizador es SentencePiece, integrado en el checkpoint oficial.

La conversión a GGUF realizada por ai-babai preserva 385 tensores en F32 (convoluciones, sesgos, normalizaciones y tensores de condicionamiento de idioma) y cuantiza los 240 tensores restantes según el preset elegido. En Q4_K_M, 209 tensores se almacenan como Q4_K y 31 como Q8_0, incluyendo las proyecciones de salida de atención y matrices cuyo ancho de fila requiere el fallback a Q8_0. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Transcripción de voz a texto multilingüe en 21 idiomas, con salida que incluye mayúsculas y puntuación.
- Condicionamiento explícito por idioma mediante códigos ISO de dos letras (por ejemplo, `ru`, `en`, `es`) o modo automático (slot cero).
- Procesamiento offline completo mediante transcribe.cpp con backend CPU y soporte opcional de Metal.
- Manejo de audio de hasta 25 segundos por ventana de encoder, con solapamiento y unión de frames para grabaciones más largas en una única decodificación RNN-T.
- Marcas temporales a nivel de frame de token (resolución de 40 ms).
- No soporta streaming, VAD, traducción, diarización ni salida de etiqueta de idioma detectado.

## Casos de uso

- Subtitulado automático de vídeo multilingüe: el modelo puede transcribir pistas de audio en cualquiera de los 21 idiomas soportados y generar subtítulos con puntuación y mayúsculas, adecuado para plataformas de contenido que necesitan procesar material en ruso, kazajo o español sin depender de servicios en la nube.
- Archivado y búsqueda de audio histórico: instituciones que digitalizan grabaciones pueden usar la variante Q4_K_M en servidores CPU para transcribir grandes volúmenes de audio sin GPU, habilitando búsqueda por texto sobre el contenido.
- Accesibilidad en tiempo no real: aplicaciones de lectura de transcripciones para personas con discapacidad auditiva, procesando segmentos de hasta 25 segundos con la variante Q8_0 para mayor fidelidad textual.
- Procesamiento en el borde (edge computing): el tamaño reducido de Q4_K_M (466 MB) permite desplegar el modelo en dispositivos con poca memoria, como Raspberry Pi o portátiles modestos, para transcripción local sin conexión.
- Análisis de llamadas de atención al cliente: transcripción de grabaciones telefónicas en ruso o inglés para extraer texto y alimentar sistemas de análisis de sentimiento o cumplimiento normativo, usando el condicionamiento de idioma para mejorar la precisión.
- Investigación lingüística comparada: el soporte de lenguas poco representadas (bashkir, tatar, turcomano, tayiko) permite a investigadores transcribir corpus en estos idiomas sin entrenar modelos propios, aprovechando la licencia MIT para uso académico y comercial.
- Integración en pipelines de CI/CD para verificación de audio: equipos de QA pueden automatizar la transcripción de grabaciones de prueba y comparar con transcripciones de referencia usando las marcas temporales de 40 ms.

## Benchmarks y rendimiento

| Modelo / variante | Tamano (MB) | Coincidencia exacta vs PyTorch | WER FLEURS (auto) | WER FLEURS (hint) |
|---|---:|---:|---:|---:|
| F32 | 3.104,5 | 252/252 | 4,92 % | 4,99 % |
| F16 | 1.558,3 | 252/252 | 4,92 % | 4,99 % |
| Q8_0 | 833,5 | 242/252 | 5,13 % | 4,85 % |
| Q4_K_M | 466,4 | 206/252 | 4,64 % | 4,64 % |

Las mediciones de coincidencia exacta se realizaron sobre 126 grabaciones cortas distintas con dos modos de hint cada una. El WER se midió sobre 80 clips de test de FLEURS en cada modo. El autor indica que los intervalos de confianza del 95 % para la diferencia de WER de Q4_K_M respecto a F32 incluyen el cero en ambos modos. En macOS 15.8.1 arm64 (M4 Pro), F32 y Q8_0 coincidieron con el texto E2E de PyTorch en 18/18 ejecuciones de CLI.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en despliegue CPU; en GPU, F32 requiere aproximadamente 3,1 GB, F16 unos 1,6 GB, Q8_0 unos 0,83 GB y Q4_K_M unos 0,47 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; A100, H100 o RTX 4090 no son necesarias, pero pueden usarse con backend compatible.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, GTX 1660 y similares; también en Apple Silicon (M1/M2/M3/M4) con backend Metal.
- Opciones de despliegue: transcribe.cpp (build fijado en el commit 1219a29f22884c530162125e4183fabdaa37c205) con backend CPU o Metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada; el motor está probado para transcripción offline de enunciados cortos, no para streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM Multilingual-v2 GGUF (este) | 776 M | 25 s por ventana | 21 | MIT | GGUF |
| Whisper large-v3 (OpenAI) | 1.550 M | 30 s por ventana | ~99 | MIT | safetensors, GGUF, etc. |
| Whisper medium | 769 M | 30 s por ventana | ~99 | MIT | safetensors, GGUF, etc. |
| Vosk models | variable (tipicamente < 100 M) | variable | variable | Apache 2.0 | varios |

GigaAM Multilingual-v2 se posiciona frente a Whisper medium en tamaño (776 M frente a 769 M), pero con una ventana de audio menor (25 s frente a 30 s) y un conjunto de idiomas mucho más reducido (21 frente a ~99), aunque con cobertura específica de lenguas túrquicas y del Cáucaso que Whisper no maneja bien. La licencia MIT es equivalente a la de Whisper. No se dispone de comparaciones directas de WER entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El motor transcribe.cpp no implementa streaming, VAD, traducción, diarización ni salida de etiqueta de idioma detectado, a diferencia del modelo original.
- Para grabaciones largas, es necesario segmentar el audio en intervalos de hasta 25 segundos; el motor usa ventanas de encoder solapadas y une los frames para una única decodificación RNN-T.
- El modo automático de idioma no devuelve una etiqueta de idioma; solo condiciona la decodificación.
- Los códigos de idioma deben ser exactos y en minúsculas; el valor literal `auto` es rechazado por la CLI.
- La cuantización Q4_K_M reduce la coincidencia exacta con la referencia PyTorch a 206/252, aunque el WER normalizado no empeora en la muestra evaluada.
- No se han publicado datos sobre sesgos del modelo, riesgo de alucinación en ASR ni comportamiento en acentos o ruido de fondo.
- La licencia MIT permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para atribuciones del modelo base.
- El repositorio tiene 0 likes y 321 descargas en el momento de la consulta, lo que sugiere validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/gigaam-multilingual-v2-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Checkpoint fuente (revisión): https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/tree/c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8
- Repositorio transcribe.cpp: https://github.com/ai-babai/transcribe.cpp
- Commit fijado del motor: https://github.com/ai-babai/transcribe.cpp/commit/1219a29f22884c530162125e4183fabdaa37c205
- Hashes de artefactos (SHA256SUMS): incluido en el repositorio Hugging Face
- Metadatos de conversión (conversion.json): incluido en el repositorio Hugging Face
