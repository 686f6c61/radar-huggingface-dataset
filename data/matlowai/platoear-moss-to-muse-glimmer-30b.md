# MATLOWAI/platoear-moss-to-muse-glimmer-30b

## Resumen
PlatoEar v7.1 es un complemento de audio de 109 MB (54,4 M de parámetros) publicado por MATLOWAI que permite a Muse-Glimmer-1.5-30B-NVFP4 procesar audio directamente. El modelo base es meta-models/Muse-Glimmer-1.5-30B-NVFP4, un modelo multimodal de NVIDIA (NVFP4, cuantización de 4 bits para GPUs Blackwell) que ve y lee texto pero no procesa sonido; PlatoEar añade esa capacidad tratando el audio como vectores, sin paso intermedio de speech-to-text y sin modificar los pesos de Glimmer.

El proyecto es un modelo "chimera" o adaptador de dos cabezas congeladas que escucha a través de dos modelos congelados: el encoder de audio de 0,6B de MOSS-Audio-8B-Instruct para voz y AST (AudioSet) para sonidos generales. Es una versión **alpha**, descrita por su autor como "un cuaderno de laboratorio más que una release": un solo entrenamiento, pruebas pequeñas y código extraído directamente de su carpeta de investigación. Forma parte del Proyecto Chimera dentro del repositorio KVDeck.

El modelo es relevante para la comunidad porque demuestra una vía ligera (54,4 M de parámetros añadidos, cero cambios en el modelo base) para inyectar entrada de audio vectorial en modelos de lenguaje multimodal ya existentes, en lugar de entrenar un modelo de audio desde cero. Esto habilitaría conversación de voz con herramientas open source y licencia Apache-2.0 sobre GPUs Blackwell con unos 20 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de audio de doble encoder (bridge) sobre Muse-Glimmer-1.5-30B-NVFP4; encoders congelados MOSS-Audio 0,6B y AST |
| Parametros totales | 54,4 M (modelo adaptador, 109 MB en disco); modelo base de 30 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (token maps de 6656 dimensiones; pruebas de 3 turnos de conversación) |
| Tipos de cuantizacion | NVFP4 para el modelo base; safetensors para el adaptador |
| Idiomas soportados | no disponibles (el audio de ejemplo es en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`platoear_v71_step800.safetensors`, SHA-256 `5307cb7689d7ee045f79c5753ad0a02f87277a533bbaa293132c5ce242ac8500`) |

## Arquitectura y entrenamiento
PlatoEar v7.1 es un bridge de dos encoders (DualEncoderBridge) que convierte audio en vectores de 6656 dimensiones ([tokens, 6656]) para inyectarlos en la entrada de Muse-Glimmer. Escucha a través de dos modelos congelados: el encoder de audio de 0,6B de MOSS-Audio (capas 8, 16, 24 y 31 a 12,5 frames por segundo) para voz, y AST (MIT/ast-finetuned-audioset-10-10-0.4593) con features temporales promediadas sobre cuatro cuartos del clip para sonidos generales. Además utiliza características de prosodia (pitch y energía, 4 valores por frame sobre bloques de 10 ms). El modelo base Muse-Glimmer-1.5-30B-NVFP4 y el encoder de audio MOSS permanecen sin cambios; con la entrada de audio desactivada, la salida de texto es idéntica (KL 0.0).

El entrenamiento consistió en una única ejecución (step 800 de 800, seleccionado manualmente; el script automático habría elegido el step 200). Los datos de sonido provienen de unos 2.500 clips de 137 clases, con créditos CC BY de Freesound en `ATTRIBUTION_FSD50K.csv`. No se proporcionan datos sobre el número de tokens, composición completa del dataset, ni si hubo RLHF/DPO. La decodificación es greedy, con hasta 262.144 tokens nuevos permitidos. El código de ejecución de Glimmer (`native_muse_glimmer_nvfp4.py`) solo se probó en tarjetas NVIDIA Blackwell.

