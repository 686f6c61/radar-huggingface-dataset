# cstr/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por CohereLabs, con 2.147 millones de parámetros y una arquitectura FastConformer. Resuelve el problema de la transcripción multilingüe de audio a texto con marcas de tiempo a nivel de palabra, cubriendo 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) más detección automática de idioma.

Esta ficha documenta la versión GGUF publicada por el usuario cstr, cuantizada para el runtime CrispASR (C++/ggml con soporte de CPU, Metal, CUDA y Vulkan). El repositorio incluye siete cuantizaciones que van desde F16 (4,3 GB) hasta Q4_K (1,25 GB), con una degradación de WER medida y documentada de forma rigurosa: Q5_K alcanza el mismo WER que la referencia fp32 (4,98 %) con solo 1,41 GiB.

La relevancia actual reside en que permite ejecutar un modelo ASR de calidad cercana a la referencia en hardware de consumo, con marcas de tiempo de 10 ms generadas por las propias cabeceras del modelo, y con un estudio comparativo de cuantizaciones poco habitual en el ecosistema GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 48 bloques, d=1280, 8 cabezas, pre-RMSNorm macaron SwiGLU) |
| Parámetros totales | 2.147.302.279 (2,15B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 35 s con chunking automático; sin límite documentado de duración total |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K, Q5_0, Q4_K con FFN down en Q5_K, Q4_K |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14) + detección automática |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer: front-end de log-mel de 128 bins con ventanas de 25 ms y salto de 10 ms, pre-énfasis de 0,97 y normalización por característica. El subsampling es de 8x mediante tres convoluciones con stride 2 y activación SiLU, lo que produce tramas de encoder de 80 ms. El encoder consta de 48 bloques FastConformer con dimensión 1280 y 8 cabezas de atención, usando pre-RMSNorm con estructura macaron y SwiGLU en la FFN.

El modelo incorpora cabeceras propias de marcas de tiempo (CTC y word boundary) que se mantienen a precisión completa en todas las cuantizaciones GGUF, lo que permite marcas de tiempo a nivel de palabra con resolución de 10 ms. El audio de más de 35 s se divide en el punto más silencioso de los últimos 100 ms de cada ventana de 35 s, manteniendo continuidad en las marcas de tiempo entre fragmentos. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción de audio a texto en 14 idiomas con detección automática de idioma.
- Modo verbatim (transcripción literal) y modo clean (elimina muletillas, falsos arranques y repeticiones).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, generadas por las cabeceras del propio modelo.
- Salida en formato SRT y JSON.
- Manejo interno de silencios mediante chunking de 35 s, sin necesidad de VAD externo.
- Búsqueda por haz (beam search) opcional, aunque con ganancia marginal de WER.
- No se documentan capacidades de tool calling, agentes ni visión; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera SRT con marcas de tiempo de 10 ms por palabra, adecuado para plataformas que exigen sincronización fina de subtítulos.
- Transcripción de reuniones y entrevistas: el chunking de 35 s y el modo clean producen actas legibles sin muletillas, con continuidad temporal entre fragmentos.
- Atención al cliente y análisis de llamadas: la transcripción multilingüe con marcas de tiempo permite indexar y buscar segmentos concretos de conversaciones grabadas.
- Generación de actas judiciales o médicas: el modo verbatim preserva el texto literal, requisito en contextos donde no se puede alterar el contenido.
- Pipelines de datos para entrenamiento de modelos: la transcripción masiva de audio a texto con WER cercano al 5 % en varios idiomas sirve para construir corpus etiquetados.
- Despliegue en edge o hardware de consumo: la cuantización Q5_K (1,41 GiB) permite ejecutar el modelo en CPU o GPU modesta con WER idéntico a la referencia fp32.
- Investigación en ASR multilingüe: el repositorio documenta paridad exacta de transcripción y marcas de tiempo frente a la implementación de referencia, lo que facilita estudios reproducibles.

## Benchmarks y rendimiento

WER (%) sobre un benchmark independiente de 5.010 clips (en, de, fr, es, it, nl, pt), greedy, modo clean, medido en Mac mini M5 Pro con Metal:

