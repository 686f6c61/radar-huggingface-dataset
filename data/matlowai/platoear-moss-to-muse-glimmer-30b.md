# MATLOWAI/platoear-moss-to-muse-glimmer-30b

## Resumen

PlatoEar v7.1 es un adaptador de audio de 109 MB (54,4 millones de parámetros) desarrollado por MATLOWAI que dota de capacidad auditiva a Muse Glimmer 1.5 30B, un modelo multimodal de texto e imagen que carece de entrada de audio. El adaptador inyecta representaciones de audio directamente como vectores en el espacio de entrada de Glimmer, sin pasar por un paso intermedio de transcripción voz-a-texto (speech-to-text), y sin modificar los pesos del modelo base. Forma parte del Proyecto Chimera dentro del repositorio KVDeck del autor.

El sistema escucha a través de dos modelos congelados: el codificador de audio de 0,6B de MOSS-Audio para voz y AST (Audio Spectrogram Transformer) para sonidos no vocales. El resultado es un pipeline de extremo a extremo que recibe un WAV y devuelve una respuesta hablada, combinando la percepción de PlatoEar, la generación de texto de Muse Glimmer y la síntesis de voz de MOSS-TTS-Realtime.

Se trata de una versión alpha explícitamente descrita por el autor como "un cuaderno de laboratorio más que un lanzamiento": un único entrenamiento, pruebas pequeñas y código extraído directamente de su carpeta de investigación. Es relevante como demostración de la técnica de inyección directa de características de audio en modelos de lenguaje multimodal sin reentrenar el backbone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador puente dual-encoder (MOSS-Audio 0.6B + AST) que proyecta características de audio al espacio de entrada de Muse Glimmer 1.5 30B (NVFP4) |
| Parametros totales | 54,4 millones (109 MB) para el adaptador; el modelo base Muse Glimmer 1.5 30B se carga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base permite hasta 262.144 tokens nuevos en las pruebas |
| Tipos de cuantizacion | NVFP4 para el modelo base Muse Glimmer; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles (el modelo base es multilingue; el adaptador de audio no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`platoear_v71_step800.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

PlatoEar v7.1 es un adaptador puente que combina dos codificadores de audio congelados. Por un lado, extrae características del codificador de audio de 0,6B de MOSS-Audio, tomando las capas 8, 16, 24 y 31 a 12,5 frames por segundo (tensor `[1, frames, 4, 1280]`). Por otro, extrae características prosódicas (tono y energía, `[1, frames, 8, 4]`) mediante DSP propio (`extract_8x10ms_prosody_dsp`) y características temporales de AST promediadas en cuatro cuartos del clip (`[1, 4, 768]`). El adaptador proyecta todo ello a vectores de dimensión 6656 (`[tokens, 6656]`) que se insertan directamente en la entrada de Muse Glimmer, sin transcripción intermedia.

El adaptador se entrenó en una única ejecución. El checkpoint publicado corresponde al paso 800 de 800, elegido manualmente, ya que la selección automática del script (paso 200) producía pesos que podían repetir una frase indefinidamente. Los datos de sonido provienen de aproximadamente 2.500 clips de 137 tipos distintos, con créditos de Freesound bajo CC BY (archivo `ATTRIBUTION_FSD50K.csv`). Con la entrada de audio desactivada, la salida de texto del modelo base permanece sin cambios (KL 0.0).

## Capacidades

- Percepción de audio directa: convierte sonidos y voz en vectores que el modelo base interpreta, sin transcripción intermedia.
- Identificación de sonidos e instrumentos (75% de acierto en 20 clips en la versión v7.1).
- Reconocimiento de voz en condiciones variadas: errores de palabra del 6,0% en hablantes no vistos, 8,1% en frases no vistas y 10,5% con ruido de fondo (ventilador y pitidos).
- Detección de silencio: permanece callado ante ruido y televisión lejana en el 100% de los casos de prueba.
- Conversación multi-turno: 92,5% de acierto en secuencias de tres turnos (habla, calla ante ruido, vuelve a hablar).
- Generación de respuestas habladas: pipeline completo con MOSS-TTS-Realtime que produce un WAV de 24 kHz.
- Preguntas personalizadas sobre el audio mediante la opción `--ask`.
- Clonación de voz mediante la opción `--voice` (limitada a voces que el usuario tenga derecho a usar).
- Tool calling, agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.

## Casos de uso

- Asistente conversacional por voz de extremo a extremo: el pipeline `talk.py` recibe un WAV de voz y devuelve una respuesta hablada, integrando percepción (PlatoEar), razonamiento (Muse Glimmer) y síntesis (MOSS-TTS-Realtime). Adecuado para prototipos de asistentes que escuchan directamente sin transcripción intermedia.
- Detección de actividad vocal y filtrado de ruido: el modelo permanece en silencio ante ruido de fondo y televisión lejana (100% en las pruebas), lo que permite usarlo como puerta de activación en sistemas de captura continua de audio.
- Clasificación de sonidos ambientales: identifica sonidos e instrumentos con un 75% de acierto sobre 137 tipos de sonido, útil para etiquetado automático de archivos de audio o monitorización de entornos.
- Reconocimiento de voz en entornos ruidosos: con un 10,5% de errores de palabra con ventilador y pitidos de fondo, puede emplearse en transcripción asistida en escenarios con ruido moderado.
- Investigación en adaptadores multimodales: sirve como referencia para estudiar la inyección directa de características de audio en modelos de lenguaje sin reentrenar el backbone (KL 0.0 con audio desactivado).
- Demostraciones interactivas de IA multimodal: el script `talk.py` con opciones `--ask` y `--voice` permite construir demos de preguntas sobre audio y clonación de voz controlada.
- Evaluación de pipelines de audio con modelos de lenguaje: útil para estudiar el comportamiento de modelos base ante entradas de audio vectorizadas frente a transcripciones tradicionales.

## Benchmarks y rendimiento

Resultados publicados por el autor (una ejecución, decodificación greedy, hasta 262.144 tokens nuevos):

| Prueba | Clips | v7 | v7.1 |
|---|---|---|---|
| Nombra un sonido o instrumento | 20 | 15% | 75% |
| Lo mismo, sin la parte AST | 20 | 10% | 5% |
| Errores de palabra, hablantes no vistos | 32 | 6,9% | 6,0% |
| Errores de palabra, frases no vistas | 32 | 8,1% | 8,1% |
| Errores de palabra con ventilador y pitidos | 20 | 12,7% | 10,5% |
| Errores de palabra con segunda voz de TV | 20 | 10,3% | 12,9% |
| Permanece callado ante ruido y TV lejana | 40 | 85% | 100% |
| Se calla erróneamente cuando le hablan | 60 | 3,3% | 4,2% |
| Da alguna respuesta a la voz (no mide si es correcta) | 20 | 97,5% | 90% |
| Tres turnos: habla, calla ante ruido, vuelve a hablar | 40 | 90% | 92,5% |

Advertencias del propio autor sobre estas cifras: las pruebas son pequeñas (en 20 clips, un clip equivale a 5 puntos); la fila "da alguna respuesta" no mide corrección (solo comprueba que la respuesta no sea silencio, eco o negativa y comparta una palabra de tres o más letras con una respuesta de referencia); el evaluador de sonidos comete errores en ambos sentidos; y el modelo empeoró en responder preguntas y en escuchar sobre una segunda voz.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB de GPU libre para el pipeline completo (pico medido de 19 GiB).
- GPU recomendadas: tarjeta NVIDIA Blackwell (el código `native_muse_glimmer_nvfp4.py` solo se probó en tarjetas Blackwell).
- Memoria de sistema: unos 15 GB de RAM libre.
- Descargas necesarias: unos 34 GB (incluye el modelo base Muse Glimmer 1.5 30B NVFP4 y los modelos auxiliares).
- Requisitos de software: Linux, compilador de C (`gcc`), Python 3.12 vía `uv`.
- Cabe en GPU de consumo: no disponible (requiere arquitectura Blackwell y ~20 GB de VRAM).
- Opciones de despliegue: script propio `talk.py` con `PlatoEarV7DualEncoderBridge.from_safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: una ejecución completa tardó entre 45 y 60 segundos con los modelos ya en disco, la mayor parte por carga de modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoEar v7.1 + Muse Glimmer 1.5 30B | 54,4M (adaptador) + 30B (base) | hasta 262.144 tokens nuevos en pruebas | 75% identificación de sonidos; 6,0% WER hablantes no vistos | Apache 2.0 | Hugging Face (alpha) |
| PlatoEar v7.1 para Qwen4 35B | 54,4M (adaptador) + 35B (base) | no disponible | no disponible | no disponible | Hugging Face (`MATLOWAI/platoear-moss-to-qwen4-35b`) |
| MOSS-Audio-8B-Instruct | 8B (modelo completo) | no disponible | no disponible | no disponible | Hugging Face (`OpenMOSS-Team/MOSS-Audio-8B-Instruct`) |

No se dispone de datos comparativos de benchmarks frente a otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Versión alpha: el autor la describe como un cuaderno de laboratorio, con un único entrenamiento y pruebas pequeñas; no es apta para producción sin validación propia.
- Las pruebas son reducidas: en conjuntos de 20 clips, un solo acierto o fallo mueve la métrica 5 puntos.
- La métrica "da alguna respuesta" no mide corrección: de 20 respuestas directas revisadas, 5 clips no eran preguntas, 6 obtuvieron respuesta adecuada y 1 parcialmente correcta.
- El evaluador de sonidos comete errores en ambos sentidos (por ejemplo, cuenta "una persona hablando sin música" como acierto de *drum*).
- Regresión respecto a v7: empeoró al responder preguntas (90% frente a 97,5%) y al escuchar sobre una segunda voz (12,9% frente a 10,3% de errores de palabra).
- Checkpoint elegido manualmente (paso 800 de 800): la selección automática (paso 200) producía pesos que repetían una frase indefinidamente.
- Cobertura de sonidos limitada: unos 2.500 clips de 137 tipos; se espera que falle ante sonidos poco comunes.
- Algunas respuestas no contestan a la pregunta (el autor cita un ejemplo concreto de fallo).
- Restricciones de hardware: requiere NVIDIA Blackwell y ~20 GB de VRAM; no se ha probado en otras arquitecturas.
- Licencia Apache 2.0 en el adaptador; deben verificarse las licencias de los modelos base y auxiliares (Muse Glimmer 1.5 30B, MOSS-Audio, AST, MOSS-TTS-Realtime) antes de uso comercial.
- Riesgo de alucinación en respuestas generadas: el pipeline solo comprueba que la respuesta no sea silencio, eco o negativa, no su corrección factual.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/platoear-moss-to-muse-glimmer-30b
- Versión para Qwen4: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Repositorio KVDeck (Proyecto Chimera): https://github.com/matlowai/KVDeck
- Modelo base Muse Glimmer 1.5 30B NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base MOSS-Audio-8B-Instruct: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- AST (MIT/ast-finetuned-audioset-10-10-0.4593): https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- MOSS-TTS-Realtime: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Realtime
