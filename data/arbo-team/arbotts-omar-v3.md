# arbo-team/arbotts-omar-v3

## Resumen

ArboTTS v3.1 Omar es un modelo de síntesis de voz (text-to-speech) bilingüe indonesio-inglés desarrollado por arbo-team, diseñado específicamente para manejar code-switching (alternancia de idiomas dentro de una misma frase) con voz masculina. Está construido sobre la arquitectura Piper VITS a 22,05 kHz y se distribuye como un único archivo ONNX en precisión FP32 de 60,57 MB, lo que lo hace extremadamente ligero y apto para ejecución en CPU sin GPU.

El modelo resuelve un problema concreto: la síntesis de voz natural en indonesio con inserciones frecuentes de términos en inglés, un patrón habitual en contextos técnicos y profesionales de Indonesia. Su relevancia actual radica en que combina licencia Apache-2.0 (sin restricciones comerciales), un tamaño reducido que permite despliegue en dispositivos de bajo recursos y una velocidad de inferencia de aproximadamente 30 veces tiempo real en CPU estándar (RTF 0,033 con 4 hilos).

El modelo se entrenó mediante fine-tuning sobre un corpus sintético de 3.447 clips bilingües (3,952 horas) generados bajo licencia Apache-2.0 y filtrados con SpeechMOS UTMOS y verificación con Whisper small en CUDA. La versión 3.1 mejora a la v2.7 anterior (que tenía licencia CC BY-NC-SA 4.0) tanto en calidad como en condiciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Piper VITS (text-to-speech, 22,05 kHz) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantización | FP32 ONNX (60,57 MB); no se documentan otras |
| Idiomas soportados | Indonesio (id) e inglés (en), con code-switching id-en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`arbotts_v3_omar_fp32.onnx`) + JSON de configuración |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Piper VITS, un sistema TTS end-to-end basado en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) que combina un encoder de texto, un prior variacional y un decoder generativo con discriminadores adversarios. Opera a una frecuencia de muestreo de 22,05 kHz y consume identificadores de fonemas bilingües (`dataset_type=phoneme_ids`) específicos de ArboTTS.

El checkpoint base es de dominio público (`rhasspy/piper-checkpoints`, `en/en_US/ljspeech/medium/lj-med_1000.ckpt`). El fine-tuning se realizó sobre 3.447 clips sintéticos bilingües (3,952 horas: 2.397 en indonesio y 1.050 en code-switching indonesio-inglés), generados bajo licencia Apache-2.0 y filtrados con SpeechMOS UTMOS (umbral ≥ 3,20, media 3,9541) y verificación con Whisper small en CUDA. El checkpoint seleccionado fue `epoch=1085-val_mos=3.3377.ckpt`, elegido mediante un bakeoff objetivo de 120 enunciados. No se documenta uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz masculina en indonesio e inglés con soporte nativo de code-switching id-en dentro de una misma frase.
- Generación de audio a 22,05 kHz en formato WAV mediante la librería `arbotts` o carga directa del archivo ONNX.
- Inferencia en CPU con RTF 0,033 (aproximadamente 30 veces tiempo real) usando 4 hilos.
- Latencia de 123–241 ms en CPU de 4 hilos.
- Integración mediante la librería Python `arbotts` (`ArboTTS(tier="omar")` o carga directa con `model_path` y `config_path`).
- Verificación de integridad mediante checksums SHA-256 publicados para los archivos ONNX y JSON.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (no aplica a un modelo TTS).

## Casos de uso

- Atención al cliente automatizada en Indonesia: el modelo puede generar respuestas habladas en indonesio con términos técnicos en inglés (por ejemplo, "deploy", "meeting", "production") sin cambiar de voz ni de modelo, gracias a su soporte nativo de code-switching.
- Sistemas de megafonía y avisos en entornos profesionales: anuncios en oficinas, fábricas o aeropuertos donde se mezclan instrucciones en indonesio con terminología inglesa, con latencia inferior a 250 ms en CPU.
- Integración en IVR y centralitas telefónicas: al ejecutarse en CPU con RTF 0,033, puede desplegarse en servidores sin GPU y atender múltiples llamadas concurrentes con recursos modestos.
- Accesibilidad y lectura de contenidos: conversión de artículos técnicos o documentación en indonesio-inglés a audio para usuarios con discapacidad visual, aprovechando el tamaño reducido del modelo (60,57 MB) para despliegue en dispositivos edge.
- Generación de contenido educativo y e-learning: narración de cursos de programación o tecnología en Indonesia, donde el vocabulario técnico en inglés es habitual, manteniendo coherencia de voz masculina.
- Prototipado rápido de asistentes de voz: al requerir solo `pip install` de la librería `arbotts` y un archivo ONNX de 60 MB, permite validar flujos de voz en cuestión de minutos sin infraestructura GPU.
- Evaluación comparativa de TTS: el modelo forma parte del benchmark abierto ARBO-TTS-Bench-ID, lo que permite reproducir y comparar resultados con otras voces bajo las mismas condiciones.

