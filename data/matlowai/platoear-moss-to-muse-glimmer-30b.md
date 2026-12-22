# MATLOWAI/platoear-moss-to-muse-glimmer-30b

## Resumen

PlatoEar v7.1 es un adaptador de audio de 54,4 millones de parámetros (109 MB en `safetensors`) que dota de capacidad auditiva a Muse Glimmer 1.5 30B, un modelo multimodal de texto y visión desarrollado por meta-models que no procesa audio de forma nativa. El adaptador, publicado por MATLOWAI bajo el paraguas de "Project Chimera" dentro del repositorio KVDeck, convierte la señal de audio en vectores que se inyectan directamente en la entrada de Glimmer sin modificar sus pesos originales y sin pasar por un paso intermedio de transcripción a texto (speech-to-text).

La arquitectura del adaptador combina dos codificadores congelados: el codificador de audio de 0,6B de MOSS-Audio (capas 8, 16, 24 y 31 a 12,5 frames por segundo) para voz, y AST (Audio Spectrogram Transformer) para sonidos no vocales, más características de prosodia (tono y energía a 10 ms). La salida es un tensor de 6.656 dimensiones por token que se coloca en el espacio de entrada de Muse Glimmer 1.5 30B.

El modelo se publica como versión alpha de laboratorio, con un único entrenamiento y pruebas de evaluación muy pequeñas (entre 20 y 60 clips por test). Su relevancia radica en demostrar que es posible añadir audición a un modelo de lenguaje multimodal existente mediante un adaptador ligero, aunque los propios autores advierten de que los números son preliminares y de que el modelo empeora en algunas tareas respecto a la versión anterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador puente dual-encoder (MOSS-Audio encoder + AST) sobre Muse Glimmer 1.5 30B (NVFP4) |
| Parámetros totales | 54,4M (adaptador PlatoEar); el modelo base Muse Glimmer 1.5 30B tiene 30B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluación permitió hasta 262.144 tokens nuevos generados) |
| Tipos de cuantización | NVFP4 (el modelo base Muse Glimmer 1.5 30B); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`platoear_v71_step800.safetensors`) + `config.json` + código Python en `code/` |

## Arquitectura y entrenamiento

PlatoEar v7.1 es un puente de audio que no modifica los pesos de Muse Glimmer 1.5 30B. La señal de audio se procesa mediante dos codificadores congelados: el codificador de audio de 0,6B de MOSS-Audio, del que se extraen las capas 8, 16, 24 y 31 a 12,5 frames por segundo (forma `[1, frames, 4, 1280]`), y AST (Audio Spectrogram Transformer, `MIT/ast-finetuned-audioset-10-10-0.4593`), cuyas características se promedian en cuatro cuartos del clip (forma `[1, 4, 768]`). A esto se añaden características de prosodia (tono y energía, forma `[1, frames, 8, 4]`, extraídas con `extract_8x10ms_prosody_dsp`). El adaptador proyecta todas estas señales a un tensor de `[tokens, 6656]` que se inyecta en la entrada de Glimmer.

El entrenamiento partió de pesos anteriores de PlatoEar propios y se realizó en un único run (step 800 de 800, elegido manualmente). Los datos de entrenamiento incluyen AMI, NSynth, LibriSpeech, YODAS2, LAION whisper-gemini-voice-annotations (CC BY 4.0), FSD50K (CC0 y CC BY 3.0, con créditos en `ATTRIBUTION_FSD50K.csv`), VoxPopuli (CC0) y voz sintética generada con MOSS-TTS. Los objetivos de texto fueron escritos mayoritariamente por Qwen4 y Muse Glimmer. No se usó audio con licencia no comercial o share-alike. Los sonidos proceden de unas 2.500 clips de 137 tipos distintos. El código de ejecución de Glimmer (`native_muse_glimmer_nvfp4.py`) solo se probó en tarjetas NVIDIA Blackwell.

## Capacidades

- Comprensión de audio directa (audio-to-vectors) sin paso intermedio de speech-to-text.
- Reconocimiento y nombrado de sonidos e instrumentos (75% de acierto en 20 clips en la versión v7.1, frente al 15% de v7).
- Reconocimiento de voz en hablantes no vistos (6,0% de errores de palabra en 32 clips) y en frases no vistas (8,1% de errores en 32 clips).
- Robustez ante ruido de fondo: 10,5% de errores de palabra con ventilador y pitidos detrás de la voz (20 clips).
- Detección de silencio: 100% de acierto al quedarse callado ante ruido y TV lejana (40 clips); 4,2% de falsos silencios cuando se le habla (60 clips).
- Respuesta a preguntas habladas: 90% de acierto en 20 clips (empeoró respecto al 97,5% de v7).
- Conversación multi-turno: 92,5% de tres turnos seguidos correctos en 40 clips.
- Preservación del comportamiento de texto: con la entrada de audio desactivada, la salida de texto es idéntica (KL 0,0).
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso específicos del adaptador.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Anotación de sonidos ambientales en datasets de audio: el adaptador nombra sonidos e instrumentos (75% de acierto en la evaluación) y puede usarse para etiquetar clips de FSD50K o grabaciones de campo antes de entrenar otros modelos.
- Asistente de voz en conversaciones multi-turno: con un 92,5% de acierto en tres turnos consecutivos y 6,0% de errores de palabra en hablantes no vistos, es adecuado para prototipos de diálogo hablado donde no se quiera depender de un ASR externo.
- Detección de actividad vocal en entornos ruidosos: el 100% de acierto al quedarse callado ante ruido y TV lejana permite usarlo como filtro de activación en asistentes domésticos.
- Análisis de prosodia en investigación: las características de tono y energía a 10 ms (`extract_8x10ms_prosody_dsp`) permiten estudiar entonación y énfasis en grabaciones de voz junto con la transcripción semántica.
- Evaluación de modelos multimodales: sirve como banco de pruebas para medir cómo un adaptador ligero (54,4M parámetros) afecta a las capacidades de texto de un modelo de 30B (KL 0,0 con audio desactivado).
- Prototipado de interfaces voz-a-texto en NVIDIA Blackwell: el código `native_muse_glimmer_nvfp4.py` está pensado para tarjetas Blackwell con cuantización NVFP4, útil para demos internas de laboratorio.
- Clasificación de audio con dos modalidades (voz y sonido no vocal): la combinación de MOSS-Audio y AST permite distinguir habla de sonidos ambientales en un mismo pipeline, aunque el propio autor advierte de que el scorer de sonidos comete errores en ambos sentidos.

