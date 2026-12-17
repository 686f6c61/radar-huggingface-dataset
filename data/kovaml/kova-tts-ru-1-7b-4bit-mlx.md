# KovaML/Kova-TTS-RU-1.7B-4bit-MLX

## Resumen

Kova-TTS-RU-1.7B-4bit-MLX es una adaptación cuantizada a 4 bits del modelo de síntesis de voz Qwen3-TTS en ruso (variante ru-stress-cf, 1,7B parámetros), desarrollada por KovaML para ejecución local en Macs con Apple Silicon mediante el framework MLX. El modelo base es siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf, un TTS que entiende marcas de acentuación colocadas directamente en el texto (U+0301 tras la vocal tónica).

Su principal aportación es la reducción drástica de memoria: cuantiza las 28 capas principales del transformer a 4 bits y las carga de forma secuencial desde disco (layer streaming), con prefetch de la capa siguiente mientras la GPU procesa la actual. El pico de RAM baja de 7.903 MB (BF16) a 678 MB (787 MB con marcado automático de acentos), una reducción de 11,7×. Además integra RUAccent para acentuar automáticamente texto ruso sin marcas manuales, reduciendo los errores de acento de 53 a 1 en 120 clips de prueba.

Es relevante porque demuestra que un TTS de 1,7B puede ejecutarse en un portátil Apple Silicon con menos de 1 GB de RAM, a costa de una penalización de velocidad de aproximadamente 2,5× frente a la versión 4-bit residente en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3-TTS (12 Hz), 28 capas principales cuantizadas a 4 bits con carga secuencial desde disco |
| Parametros totales | 1,7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (capas principales); layout custom layer-streamed |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (layout custom), tags mlx y onnx; librería MLX |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-TTS (variante de 12 Hz y 1,7B parámetros) en su versión ru-stress-cf, que acepta marcas de acento (U+0301) en el texto de entrada. KovaML cuantiza las 28 capas principales del transformer a 4 bits y las transmite una a una desde disco: mientras la GPU ejecuta una capa, el cargador precarga la siguiente, de modo que solo dos búferes de 28 MB cubren las 28 capas. De la tabla de embeddings de texto solo se leen las filas necesarias para el enunciado actual, y las características de voz se precalculan.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Como innovación destacable, la integración opcional de RUAccent (49 MB en disco) resuelve el acento léxico por contexto (por ejemplo, «дверной замо́к» frente a «старинный за́мок»), respetando las marcas manuales ya presentes. Con la misma semilla y sin auto-stress, los 120 clips de prueba coinciden byte a byte con la versión 4-bit residente en memoria.

## Capacidades

- Síntesis de voz en ruso (text-to-speech) con marcas de acento explícitas (U+0301) o acentuación automática mediante RUAccent.
- Nueve voces predefinidas: serena, vivian, sohee, aiden, dylan, eric, ono_anna, ryan y uncle_fu, derivadas de muestras sintéticas de Qwen3-TTS CustomVoice; el cambio de voz no recarga el modelo.
- Clonación de voz personalizada a partir de una grabación de 2 a 12 segundos con su transcripción exacta (hasta 400 caracteres), empaquetada en un perfil .safetensors local mediante prepare_voice.py.
- Ejecución local en Apple Silicon con MLX, con pico de memoria inferior a 1 GB.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni capacidades multilingües más allá del ruso.

## Casos de uso

- Narración de contenidos en ruso en un portátil Apple Silicon: con 678-787 MB de pico de RAM, el modelo permite generar audiolibros, podcasts o locuciones sin GPU dedicada ni servicios en la nube.
- Aplicaciones de accesibilidad en macOS: lectura en voz alta de documentos y notificaciones con acentuación correcta gracias a RUAccent, evitando errores de pronunciación en palabras homógrafas.
- Asistentes de voz locales para aplicaciones de escritorio: las nueve voces permiten asignar timbres distintos a personajes o contextos sin recargar el modelo, útil en interfaces conversacionales offline.
- Prototipado de doblaje o vídeo con voces personalizadas: prepare_voice.py permite crear un perfil de voz a partir de 2-12 segundos de audio y su transcripción, adecuado para demos y pruebas de concepto.
- Generación por lotes de avisos o mensajes de voz en pipelines locales: los scripts incluidos (speak.py, VoicePack) permiten automatizar la síntesis desde texto plano con acento automático.
- Evaluación e investigación de TTS en ruso: el modelo sirve como banco de pruebas para medir el compromiso entre memoria y latencia (streaming frente a residente) en hardware de consumo.

## Benchmarks y rendimiento

