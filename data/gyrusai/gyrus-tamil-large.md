# GyrusAI/gyrus-tamil-large

## Resumen

gyrus-tamil-large es un modelo de reconocimiento automático del habla (ASR) para tamil desarrollado por GyrusAI, obtenido mediante ajuste fino de openai/whisper-large-v3. Mantiene la arquitectura encoder-decoder de Whisper con 32 capas en el encoder y 32 en el decoder, 1.556 millones de parámetros y una longitud de contexto de 30 segundos de audio (ventana estándar de Whisper, con encoder de 1.500 posiciones). Su principal innovación es la ampliación del vocabulario de Whisper con 10.000 tokens específicos de tamil, lo que reduce de forma drástica la tokenización fragmentada característica de Whisper en este idioma.

Con el tokenizador original de Whisper, el tamil se codifica aproximadamente a un carácter por token (unas 8 tokens por palabra); con los tokens añadidos, el modelo necesita unas 2 tokens por palabra, lo que reduce unas 4 veces el número de pasos de decodificación y permite tratar palabras y sufijos tamil como unidades completas. Esta combinación de vocabulario ampliado y ajuste fino produce mejoras muy notables frente al Whisper large-v3 original: en FLEURS tamil, el WER baja de 44,27 % a 15,32 % (mejor decodificación) con la normalización tamil de Gyrus, y de 18,31 % a 7,00 % con la normalización básica de Whisper.

El modelo forma parte de una familia de tres variantes (large, large-turbo y medium) centrada en ASR tamil de alta precisión. Es relevante ahora porque ofrece una alternativa especializada y de licencia permisiva (Apache 2.0) para un idioma con escasa cobertura de calidad en modelos ASR multilingües generalistas, aunque su uso práctico exige emplear el script infer.py incluido en el repositorio en lugar de las funciones estándar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, 32 capas encoder / 32 capas decoder) |
| Parametros totales | 1.556.290.560 (~1,55 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 30 segundos por ventana (configuración estándar de Whisper) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca transformers) |

Otros datos del repositorio: vocabulario de 61.866 tokens (con 10.000 tokens tamil añadidos), tamaño del repositorio de 9,2 GB, creado el 23 de diciembre de 2026. El repositorio incluye el modelo, los modelos de lenguaje n-gram utilizados en el modo de decodificación "best" y un script de inferencia.

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder de 32+32 capas. El encoder procesa espectrogramas de audio y el decoder genera texto autorregresivamente con atención cruzada. La adaptación consiste en dos elementos: la ampliación del vocabulario con 10.000 tokens tamil (hasta 61.866) y el ajuste fino en datos de habla tamil. No se detalla en la información proporcionada el volumen de datos de entrenamiento ni si se emplearon técnicas como RLHF o DPO (irrelevantes o no documentadas para un modelo ASR de este tipo).

Un aspecto técnico crítico: los identificadores de los tokens tamil añadidos quedan por encima de los identificadores de timestamps de Whisper, de modo que la decodificación estándar de transformers —incluido el fragmento de ejemplo de la model card— trunca el texto generado. El autor indica explícitamente que debe usarse el script infer.py del repositorio, no pipeline() ni model.generate(). El modo "best" de decodificación combina beam search (tamaño 8), fusión de un modelo de lenguaje a nivel de token y rescoring con LM; el modo "greedy" es búsqueda voraz simple. Los conjuntos de test no se usaron en entrenamiento y las configuraciones de decodificación se eligieron sobre conjuntos de desarrollo separados.

## Capacidades

- Reconocimiento automático del habla exclusivamente en tamil (transcripción de audio a texto en escritura tamil).
- Decodificación en dos modos: greedy (más rápido) y best (beam search 8 + fusión de LM n-gram + rescoring, más preciso).
- Tokenización eficiente de tamil: ~2 tokens por palabra frente a ~8 del Whisper original, con tratamiento de palabras y sufijos como unidades completas.
- Ventana de audio estándar de Whisper (30 segundos por segmento), apta para audio largo mediante segmentación.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo fiables con la decodificación estándar ni soporte multilingüe más allá del tamil.
- No se documenta tool calling, capacidades de agente ni razonamiento multi-paso (no aplicables a un ASR).

