# danieltyukov/piper-nl-cml496

## Resumen

`danieltyukov/piper-nl-cml496` es una voz de síntesis de voz (text-to-speech) en neerlandés para el motor Piper, desarrollada por el usuario danieltyukov y publicada en diciembre de 2026. Se trata de un modelo VITS exportado a ONNX, entrenado exclusivamente con grabaciones de la hablante 496 del subconjunto neerlandés de CML-TTS, una locutora femenina de LibriVox, y pensado para el Dutch Speech Challenge 2027.

El modelo resuelve el problema de disponer de una voz neerlandesa natural y ligera ejecutable en CPU con Piper estándar, sin cambios ni en la arquitectura ni en el código de inferencia. El componente distribuido pesa 64 MB en ONNX y sintetiza audio a 22.050 Hz mono 16 bits. La relevancia principal reside en su proceso de curación de datos: restauración neuronal del audio con Sidon, reconstrucción del texto con Whisper y un segundo reconocedor sin modelo de lenguaje, conversión ortográfica del neerlandés anterior a 1947 y selección por naturalidad estimada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, generativa adversarial con flujo normalizador y decoder neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de síntesis; entrada por frase) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, 64 MB) |
| Idiomas soportados | nl (neerlandés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (inferencia) y checkpoint .ckpt (entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo `medium` de Piper (VITS), sin modificaciones respecto a la receta oficial de fine-tuning. El entrenamiento se reanudó desde el checkpoint público neerlandés `nl_NL-pim-medium` (`epoch=5120-step=100504.ckpt`, revisión `37d1bea250` de `rhasspy/piper-checkpoints`), con tamaño de lote 32, durante 4.433 épocas (160.000 pasos, 22,6 horas) en una única NVIDIA A100. El ajuste de inferencia que diferencia la voz release es el `noise_scale` almacenado en el `.onnx.json`, fijado en 0,4 frente al 0,667 por defecto de Piper.

Los datos provienen solo de la hablante 496 del split de entrenamiento de CML-TTS neerlandés: 3.589 enunciados (unas 9,4 horas), mayoritariamente de *Camera Obscura* (1839) de Hildebrand. El pipeline de preparación consta de cinco pasos: restauración de ruido con Sidon v0.1 (el suelo de ruido pasa de 27 dB a 47 dB por debajo de la voz), reparación del texto alineando la transcripción de Whisper con el texto del libro y validando con un segundo reconocedor sin LM (de 9,4 horas quedan 6,8 horas con texto fiel), normalización ortográfica del neerlandés previo a 1947 mediante reglas (por ejemplo, «menschen» a «mensen»), selección descartando clips con UTMOS predicho inferior a 2,8 y conservando las mejores 3,0 horas (1.151 clips), y relleno de 0,3 s de silencio en ambos extremos para evitar que se trague la primera palabra. Los clips restaurados y sus textos se publican como dataset.

## Capacidades

- Síntesis de voz neerlandesa (nl) mono a 22.050 Hz, 16 bits, con la voz de una locutora femenina de prosa del siglo XIX.
- Inferencia en CPU con Piper estándar (`piper-tts==1.8.0`), sin opciones adicionales: el `noise_scale` ajustado se lee de la configuración.
- Síntesis por lotes mediante `synthesize.py`, que convierte un texto con una frase por línea en un WAV por línea, un manifiesto y un ZIP.
- Fonemización mediante espeak-ng, con las ventajas y errores que ello implica.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Narración de audiolibros en neerlandés: el modelo fue ajustado sobre prosa literaria y reproduce el estilo pausado de una lectora, por lo que es adecuado para convertir capítulos a WAV por lotes con `synthesize.py`.
- Accesibilidad web en neerlandés: integración en un servicio de Piper en CPU para leer artículos o avisos, con un coste de cómputo reducido y sin GPU.
- Asistentes de voz locales en dispositivos embebidos: el ONNX de 64 MB cabe en Raspberry Pi o mini-PCs donde no hay acelerador gráfico.
- Locución para prototipos y demos de aplicaciones neerlandófonas: obtener un WAV de calidad verificable (NISQA 4,28) sin contratar un servicio TTS externo, respetando la licencia CC BY 4.0 con atribución.
- Evaluación comparativa en el Dutch Speech Challenge 2027: la voz está formulada para ese reto, con métricas publicadas y un conjunto de 40 frases modernas en `dev-audio.zip`.
- Investigación sobre curación de datos TTS: el dataset restaurado y la descripción del pipeline permiten reproducir el efecto de restauración, reparación de texto y selección por UTMOS frente a la receta sin modificar.
- Avisos y mensajes cortos pregenerados (tiendas, transporte, IVR básico): la síntesis frase a frase es suficiente y se puede precomputar.

## Benchmarks y rendimiento

| | Word error rate | Phoneme error | UTMOS | NISQA |
|---|---|---|---|---|
| **Her sentences** | | | | |
| Her recordings, restored | 0.066 | 0.067 | 3.28 | 4.62 |
| Unmodified recipe on her original clips | 0.106 | 0.090 | 3.10 | 3.61 |
| This voice, Piper's default settings | 0.096 | 0.062 | 3.54 | 4.20 |
| This voice as released | 0.092 | 0.059 | 3.59 | 4.19 |
| **Other books** | | | | |
| Unmodified recipe on her original clips | 0.105 | 0.082 | 3.04 | 3.62 |
| This voice, Piper's default settings | 0.101 | 0.056 | 3.44 | 4.30 |
| This voice as released | 0.093 | 0.052 | 3.53 | 4.28 |

Las métricas se calculan sobre 100 frases reservadas de la propia locutora y 200 frases de libros de otros lectores del split de test de CML-TTS. El WER procede de Whisper large-v3-turbo y el error fonético de un reconocedor wav2vec 2.0 neerlandés sin LM; más bajo es mejor. UTMOS y NISQA predicen naturalidad y calidad de audio en una escala de 1 a 5.

## Requisitos de hardware

- Inferencia en CPU con Piper estándar: el ONNX de 64 MB se ejecuta sin GPU, según indica la model card.
- VRAM estimada: no disponible; no requiere GPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en una NVIDIA A100 durante 22,6 horas para 160.000 pasos.
- Cabe en cualquier GPU de consumo o en hardware embebido por el tamaño del ONNX, aunque el uso previsto es CPU.
- Opciones de despliegue: Piper (`piper-tts==1.8.0`), con `INFERENCE.md` y `requirements-inference.txt` de versiones fijadas; también es compatible con el ecosistema ONNX runtime.
- Latencia y throughput: no disponible; solo se indica que la voz dura un 13 % menos que la locutora original por frase.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piper-nl-cml496 (esta voz) | ONNX de 64 MB, repo de 0,9 GB | nl | VITS (Piper medium) | CC BY 4.0 | Hugging Face |
| nl_NL-pim-medium | no disponible | nl | VITS (Piper medium) | no disponible | rhasspy/piper-checkpoints |
| Otras voces neerlandesas de Piper | no disponible | nl | VITS (Piper) | variable | repositorio de Piper |
| Modelos TTS neerlandeses grandes | no disponible | nl | no disponible | no disponible | no disponible |

La comparación directa con `nl_NL-pim-medium` solo es posible en el punto de partida del ajuste, ya que de él no se publican métricas en la información disponible. Frente a la receta sin modificar descrita en la model card, la voz publicada mejora el WER de 0,105 a 0,093 y el error fonético de 0,082 a 0,052 en libros de otros lectores, y eleva UTMOS de 3,04 a 3,53 y NISQA de 3,62 a 4,28.

## Limitaciones y advertencias

- La voz procede de una lectora de prosa del siglo XIX, lenta y con muchas pausas; el modelo dura un 13 % menos por frase, hace unas pocas pausas menos y mueve el tono aproximadamente un 60 % respecto a la original.
- Entrenada con solo 3,0 horas de habla: nombres propios y palabras poco frecuentes en el neerlandés de esa época pueden pronunciarse mal.
- La fonemización depende de espeak-ng, por lo que sus errores se trasladan a la salida.
- El audio de entrenamiento fue restaurado con un modelo neuronal (Sidon), por lo que pueden ser audibles trazas de ese procesamiento.
- Sin soporte de contexto largo ni de entrada de audio; la síntesis es frase a frase.
- Licencia CC BY 4.0: el uso comercial está permitido con atribución; no se aplica cláusula de no comercial.
- Repositorio sin descargas ni likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/danieltyukov/piper-nl-cml496
- Dataset restaurado: https://huggingface.co/datasets/danieltyukov/cml-tts-nl-496-restored
- Muestras: https://danieltyukov.github.io/tud-dutch-speech-challenge/
- Piper (motor): https://github.com/OHF-Voice/piper1-gpl
- Checkpoints de Piper: https://github.com/rhasspy/piper-checkpoints
- Sidon (restauración de voz): https://github.com/sarulab-speech/Sidon
- Paper referenciado en tags: https://arxiv.org/abs/2509.17052
