# Dancenteno/voz-lily-piper

## Resumen

Voz Lily es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Dancenteno, distribuido en formato Piper `medium` a 22.050 Hz y con un único hablante. Se trata de una voz infantil sintética diseñada para representar a una niña de unos 8 años, de tono alegre y curioso, pensada específicamente para la sección de cuentos infantiles en inglés de la aplicación DriveRead.

El modelo se construye sobre la arquitectura Piper (familia VITS optimizada para inferencia ONNX) y se fine-tunea desde el checkpoint de dominio público `ljspeech` de `rhasspy/piper-checkpoints` durante 800 épocas. La voz se generó de forma sintética con Qwen3-TTS (VoiceDesign, Apache 2.0) a partir de una descripción textual, sin imitar a ninguna persona real, y las muestras de entrenamiento se filtraron con Whisper large-v3.

Su relevancia es acotada: no es un modelo generalista, sino un artefacto de nicho con 0 descargas y 0 likes en el momento de la ficha, publicado bajo Apache 2.0 y orientado a despliegues ligeros de TTS en aplicaciones de lectura infantil. Su interés práctico reside en la licencia permisiva, el formato ONNX listo para producción y la posibilidad de ejecutarse en CPU con latencia baja.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (familia VITS, texto a voz), modelo `medium` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a TTS) |
| Tipos de cuantizacion | Modelo ONNX ya exportado; no se documentan variantes cuantizadas adicionales |
| Idiomas soportados | Inglés (`en`, variante `en_US`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`) |

Ficheros incluidos en el repositorio: `en_US-lily-mejor_mos-medium.onnx` y `en_US-lily-ultimo-medium.onnx`, cada uno con su `.onnx.json` asociado. Corresponden respectivamente al checkpoint con mejor puntuación MOS y al checkpoint final de las 800 épocas de entrenamiento.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Piper, derivada de VITS, con un checkpoint `medium` y una frecuencia de muestreo de 22.050 Hz para un único hablante. La inferencia se sirve mediante el runtime `piper-tts` (paquete `piper-tts`, distribuciones OHF-voice/piper1-gpl) o el proyecto original `rhasspy/piper`.

El proceso de construcción consta de cuatro pasos documentados por el autor:
1. Diseño de la voz con Qwen3-TTS (modo VoiceDesign, licencia Apache 2.0) a partir de una descripción textual: una niña alegre, curiosa, de unos 8 años.
2. Generación de clips leyendo frases en inglés procedentes de Common Voice (CC0) con esa voz.
3. Filtrado de los clips con Whisper large-v3.
4. Fine-tuning de un modelo Piper `medium` desde el checkpoint público `ljspeech` de `rhasspy/piper-checkpoints`, durante 800 épocas.

No se especifica el número de tokens, el tamaño exacto del dataset resultante tras el filtrado ni si hubo etapas de RLHF o DPO (no proceden en un modelo TTS de este tipo). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de Piper.

## Capacidades

- Síntesis de voz en inglés (`en_US`) con una voz infantil femenina sintética (niña de unos 8 años).
- Un único hablante (single speaker).
- Generación de audio a 22.050 Hz en formato WAV mediante `piper-tts`.
- Ejecución en CPU, sin necesidad de GPU, gracias a la exportación ONNX.
- Aplicable a lectura de cuentos infantiles y narración de textos largos.
- No es un modelo de lenguaje: no realiza generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni agentes multi-paso.
- No se documentan capacidades multilingües más allá del inglés.

## Casos de uso

- Narración de cuentos infantiles en inglés: el modelo genera audio de un cuento completo mediante el runtime `piper-tts`, con la voz infantil definida, para integrarlo en la sección infantil de una app de lectura como DriveRead.
- Lectura asistida en aplicaciones móviles: al ser un modelo ONNX de tamaño `medium`, puede ejecutarse en dispositivo o en CPU de servidor, permitiendo que la app reproduzca texto en voz alta sin depender de APIs externas.
- Audiolibros y contenido educativo para niños: la licencia Apache 2.0 permite empaquetar el modelo en productos comerciales de edición de libros infantiles o plataformas de aprendizaje de inglés.
- Generación de audios para material didáctico de inglés como segunda lengua (ESL/EFL), aprovechando la voz infantil para ejercicios de listening.
- Prototipado de asistentes o personajes infantiles en videojuegos y juguetes conectados, donde se requiere una voz sintética con licencia permisiva y sin derechos sobre personas reales.
- Procesado por lotes de gran cantidad de textos en inglés para convertirlos en audio offline, ya que Piper ofrece un throughput alto en CPU con memoria reducida.
- Integración en pipelines de CI/CD o servicios backend que generen audios bajo demanda, usando el formato `medium` con 22.050 Hz como compromiso entre calidad y peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor indica únicamente que existe un checkpoint con mejor puntuación MOS (`en_US-lily-mejor_mos-medium.onnx`) frente al checkpoint final de entrenamiento (`en_US-lily-ultimo-medium.onnx`), pero no aporta valores numéricos de MOS ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo Piper `medium` en ONNX y ejecutarse en CPU, no requiere VRAM.
- GPU recomendadas: no se documentan requisitos de GPU. Funciona en CPU; opcionalmente podría ejecutarse en cualquier GPU con runtime ONNX.
- Compatibilidad con GPU de consumo: sí, aunque en la práctica está pensado para CPU.
- Opciones de despliegue:
  - `piper-tts` (pip install piper-tts) mediante `python -m piper -m en_US-lily-mejor_mos-medium.onnx -f out.wav`.
  - Piper original (`rhasspy/piper`).
  - Integración mediante ONNX Runtime en aplicaciones personalizadas.
  - No aplica vLLM, llama.cpp ni TGI: es un modelo TTS, no un LLM.
- Latencia y throughput: no disponibles; no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / formato | Idioma | Licencia | Nota |
|---|---|---|---|---|---|
| Voz Lily (Dancenteno/voz-lily-piper) | TTS Piper `medium` | ONNX, 22.050 Hz | Inglés | Apache 2.0 | Voz infantil sintética para cuentos |
| Piper `ljspeech` (rhasspy/piper-checkpoints) | TTS Piper `medium` | ONNX | Inglés | Dominio público (según indica el autor) | Checkpoint base del que parte este fine-tuning; voz adulta |
| Voz generada con Qwen3-TTS VoiceDesign | TTS de referencia | No disponible | Multilingüe | Apache 2.0 | Se usó solo para diseñar la voz, no como modelo de producción |
| Alternativas de TTS en inglés bajo Apache 2.0 | TTS | No disponible | Inglés | Apache 2.0 | No se dispone de datos de comparación en la información proporcionada |

No se dispone de comparaciones cuantitativas con otros modelos TTS en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser una voz sintética generada con Qwen3-TTS, podría heredar sesgos del sistema de generación de voz; el autor aclara que no imita a ninguna persona real.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero un modelo TTS puede producir errores de pronunciación o prosodia en entradas fuera de dominio; el filtrado con Whisper large-v3 mitiga parcialmente la calidad del dataset, no la inferencia.
- Limitaciones de idioma: solo inglés (`en_US`). No es capaz de sintetizar correctamente otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. Conviene verificar las licencias de los componentes usados en la generación de datos (Common Voice CC0, checkpoint `ljspeech` de dominio público según el autor, Qwen3-TTS Apache 2.0).
- Caveat importante para producción: el modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado el 2026-12-31. No hay evidencia pública de uso, validación independiente ni métricas MOS publicadas. Conviene evaluación propia antes de integrarlo en producción.
- No se proporcionan métricas de calidad, ni curvas de entrenamiento, ni el número de horas de audio usado, cota que afecta a la fiabilidad de la qualità vocal.
- El repositorio incluye dos checkpoints que podrían diferir en calidad; no se especifica cuál se recomienda usar para producción aparte del nombre (`mejor_mos` sugiere mejor calidad percibida).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dancenteno/voz-lily-piper
- Piper (OHF-voice/piper1-gpl): https://github.com/OHF-voice/piper1-gpl
- Checkpoints de Piper (rhasspy/piper-checkpoints): https://huggingface.co/rhasspy/piper-checkpoints
- Proyecto Piper en GitHub (rhasspy/piper): https://github.com/rhasspy/piper
- Qwen3-TTS (referencia de la herramienta de diseño de voz): no disponible en los enlaces proporcionados
- Common Voice (datos CC0): https://commonvoice.mozilla.org
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3
