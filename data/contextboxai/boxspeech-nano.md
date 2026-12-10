# contextboxai/BoxSpeech-nano

## Resumen

BoxSpeech-nano es un modelo de reconocimiento automático del habla (ASR) para vietnamita, desarrollado por contextboxai, diseñado para funcionar de forma totalmente offline en dispositivos móviles y CPU. Con solo 14,1 millones de parámetros, emplea una arquitectura Zipformer encoder combinada con un decodificador RNN-T (transducer) no causal, es decir, orientado a reconocimiento por lotes (offline) en lugar de streaming. Se distribuye en formato ONNX con variantes fp32 e int8, y está pensado para integrarse directamente con el runtime sherpa-onnx o con onnxruntime.

El modelo resuelve el problema de la transcripción de voz en vietnamita en entornos con recursos limitados, donde soluciones basadas en la nube resultan inviables por latencia, coste o privacidad. Su tamaño reducido (19,6 MB en int8) y su RTF de aproximadamente 0,007 en CPU de 4 hilos lo hacen adecuado para aplicaciones de transcripción por lotes en telefonía, notas de voz o archivado de audio. La salida incluye mayúsculas, puntuación y números en formato dígito, lo que reduce la necesidad de postprocesado.

Publicado bajo licencia Apache 2.0, el modelo se acompaña de un repositorio GitHub con código de inferencia y de un paquete PyPI (`boxspeech`) que simplifica su uso. Su relevancia actual radica en la escasez de modelos ASR vietnamitas ligeros y abiertos que igualen en precisión a alternativas comerciales en dominios generales, como muestran los resultados de vi-asr-bench incluidos en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer encoder + RNN-T (transducer), offline (no causal) |
| Parametros totales | 14.141.531 (aproximadamente 14M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR por segmento de audio; no aplica ventana de tokens) |
| Tipos de cuantizacion | int8 (cuantización dinámica) y fp32 |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder/decoder/joiner en int8 y fp32), tokens.txt, bpe.model |

## Arquitectura y entrenamiento

BoxSpeech-nano sigue una arquitectura transducer clásica compuesta por un encoder Zipformer, un predictor (decoder) y un joiner, entrenada en modo offline (no causal). La entrada es audio mono a 16 kHz del que se extraen características fbank de 80 dimensiones, calculadas internamente por sherpa-onnx. La salida es un vocabulario de 2048 tokens BPE generado con SentencePiece. La decodificación puede realizarse con búsqueda greedy o con modified beam search, lo que permite ajustar el equilibrio entre latencia y precisión.

La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO, por lo que estos datos deben considerarse no disponibles. La innovación principal del modelo es su compacidad extrema (14M de parámetros) manteniendo un rendimiento competitivo frente a modelos mucho mayores en la mayoría de dominios evaluados. La cuantización dinámica a int8 reduce el tamaño a 19,6 MB con una degradación mínima de WER respecto a fp32 (por ejemplo, 5,35 frente a 5,30 de media en el grupo A con beam 4).

## Capacidades

- Transcripción de voz a texto en vietnamita para audio mono a 16 kHz.
- Reconocimiento offline por lotes: procesa el segmento completo antes de decodificar.
- Salida con mayúsculas, puntuación y números en formato dígito (por ejemplo, "7 năm").
- Decodificación configurable: greedy search o modified beam search.
- Ejecución en CPU y dispositivos móviles mediante sherpa-onnx (Android/iOS) u onnxruntime.
- Variantes fp32 para GPU e int8 para CPU/móvil.
- No soporta tool calling, function calling, agentes, visión, audio de entrada más allá de la transcripción ni modo de razonamiento extendido.
- Capacidad multilingüe limitada exclusivamente al vietnamita.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo int8 de 19,6 MB puede empaquetarse dentro de una app Android o iOS y transcribir grabaciones localmente sin conexión, preservando la privacidad del usuario.
- Archivado y búsqueda de audio corporativo: procesamiento por lotes de horas de reuniones o llamadas en servidores CPU gracias a un RTF de 0,007, lo que permite transcribir una hora de audio en unos 26 segundos con 4 hilos.
- Subtitulado diferido de contenido audiovisual en vietnamita: al ser un modelo offline, se ajusta a flujos donde el audio completo está disponible antes de generar los subtítulos, con puntuación y mayúsculas ya incluidas.
- Atención al cliente y análisis de llamadas: transcripción de grabaciones de call centers para extracción de métricas, análisis de sentimiento o cumplimiento normativo, ejecutándose en infraestructura propia sin coste por minuto.
- Asistentes de voz embebidos en dispositivos IoT: su reducido consumo de recursos permite integrarlo en hardware con CPU limitada para comandos y dictado en vietnamita.
- Investigación lingüística y creación de corpus: generación de transcripciones a gran escala de datasets vietnamitas como bud500, vivos o fleurs, con WER competitivos frente a modelos comerciales.
- Accesibilidad: conversión de voz a texto en tiempo casi real para personas con discapacidad auditiva en aplicaciones locales, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados de vi-asr-bench en modo offline, WER (%) calculado por sílabas con normalización "full". Grupo A: bud500, cv17, fleurs, gigaspeech2, lsvsc, phoaudiobook, vimd, vivos. Grupo B: vietmed, domain-block, speech-massive.

