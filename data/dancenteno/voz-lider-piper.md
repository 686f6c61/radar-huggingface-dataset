# Dancenteno/voz-lider-piper

## Resumen

Voz del Líder es un modelo de síntesis de voz (text-to-speech) en español desarrollado por Dancenteno, empaquetado en formato Piper y distribuido como ONNX. Se trata de una voz masculina madura, cálida y serena, pensada específicamente para narrar libros de liderazgo en la aplicación DriveRead. El modelo se publica en dos variantes: el checkpoint con mejor puntuación de calidad automática (`mejor_mos`) y el checkpoint final tras 800 épocas de entrenamiento (`ultimo`).

La relevancia de este modelo reside en su enfoque de construcción: la voz se diseñó sintéticamente con Qwen3-TTS (VoiceDesign, licencia Apache 2.0) y después se destiló a un modelo Piper `medium` de 22 050 Hz mediante ajuste fino sobre el checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. El modelo no imita a ninguna persona real, lo que evita problemas de derechos de imagen o voz.

El repositorio ocupa aproximadamente 0,1 GB y la licencia es Apache 2.0, lo que permite uso comercial. No se han publicado datos de benchmarks ni especificaciones detalladas de arquitectura más allá de lo indicado en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, modelo `medium`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper, un sistema de síntesis de voz neuronal basado en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), en su variante `medium` y con una frecuencia de muestreo de 22 050 Hz. Piper está mantenido por OHF-voice y está optimizado para inferencia rápida en CPU y GPU mediante ONNX Runtime.

El proceso de entrenamiento documentado consta de cuatro pasos: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) describiendo un narrador maduro, cálido y sereno; después se generaron unos 25 minutos de audio leyendo frases en español de Common Voice (CC0); a continuación se filtraron los clips con Whisper large-v3; y finalmente se afinó un modelo Piper `medium` a partir del checkpoint en español `davefx` de `rhasspy/piper-checkpoints`. Se entrenó durante 800 épocas, y se publican tanto el checkpoint con mejor puntuación de calidad automática como el checkpoint final. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Síntesis de voz en español a partir de texto (text-to-speech).
- Voz masculina madura, cálida y serena, de una sola voz.
- Frecuencia de muestreo de 22 050 Hz.
- Ejecución en formato ONNX con el runtime de Piper (`piper-tts`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al español (idioma declarado: `es`).
- No dispone de modo de razonamiento ni etiquetas think.
- No dispone de capacidades de audio de entrada (reconocimiento de voz) ni de clonación de voz en tiempo de inferencia.

## Casos de uso

- Narración de audiolibros en español: el modelo está diseñado específicamente para narrar libros de liderazgo en la aplicación DriveRead, con una voz madura y serena adecuada para contenido divulgativo.
- Lectura de artículos y boletines en aplicaciones móviles: su tamaño reducido (repo de 0,1 GB) y el formato ONNX permiten integrarlo en apps que generan audio a partir de texto sin depender de servicios en la nube.
- Accesibilidad para personas con discapacidad visual: convierte contenido textual en audio en español con una voz consistente, lo que facilita la lectura de documentos extensos.
- Generación de audio para vídeos corporativos y de formación: la voz cálida y serena encaja en piezas de liderazgo, motivación y formación interna.
- Asistentes de voz en aplicaciones de productividad: el modelo puede leer resúmenes, recordatorios y notificaciones en español con baja latencia gracias a la inferencia ONNX de Piper.
- Prototipado rápido de productos TTS: al estar empaquetado como modelo Piper `medium` y publicarse con licencia Apache 2.0, permite a desarrolladores integrar una voz en español en pipelines de generación de audio sin coste de licencia.
- Generación de pódcast o boletines de audio automatizados: el modelo puede sintetizar guiones completos en español para su publicación como audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una "puntuación de calidad automática" para seleccionar el checkpoint `mejor_mos`, pero no se proporciona la métrica concreta, el valor obtenido ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, lo que sugiere que el modelo cabe holgadamente en memoria de cualquier GPU consumer, aunque no se documenta el uso exacto de VRAM.
- GPU recomendadas: no disponible. Piper está optimizado para inferencia en CPU mediante ONNX Runtime, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,1 GB) y el formato ONNX; no se especifican modelos concretos.
- Opciones de despliegue: `piper-tts` (Python, `python -m piper`), ONNX Runtime. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz del Líder (Dancenteno) | Piper medium (VITS) | es | 22 050 Hz | Apache 2.0 | Hugging Face |
| Checkpoint `davefx` de `rhasspy/piper-checkpoints` | Piper | es | no disponible | no disponible | Repositorio Piper |
| Qwen3-TTS (VoiceDesign) | TTS | multilingüe | no disponible | Apache 2.0 | Usado para diseñar la voz |
| Whisper large-v3 | ASR (no TTS) | multilingüe | no disponible | no disponible | Usado para filtrar clips |

No se dispone de comparativas de rendimiento con otros modelos TTS en español en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al ser una voz sintética diseñada con Qwen3-TTS, puede heredar sesgos del modelo generador y del dataset Common Voice.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un modelo TTS puede producir pronunciaciones incorrectas o artefactos en texto fuera de dominio.
- Limitaciones de contexto o idioma: el modelo está entrenado únicamente en español; no se garantiza un rendimiento correcto en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el entrenamiento se realizó con unos 25 minutos de audio, un volumen reducido que puede limitar la cobertura de vocabulario y la naturalidad en textos muy variados. El modelo es una voz sintética y no imita a ninguna persona real, pero conviene verificar que el uso previsto no genere confusión sobre su origen. No se publican métricas objetivas de calidad (MOS, WER) más allá de la referencia a una puntuación automática no detallada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-lider-piper
- Piper (OHF-voice): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper: `rhasspy/piper-checkpoints` (checkpoint en español `davefx`)
- Qwen3-TTS (VoiceDesign): no se proporciona enlace en la información disponible
- Common Voice (CC0): no se proporciona enlace en la información disponible
- Whisper large-v3: no se proporciona enlace en la información disponible