## Benchmarks y rendimiento

Resultados publicados por el autor (una ejecución, decodificación greedy, hasta 262.144 tokens nuevos permitidos; v7 es la versión anterior no publicada):

| Test | Clips | v7 | v7.1 |
|---|---|---|---|
| Nombra un sonido o instrumento | 20 | 15% | 75% |
| Igual, sin la parte AST | 20 | 10% | 5% |
| Errores de palabra, hablantes no vistos | 32 | 6,9% | 6,0% |
| Errores de palabra, frases no vistas | 32 | 8,1% | 8,1% |
| Errores de palabra con ventilador y pitidos | 20 | 12,7% | 10,5% |
| Errores de palabra con segunda voz de TV | 20 | 10,3% | 12,9% |
| Se queda callado ante ruido y TV lejana | 40 | 85% | 100% |
| Se queda callado erróneamente al hablarle | 60 | 3,3% | 4,2% |
| Responde a una pregunta hablada | 20 | 97,5% | 90% |
| Tres turnos seguidos correctos | 40 | 90% | 92,5% |

Con la entrada de audio desactivada, la salida de texto no cambia (KL 0,0). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador ocupa 109 MB; el modelo base Muse Glimmer 1.5 30B en NVFP4 requiere memoria para 30B parámetros en formato de 4 bits, pero no se proporciona cifra concreta.
- GPU recomendadas: NVIDIA Blackwell (el código `native_muse_glimmer_nvfp4.py` solo se usó en tarjetas Blackwell). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible. El modelo base de 30B en NVFP4 y el requisito de Blackwell hacen improbable su uso en GPUs consumer convencionales, pero no hay datos confirmados.
- Opciones de despliegue: carga directa mediante Python con `PlatoEarV7DualEncoderBridge.from_safetensors(...)` y el código de `code/`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No hay demo de un solo comando ("There is no one-command demo yet").
- Dependencias: codificadores congelados MOSS-Audio (0,6B) y AST, más características de prosodia extraídas con DSP propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlatoEar v7.1 (adaptador) | 54,4M (adaptador) + 30B (base) | No disponible | Ver tabla de benchmarks (tests pequeños) | Apache 2.0 | Hugging Face (alpha) |
| PlatoEar v7.1 para Qwen4 | No disponible | No disponible | No disponible | No disponible | Hugging Face (`MATLOWAI/platoear-moss-to-qwen4-35b`) |
| MOSS-Audio-8B-Instruct | 8B | No disponible | No disponible | No disponible | Hugging Face (`OpenMOSS-Team/MOSS-Audio-8B-Instruct`) |
| Muse Glimmer 1.5 30B NVFP4 | 30B | No disponible | No disponible | No disponible | Hugging Face (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Versión alpha de laboratorio: un único entrenamiento, pruebas pequeñas y código extraído directamente de la carpeta de investigación del autor. El autor indica que seguirá reemplazándolo.
- Los tests son pequeños: en 20 clips, un clip equivale a 5 puntos porcentuales, por lo que la precisión de las cifras es baja.
- El scorer de sonidos comete errores en ambos sentidos: contó "una persona hablando, sin música" como correcto para *drum* y "footsteps" como incorrecto para *walk and footsteps*. El autor está corrigiendo este evaluador.
- Regresiones respecto a v7: empeora al responder preguntas (de 97,5% a 90%) y al escuchar sobre una segunda voz (de 10,3% a 12,9% de errores de palabra).
- Selección manual del checkpoint: se eligió el step 800 de 800 a mano; el script automático había seleccionado el step 200, cuyos pesos podían repetir una frase indefinidamente.
- Cobertura de sonidos limitada: los sonidos provienen de unas 2.500 clips de 137 tipos, por lo que es esperable que falle o adivine ante sonidos inusuales.
- Sin demo de un solo comando: la integración requiere cargar manualmente el adaptador y colocar los vectores en la entrada de Glimmer.
- Dependencia de hardware: el código de ejecución de Glimmer solo se probó en NVIDIA Blackwell.
- Riesgo de alucinación: no cuantificado en la información disponible, pero el propio modelo base de 30B puede alucinar en tareas de texto y el adaptador no lo corrige.
- Sesgos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen clips CC BY 3.0 de Freesound (créditos en `ATTRIBUTION_FSD50K.csv`) que pueden imponer obligaciones de atribución.
- Idiomas soportados: no disponibles; no hay garantía de cobertura multilingüe más allá de los datasets de entrenamiento (AMI, LibriSpeech, VoxPopuli, YODAS2).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATLOWAI/platoear-moss-to-muse-glimmer-30b
- Modelo base Muse Glimmer 1.5 30B NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base MOSS-Audio-8B-Instruct: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- AST (Audio Spectrogram Transformer): https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Versión para Qwen4: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- Proyecto KVDeck (Project Chimera): https://github.com/matlowai/KVDeck
