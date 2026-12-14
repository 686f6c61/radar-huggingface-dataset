# mrjoker17/LeanTTS

## Resumen

LeanTTS es un modelo compacto de síntesis de voz (text-to-speech) en streaming para inglés y mandarín, desarrollado por el usuario mrjoker17 y publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta principal es la clonación de voz zero-shot: a partir de una grabación corta de referencia y su transcripción, el modelo sintetiza nuevo habla con una voz similar. El generador es un modelo de flow-matching de 58 millones de parámetros que produce latentes acústicos por fragmentos, y un decodificador RedAE convierte cada fragmento en audio mono a 24 kHz.

El modelo se distribuye exclusivamente como bundles ONNX pensados para ejecución en CPU mediante ONNX Runtime, con dos variantes: una versión de 8 pasos orientada a calidad y una versión de 4 pasos destilada con DMD (distribution matching distillation) orientada a latencia. La variante de 4 pasos alcanza un RTF de 0,1995 y un tiempo hasta el primer audio (TTFA) de 178,9 ms en mediana sobre CPU con cuatro hilos, lo que lo hace adecuado para aplicaciones interactivas sin GPU.

Es relevante ahora porque demuestra que es posible obtener clonación de voz con calidad razonable (WER del 2,485 % en inglés y CER del 2,748 % en mandarín en Seed-TTS Eval) con un modelo de tamaño muy reducido y en hardware de consumo, algo poco habitual en la categoría de TTS zero-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generador de flow-matching (58M parámetros) + códec neuronal RedAE (encoder/decoder) + encoder de texto, exportados a ONNX |
| Parámetros totales | 58M en el generador (total del sistema no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los bundles se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) y mandarín (zh) |
| Licencia | Apache 2.0 (pesos propios y exports ONNX del encoder de texto y generador); los grafos RedAE usan pesos upstream sin modificar con sus propias licencias |
| Formato de pesos | ONNX (bundles con encoder de texto, generador y grafos de caché, encoder/decoder RedAE, vocabulario y manifest) |
| Tamaño del repositorio | 3,5 GB |
| Frecuencia de muestreo de audio | 24 kHz, mono |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

LeanTTS combina tres componentes: un encoder de texto, un generador de flow-matching de 58M parámetros que produce latentes acústicos en fragmentos (chunks) y el códec RedAE, que decodifica cada fragmento nuevo en audio PCM a 24 kHz. El diseño es explícitamente streaming: el primer fragmento emite hasta 8 frames latentes (320 ms de habla) y los siguientes hasta 32 frames por chunk. El generador incorpora grafos de caché que permiten reutilizar estado entre fragmentos, lo que reduce el coste computacional por chunk.

El modelo base se entrenó sobre las porciones en inglés y mandarín del dataset Emilia usando un encoder RedAE congelado. La variante de 4 pasos se inicializó sobre trayectorias del profesor guiado y se refinó con distribution matching distillation (DMD), de modo que el estudiante realiza una única predicción condicionada por paso de muestreo. Los bundles ONNX se evaluaron sobre los subconjuntos completos de Seed-TTS Eval en inglés y mandarín. El repositorio de código reporta por separado los resultados en PyTorch del paper.

## Capacidades

- Síntesis de voz en inglés y mandarín a 24 kHz mono.
- Clonación de voz zero-shot a partir de una grabación de referencia corta y su transcripción exacta.
- Generación en streaming con emisión incremental de audio (primer bloque a partir de 320 ms de habla).
- Dos modos de operación: calidad (8 pasos) y baja latencia (4 pasos DMD).
- Ejecución en CPU mediante ONNX Runtime, con control del número de hilos.
- Inferencia por lotes o por petición individual vía script `infer_onnx.py`.
- Demo web local con reproducción en streaming en el navegador.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en inglés o mandarín con una voz de marca concreta clonada a partir de una grabación de referencia, con TTFA inferior a 200 ms en CPU para respuestas interactivas.
- Lectura de contenidos y accesibilidad: conversión de artículos o notificaciones a voz en tiempo real en dispositivos sin GPU, gracias al RTF de 0,1995 de la variante de 4 pasos.
- Doblaje y localización ligera: generación de pistas de voz en inglés y mandarín manteniendo la identidad del hablante original mediante clonación con referencia y transcripción.
- Asistentes de voz embebidos: despliegue en servidores modestos o edge con ONNX Runtime y cuatro hilos, sin necesidad de aceleradores dedicados.
- Prototipado de interfaces conversacionales: la demo web local con streaming permite validar experiencias de voz antes de invertir en infraestructura GPU.
- Generación de audiolibros o podcasts de bajo coste: síntesis por fragmentos con una voz consistente a lo largo de textos largos, usando el modo de 8 pasos cuando prima la fidelidad de transcripción.
- Pruebas de accesibilidad multilingüe: comparación de la misma voz clonada en inglés y mandarín para validar cobertura lingüística en productos.