## Casos de uso

- Transcripción de audio en tamil para medios y archivos: uso de infer.py en modo "best" para maximizar exactitud en grabaciones de noticias, entrevistas o podcasts; el CER de 3,17 % en FLEURS indica alta fidelidad a nivel de carácter, útil cuando la recuperación de texto exacto importa.
- Subtitulado y accesibilidad: segmentación de audio en ventanas de 30 segundos y transcripción encadenada para generar subtítulos tamil de vídeo; el modo greedy ofrece menor coste de decodificación.
- Atención al cliente por voz en tamil: integración del modelo en pipelines de ASR que convierten llamadas o mensajes de voz en texto para su posterior análisis o enrutado; la normalización tamil propia del modelo evita errores de normalización con signos vocálicos y pulli.
- Procesado de corpus de investigación en lingüística tamil: transcripción de entrevistas o grabaciones de campo con el modo "best" y LM n-gram para obtener transcripciones fiables a nivel de morfema, aprovechando la tokenización por palabras y sufijos.
- Evaluación comparativa de sistemas ASR para tamil: uso de la familia gyrus (large, turbo, medium) como referencia reproducible con métricas publicadas en FLEURS y Common Voice y normalizadores documentados.
- Integración en aplicaciones móviles o de borde vía API compatible con endpoints: el tag endpoints_compatible permite servirlo con infraestructura estándar de inferencia transformers; el requisito de infer.py limita el despliegue a servidores personalizados que ejecuten esa lógica de decodificación.
- Transcripción de contenidos educativos o administrativos en tamil: dictado de notas, documentación hablada o formularios por voz, donde el WER de 22,89 % en Common Voice (habla espontánea más ruidosa) marca un límite realista de calidad para revisión humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER / CER en %, menor es mejor; FP32 en una RTX 3090; normalización tamil de Gyrus):

| Modelo | Decodificación | FLEURS (test tamil) | Common Voice (test tamil) |
|---|---|---|---|
| Whisper large-v3 (original) | greedy | 44,27 / 10,56 | 49,72 / 11,26 |
| gyrus-tamil-large | greedy | 16,07 / 3,34 | 23,50 / 3,95 |
| gyrus-tamil-large | best | 15,32 / 3,17 | 22,89 / 3,79 |
| gyrus-tamil-large-turbo | greedy | 18,37 / 4,27 | 26,52 / 4,69 |
| gyrus-tamil-large-turbo | best | 17,04 / 4,11 | 25,12 / 4,33 |
| gyrus-tamil-medium | greedy | 17,83 / 4,33 | 24,34 / 4,00 |
| gyrus-tamil-medium | best | 16,36 / 3,66 | 24,34 / 4,10 |

Con la normalización BasicTextNormalizer de Whisper (elimina signos vocálicos y pulli y corta palabras en ellos; solo comparable con otros resultados que usen esa normalización):

| Modelo | Decodificación | FLEURS (test tamil) | Common Voice (test tamil) |
|---|---|---|---|
| Whisper large-v3 (original) | greedy | 18,31 / 10,47 | 17,93 / 9,59 |
| gyrus-tamil-large | greedy | 7,28 / 5,03 | 6,61 / 3,78 |
| gyrus-tamil-large | best | 7,00 / 4,88 | 6,47 / 3,71 |
| gyrus-tamil-large-turbo | greedy | 8,57 / 6,02 | 7,89 / 4,38 |
| gyrus-tamil-large-turbo | best | 8,18 / 5,88 | 7,33 / 4,19 |
| gyrus-tamil-medium | greedy | 8,43 / 6,04 | 7,13 / 3,96 |
| gyrus-tamil-medium | best | 7,56 / 5,35 | 7,13 / 4,06 |

