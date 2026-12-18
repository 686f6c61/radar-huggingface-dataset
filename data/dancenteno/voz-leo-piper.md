# Dancenteno/voz-leo-piper

## Resumen

Voz Leo es un modelo de síntesis de voz (text-to-speech) para español, desarrollado por el usuario Dancenteno, que implementa una voz infantil masculina de entre 10 y 11 años, descrita como tranquila, clara y amistosa. Está pensada específicamente para la lectura de libros infantiles y cuentos dentro de la aplicación DriveRead.

El modelo sigue el formato Piper (modelo de tamaño `medium`, frecuencia de muestreo de 22 050 Hz y una única voz) y se distribuye en formato ONNX con su fichero de configuración `.onnx.json` asociado. La licencia es Apache 2.0, lo que permite uso comercial y modificación sin restricciones significativas.

Su relevancia radica en que cubre un nicho poco habitual: voces infantiles en español para TTS local y ligero, entrenadas mediante un pipeline sintético (diseño de voz con Qwen3-TTS, generación de clips con frases de Common Voice, filtrado con Whisper large-v3 y ajuste fino de un checkpoint Piper en español). El repositorio tiene un tamaño de 0.0 GB y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (TTS neuronal, modelo `medium`), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`es_ES-leo-mejor_mos-medium.onnx`, `es_ES-leo-ultimo-medium.onnx`) con ficheros `.onnx.json` |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de la familia Piper, en su variante `medium`, con salida a 22 050 Hz y una sola voz. Se parte del checkpoint en español `davefx` de `rhasspy/piper-checkpoints` y se realiza un ajuste fino durante 800 épocas. El repositorio incluye dos checkpoints: `es_ES-leo-mejor_mos-medium.onnx` (el de mejor puntaje MOS) y `es_ES-leo-ultimo-medium.onnx` (el correspondiente al punto final del entrenamiento).

El pipeline de creación de datos es completamente sintético: primero se diseñó la voz con Qwen3-TTS (VoiceDesign, Apache 2.0) mediante una descripción textual ("un niño de 10 a 11 años, tranquilo, que lee una aventura a sus compañeros"); después se generaron clips leyendo frases en español de Common Voice (CC0); finalmente, esos clips se filtraron con Whisper large-v3 antes de usarlos para el ajuste fino. El autor indica explícitamente que es una voz sintética y que no imita a ninguna persona real.

## Capacidades

- Síntesis de voz (text-to-speech) en español a partir de texto plano.
- Voz infantil masculina de 10-11 años, con tono tranquilo y claro, orientada a narración de cuentos.
- Salida de audio a 22 050 Hz en formato WAV mediante la herramienta `piper-tts`.
- Ejecución local y ligera (formato ONNX), apta para entornos sin GPU.
- No incluye tool calling, capacidades de agente, razonamiento multi-paso, visión ni audio de entrada.
- No es un modelo multilingüe: solo soporta español (`es`).

## Casos de uso

- Narración de libros infantiles en aplicaciones móviles o web: el modelo puede leer cuentos completos en español con una voz infantil adecuada al público, integrándose en el flujo de lectura de DriveRead.
- Audiolibros para público infantil: al ser un modelo ONNX ligero, permite generar capítulos en local o en servidores modestos sin depender de APIs externas.
- Contenido educativo para aulas: lectura en voz alta de materiales escolares con una voz cercana a la de los propios alumnos.
- Accesibilidad para niños con dificultades lectoras: conversión de texto a voz en aplicaciones de apoyo a la lectura.
- Prototipado rápido de aplicaciones TTS: la instalación con `pip install piper-tts` y una única línea de comando permite generar audio de prueba en segundos.
- Generación de contenido para vídeos o podcasts infantiles: producción de locuciones sintéticas sin coste por carácter ni dependencia de servicios en la nube.
- Pruebas de integración en pipelines de audio: al distribuirse como ONNX con su `.onnx.json`, se puede integrar en servidores de inferencia locales o en contenedores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona que `es_ES-leo-mejor_mos-medium.onnx` es el checkpoint con mejor puntaje MOS, pero no se incluyen valores numéricos de MOS, WER ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo Piper `medium` en ONNX, la inferencia es viable en CPU sin GPU dedicada.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer (incluso integradas), aunque no se aportan cifras concretas.
- Opciones de despliegue: `piper-tts` (Python, `python -m piper`), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voz Leo (Dancenteno) | Piper `medium` (ONNX) | es | 22 050 Hz | Apache 2.0 | Hugging Face, 0 descargas |
| Checkpoint `davefx` de `rhasspy/piper-checkpoints` | Piper (base del ajuste fino) | es | no disponible | no disponible en la informacion proporcionada | rhasspy/piper-checkpoints |
| Qwen3-TTS (VoiceDesign) | TTS generativo | multilingüe | no disponible | Apache 2.0 | Usado para diseñar la voz |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una voz sintética generada con Qwen3-TTS y clips sintéticos filtrados con Whisper; no imita a ninguna persona real, pero puede heredar sesgos o artefactos del pipeline sintético.
- Riesgo de alucinación o artefactos de pronunciación: al ser un modelo TTS ajustado con datos sintéticos, puede producir entonación o pronunciación imperfecta en palabras poco frecuentes o nombres propios.
- Solo soporta español (`es`); no hay soporte multilingüe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks objetivos (MOS, WER) ni comparativas con otras voces infantiles en español.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia de los datos de Common Voice (CC0) y del checkpoint base `davefx` antes de desplegar en producción.
- El tamaño del repo se indica como 0.0 GB, lo que puede reflejar un problema de carga o metadatos incompletos; conviene verificar los ficheros reales antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Dancenteno/voz-leo-piper
- Piper (repositorio oficial): https://github.com/OHF-voice/piper1-gpl
- Checkpoints Piper: `rhasspy/piper-checkpoints`
- Common Voice (dataset de frases en español, CC0): https://commonvoice.mozilla.org/
- Qwen3-TTS (VoiceDesign, Apache 2.0): no disponible en la informacion proporcionada
