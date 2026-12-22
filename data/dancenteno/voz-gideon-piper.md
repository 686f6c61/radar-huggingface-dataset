# Dancenteno/voz-gideon-piper

## Resumen

Voz Gideon es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario Dancenteno, publicado en Hugging Face bajo el identificador `Dancenteno/voz-gideon-piper`. Se trata de una voz sintética masculina de narrador épico, con timbre grave y resonante, diseñada específicamente para la sección de narración en inglés de la aplicación DriveRead.

El modelo sigue el formato Piper (`medium`, 22.050 Hz, un solo hablante) y se distribuye en formato ONNX con sus ficheros de configuración `.onnx.json`. La voz fue creada de forma completamente sintética mediante Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción textual, sin imitar a ninguna persona real, y posteriormente se afinó un checkpoint Piper `medium` partiendo del modelo de dominio público `ljspeech` de `rhasspy/piper-checkpoints`.

Su relevancia radica en que ofrece una voz narrativa épica lista para usar en pipelines de TTS ligeros (Piper) con licencia Apache 2.0, lo que facilita su integración en aplicaciones de lectura por voz o narración automatizada sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS, modelo `medium`, un solo hablante) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; Piper soporta cuantizacion int8 en su pipeline) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint Piper `medium` a 22.050 Hz de un solo hablante, basado en la arquitectura VITS que emplea Piper para síntesis de voz de extremo a extremo. Se afinó durante 800 épocas partiendo del checkpoint público `ljspeech` disponible en `rhasspy/piper-checkpoints`. El repositorio incluye dos checkpoints: `en_US-gideon-mejor_mos-medium.onnx` (mejor puntuación MOS) y `en_US-gideon-ultimo-medium.onnx` (checkpoint final), cada uno con su `.onnx.json`.

El proceso de creación fue completamente sintético en tres fases: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción textual ("narrador masculino poderoso y dramático, con voz grave y resonante, solemne y grandiosa"); después se generaron clips leyendo frases en inglés de Common Voice (CC0); finalmente se filtraron los clips con Whisper large-v3 antes del ajuste fino. No se empleó RLHF ni DPO; el entrenamiento es supervisado sobre datos sintéticos filtrados.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Voz masculina de narrador épico, grave y resonante, orientada a relatos y narración dramática.
- Un solo hablante (single speaker).
- Frecuencia de muestreo de 22.050 Hz.
- Integración directa con el ecosistema Piper (`piper-tts`, `piper1-gpl`).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Narración de audiolibros y relatos épicos: el modelo genera voz de narrador grave y solemne a 22.050 Hz, adecuada para lectura de ficción y textos dramáticos en inglés.
- Lectura por voz en aplicaciones móviles o de escritorio (como DriveRead): al ser un modelo Piper `medium` en ONNX de tamaño reducido (repo de 0,1 GB), puede ejecutarse localmente sin conexión en dispositivos con recursos limitados.
- Accesibilidad para personas con discapacidad visual: conversión de texto a voz en inglés para interfaces, documentos o noticias, con latencia baja al ejecutarse en local.
- Generación de contenido para vídeo y pódcast: producción de locuciones narrativas sintéticas sin depender de servicios cloud ni de licencias restrictivas (Apache 2.0).
- Prototipado de asistentes de voz: integración en pipelines Piper (`python -m piper`) para pruebas rápidas de TTS en inglés con una voz consistente.
- Sistemas embebidos y edge computing: al distribuirse en ONNX y con un tamaño de repositorio de 0,1 GB, es viable en Raspberry Pi u otros dispositivos con CPU, sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que uno de los checkpoints (`en_US-gideon-mejor_mos-medium.onnx`) corresponde a la mejor puntuación MOS del entrenamiento de 800 épocas, pero no se proporcionan valores numéricos de MOS ni de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y el formato ONNX de Piper `medium`, la inferencia puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, con un consumo de memoria muy reducido (del orden de cientos de MB), aunque no es necesario.
- Opciones de despliegue: Piper (`piper-tts`, `piper1-gpl`), mediante `python -m piper -m en_US-gideon-mejor_mos-medium.onnx -f out.wav`; también puede integrarse vía ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Hablantes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Gideon (Piper medium) | TTS Piper/VITS, inglés | 22.050 Hz | 1 | Apache 2.0 | Hugging Face (`Dancenteno/voz-gideon-piper`) |
| Piper `ljspeech` (checkpoint base) | TTS Piper/VITS, inglés | 22.050 Hz | 1 | Dominio público (según model card) | `rhasspy/piper-checkpoints` |
| Qwen3-TTS (VoiceDesign) | TTS por descripción textual | no disponible | no disponible | Apache 2.0 | Usado para generar la voz de Gideon |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- Es un modelo TTS de un solo hablante: no permite cambiar de voz ni clonar hablantes.
- Al ser una voz sintética generada con Qwen3-TTS, no imita a ninguna persona real, pero puede presentar artefactos propios de voces generadas y del ajuste fino sobre datos sintéticos.
- La calidad real (MOS) no está cuantificada en la información disponible; el checkpoint "mejor_mos" sugiere una selección interna, pero sin valores publicados.
- No se especifican restricciones adicionales más allá de la licencia Apache 2.0, que permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo no realiza razonamiento, tool calling ni procesamiento de audio de entrada; cualquier uso fuera de TTS en inglés no está soportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-gideon-piper
- Piper (repositorio oficial): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper: `rhasspy/piper-checkpoints` (referenciado en la model card)
- Qwen3-TTS (VoiceDesign, Apache 2.0): referenciado en la model card, sin URL explícita
- Common Voice (CC0): referenciado en la model card, sin URL explícita
- Whisper large-v3: referenciado en la model card, sin URL explícita