Nota: todas las métricas del model-index aparecen con `verified: false` (no verificadas de forma independiente). Los tamaños de los conjuntos de test citados son 582 clips en FLEURS y 500 clips en Common Voice. Los datos completos de velocidad y longitud de decodificación se remiten a RESULTS.md del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo Whisper large de ~1,55 B parámetros en FP32 ocupa aproximadamente 6,2 GB solo de pesos, más memoria para el encoder/decoder y el KV cache. El autor midió los resultados en una RTX 3090 en FP32.
- GPU recomendadas: RTX 3090 es la GPU de referencia usada por el autor; no se documentan recomendaciones adicionales.
- Cabe en GPU de consumo: sí, según la medición del autor en RTX 3090; no hay datos para tarjetas con menos VRAM.
- Opciones de despliegue: biblioteca transformers con el script infer.py del repositorio (obligatorio, no pipeline() ni model.generate()); tag endpoints_compatible para endpoints estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: no disponibles; la model card menciona que la decodificación "best" usa beam search 8 + fusión de LM + rescoring, lo que implica mayor coste que greedy, pero no se proporcionan cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento tamil (FLEURS, norm. Gyrus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyrus-tamil-large | 1,55 B | 30 s audio | 15,32 % WER (best) | Apache 2.0 | Hugging Face (32 descargas) |
| gyrus-tamil-large-turbo | no disponible | 30 s audio (Whisper) | 17,04 % WER (best) | Apache 2.0 (según familia) | Hugging Face |
| gyrus-tamil-medium | no disponible | 30 s audio (Whisper) | 16,36 % WER (best) | Apache 2.0 (según familia) | Hugging Face |
| Whisper large-v3 original | ~1,55 B | 30 s audio | 44,27 % WER (greedy) | MIT (según repositorio OpenAI) | Hugging Face / OpenAI |
| openai/whisper-large-v3-turbo | no disponible | 30 s audio | no disponible para tamil | MIT (según repositorio OpenAI) | Hugging Face |

La comparativa interna de la familia gyrus muestra que large es la variante más precisa (15,32 % en FLEURS) frente a medium (16,36 %) y turbo (17,04 %). Frente al Whisper large-v3 original, la mejora es de casi 29 puntos de WER absoluto con normalización tamil y de más de 11 puntos con normalización básica de Whisper.

## Limitaciones y advertencias

- La decodificación estándar de transformers (pipeline() y model.generate()) trunca el texto porque los IDs de los tokens tamil añadidos quedan por encima de los IDs de timestamp de Whisper; es obligatorio usar infer.py.
- El modelo solo está entrenado y documentado para tamil; no debe esperarse un rendimiento correcto en otros idiomas.
- Los resultados incluyen decodificación con LM n-gram y rescoring ("best"); usar greedy sin esos componentes reduce la precisión (16,07 % frente a 15,32 % en FLEURS).
- Las métricas son declaradas por el autor con verified: false; no hay verificación independiente.
- Comparar cifras entre normalizadores (Gyrus frente a BasicTextNormalizer) no es válido: la normalización básica de Whisper elimina signos vocálicos y pulli, inflando artificialmente la aparente calidad.
- El WER en Common Voice (22,89 %) es notablemente superior al de FLEURS (15,32 %), reflejando la dificultad del habla espontánea y ruidosa; para producción en ese dominio puede requerirse revisión humana.
- Riesgo de alucinación propio de Whisper: en segmentos de silencio, ruido o audio muy degradado, los modelos derivados de Whisper pueden generar texto improcedente; no se documentan mitigaciones en la información disponible.
- Con 32 descargas y 0 likes, el modelo tiene muy poca adopción pública; el soporte y la evolución futura son inciertos.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia base de Whisper.

## Enlaces

- Blog y model card en Hugging Face: https://huggingface.co/GyrusAI/gyrus-tamil-large
- Variante rápida: https://huggingface.co/GyrusAI/gyrus-tamil-large-turbo
- Variante media: https://huggingface.co/GyrusAI/gyrus-tamil-medium
- Guía, instalación y uso de la familia: https://github.com/gyrusai/gyrus-tamil-asr
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Artículo de referencia (arXiv): https://arxiv.org/abs/2212.04356