## Capacidades
- Reconocimiento y nombrado de sonidos e instrumentos (75% de acierto en 20 clips en la versión v7.1).
- Transcripción de voz (word error rate del 6,0% en hablantes nunca vistos, 8,1% en frases no vistas).
- Detección de habla y discriminación entre voz y ruido/TV lejana (100% de silencio correcto ante ruido en 40 clips).
- Conversación de voz multi-turno: escucha, responde, calla ante ruido y vuelve a hablar (92,5% en pruebas de tres turnos).
- Entrada vectorial de audio sin paso de speech-to-text.
- Salida de texto con modelo base Muse-Glimmer y salida de voz vía MOSS-TTS-Realtime (24 kHz WAV) en el pipeline `talk.py`.
- Clonado de voz opcional (`--voice someone.wav`, solo voces que el usuario tenga derecho a usar).
- Procesamiento de prosodia (pitch y energía).
- No dispone de tool calling, function calling ni agentes documentados.
- No dispone de visión en el adaptador (aunque el modelo base Muse-Glimmer sí vea).

## Casos de uso
- **Conversación de voz local**: con `talk.py`, el usuario habla por micrófono o WAV y recibe respuesta hablada, usando MOSS-TTS-Realtime sobre Muse-Glimmer. Adecuado por su bajo coste (54,4 M parámetros sobre un modelo base que ya existe) y porque no requiere GPU de centro de datos.
- **Clasificación y etiquetado de sonidos**: el adaptador nombra instrumentos y sonidos cotidianos (75% en 20 clips), útil para tagging automático de grabaciones o librerías de efectos sonoros.
- **Detección de actividad de voz y filtrado de ruido**: el modelo mantiene silencio de forma fiable ante ruido y TV lejana (100% en 40 clips), lo que permite usarlo como front-end de escucha activa en asistentes domésticos.
- **Transcripción robusta con ruido de fondo**: word error de 10,5% con ventilador y beeps detrás de la voz, y de 12,9% con una segunda voz; puede integrarse en pipelines de transcripción en entornos con contaminación acústica.
- **Asistentes domésticos "de escucha selectiva"**: el modelo discrimina entre "me hablan" y "hay ruido", por lo que puede actuar como vigilante de activación en un dispositivo siempre encendido sin enviar audio a la nube.
- **Prototipado de aplicaciones de accesibilidad**: permite a personas con discapacidad visual interactuar por voz con un asistente que describe su entorno acústico, aprovechando la capacidad de nombrar sonidos.
- **Investigación sobre adaptadores multimodales**: el código abierto y la licencia Apache-2.0 permiten estudiar cómo inyectar modalidades en modelos de lenguaje sin reentrenar el modelo base, lo que lo convierte en plantilla para nuevos bridges de audio.

## Benchmarks y rendimiento
Los resultados publicados por el autor en `results.json` (decodificación greedy, hasta 262.144 tokens nuevos, un solo entrenamiento):

| Prueba | Clips | v7 (no publicada) | v7.1 |
|---|---|---|---|
| Nombra un sonido o instrumento | 20 | 15% | 75% |
| Lo mismo sin la parte AST | 20 | 10% | 5% |
| Errores de palabra, hablantes nunca vistos | 32 | 6,9% | 6,0% |
| Errores de palabra, frases nunca vistas | 32 | 8,1% | 8,1% |
| Errores de palabra con ventilador y beeps | 20 | 12,7% | 10,5% |
| Errores de palabra con segunda voz de TV | 20 | 10,3% | 12,9% |
| Silencio ante ruido y TV lejana | 40 | 85% | 100% |
| Falso silencio cuando le hablan | 60 | 3,3% | 4,2% |
| Da alguna respuesta a voz (no correctitud) | 20 | 97,5% | 90% |
| Tres turnos: habla, calla, habla | 40 | 90% | 92,5% |

Además, con la entrada de audio desactivada la salida de texto no cambia (KL 0.0). **Advertencias del autor sobre estas cifras**: las pruebas son pequeñas (en 20 clips, un clip supone 5 puntos); la fila "da alguna respuesta" no mide acierto (solo que la respuesta no sea silencio, eco o negativa, y comparte una palabra de tres o más letras con una respuesta de referencia); el calificador de sonidos comete errores en ambos sentidos; y el modelo empeoró en responder preguntas y en escuchar sobre una segunda voz.

