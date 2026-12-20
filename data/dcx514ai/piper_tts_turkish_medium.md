# dcx514ai/piper_tts_turkish_medium

## Resumen

Piper TTS Türkçe Medium es un modelo de síntesis de voz (text-to-speech) en turco basado en la arquitectura VITS, empaquetado en formato ONNX para su uso con la biblioteca Piper. Lo desarrolla el usuario dcx514ai y se distribuye como un checkpoint intermedio (epoch 157) de un entrenamiento que sigue en curso, con dos voces diferenciadas: Can (voz masculina) y Ezgi (voz femenina).

El modelo resuelve la generación de audio inteligible en turco de forma completamente offline, con un tamaño reducido (77 MB en fp32 y 22,8 MB en int8) que permite ejecutarlo en CPU sin GPU dedicada. Su relevancia radica en que Piper es un estándar de facto para TTS local en asistentes y aplicaciones embebidas, y este checkpoint cubre un idioma con menos oferta de modelos abiertos de calidad.

La ficha refleja el estado real del repositorio: es un checkpoint de desarrollo con licencia sin determinar y métricas de validación que muestran saturación del entrenamiento entre los epochs 127 y 165.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (clase medium de Piper) |
| Parametros totales | ~19,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo) |
| Tipos de cuantizacion | fp32 (ONNX) e int8 (ONNX) |
| Idiomas soportados | turco (tr) |
| Licencia | other (sin determinar; el autor indica que el repo se mantiene privado hasta aclarar los derechos del dataset) |
| Formato de pesos | ONNX (`model.onnx`, `model.q8.onnx`) + configuración JSON |

Datos adicionales: frecuencia de muestreo de 22050 Hz, 2 altavoces (`num_speakers: 2`), fonemización mediante espeak-ng con código `tr`, tamaño del repo 0,1 GB.

## Arquitectura y entrenamiento

El modelo emplea VITS, una arquitectura de síntesis neuronal end-to-end que combina un codificador de texto, un prior variacional y un vocoder neuronal en un único flujo de generación. La variante corresponde a la clase "medium" de Piper, con aproximadamente 19 millones de parámetros. El punto de partida del entrenamiento fue `rhasspy/piper-checkpoints`, concretamente el checkpoint en_US lessac medium, del que solo se reutilizaron los pesos del vocoder.

El conjunto de entrenamiento consta de 8.099 clips que suman aproximadamente 23,6 horas de audio en turco, repartidos entre dos voces. Las métricas de validación registradas entre los epochs 127 y 165 muestran que el entrenamiento ha llegado a una meseta: `val_mel` oscila entre 0,4107 (mejor, epoch 157) y 0,4209; `val_mos` alcanza su máximo en 3,0426 (epoch 152) y fluctúa entre 2,78 y 3,04; `val_loss` se mantiene plano en torno a 32-33. El autor concluye que más epochs no mejorarían sustancialmente la calidad con estos datos y esta arquitectura. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo TTS.

## Capacidades

- Síntesis de voz en turco a 22050 Hz con dos voces seleccionables por índice (`-s 0` para Can, `-s 1` para Ezgi).
- Fonemización automática del texto turco mediante espeak-ng (`tr`).
- Ejecución completamente offline, sin dependencias de servicios en la nube.
- Inferencia en CPU y GPU mediante ONNX Runtime.
- Cuantización int8 disponible para reducir el tamaño a 22,8 MB.
- No dispone de tool calling, razonamiento, visión ni capacidades multimodales: es exclusivamente un modelo TTS.
- No soporta otros idiomas distintos del turco.

## Casos de uso

- Asistentes de voz locales en turco: el modelo puede integrarse en aplicaciones de escritorio o móvil que necesiten leer respuestas en voz alta sin conexión, aprovechando su tamaño reducido (22,8 MB en int8) y su capacidad de correr en CPU.
- Lectura de notificaciones y accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en aplicaciones turcófonas, con dos voces para distinguir contextos o preferencias del usuario.
- Sistemas de megafonía y avisos automáticos: generación de mensajes pregrabados dinámicamente en transporte, comercio o industria, donde la latencia de un modelo VITS es baja y no requiere GPU.
- Integración en pipelines de e-learning: narración automática de contenidos educativos en turco, con la posibilidad de alternar entre Can y Ezgi para mantener la atención.
- Prototipado de interfaces conversacionales: evaluación de flujos de diálogo en turco antes de contratar voces comerciales, usando el modelo como banco de pruebas gratuito y local.
- Generación de audio para contenidos multimedia: locuciones de prueba para vídeos, pódcast o demos de producto en turco, con la advertencia de que la licencia aún no está definida para uso comercial.