## Benchmarks y rendimiento

Calidad de voz sobre Seed-TTS Eval (WER con Whisper large-v3 en inglés, CER con Paraformer-zh en mandarín, SIM con WavLM-Large + ECAPA-TDNN):

| Bundle ONNX | Seed-EN WER ↓ | Seed-EN SIM ↑ | Seed-ZH CER ↓ | Seed-ZH SIM ↑ |
|---|---:|---:|---:|---:|
| 8-Step | 2,485 % | 0,6081 | 2,748 % | 0,7019 |
| 4-Step (DMD) | 3,467 % | 0,5875 | 3,557 % | 0,6899 |

Rendimiento en CPU con ONNX Runtime (109 peticiones, cuatro hilos, cinco de calentamiento):

| Bundle ONNX | Registro de referencia | RTF ↓ | TTFA P50 ↓ | TTFA P95 ↓ |
|---|---|---:|---:|---:|
| 8-Step | Excluido | 0,5878 | 441,7 ms | 520,1 ms |
| 8-Step | Incluido | 0,6573 | 787,0 ms | 1.032,6 ms |
| 4-Step (DMD) | Excluido | 0,1995 | 178,9 ms | 217,9 ms |
| 4-Step (DMD) | Incluido | 0,2687 | 532,7 ms | 726,7 ms |

La evaluación de calidad usó 1.088 prompts en inglés y 2.020 en mandarín. El TTFA mide hasta que el primer bloque PCM decodificado está disponible en el servidor; la reproducción en navegador y la red quedan fuera de la medición.

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto; el modelo se distribuye como bundles ONNX para ONNX Runtime.
- VRAM estimada: no aplica en el escenario documentado (CPU); para ejecución en GPU no se publican requisitos.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU y no se documentan perfiles GPU.
- GPU de consumo: no se documenta soporte, aunque al ser ONNX podría ejecutarse en GPU compatibles con ONNX Runtime sin garantías de rendimiento.
- Memoria del sistema: el repositorio ocupa 3,5 GB con ambos bundles; conviene reservar espacio para el bundle elegido y el audio generado.
- Opciones de despliegue: ONNX Runtime con `infer_onnx.py`, demo web local con `app.py`, comando `lean-tts verify` para validar bundles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,1995 y TTFA P50 de 178,9 ms con la variante de 4 pasos y referencia precalculada; RTF de 0,5878 y TTFA P50 de 441,7 ms con la de 8 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| LeanTTS | 58M (generador) | en, zh | no disponible | Apache 2.0 | ONNX | Flow-matching en streaming, CPU |
| Modelos TTS zero-shot de gran escala (p. ej. XTTS, F5-TTS) | Cientos de millones a miles de millones | Multilingüe | no disponible | Varía (a menudo no comercial) | PyTorch, a veces ONNX | Calidad alta, más recursos |
| Modelos TTS ligeros tipo VITS | Decenas de millones | Variable | no disponible | Varía | ONNX/PyTorch | Síntesis sin clonación zero-shot |

No se dispone de datos de benchmarks comparativos directos entre LeanTTS y alternativas en la información proporcionada; los valores de la tabla anterior son orientativos y no proceden de una evaluación conjunta.

## Limitaciones y advertencias

- Solo soporta inglés y mandarín; no se documenta cobertura de otras lenguas.
- Requiere una transcripción exacta de la grabación de referencia; errores en la transcripción degradan la clonación.
- La calidad depende de la grabación de referencia (ruido, duración, pronunciación) y del texto de entrada.
- Riesgo de alucinación o pronunciación incorrecta en textos con nombres propios, siglas o dominio especializado, no cuantificado en la información disponible.
- No se documentan sesgos demográficos ni acústicos específicos; al entrenarse sobre Emilia, puede heredar los sesgos de ese corpus.
- Uso ético: debe emplearse con grabaciones para las que se tenga permiso y declarar el audio sintético cuando pueda confundirse con una grabación real.
- Licencia: los pesos propios y los exports del encoder de texto y generador son Apache 2.0, pero los grafos RedAE usan pesos upstream con sus propias licencias; es obligatorio conservar los avisos de terceros.
- No se documentan cuantizaciones ni perfiles GPU, lo que limita el despliegue en entornos no-CPU sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrjoker17/LeanTTS
- Archivos del bundle ONNX: https://huggingface.co/mrjoker17/LeanTTS/tree/main
- Código fuente y demo web: https://github.com/11Jo17e/LeanTTS
- Licencia de pesos LeanTTS: https://github.com/11Jo17e/LeanTTS/blob/main/MODEL_LICENSE.md
- Avisos de terceros: https://github.com/11Jo17e/LeanTTS/blob/main/THIRD_PARTY_NOTICES.md
- Model card upstream de RedAE: https://huggingface.co/FireRedTeam/FireRedAudio