## Requisitos de hardware
- VRAM estimada: unos 20 GB de GPU libre; el autor midió un pico de 19 GiB con el pipeline `talk.py` en una NVIDIA Blackwell (NVFP4) ejecutando el base de 30 B más el adaptador y MOSS-TTS.
- RAM del sistema: unos 15 GB libres.
- GPU recomendadas: NVIDIA Blackwell (el código de ejecución de Glimmer solo se ha usado en tarjetas Blackwell). No se ha validado en A100, H100 ni RTX 4090.
- No cabe en GPU consumer de gama media; el requisito de Blackwell y NVFP4 resta compatibilidad con generaciones anteriores.
- Almacenamiento: unos 34 GB de descargas; se necesitan `gcc`, Python 3.12 y `uv`.
- Despliegue: pipeline propio `talk.py` con código `native_muse_glimmer_nvfp4.py`; no hay integración en vLLM, llama.cpp, Ollama ni TGI documentada. La librería es `custom`.
- Latencia: 45 a 60 segundos por ejecución completa en la máquina del autor con los modelos ya en disco, la mayor parte por la carga.
- Repositorio de Hugging Face: 0,1 GB (el adaptador pesa 109 MB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PlatoEar v7.1 (Muse Glimmer 1.5 30B) | 54,4 M (adaptador) + 30 B base | no disponible | Apache-2.0 | HF, alpha, 47 descargas |
| PlatoEar v7.1 (Qwen4 35B) | no disponible | no disponible | no disponible | HF (MATLOWAI/platoear-moss-to-qwen4-35b) |
| MOSS-Audio-8B-Instruct | 8 B | no disponible | no disponible | HF (OpenMOSS-Team) |
| Muse-Glimmer-1.5-30B-NVFP4 | 30 B | no disponible | no disponible | HF (meta-models) |

No se dispone de benchmarks públicos comparables de estos modelos para elaborar una comparativa de rendimiento; los únicos datos numéricos son los internos del propio adaptador.

## Limitaciones y advertencias
- Es una versión **alpha** con un solo entrenamiento (step 800 de 800 elegido a mano) y pruebas muy pequeñas (20 clips = 5 puntos de diferencia), por lo que las cifras tienen alta varianza.
- El propio autor advierte que la métrica "da alguna respuesta" no mide correctitud; en su lectura manual de 20 respuestas, 5 clips no eran preguntas y solo 6 recibieron respuesta adecuada.
- El calificador de sonidos comete errores en ambos sentidos (contó "persona hablando sin música" como acierto de *drum* y "footsteps" como fallo de *walk and footsteps*).
- Regresiones: empeora al responder preguntas y al escuchar sobre una segunda voz (12,9% vs 10,3% de errores de palabra).
- El entrenamiento usa unos 2.500 clips de 137 clases; se espera que adivine ante sonidos inusuales.
- El modelo base load 200 podía repetir frases; el 800 elegido a mano también tiene comportamiento irregular.
- No hay documentación sobre tool calling, agentes ni razonamiento multi-paso.
- Idiomas soportados no documentados; los ejemplos son en inglés.
- Restricción de licencia: Apache-2.0, pero el uso de `--voice someone.wav` debe limitarse a voces que el usuario tenga derecho a usar.
- Requisito de hardware restrictivo (Blackwell + NVFP4 + 20 GB de VRAM); no se ha validado en otras GPUs.
- La lista de benchmarks no incluye comparaciones con modelos de la misma categoría.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/platoear-moss-to-muse-glimmer-30b
- Versión para Qwen4: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Proyecto Chimera (KVDeck): https://github.com/matlowai/KVDeck
- Modelo base MOSS-Audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- MOSS-TTS-Realtime: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Realtime
- AST (MIT): https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Modelo base Muse-Glimmer: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
