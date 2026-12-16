# litert-community/granite-speech-5.0-2b

## Resumen

Granite-speech-5.0-2b (conversión LiteRT-LM) es la adaptación para dispositivos de borde del modelo de voz de IBM granite-speech-5.0-2b, un modelo compacto de reconocimiento automático del habla (ASR) y traducción de voz multilingüe. Lo publica la comunidad litert-community dentro del ecosistema LiteRT-LM de Google AI Edge, y convierte el modelo original de IBM a un formato `.litertlm` ejecutable en móviles y hardware de borde mediante LiteRT-LM.

El modelo integra un codificador de voz conformer de 16 capas, un query transformer de 2 capas con ventana y un modelo de lenguaje Granite de 40 capas derivado de un checkpoint intermedio de granite-4.0-1b-base, sumando unos 2,3 mil millones de parámetros. Acepta audio a 16 kHz y devuelve transcripciones o traducciones en inglés, francés, alemán, español, portugués y japonés (con traducción adicional de inglés a italiano y mandarín).

Su relevancia actual reside en que demuestra que un sistema ASR de calidad puede ejecutarse íntegramente en un smartphone: en un Galaxy S26 transcribe un clip de 9,9 segundos en 2,47 s, con el primer texto a los 1,21 s, con el modelo de lenguaje y el codificador de audio en la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador conformer de 16 capas + query transformer de 2 capas + LLM Granite de 40 capas (base granite-4.0-1b-base) |
| Parametros totales | ~2,3 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (`_ekv2048.litertlm`) o 4.096 tokens (`granite-speech-5.0-2b.litertlm`) |
| Tipos de cuantizacion | Pesos int8 (una escala por canal de salida) en el LLM; float16 en el codificador de audio |
| Idiomas soportados | Inglés, francés, alemán, español, portugués y japonés (traducción también a italiano y mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base también se publica en GGUF y ONNX |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de tres etapas: un front end log-mel alimenta un codificador conformer de 16 capas que procesa ventanas de audio de 24 s (en el archivo `_ekv2048`) o 36 s (en el archivo principal); un query transformer de 2 capas con ventana convierte cada 0,3 s de salida del codificador en 3 embeddings (10 por segundo de audio); y un modelo de lenguaje Granite de 40 capas, inicializado desde un checkpoint intermedio de granite-4.0-1b-base, genera el texto. La conversión la realizó litert-community con litert-torch 0.10.0 y litert-lm-builder 0.19.1 para LiteRT-LM 0.19.1.

Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La optimización destacable de esta conversión es la reescritura del grafo de prefill/decode para GPU (tensores de rango 4 o menos, sin `GATHER_ND`, pesos float16 calculados en float32), que elevó la decodificación del LLM de 15,0 a 25,9 tokens/s tras un prefill de 1.024 tokens en un Galaxy S26.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe con puntuación y mayúsculas.
- Traducción de voz: inglés a francés, alemán, español, portugués, japonés, italiano y mandarín.
- Entrada de audio de 16 kHz con segmentos de hasta ~2 minutos (recomendación de la model card original).
- Instrucciones en texto junto al audio para controlar la tarea (por ejemplo, "transcribe the speech with proper punctuation and capitalization").
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, con soporte de GPU y CPU.
- Plantilla de chat que renderiza el prompt `USER: <|audio|>{instruction}\n ASSISTANT:` y token de parada `<|end_of_text|>` (100257).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- Transcripción de reuniones y notas de voz en el móvil: el modelo procesa clips de hasta ~2 minutos con latencia de ~1,2 s al primer texto, lo que permite dictado y transcripción casi en tiempo real sin enviar audio a la nube.
- Subtitulado y traducción en directo: al soportar traducción de inglés a siete idiomas, puede integrarse en apps de viaje o accesibilidad que muestren subtítulos traducidos en el dispositivo.
- Atención al cliente por voz en kioscos o terminales: la inferencia local evita costes de API y problemas de privacidad al no transmitir grabaciones fuera del dispositivo.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: transcripción local de conversaciones en español, francés o alemán en tiempo real sobre hardware de gama alta.
- Procesamiento de audio en entornos sin conectividad: dispositivos industriales o de campo que necesitan transcribir informes de voz sin acceso a red.
- Prototipado de asistentes de voz en Android: al usar LiteRT-LM, se integra directamente en el ecosistema de Google AI Edge para pruebas en dispositivos reales.
- Análisis de llamadas o entrevistas en borde: con la ventana de 4.096 tokens del archivo principal se pueden transcribir segmentos de hasta ~5 minutos (234–307 s según la longitud de la respuesta).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, WER, BLEU, etc.) en la información disponible. Sí se publican mediciones de rendimiento en dispositivo:

| Metrica | `_ekv2048.litertlm` (GPU) | `_ekv2048.litertlm` (CPU) | `granite-speech-5.0-2b.litertlm` (GPU) | `granite-speech-5.0-2b.litertlm` (CPU) |
|---|---|---|---|---|
| Primer texto (clip 9,9 s, Galaxy S26) | 1,21 s | 1,44 s | 3,83 s | 5,16 s |
| Transcripción completa (clip 9,9 s) | 2,47 s | 3,08 s | 5,87 s | 7,65 s |
| Decodificación del LLM (prefill 1.024 tokens) | 25,9 tokens/s | no disponible | 15,0 tokens/s (archivo anterior) | no disponible |

Las mediciones de `_ekv2048.litertlm` son del 2026-11-18; las de `granite-speech-5.0-2b.litertlm` del 2026-11-07, con un archivo anterior al reemplazo del 2026-11-17.

## Requisitos de hardware

- VRAM/tamaño en disco: el archivo `_ekv2048.litertlm` ocupa 2,82 GB y el archivo principal 2,85 GB; ambos incluyen codificador de audio, LLM int8 y tabla de embeddings.
- GPU recomendadas: el caso de referencia es un Galaxy S26 (GPU móvil); no se especifican GPU de escritorio en la información disponible.
- Cabe en GPU de consumo: sí, en términos de tamaño (2,8 GB), aunque el runtime LiteRT-LM está orientado a dispositivos de borde y Android, no a GPUs de escritorio.
- Opciones de despliegue: LiteRT-LM 0.19.0 a 0.19.2 (el archivo reemplazado el 2026-11-17 solo se probó con esas versiones); el modelo base de IBM ofrece GGUF (llama.cpp/Ollama) y ONNX.
- Latencia y throughput: ver tabla de benchmarks; en Galaxy S26, ~2,5 s para un clip de 9,9 s con `_ekv2048` en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| granite-speech-5.0-2b (LiteRT-LM) | ~2,3 B | 2.048 o 4.096 tokens | 6 idiomas ASR + 2 de traducción | Apache 2.0 | LiteRT-LM (borde) |
| granite-speech-5.0-2b (original IBM) | ~2,3 B | no disponible | mismos | Apache 2.0 | PyTorch, GGUF, ONNX |
| Whisper large-v3 (referencia de la categoría) | ~1,55 B | 30 s por ventana | ~99 idiomas | MIT | múltiples runtimes |
| Whisper small | ~244 M | 30 s por ventana | ~99 idiomas | MIT | múltiples runtimes |

Nota: los datos de Whisper se incluyen como referencia general de la categoría; no provienen de la información proporcionada en esta búsqueda y deben verificarse antes de usarse en una decisión técnica. La ventaja diferencial de esta conversión es la ejecución nativa en LiteRT-LM con latencias medidas en smartphone, algo que no ofrecen las alternativas de la tabla.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo de lenguaje acoplado a ASR, puede generar texto plausible no presente en el audio, especialmente con ruido o acentos no cubiertos.
- Limitación de contexto: el archivo `_ekv2048` solo admite ~116–152 s de audio por mensaje (según la longitud de la respuesta); para más de ~2 minutos hay que usar el archivo de 4.096 tokens, con mayor latencia.
- El archivo `granite-speech-5.0-2b.litertlm` reemplazado el 2026-11-17 solo se ha probado con LiteRT-LM 0.19.0–0.19.2; versiones anteriores no están verificadas.
- El codificador de audio del archivo principal es solo CPU, lo que explica su mayor latencia frente a `_ekv2048`.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base de IBM.
- El modelo está pensado para segmentos cortos (recomendación de ~2 minutos); el procesamiento de audio largo requiere troceado manual.
- Solo se soportan seis idiomas de reconocimiento; el rendimiento en idiomas no listados no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-speech-5.0-2b
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- Versión GGUF: https://huggingface.co/ibm-granite/granite-speech-5.0-2b-GGUF
- Versión ONNX: https://huggingface.co/ibm-granite/granite-speech-5.0-2b-ONNX
- Checkpoint base del LLM: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