| Modelo | Media grupo A | Media grupo B | bud500 | cv17 | fleurs | vivos |
|---|---:|---:|---:|---:|---:|---:|
| BoxSpeech-nano int8, beam 4 | 5,35 | 15,59 | 1,91 | 7,48 | 5,33 | 5,54 |
| BoxSpeech-nano fp32, beam 4 | 5,30 | 15,58 | 1,89 | 7,37 | 5,32 | 5,48 |
| BoxSpeech-nano int8, greedy | 5,52 | 15,93 | 2,07 | 7,88 | 5,52 | 5,81 |
| Eliana ASR 1.0 | 4,70 | 16,44 | 1,64 | 5,74 | 5,35 | 4,80 |
| ElevenLabs Scribe v2 | 5,48 | 16,45 | 5,97 | 9,02 | 2,64 | 4,55 |
| VietNote Zipformer 78M (streaming) | 5,51 | 15,77 | 1,67 | 7,81 | 5,59 | 5,56 |
| VieGem ASR | 6,36 | 19,15 | 3,10 | 8,64 | 7,41 | 6,67 |
| Zipformer 30M RNN-T (streaming) | 6,59 | 18,93 | 8,80 | 5,63 | 7,42 | 5,65 |
| Gemini 3.5 Transcribe | 7,04 | 17,65 | 6,19 | 17,51 | 3,03 | 7,90 |

En velocidad, con sherpa-onnx int8, CPU de 4 hilos y decodificación greedy, el RTF es de aproximadamente 0,007 (una hora de audio se procesa en unos 26 segundos).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, la variante fp32 de 60,3 MB requiere una cantidad mínima de memoria (inferior a 1 GB incluyendo el runtime).
- GPU recomendadas: cualquier GPU moderna con soporte onnxruntime GPU; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, cualquier GPU consumer puede ejecutar la variante fp32 sin problema; la variante int8 está pensada para CPU y móvil.
- Opciones de despliegue: sherpa-onnx (Python, Android, iOS), onnxruntime (CPU/GPU), paquete PyPI `boxspeech` con CLI y API Python.
- Latencia y throughput: RTF aproximado de 0,007 en CPU de 4 hilos con int8 y greedy; el rendimiento en GPU no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Modo | WER medio grupo A | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| BoxSpeech-nano | 14M | Offline | 5,35 | Apache 2.0 | Hugging Face, GitHub, PyPI |
| VietNote Zipformer | 78M | Streaming | 5,51 | No disponible | No disponible |
| Zipformer 30M RNN-T | 30M | Streaming | 6,59 | No disponible | No disponible |
| Eliana ASR 1.0 | No disponible | No disponible | 4,70 | No disponible | No disponible |

BoxSpeech-nano ofrece la mejor relación tamaño/precisión del grupo en modo offline, superando a modelos de mayor tamaño como VietNote Zipformer 78M en la media del grupo A, aunque queda por detrás de Eliana ASR 1.0 en precisión global. Su principal ventaja es la disponibilidad abierta con licencia Apache 2.0 y su integración directa con sherpa-onnx.

## Limitaciones y advertencias

- Modelo exclusivamente offline: requiere el segmento de audio completo antes de decodificar; no es adecuado para streaming en tiempo real.
- Solo soporta vietnamita; no hay capacidades multilingües.
- La precisión disminuye con audio muy ruidoso, solapamiento de voces o terminología especializada poco frecuente (el WER en domain-block alcanza 26,89 en int8 con beam 4).
- Riesgo de alucinación inherente a los modelos transducer en segmentos con silencio o ruido extremo; se recomienda validación en producción.
- No se documentan sesgos específicos, pero al entrenarse presumiblemente con corpus vietnamitas puede presentar sesgos dialectales o de registro.
- Licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se especifican restricciones adicionales.
- No dispone de tool calling, agentes ni otras capacidades de los LLM; es un modelo puramente ASR.
- La fecha de creación del repositorio (2026-12-10) y la ausencia de descargas o likes indican que se trata de un lanzamiento muy reciente con escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/contextboxai/BoxSpeech-nano
- Repositorio GitHub de inferencia: https://github.com/iamdinhthuan/BoxSpeech
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- vi-asr-bench: https://github.com/nhathoang0110/vi-asr-bench
- Paquete PyPI: `boxspeech` (pip install boxspeech)
