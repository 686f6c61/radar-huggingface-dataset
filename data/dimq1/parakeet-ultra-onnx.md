# DimQ1/parakeet-ultra-onnx

## Resumen

Parakeet Ultra ONNX (INT4) es una exportación a ONNX Runtime del modelo de reconocimiento automático del habla moondream/parakeet-ultra, a su vez una versión post-entrenada de nvidia/parakeet-tdt-0.6b-v3. Se trata de un modelo FastConformer con decodificador TDT (Token and Duration Transducer) de 0.6B parámetros que cubre 25 idiomas europeos y está pensado para reconocimiento en streaming sobre CPU.

La versión `int4-v2`, publicada el 24 de diciembre de 2026, es la recomendada: introduce un encoder con contexto cacheado a la izquierda que mantiene claves, valores y entradas de convolución de hasta 250 frames (20 s), de modo que en cada paso de 0.3 s solo se calculan los frames nuevos. Todo el modelo ocupa 474 MB con pesos INT4 calibrados, y el runtime medido alcanza un RTF de 0.22 en CPU con pico de memoria de 537 MB.

El modelo es relevante ahora porque demuestra que un reconocedor europeo multilingüe de calidad puede ejecutarse en tiempo real con un solo núcleo y medio en CPU, sin GPU ni cuantización agresiva que destruya la precisión en grabaciones largas. La ficha incluye únicamente datos publicados por el autor en la model card; los apartados sin información explícita se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token and Duration Transducer), encoder cacheado en streaming |
| Parámetros totales | 0.6B (heredados de parakeet-tdt-0.6b-v3) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventana de audio en caché de 250 frames (~20 s) |
| Tipos de cuantización | INT4 (MatMulNBits, bloques de 32, simétrica; convoluciones pointwise en 4-bit tipo k-quant con puntos cero en `int4-compact`); exportación FP32 base mencionada |
| Idiomas soportados | 25 idiomas europeos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.onnx + .data, decoder_joint-model.onnx, nemo128.onnx con log-mel front end, vocab.txt, config.json) |

## Arquitectura y entrenamiento

El modelo base es nvidia/parakeet-tdt-0.6b-v3, un FastConformer con decodificador TDT que moondream post-entrenó y publicó como parakeet-ultra. La versión ONNX conserva la topología exacta del export FP32 de parakeet-tdt-0.6b-v3: los tensores se mapean uno a uno, las BatchNorm se pliegan en las convoluciones depthwise y las compuertas de las LSTM se reordenan para ONNX. El autor indica que, con pesos FP32 de v3, el procedimiento reproduce el grafo v3 con un error de 1e-6.

La cuantización de `int4-v2` no se hizo por redondeo directo: los códigos, escalas y sesgos se ajustaron en forma cerrada mediante GPTQ con retroalimentación de error y mínimos cuadrados posteriores, calibrando sobre la salida de cada capa con 520 clips de validación de Common Voice 17. No se menciona entrenamiento adicional ni RLHF/DPO; el post-entrenamiento corresponde al modelo original de moondream. La innovación clave del build v2 es el encoder con memoria: cada capa guarda claves, valores y entradas de convolución de los frames ya reconocidos mediante entradas opcionales `cache_kNN`, `cache_vNN` y `cache_gNN` (descripciones `[1, Tc, 1024]` y `[1, 4, 1024]`), con `cached_left_frames: 250` en config.json. La cabeza VAD del modelo original no se exporta.

## Capacidades

- Reconocimiento automático del habla multilingüe en 25 idiomas europeos, entre ellos español, alemán, francés, italiano, portugués, ruso, polaco y neerlandés.
- Reconocimiento en streaming con pasos de 0.3 s y look-ahead de 0.96 s, con vista previa en vivo.
- Reconocimiento de grabaciones largas estables gracias a la caché de contexto de 20 s, que elimina el efecto de ventana de ~5 s del primer build.
- Front end de log-mel empaquetado (`nemo128.onnx`), lo que evita dependencias externas para la extracción de características.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio nuevo ni modo de razonamiento.
- Etiqueta `streaming` y arquitectura TDT con predicción de duración de tokens.

