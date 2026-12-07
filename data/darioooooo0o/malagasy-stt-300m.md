# darioooooo0o/malagasy-stt-300m

## Resumen

El modelo `darioooooo0o/malagasy-stt-300m` es un sistema de reconocimiento automático del habla (ASR) especializado en malgache, desarrollado por el usuario darioooooo0o. Se trata de un ajuste fino del modelo Omnilingual ASR CTC 300M v2 de Meta (publicado originalmente como `facebookresearch/omnilingual-asr` y convertido a `Wav2Vec2ForCTC` por `aadel4/omniASR-CTC-300M-v2`), con 325.984.945 parámetros y una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

El modelo resuelve el problema del reconocimiento de voz offline en malgache para aplicaciones móviles y de servidor, incluyendo comandos de voz y texto libre. Su relevancia radica en que ofrece un rendimiento comparable a los mejores modelos públicos de malgache en habla limpia (9,99 % WER frente a 9,91 % y 10,00 % de las alternativas) y supera significativamente a estos en entornos ruidosos (29,7 % WER frente a 43,2 %), con un tamaño reducido de 370 MB en formato int8 ONNX que permite su despliegue en teléfonos.

La versión actual es una release candidate (r5) que, según el autor, es "suficientemente buena para probar, pero aún no probada en teléfonos reales". El modelo se distribuye junto con un modelo complementario de texto a voz (`darioooooo0o/malagasy-tts-mgvoca`, 21 MB, dos voces) para construir aplicaciones de voz completas y offline.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (transformer CTC, base Omnilingual ASR de Meta) |
| Parámetros totales | 325.984.945 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada dependiente de la duración del audio a 16 kHz) |
| Tipos de cuantización | int8 (ONNX); fp32 en safetensors |
| Idiomas soportados | Malgache (mg), Plateau Malagasy (plt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Wav2Vec2 con cabeza CTC (Connectionist Temporal Classification), derivada del modelo Omnilingual ASR CTC 300M v2 de Meta. La entrada es audio mono a 16 kHz en formato float y la salida son log-probabilidades sobre el token en blanco, el espacio y las letras malgaches, con la normalización integrada en el grafo ONNX. El modelo se distribuye con dos decodificadores: un 4-grama KenLM para servidor (`lm/mg4.binary`) y un LM compacto de 63 MB para dispositivos móviles (`lm/mg3xs.mglm`), además de un decodificador on-device incluido en el SDK de Android del repositorio de código.

El entrenamiento se realizó en varias rondas. La base inicial fue Afrivoice Malagasy (Digital Umuganda, CC-BY-4.0) con 153 horas transcritas por humanos y una división speaker-disjoint. La ronda 2 añadió aproximadamente 250 horas de audio Afrivoice sin transcribir, etiquetado por el propio modelo con filtrado por confianza, más el corpus Meta Omnilingual ASR Plateau y 10 lenguas regionales malgaches (CC-BY-4.0, ~126 horas), con aumento de velocidad, ruido y banda telefónica. La release r5 continuó el entrenamiento únicamente con etiquetas del propio modelo (sin etiquetas de terceros), añadiendo reverberación de sala simulada y ruido de fondo de conversación de los hablantes de entrenamiento.

## Capacidades

- Reconocimiento automático del habla en malgache (mg) y plateau malgache (plt) a partir de audio mono de 16 kHz.
- Transcripción de voz limpia con 9,99 % WER (beam search con LM de 4-gramas) y 12,27 % WER en decodificación greedy.
- Reconocimiento robusto en entornos ruidosos: 29,7 % WER en salas reales simuladas con ruido doméstico, frente a 43,2 % de la alternativa Flo976 int8.
- Emparejamiento de comandos de voz en conjunto cerrado (`CommandSet`) con umbral recomendado `accept = 0.29`: 81,7 % de aciertos, 0,50 % de acciones erróneas y 1,00 % de falsos disparos en salas reales.
- Despliegue offline en dispositivos móviles mediante ONNX int8 (370 MB) y decodificador on-device con LM compacto.
- Integración con SDK de Android (`sdk/android` y `sdk/android-sample` en el repositorio de código) para decodificación, emparejamiento de comandos y aplicación de ejemplo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo puramente ASR).
- No soporta visión, audio de entrada más allá de la transcripción ni modo thinking.

## Casos de uso

