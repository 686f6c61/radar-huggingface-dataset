# Dancenteno/voz-alba-piper

## Resumen

Voz Alba es un modelo de síntesis de voz (text-to-speech) en español de España, empaquetado en formato Piper y publicado por el usuario Dancenteno bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del checkpoint en español `davefx` del repositorio `rhasspy/piper-checkpoints`, sobre la arquitectura Piper `medium` a 22 050 Hz. El modelo contiene una única voz femenina, descrita por el autor como "cálida e íntima", orientada a la narración de audiolibros de novela larga dentro de la aplicación DriveRead.

El interés del modelo reside en su proceso de creación: la voz se diseñó sintéticamente con Qwen3-TTS (VoiceDesign), se generaron clips leyendo frases de Common Voice (CC0), se filtraron con Whisper large-v3 y finalmente se afinó un modelo Piper `medium` durante 800 épocas. El resultado es un artefacto ligero (repo de 0,1 GB) en formato ONNX, pensado para inferencia local y despliegue embebido, no para servidores de altas prestaciones.

Es relevante por su carácter abierto (Apache 2.0), su tamaño reducido y su enfoque en una tarea concreta: narración de larga duración en español. No obstante, se trata de un modelo recién publicado (diciembre de 2026) sin descargas ni valoraciones, por lo que su calidad real no está validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper `medium` (VITS, text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión nativa del checkpoint) |
| Idiomas soportados | Español (es, es_ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |
| Frecuencia de muestreo | 22 050 Hz |
| Voces | 1 (femenina, "Alba") |
| Tamaño del repo | 0,1 GB |
| Punto de control base | `davefx` de `rhasspy/piper-checkpoints` |
| Epocas de entrenamiento | 800 |

## Arquitectura y entrenamiento

El modelo se basa en Piper, un sistema de TTS neuronal que emplea una arquitectura del tipo VITS (variational inference with adversarial learning for end-to-end text-to-speech), en su variante `medium`. Piper está diseñado para inferencia eficiente en CPU y dispositivos de bajos recursos, y exporta los pesos a ONNX para su despliegue con la librería `piper-tts` o `piper1-gpl`. La salida es audio a 22 050 Hz con una única voz.

El proceso de entrenamiento descrito por el autor consta de cuatro fases: (1) diseño de la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción del estilo del narrador; (2) generación de clips leyendo frases en español de Common Voice (CC0); (3) filtrado de los clips con Whisper large-v3 para descartar muestras de baja calidad; y (4) ajuste fino de un modelo Piper `medium` desde el checkpoint `davefx`. El autor publica dos puntos de control: el de mejor puntuación automática de calidad (MOS) y el final del entrenamiento (800 épocas). No se especifican el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO, algo que no aplica a un modelo TTS de este tipo.

## Capacidades

- Síntesis de voz en español de España a partir de texto, con una voz femenina única.
- Estilo narrativo orientado a audiolibro de novela larga (tono cálido e íntimo).
- Salida de audio a 22 050 Hz en formato WAV.
- Inferencia local mediante `piper-tts` o `piper1-gpl` (ONNX Runtime).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No soporta visión, audio de entrada ni modo thinking.
- Multilingüismo limitado al español; no se declaran otras lenguas.
- No es un modelo clonador de voz: el autor indica que es una voz sintética que no imita a ninguna persona real.

## Casos de uso

- Narración de audiolibros: el modelo está diseñado específicamente para leer textos largos de novela con un tono cálido y sostenido, adecuado para la app DriveRead y para cualquier pipeline de audiolibros en español.
- Lectura de artículos y boletines: integrado en un script que convierta texto a WAV, permite generar versiones en audio de contenido editorial o newsletters para consumo en movilidad.
- Asistencia de accesibilidad: conversión de documentos y páginas web a voz para personas con discapacidad visual, aprovechando la inferencia local y el reducido tamaño del modelo.
- Sistemas de aviso y notificación por voz: generación de mensajes hablados en español para aplicaciones de domótica, transporte o atención telefónica básica, donde se requiere una voz natural y ligera.
- Prototipado de interfaces conversacionales: al ser un modelo pequeño y de licencia permisiva, sirve para validar flujos de voz en productos antes de invertir en soluciones comerciales.
- Generación de contenido multimedia: doblaje de vídeos cortos, pódcast sintéticos o material educativo en español, con la ventaja de que el modelo corre en CPU.
- Pruebas de calidad y evaluación de TTS: el par de checkpoints (mejor MOS y final) permite comparar el efecto del sobreentrenamiento en la calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona una "puntuación de calidad automática" (MOS) para seleccionar el mejor checkpoint, pero no proporciona los valores numéricos ni la metodología completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo ONNX de Piper `medium` (repo de 0,1 GB), se espera que funcione en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican. Piper está optimizado para CPU; una GPU no es necesaria.
- Cabe en GPU de consumo: sí, con enorme holgura, aunque no es su entorno objetivo.
- Opciones de despliegue: `piper-tts` (pip), `piper1-gpl`, ONNX Runtime. No se documenta soporte para vLLM, TGI ni Ollama (no aplica a TTS).
- Latencia y throughput estimados: no disponibles. Piper `medium` suele ser más rápido que tiempo real en CPU moderna, pero no hay datos publicados para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Voces | Licencia | Formato | Contexto |
|---|---|---|---|---|---|---|
| Voz Alba (este modelo) | Piper `medium` (VITS) | Español (es_ES) | 1 femenina | Apache 2.0 | ONNX | no aplica |
| Piper `es_ES` `davefx` (base) | Piper `medium` (VITS) | Español (es_ES) | Múltiples (según checkpoint) | MIT/Apache según checkpoint | ONNX | no aplica |
| Qwen3-TTS (VoiceDesign) | TTS generativo | Multilingüe | Diseño por descripción | Apache 2.0 | no disponible | no disponible |
| Coqui XTTS v2 | TTS neuronal | Multilingüe (incl. es) | Clonación y voces | Coqui Public Model License (no comercial) | PyTorch | no aplica |

La comparativa se limita a alternativas de la misma categoría (TTS en español); no hay datos de rendimiento comparativo publicados para Voz Alba.

## Limitaciones y advertencias

- Modelo sin descargas ni valoraciones en Hugging Face en el momento de la consulta; su calidad no está validada por la comunidad.
- Una sola voz y un solo idioma (español de España); no cubre variantes latinoamericanas ni otras lenguas.
- No es un modelo clonador: no permite imitar voces de personas reales, y el autor advierte que la voz es sintética.
- Riesgo de artefactos prosódicos en textos muy largos o con puntuación atípica; no hay evaluación publicada al respecto.
- No se documentan sesgos específicos, pero al entrenarse con frases de Common Voice y una voz diseñada con Qwen3-TTS, puede heredar sesgos de pronunciación o de estilo de ese corpus.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar los avisos de licencia y verificar las licencias del checkpoint base `davefx` y de los datos de Common Voice (CC0).
- No apto para tareas de generación de texto, razonamiento, código ni agentes; es exclusivamente un modelo TTS.
- El rendimiento en producción depende de la versión de `piper-tts` y del runtime ONNX; no se especifican versiones mínimas.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-alba-piper
- Repositorio Piper (OHF-voice): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper (incluye `davefx`): https://huggingface.co/rhasspy/piper-checkpoints
- Common Voice (Mozilla): https://commonvoice.mozilla.org/
- Qwen3-TTS (VoiceDesign): no disponible en la información proporcionada
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