## Casos de uso

- Dictado en tiempo real en escritorio o móvil: el encoder cacheado con pasos de 0.3 s y look-ahead de 0.96 s permite transcripción incremental con RTF de 0.22 en CPU, apta para aplicaciones sin GPU.
- Transcripción de reuniones largas en servidor modesto: con 250 frames de caché (20 s) y un pico de 537 MB de memoria privada, el modelo sostiene grabaciones continuas sin el error de inventar frases que aparecía en la ventana de 5 s del build `int4`.
- Subtitulado y accesibilidad en aplicaciones de vídeo europeas: los 25 idiomas europeos cubiertos permiten un mismo binario ONNX para alemán, francés, español, italiano, polaco, ruso y el resto de la lista.
- Integración en aplicaciones .NET/C#: el autor publica el repositorio VoiceType con el runtime de referencia `ParakeetEncoderCache` y los conversores, lo que reduce el trabajo de integración en ese ecosistema.
- Reconocimiento offline en dispositivos con recursos limitados: 474 MB en disco y 537 MB de memoria privada caben en equipos de gama media; solo se requieren entre 1.6 y 4.5 núcleos para tiempo real según el build.
- Pipelines de voz con WebGPU: aunque el build v2 es más lento en WebGPU (RTF 0.24 frente a 0.18 del primero), puede ejecutarse en navegador y GPU; para producción en GPU conviene medir antes de elegir versión.
- Procesamiento por lotes de Common Voice o corpus en ruso/inglés: con un WER del 8.72 % agregado en Common Voice 17 TEST y errores comparables por idioma, es viable como paso de transcripción automática con revisión posterior.

## Benchmarks y rendimiento

Daten de Common Voice 17 TEST en streaming, WER (con "ё" y "е" como letras distintas) y RTF en CPU:

| Build | WER total | Ruso | Inglés | RTF |
|---|---:|---:|---:|---:|
| parakeet-tdt-0.6b-v3, INT4 | 9.12 % | 6.67 % | 11.36 % | 0.49 |
| parakeet-tdt-0.6b-v3, INT4 compact | 8.96 % | 6.48 % | 11.23 % | 0.41 |
| `int4` | 8.31 % | 5.51 % | 10.87 % | 0.43 |
| `int4-compact` | 8.56 % | 5.71 % | 11.19 % | 0.43 |
| `int4-v2` | 8.72 % | 6.43 % | 10.83 % | 0.21 |

Comparativa `int4` frente a `int4-v2` en modo streaming con ONNX Runtime 1.32 y RTF en CPU:

| Prueba | Palabras | `int4` | `int4-v2` |
|---|---:|---:|---:|
| Inglés continuo (LibriSpeech test-clean, 26 grabaciones de 77 a 90 s) | 5,988 | 8.30 % | 2.30 % |
| Ruso continuo (20 grabaciones de 8 a 60 s) | 1,547 | 13.38 % | 12.73 % |
| Frases cortas de inglés (Common Voice 17) | 2,230 | 11.21 % | 11.17 % |
| Frases cortas de ruso (tres conjuntos) | 5,953 | 6.03 % | 6.48 % (p = 0.36) |
| RTF en inglés continuo | — | 0.42 | 0.22 |
| Núcleos de CPU ocupados a tiempo real | — | 4.5 | 1.6 |
| Memoria privada máxima | — | 950 MB | 537 MB |

Siete idiomas adicionales, 250 TEST clips por idioma, WER ("ё" como "е"):

| Idioma | Palabras | `int4` | `int4-v2` |
|---|---:|---:|---:|
| Alemán | 2,357 | 5.64 % (133) | 5.35 % (126) |
| Español | 2,391 | 4.85 % (116) | 4.52 % (108) |
| Francés | 2,619 | 7.56 % (198) | 7.29 % (191) |
| Italiano | 2,531 | 4.39 % (111) | 4.43 % (112) |
| Neerlandés | 2,142 | 9.01 % (193) | 8.87 % (190) |
| Portugués | 1,577 | 8.81 % (139) | 8.75 % (138) |
| Polaco | 1,835 | 4.90 % (90) | 5.12 % (94) |
| Conjunto | 15,452 | 6.34 % (980) | 6.21 % (959) |

