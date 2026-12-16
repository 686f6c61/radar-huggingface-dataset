# BuilderHelm/indic-transcribe-flex-coreml

## Resumen

Indic-Transcribe Flex Core ML + MLX es una conversión optimizada para Apple Silicon del modelo de reconocimiento automático del habla Indic-Transcribe Flex, desarrollado originalmente por Bodhan AI / AI4Bharat. BuilderHelm ha empaquetado el modelo para transcripción offline en el dispositivo (dictado y transcripción de ficheros) dentro de su aplicación ZenVoice, dividiendo la inferencia entre el Neural Engine (encoder, vía Core ML) y la GPU (decoder, vía MLX), ambos con pesos INT8.

El modelo cubre 27 idiomas, con especial foco en lenguas índicas (hindi, tamil, telugu, bengalí, urdu, punyabí, etc.) además de inglés indio y modo Hinglish (hindi romanizado). Es relevante porque demuestra que es posible ejecutar un sistema ASR multilingüe de calidad en hardware de consumo Apple sin conexión a la nube: en un Apple M5 alcanza 37,2× tiempo real con un paquete de 1,28 GB, frente a 8,4× tiempo real y 2,45 GB de la versión FP16 anterior, sin degradación medible de WER.

La ficha describe la build INT8 actual (revisión `main`) y menciona la build FP16 anterior (revisión `fp16`) cuando aporta contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Core ML (Neural Engine) + decoder MLX (GPU); modelo base Indic-Transcribe Flex de Bodhan AI / AI4Bharat |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (funciones del encoder por duración de clip: 3, 5, 10, 15 y 30 segundos) |
| Tipos de cuantizacion | INT8 (encoder Core ML y decoder MLX), frontend FP32; build anterior FP16 |
| Idiomas soportados | 27: as, bgc, bhb, bho, bn, brx, doi, en, gu, hi, hne, kn, kok, ks, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Indic Open Model License (`license: other`, `license_name: indic-open-model-license`) |
| Formato de pesos | `windows.mlpackage` (Core ML INT8), `decoder-int8.safetensors` (MLX INT8), `frontend.mlpackage` (Core ML FP32), `tokenizer.json`, `config.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo es un sistema ASR encoder-decoder. En esta conversión, el encoder se exporta a Core ML con pesos INT8 y se ejecuta en el Neural Engine (`CPU_AND_NE`), mientras que el decoder se exporta a MLX con pesos INT8 y se ejecuta en la GPU. El frontend de extracción de características de audio permanece en FP32 como `frontend.mlpackage`.

Dos optimizaciones destacan en la conversión. Primero, el encoder expone una función por duración de clip (3, 5, 10, 15 y 30 segundos) compartiendo pesos, de modo que un clip de 4 segundos no paga el coste de 30 segundos; además cada función recibe la longitud real del clip para evitar padding en la atención. Segundo, en el decoder key, value y query comparten un único producto matricial y cada paso se planifica en la GPU antes de leer el token anterior.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El tokenizer original y los prompts de idioma se mantienen sin cambios respecto al checkpoint base.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 27 idiomas, con foco en lenguas índicas.
- Transcripción en escritura nativa por idioma (devanagari para hindi, etc.) y modo Hinglish con salida en alfabeto latino.
- Detección automática de idioma si se omite el código de idioma.
- Selección explícita de idioma mediante prompts del tokenizer; bhili y haryanvi requieren selección explícita.
- Modo de salida mixta expuesto por el SDK.
- Ejecución totalmente offline en el dispositivo (on-device), sin envío de audio a la nube.
- Procesamiento por fragmentos de hasta 30 segundos con selección dinámica de función según la duración real del clip.
- No se indica soporte de tool calling, agentes ni visión; es un modelo específico de ASR.

## Casos de uso

- Dictado offline en macOS/iOS: integrado en ZenVoice, permite dictar en hindi, tamil, inglés indio u otros idiomas sin conexión, con latencia muy baja gracias a los 37,2× tiempo real en M5.
- Transcripción de ficheros de audio en lote: el encoder selecciona la función de duración más corta que contiene cada clip, lo que reduce el coste computacional en grabaciones cortas y acelera el procesado masivo de archivos.
- Subtitulado y actas de reuniones en contextos con conectividad limitada: al ejecutarse íntegramente en el dispositivo, es adecuado para entornos sanitarios, jurídicos o rurales donde no se puede enviar audio a servidores externos.
- Aplicaciones de accesibilidad para usuarios de lenguas índicas: transcripción en tiempo real de voz a texto en escritura nativa para personas con discapacidad auditiva o para facilitar la comunicación.
- Procesamiento de contenido Hinglish: el modo romanizado permite transcribir conversaciones mixtas hindi-inglés en alfabeto latino, útil para redes sociales, atención al cliente o análisis de contenido.
- Investigación lingüística y corpus: transcripción de grabaciones de campo en lenguas minoritarias (santali, bodo, dogri, maithili, etc.) con salida en escritura nativa y sin dependencia de servicios en la nube.
- Integración en flujos de trabajo de desarrolladores: el SDK BuilderHelmAudio y el formato Core ML/MLX permiten incrustar el modelo en apps nativas de Apple Silicon para dictado dentro de IDEs, editores o herramientas de productividad.

## Benchmarks y rendimiento

Evaluación sobre 2.000 clips del conjunto de test FLEURS (400 por idioma en hindi, tamil, telugu, bengalí e inglés estadounidense), eliminando mayúsculas y puntuación antes de puntuar:

| Idioma | WER INT8 | WER FP16 |
|---|---:|---:|
| Hindi | 10,98 % | 10,97 % |
| Tamil | 24,05 % | 24,05 % |
| Telugu | 21,74 % | 22,05 % |
| Bengalí | 15,26 % | 15,26 % |
| Inglés (EE. UU.) | 8,37 % | 8,37 % |
| **Todos (2.000 clips)** | **15,20 %** | 15,25 % |

El intervalo de confianza al 95 % para la diferencia es de −0,17 a +0,04 puntos porcentuales, por lo que ambas builds se consideran equivalentes en precisión. En velocidad, la build INT8 alcanza 37,2× tiempo real en un Apple M5, frente a 8,4× de la build FP16.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (Neural Engine para el encoder, GPU para el decoder). No se indica soporte para GPU NVIDIA/AMD ni para CPU x86.
- Tamaño de descarga: 1,28 GB para la build INT8; 2,45 GB para la build FP16 anterior.
- Memoria: no se especifica VRAM/RAM mínima; el tamaño del paquete (1,28 GB) sugiere que cabe holgadamente en equipos Apple Silicon de gama de entrada con 8 GB de memoria unificada, aunque no se confirma en la información disponible.
- Rendimiento medido: 37,2× tiempo real en Apple M5 (INT8); 8,4× tiempo real en Apple M5 (FP16).
- Opciones de despliegue: aplicación ZenVoice (build INT8) y SDK BuilderHelmAudio (carga solo la revisión FP16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato Core ML/MLX.
- Descarga y verificación: `hf download BuilderHelm/Indic-Transcribe-Flex-CoreML --local-dir ...` con comprobación de SHA-256 mediante `manifest.json`.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos ASR (por ejemplo Whisper de OpenAI o modelos de AI4Bharat sin conversión). Los únicos datos comparativos disponibles son entre las dos builds del propio modelo:

| Build | Pesos | Descarga | Velocidad (M5) | Runtime |
|---|---|---:|---:|---|
| INT8 (actual) | Encoder Core ML INT8, decoder MLX INT8, frontend FP32 | 1,28 GB | 37,2× RT | ZenVoice en Apple Silicon |
| FP16 (anterior) | Encoder y decoder Core ML FP16, frontend FP32 | 2,45 GB | 8,4× RT | BuilderHelmAudio en Apple Silicon |

## Limitaciones y advertencias

- La build INT8 solo la carga ZenVoice; BuilderHelmAudio y las versiones de ZenVoice hasta la 1.6.5 usan la revisión FP16, lo que puede provocar incompatibilidades si se integra en versiones antiguas.
- El modelo está restringido a Apple Silicon; no hay builds para otras plataformas en la información disponible.
- Los idiomas bhili y haryanvi requieren selección explícita; la detección automática no los cubre.
- El WER en tamil (24,05 %) y telugu (21,74 %) es notablemente superior al de hindi (10,98 %) e inglés (8,37 %), por lo que la precisión varía considerablemente según el idioma.
- La licencia Indic Open Model License es de tipo "other"; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que debe revisarse `LICENSE.md` antes de desplegar en producción.
- No se han publicado datos sobre sesgos, tasas de alucinación en transcripción (inserciones espurias) ni comportamiento con audio ruidoso o con acentos no nativos.
- El modelo es exclusivamente ASR: no realiza traducción, diarización de hablantes ni puntuación (la evaluación elimina mayúsculas y puntuación antes de puntuar, lo que sugiere que la salida no las incluye de forma fiable).

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML
- Revisión FP16: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML/tree/e0fb867958841bda98cb29ddbed6b47d6ec87ec3
- Modelo base: https://huggingface.co/bodhan-ai/indic-transcribe-flex
- Perfil del autor: https://huggingface.co/BuilderHelm
- Repositorio GitHub: https://github.com/BuilderHelm/BuilderHelmAudio
- ZenVoice (web): https://getzenvoice.com
- ZenVoice (descarga para Mac): https://getzenvoice.com/download
- Licencia: https://huggingface.co/BuilderHelm/Indic-Transcribe-Flex-CoreML/blob/main/LICENSE.md