| Fichero | Tamaño | WER global | WER core | Texto idéntico a fp32 |
|---|---|---|---|---|
| Referencia Cohere fp32 | — | 4,98 | 3,49 | — |
| F16 | 4,01 GiB | 4,98 | 3,50 | 4.980/5.010 |
| Q8_0 | 2,15 GiB | 4,98 | 3,49 | 4.959 |
| Q6_K | 1,68 GiB | 4,99 | 3,49 | 4.840 |
| Q5_K | 1,41 GiB | 4,98 | 3,48 | 4.750 |
| Q5_0 | 1,41 GiB | 5,01 | 3,58 | 4.712 |
| Q4_K (FFN down Q5_K) | 1,22 GiB | 5,00 | 3,52 | 4.493 |
| Q4_K | 1,17 GiB | 5,00 | 3,52 | 4.467 |

Paridad frente a la implementación de referencia en el conjunto de 58 clips: Q8_0 obtiene 55/58 transcripciones exactas y CER del 0,145 %; F16 alcanza 56/58 y 0,116 %. Sobre FLEURS, Q8_0 y Q4_K obtienen un WER medio del 9,33 % en idiomas con separación de palabras. Como referencia, Cohere Transcribe 03-2026 a través de CrispASR obtiene 6,58 % (Q8_0) en el mismo benchmark de 5.010 clips.

## Requisitos de hardware

- VRAM estimada: 1,25 GB (Q4_K), 1,41 GB (Q5_K/Q5_0), 1,68 GB (Q6_K), 2,15 GB (Q8_0), 4,01 GB (F16), más overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q8_0; Tesla T4 validada con CUDA para Q8_0 y Q4_K.
- Cabe en GPU de consumo: sí, desde Q4_K en adelante en GPUs de gama baja; Apple M1 validado con Metal.
- Opciones de despliegue: CrispASR (CLI, servidor y bindings Python/Go/Rust/Dart/Java/C#/Ruby), con backends CPU, Metal, CUDA y Vulkan.
- Latencia y throughput: no se publican cifras absolutas de latencia; sí se documenta que beam search multiplica el tiempo por 2,1–2,5x, que desactivar las marcas de tiempo acelera un 15 % y que un VAD externo reduce la velocidad a la mitad en grabaciones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Marcas de tiempo | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (esta ficha) | 2,15B | 14 | 10 ms por palabra | Apache 2.0 | GGUF |
| Cohere Transcribe 2.0 Nano | 0,45B | 14 | no disponible | Apache 2.0 | GGUF |
| Cohere Transcribe 03-2026 | no disponible | no disponible | no disponible | no disponible | GGUF vía CrispASR |

En el benchmark de 5.010 clips, Transcribe 2.0 Q5_K obtiene 4,98 % de WER frente al 6,58 % de Transcribe 03-2026 Q8_0. Frente al Nano, el modelo completo mejora el WER medio en FLEURS del 11,2–11,3 % al 9,33 %.

## Limitaciones y advertencias

- El WER se degrada en italiano (aproximadamente +0,17 puntos) en Q4_K y Q5_0; el resto de idiomas se mantiene dentro de 0,1 puntos de la referencia.
- Colocar un VAD (por ejemplo Silero) delante del modelo empeora el WER (de 4,98 % a 5,23 %) y reduce la velocidad a la mitad; el chunking interno ya gestiona los silencios.
- Las cuantizaciones Q4_K y Q5_0 generan menos transcripciones idénticas a la referencia (4.467 y 4.712 de 5.010 respectivamente), lo que puede importar en aplicaciones que requieran reproducibilidad exacta.
- No se documentan sesgos específicos del modelo ni tasas de alucinación; como todo sistema ASR, puede producir texto plausible en audio ruidoso o con acentos no representados.
- El modelo está limitado a tareas de transcripción; no soporta tool calling, agentes ni modalidades distintas del audio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la model card del modelo base para condiciones adicionales.
- Los datos de rendimiento proceden de mediciones del autor del repositorio GGUF, no de una evaluación independiente externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cstr/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- GGUF del modelo Nano: https://huggingface.co/cstr/cohere-transcribe-2.0-nano-GGUF
- Runtime CrispASR: https://github.com/CrispStrobe/CrispASR
