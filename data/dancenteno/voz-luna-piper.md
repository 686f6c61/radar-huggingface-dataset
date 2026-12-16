# Dancenteno/voz-luna-piper

## Resumen

Voz Luna es un modelo de texto a voz (TTS) en español, de voz femenina con tono aniñado, dulce y juguetón, orientado a la lectura de libros infantiles y cuentos. Lo publica el usuario Dancenteno en Hugging Face y se distribuye en formato Piper `medium` a 22 050 Hz con una única voz, empaquetado como ONNX. Su uso previsto es la sección de libros infantiles de la aplicación DriveRead.

Técnicamente es un modelo Piper (familia rhasspy/piper1-gpl), afinado a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints` durante 800 épocas. La voz se diseñó de forma sintética con Qwen3-TTS (VoiceDesign, Apache 2.0) y se entrenó con clips generados a partir de frases en español de Common Voice (CC0), filtrados con Whisper large-v3. El repositorio ocupa aproximadamente 0,1 GB.

Es relevante porque cubre un nicho concreto poco atendido: voces TTS infantiles en español, ligeras y desplegables en local mediante Piper, con licencia Apache 2.0 y sin dependencia de servicios en la nube. No es un modelo de lenguaje sino un modelo acústico de síntesis de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (modelo `medium`), síntesis de voz neuronal; arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`es_ES-luna-ultimo-medium.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Piper de rhasspy/piper1-gpl, un sistema de TTS neuronal que convierte texto en fonemas y estos en audio mediante un modelo acústico y un vocoder. En este caso se trata de un modelo de tamaño `medium` con una única voz y una frecuencia de muestreo de 22 050 Hz. La model card no detalla la arquitectura interna (capas, dimensiones, tipo de vocoder) ni el número de parámetros.

El proceso de creación consta de cuatro pasos documentados: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) describiendo una narradora joven, dulce y suave para cuentos; después se generaron clips leyendo frases en español de Common Voice (CC0); esos clips se filtraron con Whisper large-v3; y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints` durante 800 épocas. La model card indica explícitamente que es una voz sintética que no imita a ninguna persona real. No se documentan datos sobre número de tokens, horas de audio ni técnicas de RLHF/DPO (no aplicables a un TTS).

## Capacidades

- Síntesis de voz (texto a audio) en español, voz femenina de tono aniñado y dulce.
- Una sola voz; no hay control de hablante ni clonación.
- Salida de audio a 22 050 Hz en formato WAV mediante Piper.
- Diseñada para lectura de cuentos y libros infantiles, con frases narrativas.
- No incluye soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (no es un modelo de lenguaje).
- No se documentan modos especiales (thinking, visión, audio de entrada, etc.).

## Casos de uso

- Narración de libros infantiles en aplicaciones: el modelo genera la locución de cuentos en español con una voz dulce y aniñada, adecuada para la sección infantil de DriveRead y apps similares.
- Audiolibros y cuentos para niños en local: al ser un modelo Piper ligero en ONNX, puede ejecutarse en el dispositivo del usuario sin enviar texto a servicios en la nube.
- Lectura en voz alta de contenido educativo: integración en apps de lectura para convertir párrafos en audio mediante la CLI de Piper o su API.
- Generación de audios de ejemplo para prototipos: la model card incluye `prueba_luna_ultimo.wav`, útil para evaluar la voz antes de integrarla.
- Sistemas de accesibilidad: lectura de texto en español para usuarios con dificultades visuales o de lectura, con un timbre suave y comprensible.
- Contenido multimedia infantil (vídeos, juegos, podcasts): producción de locuciones para material dirigido a público infantil en español.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa aproximadamente 0,1 GB, por lo que el modelo es muy ligero y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo Piper `medium` en ONNX, la inferencia es viable en CPU y en GPU consumer (no se documentan requisitos concretos).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer, aunque no se aportan datos de VRAM exactos.
- Opciones de despliegue: Piper (`pip install piper-tts`, uso con `python -m piper -m es_ES-luna-ultimo-medium.onnx -f salida.wav`); al estar en ONNX, puede ejecutarse con ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia de categoría, el modelo se basa en el checkpoint en español `davefx` de `rhasspy/piper-checkpoints`, pero no se aportan métricas comparativas con otras voces Piper en español.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Luna (Piper, es) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (Dancenteno/voz-luna-piper) |
| Checkpoint `davefx` (Piper, es) | no disponible | no aplica | no disponible | no disponible | rhasspy/piper-checkpoints |
| Otras voces Piper en español | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una voz sintética: no imita a ninguna persona real, según la model card.
- Una sola voz y un solo idioma (español); no hay control de hablante ni multilingüismo.
- No se documentan sesgos conocidos ni tasas de alucinación (no aplica como TTS, aunque puede haber errores de pronunciación no evaluados).
- No se aportan benchmarks ni evaluaciones objetivas de calidad (MOS, inteligibilidad, etc.).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de origen (Common Voice CC0) y del checkpoint base `davefx`.
- El modelo se publica como ONNX; no se documentan variantes cuantizadas ni requisitos de despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-luna-piper
- Piper (repositorio): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper: https://github.com/rhasspy/piper-checkpoints
