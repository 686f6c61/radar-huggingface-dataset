# AustinJiangH/voixful-cohere-transcribe-2.0

## Resumen

Voixful Cohere Transcribe 2.0 es una conversión del modelo de reconocimiento automático del habla Cohere Transcribe 2 (2B parámetros, publicado por Cohere y Cohere Labs el 7 de diciembre de 2026) al formato `.aimodel` de Core AI de Apple, pensado para ejecutarse en Apple Silicon. La conversión, realizada por el usuario AustinJiangH, aplica palettización k-means de 8 bits al encoder y al decoder, y es la que consume el paquete Swift Voixful (backend `cohere2`, componente `VoixfulCohereTranscribe2`).

El modelo resuelve transcripción multilingüe en 14 idiomas con soporte de code-switching y detección automática de idioma por fragmentos de 35 segundos. Su interés práctico está en que lleva un ASR de 2B parámetros al Neural Engine de los chips M-series con un factor de tiempo real de 0.08 (5,5 s de audio transcritos en 420 ms en un M5 Pro) y un pico de memoria de 4,3 GB, manteniendo paridad exacta con el checkpoint original en fp32: 29 de 29 transcripciones idénticas a nivel de token.

La relevancia es doble: por un lado demuestra un pipeline de conversión reproducible (coreai-torch / coreai-opt) para modelos de audio en hardware de consumo Apple; por otro, la licencia Apache 2.0 del modelo base se mantiene en el derivado, lo que facilita su integración en productos comerciales. El repositorio ocupa 2,1 GB y no incluye la cabeza de alineación temporal ni los ficheros `fp8_scales.safetensors` del checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con cross-attention (Cohere Transcribe 2), convertido a programa Core AI (`.aimodel`) con funciones `encode_800`, `encode_1600`, `encode_3500` y `step_cohere2` |
| Parámetros totales | 2B (modelo base Cohere Transcribe 2) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas mel de 8, 16 y 35 s; chunks de decoder de hasta 512 posiciones por fragmento de ≤35 s; audio largo dividido en cortes cercanos a 31,5 s |
| Tipos de cuantización | Palettización k-means de 8 bits (encoder y decoder); el modelo base no se distribuye aquí en otras precisiones |
| Idiomas soportados | 14: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Core AI `.aimodel` (`main.mlirb`, `main.hash`, `metadata.json`) más `cohere2.json`, `tokens.json` y `mel_filters.f32`; no se incluyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Cohere Transcribe 2, un sistema ASR de 2B parámetros con encoder y decoder transformer y cross-attention por capa. La conversión reexpresa los pesos como funciones Core AI y los palettiza a 8 bits con k-means; el decoder opera en modo greedy con la caché K/V como estado del programa. El host calcula las características log-mel con los mismos filtros slaney de 128 × 257 que el `CohereAsrFeatureExtractor` original, pero sin el dither de 1e-5 (es decir, como hace NeMo). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica destacable es la separación en funciones: tres codificadores de ventana mel (8, 16 y 35 s) que producen las K/V de cross-attention de todas las capas del decoder, y una función de paso de decoder que ejecuta una iteración greedy. Esto permite cargar el programa una vez por proceso (0,64 s, oculto por prewarm en uso de sesión) y ejecutar encoder y decoder en el Neural Engine. La primera ejecución completa con especialización tarda 14,6 s.

## Capacidades

- Transcripción automática de voz multilingüe en 14 idiomas con prompt de locale explícito.
- Detección automática de idioma (`Locale.autoDetect`) por fragmento de 35 s, con posibilidad de cambio de idioma dentro de una misma locución.
- Code-switching intra-frase: mezcla de idiomas dentro de una oración.
- Dos modos de transcripción: `clean` por defecto (elimina muletillas y repeticiones) y `verbatim` (seleccionable con `VOIXFUL_COHERE2_MODE=verbatim`).
- Decodificación greedy con caché K/V como estado, adecuada para inferencia de baja latencia en dispositivo.
- Procesamiento de audio largo mediante segmentación en cortes cercanos a 31,5 s, eligiendo el punto más silencioso.
- No incluye marcas de tiempo por palabra (la cabeza de alineación no se convirtió).
- No soporta decodificación beam search ni muestreo; solo greedy.

## Casos de uso