## Benchmarks y rendimiento

Evaluación WER/CER sobre 40 frases de test en turco, con transcripción mediante Whisper large-v3 (idioma `tr`) y normalización a minúsculas sin puntuación:

| Modelo | Voz | WER | CER |
|---|---|---|---|
| fp32 (`model.onnx`) | Can | 5,74% | 1,24% |
| fp32 (`model.onnx`) | Ezgi | 3,63% | 0,66% |
| int8 (`model.q8.onnx`) | Can | 4,83% | 0,99% |
| int8 (`model.q8.onnx`) | Ezgi | 5,74% | 1,32% |

Métricas de validación del entrenamiento (epoch 157, versión publicada):

| Metrica | Valor |
|---|---|
| val_mel | 0,4107 |
| val_mos | 3,0407 |
| val_loss | ~32,23 (mejor registrado) |

Frecuencia fundamental medida (mediana F0, fp32): Can ≈ 103 Hz, Ezgi ≈ 163 Hz. El autor advierte que con 40 frases las diferencias de pocos puntos no son estadísticamente concluyentes y que el WER incluye errores propios del ASR, por lo que los valores sirven para comparar modelos entre sí, no como medida absoluta de calidad.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo fp32 ocupa 77 MB y el int8 22,8 MB en memoria, por lo que cabe en cualquier equipo.
- GPU recomendadas: no disponibles en la información; el modelo está pensado para CPU y puede ejecutarse en GPU mediante ONNX Runtime.
- Cabe en cualquier GPU consumer, e incluso en CPU de gama baja, dado su tamaño de ~19 M de parámetros.
- Opciones de despliegue: Piper (biblioteca nativa), ONNX Runtime; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: la model card incluye una tabla de RTF (5 segundos de audio, mediana de 10 ejecuciones) que aparece truncada en la información disponible; no se pueden citar valores concretos. El autor señala que el int8 es más lento que el fp32 en CPU y GPU pese a ser más pequeño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Piper TTS Türkçe Medium (este) | ~19,0 M | no aplica (TTS) | WER 3,63-5,74% (40 frases) | other (sin determinar) | Hugging Face, checkpoint intermedio |
| Piper en_US lessac medium (origen del vocoder) | ~19 M (clase medium) | no aplica | no disponible | MIT (proyecto Piper) | rhasspy/piper-checkpoints |
| Otros modelos Piper en turco | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas turcas comparables en la información proporcionada, por lo que la comparativa se limita al checkpoint base del que deriva el vocoder.

## Limitaciones y advertencias

- Es un checkpoint intermedio (epoch 157) de un entrenamiento en curso; la calidad puede cambiar en versiones posteriores y no debe tratarse como una versión estable.
- La licencia no está determinada: el autor indica que el repositorio se mantiene privado hasta aclarar los derechos de uso del dataset. No se recomienda su uso comercial hasta que se publique una licencia definitiva.
- Las métricas de validación muestran saturación (val_mel y val_loss planos entre los epochs 127 y 165), lo que sugiere que el modelo ha alcanzado su techo con los datos actuales.
- El conjunto de evaluación es muy pequeño (40 frases), por lo que las diferencias de WER/CER entre fp32 e int8 no son concluyentes.
- El WER medido incluye errores del ASR (Whisper large-v3), no solo del TTS.
- Solo soporta turco; no hay capacidades multilingües.
- La cuantización int8, aunque reduce el tamaño, resulta más lenta que fp32 según la tabla de RTF del autor.
- Al ser un modelo TTS, no ofrece razonamiento, tool calling ni generación de texto; no debe evaluarse con benchmarks de LLM.
- Riesgo de artefactos de pronunciación en palabras poco frecuentes o extranjeras, dado que la fonemización depende de espeak-ng.

## Enlaces

- Hugging Face: https://huggingface.co/dcx514ai/piper_tts_turkish_medium
- Checkpoint base del vocoder: `rhasspy/piper-checkpoints` (repo de Piper; enlace directo no disponible en la información proporcionada)
- Muestras de audio: https://huggingface.co/dcx514ai/piper_tts_turkish_medium/resolve/main/samples/speaker0_0.wav (y speaker0_1 a speaker0_4, speaker1_0 a speaker1_4)
- Proyecto Piper: no disponible en la información proporcionada
- Paper de VITS: no disponible en la información proporcionada