Datos publicados por el autor (MacBook Pro con M5 Pro, 64 GB de memoria unificada, macOS 27.3; 20 frases × 3 voces × 2 semillas = 120 clips por build más un warm-up):

| Build | Pico de RAM |
|---|---|
| Original ru-stress-cf (BF16) | 7.903 MB |
| 4-bit, todas las capas principales residentes en RAM | 2.069 MB |
| 4-bit, layer-streamed | 678 MB |
| 4-bit, layer-streamed + auto-stress | 787 MB |

| Metrica | Layer-streamed 4-bit | 4-bit residente |
|---|---|---|
| Tiempo de computo por segundo de audio | 1,64 s | 0,65 s |
| Time to first audio | 0,67 s | 0,25 s |

- Con auto-stress en 120 clips, el tiempo mediano de cómputo fue de 0,83 s por segundo de audio en la ejecución final (1,27 s en una ejecución anterior con carga variable de fondo).
- Errores de acento detectados por meter2 (806 de 810 posiciones acentuadas correctas): 53 sin auto-stress frente a 1 con auto-stress.
- Prueba separada con las nueve voces y auto-stress: pico de memoria de 771 MB y cero errores de acento en 153 palabras marcadas; la síntesis fue más lenta que el tiempo real en 25 de 27 clips.

No se han publicado resultados de benchmarks estándar (como MOS, WER o comparativas con otros TTS) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 678 MB de pico en modo layer-streamed sin auto-stress; 787 MB con auto-stress; 771 MB con las nueve voces y auto-stress; 2.069 MB si las capas 4-bit se mantienen residentes en RAM.
- GPU recomendadas: Apple Silicon con MLX (medido en M5 Pro con 64 GB de memoria unificada). No se indica compatibilidad con GPU NVIDIA ni CUDA.
- Cabe en cualquier Mac con Apple Silicon y memoria unificada suficiente (el pico de proceso es inferior a 1 GB, sin contar el sistema).
- Opciones de despliegue: scripts propios del repositorio (speak.py y VoicePack de compact_tts.py); no se puede cargar directamente con mlx_audio.tts.load estándar. El repo incluye también un tag onnx, aunque no se detalla su uso.
- Latencia y throughput: 1,64 s de cómputo por segundo de audio en streaming (0,65 s en residente); time to first audio de 0,67 s (0,25 s en residente); 0,83 s por segundo de audio con auto-stress en la ejecución final.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pico de RAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kova-TTS-RU-1.7B-4bit-MLX | 1,7B (4 bits) | No disponible | 678-787 MB | Apache 2.0 | Hugging Face (MLX) |
| siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf (BF16) | 1,7B | No disponible | 7.903 MB | No disponible en la informacion | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B | No disponible | No disponible | No disponible en la informacion | Hugging Face |

La diferencia clave frente a las alternativas es el consumo de memoria: el build 4-bit layer-streamed reduce el pico 11,7× respecto al modelo base BF16, a cambio de aproximadamente 2,5× más tiempo de cómputo. No se dispone de comparativas de calidad de voz (MOS) entre las tres variantes.

## Limitaciones y advertencias

- Solo soporta ruso; no hay capacidades multilingües.
- La síntesis en modo layer-streamed es más lenta que el tiempo real en la mayoría de clips probados (25 de 27 con las nueve voces), por lo que no es adecuada para streaming en tiempo real estricto.
- El ajuste de RUAccent se realizó sobre las mismas frases de prueba, por lo que el rendimiento en texto no visto puede diferir.
- El layout de pesos es personalizado: no se carga con mlx_audio.tts.load estándar; es obligatorio usar los scripts del repositorio.
- Los perfiles de voz personalizados embebidos en .safetensors contienen el audio original y su transcripción; deben mantenerse separados de los archivos públicos del modelo por motivos de privacidad.
- No se han publicado datos sobre sesgos, riesgo de alucinación (en TTS, artefactos o pronunciaciones erróneas) ni evaluación subjetiva de calidad.
- Licencia Apache 2.0 para el modelo; las licencias de los modelos base y de RUAccent deben verificarse por separado antes de uso comercial.
- El modelo es una cuantización a 4 bits: sin auto-stress y con la misma semilla reproduce byte a byte la versión residente, pero la fidelidad frente al BF16 original no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/KovaML/Kova-TTS-RU-1.7B-4bit-MLX
- Modelo base: https://huggingface.co/siriusfreak/qwen3-tts-12hz-1.7b-ru-stress-cf
- RUAccent: https://huggingface.co/ruaccent/accentuator
- Qwen3-TTS CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Documentación de uso: USAGE.md (incluido en el repositorio del modelo)
