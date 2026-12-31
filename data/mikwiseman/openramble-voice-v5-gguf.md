# mikwiseman/openramble-voice-v5-gguf

## Resumen

OpenRamble Voice v5 es un modelo de reconocimiento automático del habla (ASR) en formato GGUF, derivado de Moondream Parakeet Ultra, que a su vez parte de NVIDIA Parakeet TDT 0.6B v3. Lo publica el usuario mikwiseman y es el motor de voz de Ramble, una aplicación de dictado gratuita y offline que soporta 25 idiomas europeos. Su rasgo diferencial es el reconocimiento dirigido a un hablante concreto (target-speaker ASR): con unos segundos de muestra de una voz, el modelo transcribe principalmente a esa persona e ignora en gran medida lo que dicen otras.

La arquitectura declarada es FastConformer con decodificación TDT (Token-and-Duration Transducer), con módulos adicionales para seguir a un hablante y cuantizada a GGUF para ejecutarse en dispositivo (Mac, Windows, Linux, iOS, Android y navegador). El repositorio ocupa 3.8 GB y se distribuye en varias variantes de cuantización Q8_0 y 4 bits. La versión vigente es Voice v5.1; los archivos v5.2 figuran como descargas antiguas para versiones concretas de la aplicación.

Es relevante porque ofrece en abierto (CC BY-SA 4.0) un ASR multilingüe con seguimiento de hablante que compite con modelos cerrados o mucho mayores en escenarios de solapamiento de voces y cambio de idioma, con un formato y un motor propios que permiten inferencia offline en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificación TDT (transducer) y módulos de target-speaker ASR |
| Parámetros totales | No disponible (el base NVIDIA Parakeet TDT 0.6B v3 indica 0.6B en el nombre; el recuento de parámetros de este repo no está verificado y no se infiere del tamaño de pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q8_0, Q4_careful, Q4_plus_heads; (v5.2 antiguo: Q8_0, Q4_plus_top8) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF |

Archivos publicados:

| Archivo | Versión | Uso previsto | Tamaño (bytes) |
|---|---|---|---|
| `openramble-voice-v5-Q8_0.gguf` | Voice v5.1 | Mac, Windows, Linux, línea de comandos | 894.238.180 |
| `openramble-voice-v5-Q4_careful.gguf` | Voice v5.1 | iPhone (Ramble 1.15.0+), Android (1.14.0+) | 489.487.844 |
| `openramble-voice-v5-Q4_plus_heads.gguf` | Voice v5.1 | Navegador y versiones antiguas en iPhone/Android | 489.487.844 |
| `openramble-voice-v5.2-Q8_0.gguf` | Voice v5.2 (antiguo) | Solo Ramble 0.58.0 Windows/Linux | 1.165.703.108 |
| `openramble-voice-v5.2-Q4_plus_top8.gguf` | Voice v5.2 (antiguo) | Sin aplicación asociada | 735.786.948 |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer con decodificación TDT, la familia de NVIDIA Parakeet. Parte de Moondream Parakeet Ultra, una versión post-entrenada de NVIDIA Parakeet TDT 0.6B v3, y fue entrenado por WaiWai, LLC para Ramble. Respecto a un Parakeet convencional, Voice v5 incorpora componentes adicionales para el seguimiento de voz: el modelo puede condicionarse a una muestra de hablante (unos segundos en WAV) y suprimir la voz de terceros. Por eso no es compatible como archivo Parakeet estándar; el autor remite a Voice v4 para herramientas que esperan un archivo Parakeet normal.

Los detalles sobre número de tokens de entrenamiento, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. En inferencia, el seguimiento de voz utiliza un vector de hablante calculado con WeSpeaker ResNet34-LM (7 MB, CC BY 4.0), que convierte la muestra en las representaciones que el modelo consume. El motor de ejecución es `ore`, un motor de voz escrito en C con soporte Metal para macOS, del repositorio mikwiseman/openramble.

## Capacidades

- Reconocimiento automático del habla en 25 idiomas europeos, con transcripción de audio WAV a 16 kHz, mono y 16 bits.
- Reconocimiento dirigido a hablante: con una muestra de unos segundos, transcribe preferentemente a esa persona e ignora la voz de otros.
- Cambio de idioma dentro de una misma grabación: en las pruebas de mezcla inglés/ruso, inglés/español, inglés/alemán y inglés/francés obtiene resultados adelantados a los modelos comparados.
- Funcionamiento offline y en dispositivo, sin dependencias de nube, mediante GGUF y el motor `ore`.
- Ejecución en múltiples plataformas: macOS, Windows, Linux (CLI), iOS, Android y navegador, según la variante de cuantización.
- Modo sin muestra de hablante para transcripción convencional de todos los hablantes.
- No dispone de capacidades de generación de texto, visión, tool calling ni agentes: es exclusivamente un modelo ASR.

## Casos de uso

- Dictado personal offline: el modelo transcribe en tiempo real la voz del usuario en 25 idiomas sin conexión, usando la variante Q8_0 en escritorio o Q4_careful en móvil, lo que encaja con aplicaciones de escritura por voz en entornos sin red o con requisitos de privacidad.
- Reuniones y llamadas con solapamiento: con una muestra previa del usuario, el modelo aísla su voz cuando otros hablan encima; en inglés obtiene 12,45 palabras erróneas de 100 frente a 75,37 sin muestra, útil para notas dictadas durante reuniones.
- Notas dictadas en entornos ruidosos: en un café ruidoso obtiene 11,93 palabras erróneas de 100 en inglés, comparable a los mejores modelos comparados, para dictado en movilidad.
- Transcripción de conversaciones bilingües: en mezclas inglés/español, inglés/ruso, inglés/alemán e inglés/francés consigue entre 2,99 y 4,67 errores por 100 palabras, por delante de los comparados, adecuado para equipos que alternan de idioma.
- Integración en aplicaciones móviles y web: los archivos Q4 de 489 MB y el motor `ore` permiten ASR en dispositivo en iOS, Android y navegador sin servidor.
- Pipelines de transcripción de audio en lote: mediante `ore-cli` y WAV a 16 kHz mono es posible procesar grabaciones por lotes en Linux con hilos configurables.
- Seguridad y control de reuniones: la capacidad de seguir a un hablante concreto puede emplearse para filtrar intervenciones no autorizadas en grabaciones con múltiples participantes (siempre que se disponga de muestra previa).

## Benchmarks y rendimiento

Los resultados corresponden a Voice v5.1 `Q8_0` con el motor de Ramble 0.76.0 (29 de diciembre de 2026). Las dos variantes de 4 bits de v5.1 no están cubiertas por estas pruebas. La métrica es palabras erróneas de 100 (menor es mejor). "Sigue tu voz" indica que el modelo recibió unos doce segundos de la voz objetivo antes. Celda vacía: sin medición disponible.

| Prueba (errores por 100 palabras) | Sigue tu voz | Sin muestra | CocktailASR-1 | Mejor de los demás |
|---|---:|---:|---:|---:|
| Solapamiento de voz, inglés | 12,45 | 75,37 | 6,37 | 53,69 (Whisper large-v3-turbo) |
| Solapamiento de voz, ruso | 26,23 | 81,95 | — | 70,73 (Parakeet TDT 0.6B v3) |
| Pausa de reflexión con otros hablando, inglés | 5,97 | 27,86 | 6,63 | 15,82 (GigaAM Multilingual v2) |
| Pausa de reflexión con otros hablando, ruso | 19,73 | 44,17 | — | 21,52 (GigaAM v4) |
| Dictado en café ruidoso, inglés | 11,93 | 12,62 | 11,64 | 7,64 (Cohere Transcribe 2) |
| Dictado en café ruidoso, ruso | 28,85 | 28,85 | — | 12,74 (GigaAM Multilingual v2) |
| Sala silenciosa, inglés | 2,61 | 2,61 | 3,40 | 2,00 (Cohere Transcribe 2) |
| Sala silenciosa, ruso | 6,61 | 5,06 | — | 1,51 (GigaAM Multilingual v2) |
| Mezcla inglés y ruso | — | 3,88 | — | 7,16 (GigaAM v4) |
| Mezcla inglés y español | — | 2,99 | — | 12,91 (Qwen3-ASR) |
| Mezcla inglés y alemán | — | 4,25 | — | 10,51 (Parakeet Ultra) |
| Mezcla inglés y francés | — | 4,67 | — | 9,23 (Parakeet Ultra) |
| Reuniones grabadas (AMI), inglés | — | 31,41 | — | 26,20 (GigaAM Multilingual v2) |
| Salas grabadas (SVQ), inglés | — | 20,24 | — | 8,19 (Qwen3-ASR) |
| Salas grabadas (SVQ), ruso | — | 25,78 | — | 8,17 (GigaAM Multilingual v2) |

Comparados en el informe del autor: Whisper large-v3 y large-v3-turbo, Parakeet TDT 0.6B v3, Parakeet Ultra, Cohere Transcribe 2, Qwen3-ASR, TheWhisper, GigaAM Multilingual v2, Xiaomi CocktailASR-1 y dos modelos de Apple para macOS 27.

## Requisitos de hardware

- Memoria: el archivo Q8_0 ocupa 894.238.180 bytes (~853 MiB) y el Q4 489.487.844 bytes (~467 MiB); la memoria necesaria para inferencia es del orden del tamaño del archivo más el vector de hablante (weight.bin de 7 MB).
- GPU: funciona en Mac con Metal, Windows y Linux con CPU multihilo (el parámetro de hilos de `ore-cli` es configurable); no se especifican modelos de GPU concretos.
- GPU de consumo: cabe en cualquier GPU de consumo actual con al menos ~1 GB de VRAM libre para Q4 y ~2 GB para Q8_0, sin datos de latencia publicados.
- Despliegue: motor `ore` (C/Metal) en Mac, Windows y Linux y aplicaciones Ramble en iOS, Android y navegador. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato es GGUF propio y el modelo no es un Parakeet estándar.
- Entrada requerida: WAV a 16 kHz, mono, 16 bits; para el modo target-speaker, muestra de voz y `weight.bin` (WeSpeaker ResNet34-LM).
- Latencia y rendimiento: no disponibles (el número de hilos sugiere paralelismo CPU, sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Follows target speaker | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRamble Voice v5 (Q8_0) | No disponible (base 0.6B TDT) | Sí (con muestra) | ~894 MB (Q8_0) / ~489 MB (Q4) | CC BY-SA 4.0 | Abierto, GGUF + motor propio |
| Xiaomi CocktailASR-1 | No disponible | Sí | 17,8 GB | No disponible | No disponible |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | No | No disponible | No disponible | Abierto (NVIDIA) |
| Cohere Transcribe 2 | No disponible | No | No disponible | No disponible | No disponible |
| Whisper large-v3-turbo | No disponible | No | No disponible | No disponible | Abierto (OpenAI) |
| GigaAM Multilingual v2 / v4 | No disponible | No | No disponible | No disponible | No disponible |

Comparación cualitativa: Voice v5 es el único, junto con CocktailASR-1, que puede condicionarse a una muestra de hablante, y es mucho más pequeño (0,5–0,9 GB frente a 17,8 GB). Frente a Cohere Transcribe 2 y GigaAM, empata o pierde en ruido de fondo y salas silenciosas, pero gana en cambio de idioma y en solapamiento de voz con muestra de hablante. El contexto de los modelos comparados no está disponible.

## Limitaciones y advertencias

- En solapamiento de voz en inglés, CocktailASR-1 obtiene 6,37 errores por 100 frente a 12,45 de Voice v5.1; en inglés en un café ruidoso, Cohere Transcribe 2 obtiene 7,64 frente a 11,93, y en ruso ruidoso GigaAM Multilingual v2 obtiene 12,74 frente a 28,85.
- En salas silenciosas y grabaciones sin muestra (AMI, SVQ), los comparados superan a Voice v5.1 (por ejemplo, SVQ inglés: 8,19 frente a 20,24).
- En griego los otros modelos son mejores según el informe; el modelo cubre 25 idiomas y no se documentan rendimientos por idioma fuera de los probados.
- Los benchmarks solo cubren Q8_0 de v5.1; las variantes Q4 de iOS/Android/navegador no tienen datos públicos de calidad.
- Riesgo de alucinación/inserción de palabras ajenas: sin muestra de hablante, las palabras erróneas suben enormemente en solapamiento (75,37 en inglés) y el autor advierte sobre "palabras de terceros" durante silencios (contenido de la tabla final truncado en la información disponible).
- No es compatible con herramientas que esperan un Parakeet estándar; para ello existe Voice v4.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir obras derivadas bajo la misma licencia; revisar implicaciones para uso comercial (ShareAlike puede afectar a productos derivados).
- Requiere el motor `ore` o la aplicación Ramble; no hay ruta documentada de integración con ecosistemas estándar (llama.cpp/vLLM/TGI).
- El seguimiento de hablante necesita la muestra de voz y `weight.bin` (CC BY 4.0, de terceros) y se comporta con calidad variable según el cambio de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v5-gguf
- Repositorio del motor `ore`: https://github.com/mikwiseman/openramble/tree/main/engine
- Peso del vector de hablante (WeSpeaker ResNet34-LM): https://huggingface.co/FluidInference/speaker-diarization-coreml/resolve/7eab74f3463c736418d0eb10296261ae581146c9/wespeaker_v2.mlmodelc/weights/weight.bin
- Aplicación Ramble: https://ramble.is/
- Versión anterior sin target-speaker (Voice v4): https://huggingface.co/mikwiseman/openramble-voice-v4-gguf
- Modelos base: https://huggingface.co/moondream/parakeet-ultra y https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
