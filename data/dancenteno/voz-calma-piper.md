# Dancenteno/voz-calma-piper

## Resumen

Voz Calma es un modelo de síntesis de voz (text-to-speech) en español desarrollado por Dancenteno, empaquetado en formato Piper `medium` a 22 050 Hz con una única voz. Está diseñado específicamente para la sección Narrativa de la aplicación DriveRead, con un estilo de locución muy tranquila, suave y de entonación pareja, orientado a lectura de concentración y relajación (modo TDA).

El modelo se distribuye como pesos ONNX compatibles con el runtime Piper, lo que permite inferencia local en CPU con baja latencia y sin dependencias de GPU. Su relevancia radica en que ofrece una voz sintética en español con licencia Apache 2.0, entrenada íntegramente con datos sintéticos y clips de dominio público, lo que simplifica su uso comercial y su integración en aplicaciones de lectura asistida.

El repositorio ocupa aproximadamente 0,1 GB e incluye dos checkpoints (el de mejor puntuación automática de calidad y el final tras 800 épocas), junto con una muestra de audio de ejemplo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper `medium` (VITS, text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |
| Frecuencia de muestreo | 22 050 Hz |
| Voces | 1 (voz única) |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper `medium`, una variante de VITS para síntesis de voz extremo a extremo que combina un codificador de texto, un prior variacional y un decodificador neuronal de audio, exportada a ONNX para inferencia eficiente. Se parte del checkpoint en español `davefx` de `rhasspy/piper-checkpoints` y se afina durante 800 épocas.

El proceso de creación de datos fue completamente sintético: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) describiendo el estilo del narrador; después se generaron clips leyendo frases en español de Common Voice (CC0); finalmente se filtraron los clips con Whisper large-v3 antes del ajuste fino. Al tratarse de una voz sintética, no imita a ninguna persona real.

## Capacidades

- Síntesis de voz en español a partir de texto plano, con salida en WAV a 22 050 Hz.
- Estilo de locución específico: voz tranquila, suave y de entonación casi plana, pensada para lectura prolongada.
- Inferencia local en CPU mediante el runtime Piper, sin necesidad de GPU.
- Compatible con el ecosistema `piper-tts` (instalación vía `pip install piper-tts`).
- No soporta tool calling, agentes, visión ni otras modalidades: es exclusivamente un modelo TTS.
- No dispone de modo thinking ni de control de emociones o velocidad más allá de los parámetros estándar de Piper.

## Casos de uso

- Lectura de concentración y relajación en aplicaciones de lectura asistida: la voz está diseñada para modo TDA, con entonación pareja que reduce la carga cognitiva durante sesiones largas de escucha.
- Integración en la app DriveRead (sección Narrativa): el modelo se usa directamente como motor de narración de textos largos, aprovechando su formato ONNX y su bajo consumo de recursos.
- Audiolibros y narración de documentos: al ser una voz neutra y constante, es adecuada para convertir artículos, informes o capítulos en audio reproducible en dispositivos de gama baja.
- Accesibilidad para personas con dificultades de lectura: permite escuchar contenido escrito en español con una voz clara y sin variaciones bruscas de tono.
- Sistemas de aviso y notificaciones en español: su tono calmado encaja en mensajes informativos o de bienestar, donde no se busca urgencia ni énfasis.
- Prototipado de asistentes de voz en local: al ejecutarse en CPU con Piper, sirve para validar pipelines TTS en español sin coste de GPU ni dependencias en la nube.
- Generación de material de estudio o meditación guiada: la ausencia de variación de tono favorece la escucha pasiva y repetitiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que uno de los checkpoints corresponde al punto con mejor puntuación de calidad automática (MOS estimado) y el otro al final del entrenamiento tras 800 épocas, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; Piper ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU de forma nativa.
- Cabe en cualquier equipo consumer: el repositorio ocupa ~0,1 GB y el runtime Piper es ligero.
- Opciones de despliegue: Piper (`piper-tts`, `python -m piper`), con pesos ONNX; no se documentan integraciones con vLLM, TGI ni Ollama (no aplican a TTS).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Voces | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Voz Calma (Dancenteno) | Piper medium (VITS) | es | 1 | Apache 2.0 | ONNX | Hugging Face |
| Checkpoint `davefx` (rhasspy/piper-checkpoints) | Piper | es | múltiples | no disponible | ONNX | GitHub / Hugging Face |
| Qwen3-TTS (VoiceDesign) | TTS generativo | multilingüe | diseño de voz | Apache 2.0 | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Es una voz sintética diseñada con Qwen3-TTS; no imita a ninguna persona real, pero puede heredar sesgos acústicos del modelo generador.
- La entonación casi plana es intencionada; puede resultar monótona en contextos que requieran énfasis o expresividad.
- Solo soporta español (`es`); no hay soporte multilingüe documentado.
- No se han publicado métricas objetivas de calidad (MOS, WER) en la información disponible, por lo que la evaluación cualitativa queda pendiente.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones de los datos de origen (Common Voice CC0 y Qwen3-TTS Apache 2.0).
- Al ser un modelo TTS, no debe esperarse razonamiento, generación de texto ni capacidades de agente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-calma-piper
- Piper (repositorio): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper: https://github.com/rhasspy/piper-checkpoints