- Transcripción en tiempo real en aplicaciones macOS/iOS: con un factor de tiempo real de 0.08 y 8,2 ms por token de decoder, el modelo puede alimentar subtítulos en vivo o parciales en un Mac con chip M-series sin salir del Neural Engine.
- Dictado por voz multilingüe en apps nativas: el paquete Swift Voixful integra el backend `cohere2`, de modo que una app puede transcribir dictado en cualquiera de los 14 idiomas con detección automática cuando el idioma no se conoce.
- Reuniones y notas con cambio de idioma: la detección automática por fragmentos de 35 s y el buen rendimiento en grabaciones largas con cambios de idioma entre chunks lo hacen adecuado para actas de reuniones bilingües.
- Atención al cliente y transcripción de llamadas: el modo `clean` elimina muletillas y repeticiones, lo que reduce el ruido en transcripciones que se indexan o se analizan posteriormente.
- Procesamiento por lotes en estaciones de trabajo Apple: 4,3 GB de pico de memoria permiten ejecutar la transcripción en paralelo con otras tareas en un Mac Studio o MacBook Pro de gama alta.
- Subtitulado de contenido audiovisual: la segmentación automática en cortes de ~31,5 s y la salida de texto por fragmentos simplifican la generación de subtítulos, aunque sin marcas de tiempo por palabra.
- Investigación en ASR en dispositivo: sirve como referencia de conversión de un modelo de 2B a Core AI con palettización de 8 bits y paridad verificada frente a fp32.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Paridad con upstream (transformers fp32) | 29/29 transcripciones idénticas a nivel de token (2 clips FLEURS × 14 idiomas + 1 fixture en inglés) |
| WER medio frente a upstream | 0 |
| WER (CER en zh/ja/ko) frente a referencias humanas | 9,02 % (upstream: 9,02 %) |
| Open ASR Leaderboard (checkpoint upstream, según model card) | 4,97 % WER medio (conjunto de 9) |
| MER auto vs explícito, frases de 1–3,5 s | 0,22 vs 0,04 |
| MER auto vs explícito, cambios intra-frase de 3–5 s | 0,35 vs 0,19 |
| MER auto vs explícito, dos frases de ~10 s en idiomas distintos | 0,21 vs 0,18 |
| MER auto vs explícito, clips de ≥10 s en un solo idioma | Iguales |
| Pasada en caliente, clip de 5,5 s (M5 Pro) | 420 ms (decoder 8,2 ms/token) |
| Factor de tiempo real | 0,08 (5,5 s) – 0,04 (25–68 s) |
| Memoria pico | 4,3 GB |
| Carga de funciones por proceso | 0,64 s |
| Primera ejecución (especialización) | 14,6 s |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 4,3 GB de pico en M5 Pro con encoder y decoder en el Neural Engine; el fichero del modelo ocupa 2050 MB.
- GPU recomendadas: chips Apple Silicon con Neural Engine (M5 Pro medido); no se proporcionan datos para A100, H100 ni RTX 4090, ya que el formato `.aimodel` es específico de Core AI en Apple Silicon.
- Cabe en GPU de consumo: sí, en Apple Silicon; no es desplegable en GPU NVIDIA o AMD con este formato.
- Opciones de despliegue: Core AI de Apple mediante el paquete Swift Voixful (backend `cohere2`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 420 ms por clip de 5,5 s en caliente, 8,2 ms por token de decoder, factor de tiempo real entre 0,04 y 0,08; carga de 0,64 s por proceso y 14,6 s en la primera ejecución con especialización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/ventana | Idiomas | Licencia | Formato/despliegue |
|---|---|---|---|---|---|
| Voixful Cohere Transcribe 2.0 (este) | 2B | Ventanas de 8/16/35 s, chunks de ≤35 s | 14 | Apache 2.0 | Core AI `.aimodel`, Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (upstream) | 2B | Igual (ventanas de 8/16/35 s) | 14 | Apache 2.0 | Transformers, fp32, incluye cabeza de alineación y `fp8_scales.safetensors` |
| Whisper large-v3 | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas de la misma categoría (Whisper, Parakeet u otros ASR multilingües) no está disponible en la información proporcionada; solo se puede contrastar con el checkpoint upstream, del que este derivado mantiene paridad exacta de transcripción y WER.

## Limitaciones y advertencias

- Sin marcas de tiempo por palabra: la cabeza de alineación no se convirtió, lo que impide alineaciones a nivel de palabra.
- Solo decodificación greedy, con 512 posiciones de decoder por fragmento de ≤35 s; no hay beam search ni muestreo.
- El audio largo se corta en el punto más silencioso cerca de cada frontera de 31,5 s; una palabra a caballo del corte en habla continua puede quedar corrupta.
- La detección automática de idioma no informa del idioma detectado y empeora claramente en audio corto (MER 0,22 frente a 0,04 con locale explícito en frases de 1–3,5 s).
- En una pasada de ~20 s el modelo a veces transcribe solo una de dos frases en idiomas distintos (el upstream se comporta igual).
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; al ser un derivado de un modelo de Cohere, hereda los sesgos del checkpoint original, no evaluados aquí.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero exige mantener la atribución a Cohere y Cohere Labs y una copia de la licencia al redistribuir.
- Dependencia de hardware: el formato `.aimodel` solo se ejecuta en Apple Silicon con Core AI; no es portable a otras plataformas sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de la conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinJiangH/voixful-cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Open ASR Leaderboard: no disponible en la información proporcionada
- Paper, blog o repositorio del modelo base: no disponible en la información proporcionada