## Benchmarks y rendimiento

Evaluación sobre ARBO-TTS-Bench-ID (120/120 enunciados, 12 categorías de estrés en indonesio y bilingüe, `faster-whisper` small en CUDA, SpeechMOS `utmos22_strong`, CPU con 4 hilos, intervalo de confianza bootstrap al 95%):

| Modelo | Licencia | UTMOS ↑ | WER Best ↓ | CER Best ↓ | DSP Pass ↑ | Anomaly ↓ | Mean RTF ↓ |
|---|---|---|---|---|---|---|---|
| ArboTTS v3.1 Omar FP32 | Apache-2.0 | 3,241 [3,199; 3,280] | 20,53% [17,90%; 23,10%] | 5,15% [4,31%; 5,93%] | 100,0% | 0,0% | 0,033 |
| Legacy ArboTTS v2.7 Omar FP32 | CC BY-NC-SA 4.0 | 3,019 [2,968; 3,073] | 24,44% [21,67%; 27,36%] | 6,40% [5,53%; 7,26%] | 100,0% | 0,0% | 0,037 |

Datos adicionales publicados:

- UTMOS medio en 5 frases held-out de code-switching indonesio-inglés: 3,4350 (pico de 3,8194).
- Categoría `01_code_switching_tech`: WER reducido de 39,89% a 23,97% (casi 16 puntos porcentuales).
- Categoría `09_scientific_medical_legal`: WER reducido de 35,79% a 19,69% (16,1 puntos porcentuales).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecución en CPU. El archivo ONNX ocupa 60,57 MB en disco y en memoria.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. No se documentan requisitos de GPU.
- Cabe en cualquier CPU consumer moderna; el rendimiento publicado (RTF 0,033) se midió con 4 hilos de CPU.
- Opciones de despliegue: librería Python `arbotts` (instalación vía `pip install git+https://github.com/ARBO-TEAM/arboTTS.git`), carga directa del archivo ONNX con `model_path` y `config_path`, o cualquier runtime compatible con ONNX.
- Latencia y throughput: 123–241 ms de latencia y RTF 0,033 (aproximadamente 30 veces tiempo real) en CPU con 4 hilos, según datos del autor.

## Comparativa con modelos similares

| Modelo | Licencia | Idiomas | Tamaño | UTMOS (benchmark) | WER Best | RTF |
|---|---|---|---|---|---|---|
| ArboTTS v3.1 Omar FP32 | Apache-2.0 | id, en (code-switching) | 60,57 MB ONNX | 3,241 | 20,53% | 0,033 |
| Legacy ArboTTS v2.7 Omar FP32 | CC BY-NC-SA 4.0 | id, en (code-switching) | no disponible | 3,019 | 24,44% | 0,037 |
| ArboTTS Nina v3 (voz femenina) | Apache-2.0 | id, en (code-switching) | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa publicada es frente a la versión anterior del mismo modelo (v2.7), que además tenía licencia no comercial. La voz femenina complementaria (Nina v3) se ofrece bajo la misma licencia Apache-2.0, pero no se han publicado sus métricas en la información disponible. No se dispone de comparativas con otros modelos TTS de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- Solo se documenta una voz masculina (Omar); para voz femenina debe usarse el modelo complementario `arbo-team/arbotts-nina-v3`.
- El corpus de entrenamiento es completamente sintético (3.447 clips), lo que puede introducir sesgos propios del generador utilizado para crear los datos.
- El WER medio de 20,53% en el benchmark indica que, aunque la inteligibilidad es razonable, existen errores de pronunciación o transcripción en categorías de estrés (especialmente code-switching técnico y terminología científica, médica o legal).
- No se documentan métricas de naturalidad subjetiva (MOS humano); las evaluaciones se basan en UTMOS y Whisper, que son métricas automáticas.
- El modelo está limitado a indonesio e inglés; no soporta otros idiomas.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en dominios no cubiertos por el benchmark.
- No se documenta soporte para control de prosodia, emoción, velocidad ni SSML; las capacidades de control expresivo no están disponibles en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/arbotts-omar-v3
- Repositorio GitHub: https://github.com/ARBO-TEAM/arboTTS
- Release v3.1.0: https://github.com/ARBO-TEAM/arboTTS/releases/tag/v3.1.0
- Voz femenina complementaria: https://huggingface.co/arbo-team/arbotts-nina-v3
- Benchmark abierto: https://github.com/ARBO-TEAM/arbo-tts-bench-id
