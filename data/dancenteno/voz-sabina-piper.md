# Dancenteno/voz-sabina-piper

## Resumen

Voz Sabina es un modelo de síntesis de voz (text-to-speech) en español, desarrollado por el usuario Dancenteno, basado en la arquitectura Piper en su variante `medium` a 22 050 Hz y con una única voz femenina. Está pensado específicamente para la sección de narrativa de la aplicación DriveRead, con un timbre maduro, grave y pausado orientado a novela negra y misterio.

El modelo se distribuye en formato ONNX con sus ficheros de configuración `.onnx.json` asociados, lo que permite su despliegue directo con la librería `piper-tts`. Se ofrece en dos puntos de entrenamiento: el de mejor puntuación de calidad automática y el punto final tras 800 épocas. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,1 GB.

Su relevancia radica en que ejemplifica un flujo de creación de voces sintéticas completamente abierto: diseño de voz con Qwen3-TTS, generación de clips sobre frases de Common Voice, filtrado con Whisper large-v3 y ajuste fino de un checkpoint Piper en español. Es una voz sintética que no imita a ninguna persona real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (modelo `medium`, TTS neuronal basado en VITS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper en su variante `medium`, un sistema de síntesis de voz neuronal del ecosistema Piper (OHF-voice/piper1-gpl) que opera a una frecuencia de muestreo de 22 050 Hz y produce una única voz. El punto de partida del ajuste fino es el checkpoint en español `davefx` de `rhasspy/piper-checkpoints`.

El proceso de creación descrito por el autor consta de cuatro pasos: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) describiendo el estilo del narrador; después se generaron clips leyendo frases en español de Common Voice (CC0); a continuación se filtraron los clips con Whisper large-v3; y finalmente se afinó el modelo Piper `medium` durante 800 épocas. El repositorio incluye dos checkpoints: `es_ES-sabina-mejor_mos-medium` (mejor puntuación de calidad automática) y `es_ES-sabina-ultimo-medium` (punto final del entrenamiento), además de un WAV de ejemplo (`prueba_sabina_mejor_mos.wav`).

## Capacidades

- Síntesis de voz en español a partir de texto, con una única voz femenina de timbre maduro, grave y pausado.
- Salida de audio a 22 050 Hz en formato WAV mediante la herramienta `piper`.
- Diseño de estilo orientado a narración de novela negra y misterio.
- No soporta tool calling ni function calling (es un modelo TTS, no de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al español.
- No dispone de modo de razonamiento, visión ni audio de entrada.

## Casos de uso

- Narración de audiolibros de novela negra y misterio: el timbre grave y pausado de la voz encaja con el registro narrativo requerido, y el modelo puede generar capítulos completos por lotes desde texto plano mediante `piper`.
- Lectura de textos en la aplicación DriveRead: integración directa en la sección de narrativa de la app, convirtiendo párrafos en audio con la CLI de `piper` o mediante su API.
- Generación de avisos y locuciones en español para aplicaciones móviles: al ser un modelo ONNX de tamaño reducido (repositorio de 0,1 GB), puede ejecutarse en dispositivos con recursos limitados sin depender de servicios en la nube.
- Prototipado de asistentes de voz en español: sirve como voz base para pruebas de UX conversacional antes de invertir en una voz comercial.
- Accesibilidad: conversión de contenido escrito en español a audio para usuarios con discapacidad visual o dificultades de lectura.
- Producción de contenido narrativo para vídeos o pódcast: generación de locuciones de estilo literario con una voz consistente a lo largo de series de episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 0,1 GB, lo que sugiere un modelo pequeño apto para CPU.
- GPU recomendadas: no disponible; Piper está diseñado para ejecutarse en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del artefacto ONNX.
- Opciones de despliegue: `piper-tts` (CLI `python -m piper`), con soporte de ficheros `.onnx` y `.onnx.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Sabina (Piper medium) | TTS Piper medium | es | 22 050 Hz | Apache 2.0 | Hugging Face (Dancenteno) |
| Checkpoint `davefx` de rhasspy/piper-checkpoints | TTS Piper | es | no disponible | no disponible | rhasspy/piper-checkpoints |
| Qwen3-TTS (VoiceDesign) | TTS generativo | multilingüe | no disponible | Apache 2.0 | usado para diseñar la voz |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Es una voz sintética: no imita a ninguna persona real, según indica el autor.
- Solo soporta español; no hay capacidades multilingües.
- Una única voz (femenina, madura, grave y pausada), sin control de estilo ni de emoción más allá del texto de entrada.
- Riesgo de alucinación no aplica en el sentido de texto, pero la calidad de la síntesis depende de la puntuación y normalización del texto de entrada.
- No se han publicado benchmarks objetivos de calidad (MOS u otros) en la información disponible; solo se menciona una "puntuación de calidad automática" sin cifras.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo está orientado a un caso de uso concreto (narración en DriveRead); su generalización a otros dominios (conversación, voces infantiles, otros acentos) no está documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-sabina-piper
- Piper (OHF-voice/piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper en español (`rhasspy/piper-checkpoints`): https://huggingface.co/rhasspy/piper-checkpoints