- **Comandos de voz offline en aplicaciones Android**: el modelo se integra mediante el SDK de Android con decodificador on-device y LM compacto (`mg3xs.mglm`), permitiendo que una app responda a comandos en malgache sin conexión a internet. El tamaño de 370 MB int8 y la latencia de 0,79 s mediana por comando corto en emulador x86 lo hacen viable para dispositivos con 3 GB de RAM.
- **Transcripción de audio en servidores**: con el LM de 4-gramas (`mg4.binary`) y beam search, el modelo transcribe habla limpia con 9,99 % WER, adecuado para pipelines de subtitulado o indexación de contenido en malgache.
- **Atención al cliente por voz en malgache**: combinado con el modelo TTS complementario (`malagasy-tts-mgvoca`), permite construir asistentes de voz que escuchan un comando y responden en voz alta de forma totalmente offline.
- **Sistemas de dictado para entornos ruidosos**: el modelo mantiene 29,7 % WER en salas con reverberación y ruido doméstico, lo que lo hace adecuado para aplicaciones de dictado en oficinas o hogares con ruido de fondo.
- **Investigación en ASR de lenguas de bajos recursos**: el modelo sirve como punto de partida para experimentos con malgache y lenguas regionales, con pesos en safetensors y configuración de `Wav2Vec2ForCTC` compatibles con la librería Transformers.
- **Control por voz de dispositivos domésticos**: el emparejamiento de comandos en conjunto cerrado con 81,7 % de aciertos y 1,00 % de falsos disparos en salas reales permite implementar control de electrodomésticos o sistemas de domótica con vocabulario limitado.
- **Evaluación comparativa de modelos ASR de malgache**: el modelo incluye datos de benchmark reproducibles (693 clips de prueba, 26 hablantes, 284 respuestas de impulso de sala reales) que permiten comparar con alternativas como Flo976 y badrex.

## Benchmarks y rendimiento

Los resultados se midieron con hablantes retenidos (speaker-disjoint) y no presentes en ningún split de entrenamiento.

**Habla limpia, 693 clips de prueba (LM de 4-gramas en servidor `mg4.binary`):**

| Decodificación | CER | WER |
|---|---|---|
| Greedy | 2,83 % | 12,27 % |
| + LM de 4-gramas (alpha 0,7, beta 2,0) | 2,45 % | 9,98 % |

**Comparación con modelos públicos, 564 clips limpios / 26 hablantes (WER con LM):**

| Modelo | WER |
|---|---|
| Este modelo | 9,99 % |
| Flo976/w2v-bert-malagasy (fp32, 2,4 GB) | 9,91 % |
| badrex/w2v-bert-2.0-malagasy-asr | 10,00 % |

Las diferencias con los intervalos de confianza del 95 % agrupados por hablante contienen cero ([-0,66, +0,45] y [-0,61, +0,60]), por lo que el rendimiento se considera equivalente en habla limpia.

**Salas reales (crops de 2-6 palabras, 22 hablantes retenidos, 284 respuestas de impulso de sala reales, 91 salas, ruido de OpenSLR 28):**

| Modelo | WER con LM |
|---|---|
| Este modelo | 29,7 % |
| Flo976 int8 ONNX (612 MB) | 43,2 % |

La mejora es de 13,5 puntos (IC 95 % [+8,1, +18,3]).

**Comandos de voz (emparejamiento en conjunto cerrado, `accept = 0,29`, 300 clips estilo teléfono, 6 conjuntos de comandos × 50):**

| Audio | Aciertos | Acción errónea | Falso disparo |
|---|---|---|---|
| 8 condiciones de ruido sintético | 84,1 % | 0,21 % | 1,12 % |
| Salas reales (4 condiciones) | 81,7 % | 0,50 % | 1,00 % |
| Salas reales, release anterior @0,35 | 69,1 % | 0,75 % | 1,50 % |