## Requisitos de hardware

- VRAM en CPU: el build `int4-v2` registra 537 MB de memoria privada máxima en inferencia en tiempo real; el build `int4` original llegaba a 950 MB.
- VRAM en GPU: no disponible; la documentación del autor se centra en CPU y solo menciona RTF 0.24 en WebGPU.
- Cabe en cualquier equipo con al menos ~1 GB de memoria libre y 1.6 núcleos disponibles a tiempo real; no requiere GPU.
- Despliegue mediante ONNX Runtime 1.32 (versión de referencia), con WebGPU como opción experimental; no se citan vLLM, llama.cpp ni Ollama por tratarse de un modelo de reconocimiento de voz, no de texto generativo.
- Latencia: pasos de 0.3 s con 0.96 s de look-ahead en modo streaming con vista previa; RTF 0.22 en CPU para inglés continuo.
- En WebGPU el build v2 rinde RTF 0.24 frente a 0.18 del primer build; el autor recomienda usarlo en CPU.
- Tamaño de peso en disco: 474 MB (`int4-v2`), 731 MB (`int4`) y 477 MB (`int4-compact`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | WER agregado Common Voice 17 | Licencia | Formato |
|---|---|---|---|---|---|
| DimQ1/parakeet-ultra-onnx (`int4-v2`) | 0.6B | 250 frames en caché (~20 s) | 8.72 % (RTF 0.21) | CC-BY-4.0 | ONNX INT4 |
| DimQ1/parakeet-ultra-onnx (`int4`, build inicial) | 0.6B | ventana ~5 s | 8.31 % (RTF 0.43) | CC-BY-4.0 | ONNX INT4 |
| parakeet-tdt-0.6b-v3, INT4 (referencia del autor) | 0.6B | no disponible | 9.12 % (RTF 0.49) | no disponible en este documento | ONNX INT4 |
| moondream/parakeet-ultra | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- En grabaciones cortas, `int4-v2` y `int4` tienen precisiones similares; en uno de los tres conjuntos de ruso (Common Voice 17) el nuevo build es peor, 5.32 → 6.24 %, con p = 0.035.
- En WebGPU el build v2 es más lento que el primero (RTF 0.24 frente a 0.18); puede que no compense usarlo ahí.
- La cabecera VAD del modelo original no está exportada; si se necesita detección de actividad de voz debe hacerse fuera del grafo.
- La caché de contexto está limitada a 250 frames (~20 s); las pruebas en ruso continuo muestran un WER del 12.73 %, sensiblemente peor que el del inglés.
- Los benchmarks publicados cubren inglés, ruso y siete idiomas europeos más; no hay datos publicados para el resto de los 25 idiomas anunciados.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución. No se detallan restricciones adicionales en la model card.
- No se han publicado evaluaciones del modelo base `moondream/parakeet-ultra` en este documento; los benchmarks se refieren a esta exportación.
- Riesgo de alucinación: el autor documenta explícitamente frases inventadas y saltos en el build `int4` con ventana de 5 s; el build v2 las corrige en grabaciones largas de inglés (WER 8.30 % → 2.30 %), pero conviene validar por dominio.
- El RTF depende del hardware y de la versión de ONNX Runtime; las cifras de los builds antiguos se tomaron con otra versión del reconocedor.

## Enlaces

- Hugging Face: https://huggingface.co/DimQ1/parakeet-ultra-onnx
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio VoiceType con runtime de referencia: https://github.com/DimQ1/nemotron-speech-csharp
- Implementación `ParakeetEncoderCache`: https://github.com/DimQ1/nemotron-speech-csharp/tree/master/libraries/SpeechLib/src/SpeechLib.Providers
