# audio-cpp/DITTO-GGUF

## Resumen

DITTO-GGUF es la distribución en formato GGUF del modelo DITTO (Digital Talking-head Toolkit) de Ant Group, un sistema de animación de retratos guiado por audio. El modelo original, alojado en `digital-avatar/ditto-talkinghead`, toma una imagen o vídeo de referencia de una persona y una pista de audio, y genera fotogramas de vídeo en los que el retrato articula la boca y la expresión facial en sincronía con la locución. No sintetiza voz: produce vídeo a partir de audio.

Esta variante, publicada por el usuario `audio-cpp`, empaqueta todos los componentes necesarios (HuBERT para extracción de características de audio, difusión de movimiento, renderizado de retrato, análisis facial y acondicionamiento ocular) en un único fichero GGUF que se ejecuta nativamente en el runtime C++ [audio.cpp](https://github.com/0xShug0/audio.cpp). Con 576 millones de parámetros y un repositorio de 2,2 GB, está pensada para inferencia local en GPU de consumo, con soporte de streaming y backend CUDA (incluido un renderizador cuDNN/F16).

Su relevancia radica en que traslada un pipeline de talking-head de varios modelos interdependientes a un único artefacto portable, reproducible y ejecutable sin descargas adicionales, lo que simplifica el despliegue en producción y la experimentación offline. La licencia es mixta: el código de DITTO es Apache-2.0, pero los pesos de InsightFace incluidos están restringidos a investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: HuBERT (audio) + difusión de movimiento + renderizador de retrato con convoluciones (no es un transformer monolítico) |
| Parámetros totales | 576.361.783 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vídeo); ventana de movimiento de 80 fotogramas con solapamiento de 10, requiere ~3,2 s de audio inicial en streaming |
| Tipos de cuantización | F16 (1,204 GiB) y Q8_0 mixta (0,878 GiB) |
| Idiomas soportados | no disponible (independiente del idioma; depende del audio de entrada) |
| Licencia | apache-2.0-and-third-party-model-terms (código Apache-2.0; pesos InsightFace restringidos a investigación no comercial) |
| Formato de pesos | GGUF (F16 y Q8_0), con pesos, configuración y especificación del modelo embebidos |
| Salida | Fotogramas RGB24 a 25 FPS + metadatos JSON |
| Entrada de audio | PCM mono a 16 kHz |
| Resolución de referencia | Probado con retrato de 1432×1432 |

## Arquitectura y entrenamiento

DITTO no es un único transformer, sino un pipeline de varios componentes acoplados: un extractor de características de audio basado en HuBERT, un módulo de difusión de movimiento que genera la dinámica facial, un renderizador de retrato con convoluciones (2D y 3D) y módulos de análisis facial y acondicionamiento ocular. El paquete GGUF embebe todos ellos junto con la configuración y la especificación del modelo para audio.cpp, de modo que la inferencia no requiere descargas separadas.

En cuanto a la cuantización, F16 almacena los pesos de proyección y las convoluciones del renderizador en media precisión, mientras que la variante Q8_0 mixta cuantiza los pesos de proyección elegibles y mantiene las convoluciones del renderizador en F16; las constantes de normalización y acondicionamiento permanecen en F32. Los cargadores de componentes pueden conservar cómputo en F32. El modelo incluye un modo de streaming que acepta PCM mono incremental y emite fotogramas ordenados a medida que llega el audio, reutilizando grafos y características de la fuente entre peticiones. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generación de vídeo talking-head a partir de una imagen de referencia y audio de conducción.
- Generación a partir de vídeo de referencia (`reference_video_file`), no solo imagen.
- Sincronización labial y animación de expresión facial guiada por audio.
- Acondicionamiento ocular específico para naturalidad de la mirada.
- Modo streaming con entrada PCM incremental (mono 16 kHz) y salida de fotogramas ordenados.
- Exportación de fotogramas RGB24 más metadatos JSON para post-proceso y muxing con el audio original.
- Ejecución en CUDA (con renderizador GGML por defecto o cuDNN/F16 opcional), CPU y Vulkan.
- No realiza síntesis de voz ni reconocimiento de habla; solo animación visual.
- Capacidades multilingües: no aplica (independiente del idioma del audio).

## Casos de uso

- **Avatares para atención al cliente**: generar respuestas en vídeo de un agente virtual a partir de una foto fija y el audio de la respuesta TTS, con salida a 25 FPS y streaming para reducir la latencia percibida.
- **Doblaje y localización de vídeo**: animar el retrato de un presentador con la pista de audio doblada a otro idioma, manteniendo la sincronía labial sin regrabar.
- **Creación de contenido para redes**: producir clips de un personaje o marca a partir de una imagen promocional y una locución, con paquetes Q8_0 de menos de 1 GiB para iterar rápido en GPU de consumo.
- **Prototipado de asistentes conversacionales con cara**: integrar el modelo en un pipeline que combine STT, LLM y TTS, usando el modo streaming para emitir fotogramas a medida que llega el audio.
- **Investigación en animación facial**: usar las variantes F16 y Q8_0 como referencia reproducible para comparar calidad (SSIM) y coste (RTF) de distintas cuantizaciones.
- **Generación offline por lotes**: procesar lotes de audios con el CLI de audio.cpp y exportar MP4 con `video_artifacts_render.py` y `ffmpeg`, sin dependencia de servicios en la nube.
- **Demostraciones educativas**: animar retratos históricos o pictóricos (el ejemplo oficial usa la Mona Lisa) para ilustrar técnicas de difusión aplicadas a vídeo.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5090, ocho hilos, build Debug, renderizador cuDNN/F16, ejemplo oficial de 15,7546875 s y retrato original de 1432×1432 (no la demo de la Mona Lisa). Cada paquete se ejecutó secuencialmente con un calentamiento y dos peticiones medidas en la misma sesión.