**Comprobación en dispositivo (emulador Android, perfil de 3 GB de RAM):** el decodificador on-device del SDK produce la misma transcripción que la referencia en Python en 38 de 40 clips, con latencia mediana de 0,79 s por comando corto en x86 emulado (no en un teléfono ARM real).

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo int8 ONNX ocupa 370 MB, por lo que la inferencia requiere aproximadamente 0,5-1 GB de RAM/VRAM en función del backend y del tamaño del audio de entrada. El modelo fp32 en safetensors ocupa 2,7 GB en el repositorio y requiere alrededor de 1,5-2 GB de VRAM para inferencia.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior con 6-8 GB de VRAM puede ejecutar el modelo fp32 sin problemas. Para servidores, una A100 o H100 no es necesaria pero permite mayor throughput en procesamiento por lotes.
- **Cabe en GPU consumer**: sí, en cualquier GPU con al menos 2 GB de VRAM para int8 y 4 GB para fp32. También cabe en dispositivos móviles Android con 3 GB de RAM (verificado en emulador).
- **Opciones de despliegue**: ONNX Runtime (recomendado para móvil y servidor), Transformers con `Wav2Vec2ForCTC` (safetensors), SDK de Android del repositorio de código, y decodificadores KenLM (`mg4.binary` para servidor, `mg3xs.mglm` para móvil).
- **Latencia y throughput**: 0,79 s mediana por comando corto en emulador Android x86 con 3 GB de RAM. No se han publicado datos de throughput en GPU ni en teléfonos ARM reales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER habla limpia | WER salas ruidosas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (malagasy-stt-300m) | 325.984.945 | No disponible | 9,99 % | 29,7 % | Apache-2.0 | Hugging Face, ONNX int8 370 MB |
| Flo976/w2v-bert-malagasy | No disponible | No disponible | 9,91 % | 43,2 % (int8) | No disponible en la información | Hugging Face, fp32 2,4 GB / int8 612 MB |
| badrex/w2v-bert-2.0-malagasy-asr | No disponible | No disponible | 10,00 % | No disponible | No disponible en la información | Hugging Face |

El modelo base Omnilingual ASR CTC 300M v2 de Meta (Apache-2.0) es el punto de partida, pero no se dispone de sus resultados específicos en malgache en la información proporcionada.

## Limitaciones y advertencias

- **No probado en teléfonos reales**: el autor indica explícitamente que la release r5 no ha sido validada en dispositivos ARM reales; la latencia de 0,79 s se midió en un emulador x86. El audio de sala y ruido es real pero se mezcló digitalmente, no se regrabó a través de un teléfono.
- **Umbral de comandos interino**: el valor `accept = 0,29` se eligió tras una comprobación held-out que no certificó 0,30 (una mitad tuvo 1,50 % de falsos disparos frente al límite de 1,38 %, 2 eventos por encima, todos de un mismo grupo de comandos). El autor recomienda reajustar el umbral con los comandos propios del usuario.
- **Riesgo de alucinación**: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o con acentos no representados en el entrenamiento. El WER en salas ruidosas es del 29,7 %, lo que implica que aproximadamente 3 de cada 10 palabras pueden ser erróneas en esas condiciones.
- **Sesgos de dominio**: el entrenamiento se basa en Afrivoice Malagasy y el corpus Omnilingual ASR, por lo que el rendimiento puede degradarse con hablantes de variedades regionales no cubiertas o con vocabulario técnico especializado.
- **Limitaciones de idioma**: el modelo solo soporta malgache (mg) y plateau malgache (plt); no es multilingüe y no debe usarse para otros idiomas.
- **Licencia Apache-2.0**: permite uso comercial sin restricciones adicionales, pero el modelo base de Meta también es Apache-2.0, por lo que no hay conflicto de licencias. No obstante, el autor no ofrece garantías sobre el rendimiento en producción.
- **Dependencia del LM**: los resultados de WER con LM requieren los archivos KenLM incluidos (`mg4.binary` para servidor, `mg3xs.mglm` para móvil); sin ellos, el WER en habla limpia sube del 9,98 % al 12,27 %.
- **Caveat de producción**: al ser una release candidate, el autor recomienda probar el modelo con datos propios antes de desplegarlo en producción y no asumir que los umbrales de comandos funcionarán igual en todos los dispositivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/malagasy-stt-300m
- Modelo TTS complementario: https://huggingface.co/darioooooo0o/malagasy-tts-mgvoca
- Modelo base convertido: https://huggingface.co/aadel4/omniASR-CTC-300M-v2
- Repositorio de Meta Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Modelo Flo976/w2v-bert-malagasy: https://huggingface.co/Flo976/w2v-bert-malagasy
- Modelo badrex/w2v-bert-2.0-malagasy-asr: https://huggingface.co/badrex/w2v-bert-2.0-malagasy-asr
- Corpus Afrivoice Malagasy (Digital Umuganda): https://huggingface.co/datasets/DigitalUmuganda/Afrivoice-Malagasy
- Corpus OpenSLR 28 (ruido de sala): https://www.openslr.org/28/
