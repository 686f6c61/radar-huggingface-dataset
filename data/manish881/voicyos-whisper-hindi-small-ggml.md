# Manish881/voicyos-whisper-hindi-small-ggml

## Resumen

VoicyOS Whisper Hindi Small GGML q5_1 es una conversión cuantizada del modelo de reconocimiento automático del habla (ASR) `vasista22/whisper-hindi-small`, un fine-tuning de Whisper Small de OpenAI especializado en hindi. Lo publica el usuario Manish881 y está pensado para inferencia offline con `whisper.cpp`, en concreto para el motor de dictado en hindi de VoicyOS Android.

El repositorio no contiene entrenamiento nuevo: es únicamente una conversión de formato (safetensors a GGML f16) y posterior cuantización a `q5_1`, lo que reduce el peso del fichero a unos 190 MB (0,2 GB en el repo). Al estar en formato GGML y con esa huella, el modelo puede ejecutarse en dispositivos móviles y CPU sin GPU dedicada, lo que lo hace relevante para aplicaciones de dictado y transcripción en local con requisitos de privacidad o conectividad limitada.

La arquitectura subyacente es Whisper Small (transformer encoder-decoder con atención, aproximadamente 244 millones de parámetros en su versión original), adaptada al hindi mediante fine-tuning. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | No disponible en la ficha (Whisper Small tiene ~244 M en su versión original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | GGML q5_1 (fichero `ggml-hindi-small-q5_1.bin`, 190.085.487 bytes) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache-2.0 (arquitectura Whisper original bajo MIT) |
| Formato de pesos | GGML (conversión desde safetensors de Hugging Face) |

## Arquitectura y entrenamiento

El modelo base es `vasista22/whisper-hindi-small`, un fine-tuning de Whisper Small de OpenAI realizado por Vasista Sai Lodagala en el marco del Whisper fine-tuning sprint. Whisper es una arquitectura transformer encoder-decoder entrenada para transcripción y traducción de voz, que opera sobre espectrogramas de audio en ventanas de 30 segundos. El fine-tuning adapta el modelo al hindi, idioma para el que el Whisper original tiene cobertura limitada.

Esta ficha concreta no añade entrenamiento: el autor del repositorio ha ejecutado `convert-h5-to-ggml.py` de whisper.cpp para pasar los safetensors a GGML f16 y después `whisper-quantize` con el método `q5_1`. La revisión upstream utilizada es `fb4a24afc20c42906deed31c3689e4be31da41fe`. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO en la información disponible.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, con salida de texto transcrito.
- Inferencia offline mediante `whisper.cpp`, sin dependencia de servicios en la nube.
- Ejecución en CPU y dispositivos móviles gracias al formato GGML y a la cuantización q5_1.
- Procesamiento de audio de 16 kHz (el ejemplo de uso emplea `audio_16k.wav`).
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio generativo ni modo de razonamiento en la información disponible.

## Casos de uso

- Dictado en aplicaciones Android: integrado en VoicyOS para convertir voz en texto en hindi sin conexión, aprovechando el tamaño reducido del fichero GGML (190 MB) y la ejecución en CPU.
- Transcripción de notas de voz en local: procesar grabaciones de 16 kHz en un portátil o servidor sin GPU, con `whisper-cli -m ggml-hindi-small-q5_1.bin -l hi -nt -f audio_16k.wav`.
- Subtitulado de contenido en hindi: generar transcripciones de vídeos o pódcasts en hindi para posterior edición o publicación.
- Asistentes de voz para atención al cliente en hindi: transcripción de consultas telefónicas o mensajes de voz en entornos con requisitos de privacidad que impiden enviar audio a la nube.
- Herramientas de accesibilidad: conversión de voz a texto para usuarios con discapacidad auditiva en contextos de habla hindi.
- Procesamiento por lotes de archivos de audio: transcripción masiva de grabaciones almacenadas en un servidor con CPU, usando el binario de whisper.cpp en un pipeline automatizado.
- Investigación en ASR de bajos recursos: punto de partida cuantizado para evaluar el rendimiento del fine-tuning en hindi con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el formato GGML; el fichero pesa 190 MB y puede ejecutarse en CPU. En GPU, el consumo de memoria sería del orden de unos cientos de MB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y dispositivos móviles.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria libre, aunque no hay datos oficiales.
- Opciones de despliegue: `whisper.cpp` (librería declarada en el repo); el ejemplo de uso emplea `whisper-cli`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoicyOS Whisper Hindi Small GGML q5_1 | No disponible (~244 M en Whisper Small) | No disponible (ventanas de 30 s) | Hindi | Apache-2.0 | GGML q5_1 |
| vasista22/whisper-hindi-small | No disponible (~244 M en Whisper Small) | No disponible (ventanas de 30 s) | Hindi | Apache-2.0 | Safetensors |
| Whisper Small (OpenAI) | ~244 M | No disponible (ventanas de 30 s) | Multilingüe | MIT | Varios (incluido GGML) |

La diferencia principal frente al modelo base es el formato y la cuantización: el GGML q5_1 reduce el tamaño y permite ejecución en CPU y móvil, a costa de una posible pérdida de precisión no cuantificada en la información disponible.

## Limitaciones y advertencias

- Solo soporta hindi (`hi`); no está pensado para otros idiomas.
- Al ser una cuantización q5_1, puede degradar la precisión de transcripción respecto al modelo en safetensors; no se documenta la magnitud de esa degradación.
- No se han publicado benchmarks ni evaluaciones de calidad en la información disponible, por lo que el rendimiento real es desconocido.
- Riesgo de alucinación y errores de transcripción inherente a los modelos Whisper, especialmente con audio ruidoso o acentos no representados en el fine-tuning.
- El modelo está orientado a dictado y ASR; no ofrece traducción, razonamiento ni otras capacidades.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar también la licencia MIT de la arquitectura Whisper original.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan sesgos específicos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Manish881/voicyos-whisper-hindi-small-ggml
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Repositorio Whisper de OpenAI: no disponible en la información proporcionada.
