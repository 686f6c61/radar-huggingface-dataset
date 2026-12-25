# litert-community/TIGER-DnR-LiteRT

## Resumen

TIGER-DnR-LiteRT es una conversión a LiteRT (el runtime on-device de Google, antiguo TensorFlow Lite) del modelo TIGER-DnR de separación de fuentes de audio cinematográfico. Lo publica la organización litert-community y deriva del modelo base JusperLee/TIGER-DnR, presentado en ICASSP 2025. El modelo divide una mezcla de audio en tres pistas (stems): diálogo, efectos de sonido y música, ejecutándose íntegramente en el dispositivo.

La particularidad de esta versión es su orientación a GPU nativa mediante ficheros `.tflite` compilados para LiteRT `CompiledModel`. Se distribuye como tres grafos hermanos de tipo band-split TIGER de aproximadamente 1,41 M de parámetros cada uno, en precisión FP16 y con un tamaño de unos 16,1 MB por grafo. Cada grafo procesa un fragmento de 12,06 s a 44,1 kHz en mono y contribuye una fuente distinta según la convención del dataset DnR.

Es relevante ahora porque demuestra que un modelo de separación de audio de calidad cinematográfica puede ejecutarse sin servidor, con residencia completa en GPU en un móvil de gama media (verificado en Pixel 8a con Tensor G3: 23 974 de 23 974 nodos en una única partición y correlación de forma de onda de 0,99987 frente a PyTorch), lo que habilita edición de audio y postproducción en tiempo real en dispositivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TIGER (band-split, re-autorizado como grafos LiteRT `.tflite` GPU-native) |
| Parametros totales | ~1,41 M por grafo (tres grafos: dialog, effect, music) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplicable; fragmento de audio de 12,06 s (531 968 muestras a 44,1 kHz) con relleno reflect de 1024 muestras por lado (entrada total 534 016 muestras) |
| Tipos de cuantizacion | FP16 (16,1 MB por grafo) |
| Idiomas soportados | No disponible (modelo de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.tflite` (LiteRT) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TIGER (ICASSP 2025) en su variante band-split, re-autorizada a LiteRT para ejecución nativa en GPU. La STFT (ventana 2048, hop 512, Hann periódica) se ejecuta dentro del grafo como un `Conv1d` de DFT enventanada. La entrada es `[1, 534016]` en float32 y la salida son dos tensores `[1, 3, 1025, 1040]` (parte real e imaginaria) con los espectrogramas complejos de las tres fuentes; la iSTFT y el solapamiento de fragmentos (overlap-add) se realizan en el host. Por convención DnR, cada grafo aporta una pista: diálogo = fuente 2 de `tiger_dialog`, efectos = fuente 1 de `tiger_effect`, música = fuente 0 de `tiger_music`.

Los grafos se entrenaron con el dataset DnR, de construcción abierta, por los autores originales del modelo base. La conversión a LiteRT se realizó con `litert_torch` (antiguo `ai-edge-torch`), que según la model card reproduce el modelo PyTorch sin modificar con una coincidencia de 4e-7 en un Galaxy S26. En la verificación en Pixel 8a, la correlación de forma de onda entre la salida GPU y PyTorch es de 0,99987. No se detalla en la información disponible el número de tokens de audio ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Separación de fuentes de audio cinematográfico en tres pistas: diálogo, efectos de sonido y música.
- Procesamiento de audio mono a 44,1 kHz en fragmentos de 12,06 s.
- Inferencia completamente on-device con residencia total en GPU (LITERT_CL).
- Ejecución en Android (Kotlin, `CompiledModel` GPU), Python de escritorio (interpreter de LiteRT) y navegador (LiteRT.js con WebGPU).
- Conversión fiel desde PyTorch mediante `litert_torch`.
- No dispone de capacidades de texto, visión, tool calling ni razonamiento multi-paso: es un modelo puramente audio-to-audio.

## Casos de uso

- Postproducción de vídeo en móvil: dividir la mezcla de una escena en diálogo, efectos y música directamente en el dispositivo para ajustar niveles o sustituir una pista sin subir el material a la nube; el fragmento de 12,06 s con solapamiento permite procesar clips largos por bloques.
- Edición de pódcasts y entrevistas: aislar la voz (diálogo) del ruido de fondo y de la música de ambiente usando el grafo `tiger_dialog` y reconstruyendo con iSTFT en el host.
- Herramientas de accesibilidad: generar una pista de diálogo limpia para subtitulado o transcripción automática en dispositivos con recursos limitados, reduciendo la interferencia de música y efectos.
- Aplicaciones de doblaje y localización: separar la música y los efectos de una película para conservar la banda sonora original mientras se sustituye el diálogo por una locución en otro idioma.
- Creación de contenido en redes: extraer la música de una grabación de ambiente para reutilizarla como banda sonora, o aislar efectos para librerías de sonido, todo sin conexión.
- Investigación en separación de fuentes: el modelo sirve como referencia ligera (1,41 M de parámetros) para comparar métodos band-split y validar pipelines LiteRT en distintos aceleradores (CPU/XNNPACK, GPU, WebGPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card sí aporta medidas de rendimiento en dispositivo:

| Dispositivo / runtime | Grafo | Resultado |
|---|---|---|
| Galaxy S26 · LiteRT 2.2.0 · NPU (QNN/HTP) | dialog / effect / music (fp16) | No ejecutado: process_crashed (2026-08-26) |
| Raspberry Pi 5 · LiteRT 2.2.0.dev20260804 · CPU/XNNPACK, 4 hilos | tiger_dialog_fp16 | 42 421 ms p50 |
| Raspberry Pi 5 · LiteRT 2.2.0.dev20260804 · CPU/XNNPACK, 4 hilos | tiger_effect_fp16 | 42 412 ms p50 |
| Raspberry Pi 5 · LiteRT 2.2.0.dev20260804 · CPU/XNNPACK, 4 hilos | tiger_music_fp16 | 42 479 ms p50 |
| Navegador · Chromium 151 en M4 Max · LiteRT.js 2.5.3 · WebGPU | tiger_dialog_fp16 | 484 ms p50 (salida difiere de CPU, max rel diff 1e+05) |
| Navegador · Chromium 151 en M4 Max · LiteRT.js 2.5.3 · WebGPU | tiger_effect_fp16 | 498 ms p50 (max rel diff 3.7e+05) |
| Navegador · Chromium 151 en M4 Max · LiteRT.js 2.5.3 · WebGPU | tiger_music_fp16 | 497 ms p50 (max rel diff 6.5e+05) |
| Pixel 8a (Tensor G3) · LITERT_CL | grafos fp16 | 23 974/23 974 nodos en 1 partición; correlación con PyTorch 0,99987 |

## Requisitos de hardware

- VRAM/tamaño: 16,1 MB por grafo en FP16, por lo que los tres grafos ocupan en torno a 48 MB de peso; cabe holgadamente en cualquier GPU móvil o de escritorio.
- GPU recomendadas: GPU integrada de móvil compatible con LiteRT (verificado en Pixel 8a, Tensor G3) y WebGPU en escritorio (probado en M4 Max). El acelerador NPU QNN/HTP del Galaxy S26 provocó un fallo del proceso con LiteRT 2.2.0.
- Cabe en GPU de consumo: sí; el modelo es de escala de megabytes y no requiere GPU de gama alta. En CPU (Raspberry Pi 5 con 4 hilos) tarda unos 42 s por fragmento, por lo que no es adecuado para tiempo real en CPU.
- Opciones de despliegue: LiteRT `CompiledModel` (Android, Kotlin, `com.google.ai.edge.litert:litert`), interpreter de LiteRT en Python de escritorio y LiteRT.js con WebGPU en navegador.
- Latencia y throughput estimados: ~484–498 ms p50 por fragmento de 12,06 s en WebGPU sobre M4 Max; ~42,4 s p50 en Raspberry Pi 5 CPU; el rendimiento en GPU móvil no se cuantifica en la información disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos de separación de fuentes en la información proporcionada; únicamente se referencia el modelo base JusperLee/TIGER-DnR.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| TIGER-DnR-LiteRT (este) | ~1,41 M por grafo (3 grafos) | Fragmento de 12,06 s, 44,1 kHz mono | Apache-2.0 | Hugging Face, `.tflite` |
| JusperLee/TIGER-DnR (base) | No disponible | No disponible | No disponible | Hugging Face (modelo base PyTorch) |
| Otros separadores de fuentes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La salida de LiteRT.js con WebGPU difiere de la salida en CPU (max rel diff entre 1e+05 y 6,5e+05), por lo que la paridad numérica no está garantizada en navegador.
- En el Galaxy S26 con NPU QNN/HTP (LiteRT 2.2.0) el proceso se cerró inesperadamente; el soporte de NPU no está validado.
- La inferencia en CPU es muy lenta (unos 42 s por fragmento de 12 s en Raspberry Pi 5), lo que limita su uso en tiempo real fuera de GPU.
- El modelo requiere que el host realice el relleno reflect de 1024 muestras, la iSTFT y el solapamiento de fragmentos; los errores en ese pipeline afectan directamente a la calidad de la separación.
- Es un modelo exclusivamente de audio: no procesa texto, imagen ni ofrece tool calling, por lo que no debe confundirse con un modelo de lenguaje pese a la etiqueta genérica de "modelo".
- No se detallan sesgos, cobertura de idiomas ni dominios de audio distintos del cinematográfico; la separación puede degradarse en grabaciones fuera del dominio de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del dataset DnR, que no se detallan en la información disponible.
- No hay datos publicados de benchmarks objetivos (SDR, SIR, SAR) en la información disponible, por lo que la evaluación de calidad debe realizarse por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/TIGER-DnR-LiteRT
- Modelo base: https://huggingface.co/JusperLee/TIGER-DnR
- Repositorio TIGER: https://github.com/JusperLee/TIGER
- Dataset DnR: https://github.com/darius522/dnr-utils
- Referencia LiteRT: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Fichas edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/tiger-dnr__tiger_dialog_fp16/CARD.md
- Fichas edge-compat (effect): https://github.com/john-rocky/edge-compat/blob/main/cards/tiger-dnr__tiger_effect_fp16/CARD.md
- Fichas edge-compat (music): https://github.com/john-rocky/edge-compat/blob/main/cards/tiger-dnr__tiger_music_fp16/CARD.md
- Paper de referencia (arXiv): https://arxiv.org/abs/2410.01469