| Paquete | RTF en caliente | VRAM pico del proceso | SSIM fotograma completo / rostro vs Python |
|---|---:|---:|---:|
| F32 (control de validación, no distribuido) | 0,6445 | 3.114 MiB | 0,992249 / 0,987999 |
| F16 | 0,6505 | 3.024 MiB | 0,992095 / 0,987799 |
| Q8_0 mixta | 0,6516 | 3.024 MiB | 0,987622 / 0,982806 |

RTF es tiempo de generación dividido por la duración de la entrada (menor es mejor). Los tiempos usan `session.wall_ms` y excluyen carga del modelo, exportación de fotogramas y codificación MP4. La VRAM se muestreó cada 200 ms. Las diferencias de tiempo de en torno al 1 % no demuestran ventaja de velocidad; el beneficio principal es el menor tamaño del paquete, con una reducción medida de 90 MiB de VRAM. La calidad se compara con una salida oficial de Python guardada, con codificación idéntica y recorte facial fijo; SSIM mide acuerdo de imagen, no una puntuación perceptual ni de sincronía labial independiente. Cada paquete produjo artefactos de fotogramas idénticos byte a byte en sus tres peticiones. No hay datos de rendimiento en CPU o Vulkan.

## Requisitos de hardware

- **VRAM estimada**: unos 3.024 MiB de pico de proceso medidos en RTX 5090 con F16 y Q8_0; el control F32 requirió 3.114 MiB. Cabe en GPUs de consumo con 4 GB o más.
- **GPU recomendadas**: RTX 5090 (medida oficial); cualquier GPU NVIDIA con soporte CUDA y, para el renderizador cuDNN/F16, con `GGML_CUDA_CUDNN_CONV2D` y `GGML_CUDA_CUDNN_CONV3D` habilitados y runtime cuDNN compatible.
- **GPU de consumo**: sí, en tarjetas con al menos ~3-4 GB de VRAM; el autor no publica pruebas en modelos concretos más allá de la RTX 5090.
- **Opciones de despliegue**: runtime audio.cpp (CLI `audiocpp_cli` con `--family ditto --task gen`), backends CUDA, CPU y Vulkan; renderizador GGML por defecto o cuDNN/F16 opcional. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este pipeline).
- **Latencia y throughput**: RTF en caliente de 0,6505 (F16) y 0,6516 (Q8_0) en RTX 5090; en streaming se necesitan ~3,2 s de audio inicial antes de emitir, y el soporte de streaming no implica salida inmediata ni tiempo real en todos los dispositivos.
- **Post-proceso**: `tools/models/video_artifacts_render.py` y `ffmpeg` para codificar y mezclar el audio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada. A continuación se comparan únicamente características estructurales conocidas de esta ficha:

| Modelo | Parámetros | Contexto / ventana | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DITTO-GGUF (este) | 576 M | Ventana de 80 fotogramas (~3,2 s de audio inicial en streaming) | GGUF F16 / Q8_0 | Apache-2.0 + términos de terceros (InsightFace no comercial) | Hugging Face, runtime audio.cpp |
| DITTO original (`digital-avatar/ditto-talkinghead`) | no disponible | no disponible | pesos originales (no GGUF) | Apache-2.0 (código) | Hugging Face |
| Otras alternativas de talking-head | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia mixta**: los paquetes combinados incluyen pesos de InsightFace restringidos a investigación no comercial; el uso comercial requiere revisar los términos de terceros enlazados en la model card.
- **No genera voz**: solo produce fotogramas de vídeo; la síntesis de habla debe aportarse por separado.
- **Dependencia de la calidad de la referencia**: la fidelidad del resultado depende de la imagen o vídeo de entrada y del audio de conducción; no se documentan sesgos demográficos específicos.
- **Riesgo de artefactos y deriva numérica**: Q8_0 presenta mayor deriva numérica que F16 (SSIM 0,987622 frente a 0,992095 en fotograma completo), por lo que F16 es la opción recomendada para máxima fidelidad.
- **Streaming no equivale a tiempo real**: requiere ~3,2 s de contexto de audio inicial y el autor advierte que no implica salida inmediata ni velocidad en tiempo real en todos los dispositivos.
- **Cobertura de rendimiento limitada**: las mediciones son solo en CUDA offline con RTX 5090; no hay afirmaciones de rendimiento en CPU o Vulkan.
- **Dependencias del entorno**: el renderizador cuDNN/F16 exige flags de compilación y runtime compatibles; el fallback de remuestreo sinc puede introducir deriva numérica si falta libsoxr.
- **Riesgo de uso indebido**: la animación de retratos reales plantea riesgos de suplantación y deepfakes; no se documentan salvaguardas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audio-cpp/DITTO-GGUF
- Repositorio DITTO de Ant Group: https://github.com/antgroup/ditto-talkinghead
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
- Documentación de DITTO en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/feature/ditto/docs/models/ditto.md
- Licencia de DITTO: https://github.com/antgroup/ditto-talkinghead/blob/main/LICENSE
- Demo F16: https://huggingface.co/audio-cpp/DITTO-GGUF/resolve/main/demos/mona-lisa-f16.mp4
- Demo Q8: https://huggingface.co/audio-cpp/DITTO-GGUF/resolve/main/demos/mona-lisa-q8_0.mp4
