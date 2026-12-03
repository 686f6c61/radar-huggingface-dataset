# audio-cpp/TalkingHead-GGUF

## Resumen

TalkingHead-GGUF es un paquete de pesos en formato GGUF para el modelo Ampixa TalkingHead, un sistema de animación de retratos (talking-head) que convierte una imagen fija y una pista de audio en vídeo con movimiento facial sincronizado. Lo publica el proyecto audio.cpp, una implementación en C++ pensada para ejecutar modelos de audio y vídeo sin depender del stack de Python/PyTorch. El modelo no genera voz: recibe audio ya sintetizado o grabado y produce los fotogramas correspondientes.

La relevancia de este paquete es de ingeniería: empaqueta el codificador de audio, el estudiante de movimiento de un solo paso, el frontend de retrato y los pesos del renderizador en un único fichero GGUF que se ejecuta en una build experimental de audio.cpp con la familia `talkinghead`. Según las mediciones del autor en una RTX 5090, el pipeline en C++ con CUDA/cuDNN procesa 213 fotogramas en 1,737 s (8,15 ms/fotograma, RTF 0,204) con un pico de VRAM de proceso de 1.348 MiB, cifras comparables a TensorRT y ligeramente mejores que PyTorch.

El modelo subyacente tiene 135.887.922 parámetros y el repositorio ocupa 1,4 GB. Se distribuye en cuatro variantes (real-time y full quality, en F16 y F32) bajo licencia Apache-2.0, con la condición de conservar los avisos de terceros (LivePortrait, MediaPipe, Ditto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de animación de retrato: codificador de audio + estudiante de movimiento de un paso + renderizador estilo LivePortrait |
| Parametros totales | 135.887.922 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana inicial de movimiento de ~3,9 s de audio (incluyendo contexto) |
| Tipos de cuantizacion | F16 y F32 (los paquetes F16 mantienen parámetros de normalización y condicionamiento en F32) |
| Idiomas soportados | no disponible (el modelo no procesa texto; depende del audio de entrada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros: realtime-f16 186,3 MiB, realtime-f32 366,4 MiB, full-f16 262,5 MiB, full-f32 518,6 MiB) |

## Arquitectura y entrenamiento

El paquete GGUF no es un transformer de lenguaje, sino un sistema de image-to-video especializado en talking heads. La cadena de inferencia combina un codificador de audio, un estudiante de movimiento de un solo paso (one-step motion student) que traduce el audio en parámetros de movimiento facial, y un renderizador de estilo LivePortrait que deforma y recompone el retrato. Los landmarks del retrato se ejecutan en CPU; el resto de componentes neuronales usan el backend seleccionado (CUDA, Vulkan o CPU). En CUDA, si la build habilita `GGML_CUDA_CUDNN_CONV2D` y `GGML_CUDA_CUDNN_CONV3D`, se selecciona automáticamente el renderizador cuDNN; en caso contrario se usa GGML.

Los pesos provienen del checkpoint `4b65dd2b5df7c69264302a086d09dd999f26a185` del repositorio `ampixa/talkinghead` (revisión de código `a61c5e346dc5ac40f1149bebaefcf87ac477e2b2`). La extracción de movimiento fuente preserva la aritmética de autocast FP16 en CPU del proyecto original, independientemente del almacenamiento del paquete. No se documentan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO; al tratarse de un modelo de animación, esos conceptos no aplican directamente.

Una particularidad técnica relevante: el RNG de movimiento difiere del NumPy del proyecto original, por lo que una misma semilla no garantiza vídeos idénticos. El remuestreo en vivo usa SOXR con estado; una entrada a 16 kHz no necesita remuestreador externo.

## Capacidades

- Animación de retrato a partir de audio: genera fotogramas de vídeo sincronizados con el habla de entrada.
- Modo offline: acepta audio completo de conducción y produce el vídeo resultante.
- Modo streaming: procesa fragmentos de audio con salida de vídeo en streaming (`--mode streaming` para ficheros; interfaz `process_audio_chunk` para productores en vivo en C++).
- Control de movimiento: movimiento de cabeza, ocho emociones, gestos automáticos de prosodia y gestos guionizados (asentimientos, inclinaciones, miradas).
- Dos niveles de renderizador: pruned real-time (menor coste) y full quality.
- Salida en RGB24 crudo: exporta ficheros de fotogramas con sus dimensiones registradas en log; la codificación a MP4 queda a cargo de la aplicación.
- No genera voz: requiere audio externo ya sintetizado o grabado.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Avatares en tiempo real para videollamadas o asistencia remota: el renderizador real-time alcanza 8,15 ms/fotograma en RTX 5090 (RTF 0,204), suficiente para animar un retrato con audio en directo usando la interfaz `process_audio_chunk`.
- Locución de vídeo pregrabado: en modo offline se procesa un audio completo y se obtienen los fotogramas RGB24 que después se codifican con el stack de vídeo propio de la aplicación.
- Generación de contenido para marketing: animar retratos de marca o personajes con pistas de voz sintetizada, usando gestos guionizados para controlar asentimientos y miradas.
- Doblaje y localización: sustituir la pista de voz de un vídeo por otra grabación y regenerar el movimiento facial sincronizado, con la ventaja de que el modelo no depende del idioma del audio.
- Prototipado de personajes virtuales en juegos o aplicaciones interactivas: integrar el paquete en una build de audio.cpp con backend Vulkan o CUDA y consumir los fotogramas vía la API de tareas en C++.
- Investigación en animación facial: comparar el rendimiento del port en C++ frente a PyTorch y TensorRT con el mismo fixture (8,52 s de audio, 213 fotogramas) y el mismo retrato (`face04.jpg`).
- Demos educativas y de divulgación: el ejemplo de la Mona Lisa con audio en vivo ilustra el pipeline completo con un búfer de reproducción de 4,2 s en el cliente.

## Benchmarks y rendimiento

Mediciones del autor en RTX 5090 con el renderizador real-time, audio de 8,52 s y retrato `face04.jpg` (213 fotogramas de salida):

| Implementacion | Tiempo en caliente | ms/fotograma | RTF |
|---|---:|---:|---:|
| audio.cpp CUDA/cuDNN | 1,737 s | 8,15 | 0,204 |
| Python / PyTorch CUDA oficial | 1,922 s | 9,02 | 0,226 |
| Python / TensorRT oficial | 1,748 s | 8,21 | 0,205 |

Pico de VRAM de proceso con el mismo fixture:

| Implementacion | VRAM pico |
|---|---:|
| audio.cpp CUDA/cuDNN | 1.348 MiB |
| Python / PyTorch CUDA oficial | 2.192 MiB |
| Python / TensorRT oficial | 1.354 MiB |

Advertencias del autor: los límites de medición difieren (Python incluye codificación MP4 y muxing de audio; audio.cpp incluye inferencia y preparación de fotogramas RGB, pero excluye serialización HTTP y codificación de vídeo), por lo que no se puede afirmar una mejora equivalente de extremo a extremo. Las cifras de audio.cpp y TensorRT son medianas de tres llamadas en caliente; la de PyTorch es una sola llamada. No se incluyen tiempos de carga del modelo ni de compilación del motor TensorRT. No hay benchmarks de calidad (por ejemplo, métricas de fidelidad facial o de sincronización labial) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.348 MiB de pico de proceso con audio.cpp CUDA/cuDNN en el fixture de referencia; 1.354 MiB con TensorRT y 2.192 MiB con PyTorch.
- GPU recomendada según las mediciones: RTX 5090. No se documentan mediciones en A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, con los tamaños de paquete indicados (186,3 MiB a 518,6 MiB) y el pico de VRAM medido; no se especifican modelos concretos más allá de la RTX 5090.
- Backends: CUDA con cuDNN opcional, Vulkan y CPU (GGML). El renderizador cuDNN exige las librerías runtime correspondientes.
- Despliegue: `audiocpp_cli` con `--family talkinghead --task gen`; requiere una build de audio.cpp que incluya la familia experimental `talkinghead` (no funciona con versiones anteriores).
- Latencia y throughput: 8,15 ms/fotograma y RTF 0,204 en RTX 5090 con el renderizador real-time; el renderizador full quality no tiene cifras publicadas.
- Los landmarks de retrato se ejecutan en CPU; el resto de componentes neuronales, en el backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| TalkingHead-GGUF (audio.cpp) | 135,9 M | Animación de retrato, port C++ | Apache-2.0 | GGUF | 8,15 ms/fotograma, RTF 0,204, 1.348 MiB VRAM (RTX 5090) |
| ampixa/talkinghead (PyTorch) | no disponible | Animación de retrato, implementación oficial | Apache-2.0 | safetensors / PyTorch | 9,02 ms/fotograma, RTF 0,226, 2.192 MiB VRAM |
| ampixa/talkinghead (TensorRT) | no disponible | Animación de retrato, motor TensorRT | Apache-2.0 | motor TensorRT | 8,21 ms/fotograma, RTF 0,205, 1.354 MiB VRAM |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No genera voz: necesita audio de entrada; la calidad del resultado depende de la pista de audio y del retrato.
- Requiere una build de audio.cpp con la familia experimental `talkinghead`; no funciona con releases anteriores.
- El RNG de movimiento difiere del upstream, por lo que la misma semilla no produce vídeos idénticos a los de PyTorch.
- La ventana inicial de movimiento necesita unos 3,9 s de audio, incluyendo contexto; no es un modelo de contexto largo en el sentido de un LLM.
- Los gestos automáticos de prosodia solo están disponibles en modo offline; los gestos guionizados sí funcionan con entrada en vivo.
- El CLI exporta fotogramas RGB24 crudos, no MP4; la codificación y el muxing corren a cargo de la aplicación.
- Los datos de entrada, movimiento y fotogramas emitidos no se retienen durante toda la grabación, pero los datos del vídeo fuente sí quedan en caché.
- La licencia Apache-2.0 exige conservar `LICENSE` y `NOTICE`, incluidos los avisos de LivePortrait, MediaPipe, Ditto y otros terceros, al redistribuir.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque el modelo no procesa texto; el riesgo principal es la fidelidad de la animación y el uso indebido de retratos de terceros.
- Las cifras de rendimiento proceden de una única GPU (RTX 5090) y de un fixture concreto; no deben extrapolarse sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/audio-cpp/TalkingHead-GGUF
- Modelo base: https://huggingface.co/ampixa/talkinghead
- Repositorio del proyecto: https://github.com/Ampixa/talkinghead
- Demo (vídeo): https://huggingface.co/audio-cpp/TalkingHead-GGUF/resolve/main/demos/mona-lisa-streaming.mp4
- Póster de la demo: https://huggingface.co/audio-cpp/TalkingHead-GGUF/resolve/main/demos/preview.jpg
- Retrato de la demo (Wikimedia Commons): https://commons.wikimedia.org/wiki/File:Mona_Lisa.jpg
