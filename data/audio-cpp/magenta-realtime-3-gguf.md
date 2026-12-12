# audio-cpp/Magenta-RealTime-3-GGUF

## Resumen

Magenta RealTime 3 GGUF es una conversión al formato GGUF del modelo google/magenta-realtime-3, un sistema de generación musical en tiempo real desarrollado por Google dentro del proyecto Magenta. La conversión la mantiene el autor audio-cpp y está empaquetada para la librería audio.cpp, una implementación nativa en C++ que permite ejecutar inferencia sin depender de Python, JAX, ONNX, TensorFlow Lite ni MLX. El modelo resuelve dos tareas: generación de música a partir de una descripción textual y generación de acompañamiento a partir de una grabación de audio de entrada (audio-to-audio).

El paquete GGUF integra en un único fichero el transformer de acompañamiento, el códec SpectroStream (encoder y decoder), el modelo MusicCoCa, el tokenizador, la configuración y el contrato del modelo. Con 2.582.965.736 parámetros, se sitúa en el rango de los 2.600 millones, un tamaño que cabe en GPU de consumo con cuantización Q8_0. La relevancia actual radica en que ofrece inferencia nativa en C++ con aceleración CUDA, latencias de primer frame de audio (TTFA) de 18-22 ms y un consumo de VRAM de 4-6 GiB, muy por debajo de los 16,9 GiB del stack oficial en Python/JAX.

La licencia es CC BY 4.0 para los pesos y Apache 2.0 para el código upstream, lo que permite uso comercial con atribución a Google y a los autores originales de Magenta RealTime 3. El modelo está pensado para música generativa interactiva, acompañamiento en directo y prototipado de herramientas creativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acompañamiento con códec SpectroStream y MusicCoCa (arquitectura exacta del transformer no detallada en la informacion disponible) |
| Parametros totales | 2.582.965.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, F32 (original); conversion en sesion a native, f32, f16, bf16, q8_0 y q4_k |
| Idiomas soportados | no disponible (modelo de audio/musica; los prompts de texto estan en ingles en los ejemplos) |
| Licencia | CC BY 4.0 (pesos), Apache 2.0 (codigo upstream) |
| Formato de pesos | GGUF (paquetes: f16, q8_0 y orig F32) |

## Arquitectura y entrenamiento

El modelo original de Google combina un transformer autorregresivo de acompañamiento con el códec neural SpectroStream para la representación y síntesis de audio, y con MusicCoCa para el condicionamiento musical. La conversión GGUF empaqueta los tres componentes junto con el tokenizador y la configuración en un solo fichero, de modo que la inferencia nativa en audio.cpp no requiere Python ni frameworks de aprendizaje profundo. El transformer almacena sus pesos en F16 (normas y sesgos en F32) en el paquete f16, o en Q8_0 donde el formato lo soporta en el paquete q8_0, mientras que el códec se mantiene siempre en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable está en el lado de la implementación: el modo streaming consume audio de entrada de forma incremental y emite frames de audio de 40 ms, con soporte para chunks de audio en vivo sin retener la grabación. La entrada admite mono o estéreo y la salida es estéreo a 48 kHz; las entradas que no están a 48 kHz se remuestrean en tiempo de ejecución mediante SOXR. El primer frame del encoder es de cebado y se descarta, y un frame final incompleto del códec no se rellena.

## Capacidades

- Generación de música a partir de texto: produce audio musical condicionado por una descripción textual (por ejemplo, "warm acoustic guitar").
- Generación de acompañamiento audio-to-audio: toma una grabación de entrada y genera una pista de acompañamiento (por ejemplo, bajo) alineada con ella.
- Generación con entrada enmascarada: permite generar sin audio de entrada especificando una duración mediante el parámetro duration_sec.
- Streaming en tiempo real: modo streaming que consume audio de forma incremental y emite frames de 40 ms.
- Condicionamiento por rol instrumental: el parámetro target_role permite seleccionar el rol del acompañamiento (por ejemplo, bass).
- Control de semilla: la generación es determinista respecto a la semilla, el guidance y el muestreo configurados.
- Inferencia nativa sin dependencias de Python, JAX, ONNX, TensorFlow Lite ni MLX.
- Soporte de backend CUDA, CPU y Vulkan (las comprobaciones de finalización con entrada de audio pasan en CPU y Vulkan).
- No se documentan capacidades de tool calling, agentes, visión ni audio-entendimiento en la información disponible.

## Casos de uso

- Acompañamiento musical en directo: el modo streaming consume chunks de audio del instrumento del músico y emite frames de 40 ms de acompañamiento, lo que permite tocar en tiempo real con una latencia de primer frame de unos 20 ms en CUDA.
- Producción musical asistida: dado un archivo WAV de una grabación, el modelo genera una pista de acompañamiento (por ejemplo, bajo) con target_role, útil para maquetas y preproducción.
- Generación de música por prompt: con duration_sec y sin audio de entrada, se generan piezas cortas a partir de descripciones textuales, adecuado para bandas sonoras de prototipos, vídeos o juegos.
- Herramientas creativas de escritorio: al ser una librería C++ sin dependencias de Python, se puede integrar en aplicaciones nativas (DAW, editores de vídeo) mediante la API de sesión de audio.cpp.
- Investigación en modelos generativos de audio: la conversión permite comparar implementaciones nativas frente al stack oficial en JAX con prompts, semillas y guidance idénticos, con métricas de RTF y VRAM reproducibles.
- Despliegue en hardware de consumo: con Q8_0 el modelo ocupa unos 4 GiB de VRAM en inferencia, lo que permite ejecutarlo en GPUs de gama alta de consumo como la RTX 5090 usada en la validación.
- Servicios de generación musical bajo demanda: el bajo coste de VRAM y el RTF inferior a 1 (0,192 en Q8 para texto) permiten atender peticiones de audio de 20 segundos en menos de 4 segundos de cómputo en caliente.

## Benchmarks y rendimiento

Validación del 2026-12-09 en RTX 5090, CUDA 12.9, build Debug con cuDNN y ocho hilos. Los tiempos en caliente excluyen carga y JIT. Python usa JAX upstream con cómputo BF16; la implementación nativa usa pesos F16 o Q8 del transformer. Ambos usan el códec F32.

Generación de música solo texto, salida de 20 segundos:

| Implementacion | Tiempo en caliente | RTF | TTFA de computo | VRAM pico |
|---|---:|---:|---:|---:|
| Python oficial / JAX CUDA | 8,08 s | 0,404 | 66,1 ms | 16.944 MiB |
| audio.cpp CUDA F16 | 4,95 s | 0,248 | 21,0 ms | 6.034 MiB |
| audio.cpp CUDA Q8 | 3,83 s | 0,192 | 18,2 ms | 4.006 MiB |

Acompañamiento guiado por audio, entrada de 20 segundos y salida de 19,96 segundos:

| Implementacion | Tiempo en caliente | RTF | TTFA de computo | VRAM pico |
|---|---:|---:|---:|---:|
| Python oficial / JAX CUDA | 10,48 s | 0,525 | 76,4 ms | 16.946 MiB |
| audio.cpp CUDA F16 | 5,34 s | 0,268 | 22,5 ms | 6.044 MiB |
| audio.cpp CUDA Q8 | 4,20 s | 0,210 | 20,3 ms | 4.016 MiB |

F16 es 1,63 veces más rápido en generación de texto y 1,96 veces en acompañamiento; Q8 alcanza 2,11 y 2,50 veces respectivamente. El TTFA mide el primer frame de audio emitido, excluyendo captura de micrófono y buffering de reproducción. La similitud coseno de la forma de onda del decoder forzado supera 0,9999998 frente a Python; el latente del encoder da 0,9992; las generaciones libres no son idénticas.

## Requisitos de hardware

- VRAM estimada: unos 6,0 GiB en F16 y unos 4,0 GiB en Q8_0 para el transformer con códec F32, según la validación en RTX 5090.
- GPU recomendadas: RTX 5090 (validada); por consumo de VRAM, GPUs con 8 GiB o más deberían ser suficientes en Q8_0, aunque no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: sí, con Q8_0 en tarjetas de 8 GiB o más; F16 requiere algo más de margen.
- Opciones de despliegue: CLI audiocpp_cli con backend CUDA, CPU o Vulkan; API de sesión en C++; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,192 (Q8, texto) y 0,210 (Q8, acompañamiento); TTFA de 18,2-22,5 ms en CUDA; frames de 40 ms en modo streaming.
- Almacenamiento: el repositorio ocupa 9,3 GB e incluye los paquetes f16, q8_0 y orig F32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue | Rendimiento |
|---|---|---|---|---|---|---|
| Magenta RealTime 3 GGUF (audio.cpp) | 2.582.965.736 | no disponible | GGUF | CC BY 4.0 | audio.cpp nativo (C++, CUDA/CPU/Vulkan) | RTF 0,192-0,210 en Q8; VRAM 4 GiB |
| google/magenta-realtime-3 (oficial) | 2.582.965.736 | no disponible | JAX | CC BY 4.0 | Python/JAX | RTF 0,404-0,525; VRAM 16,9 GiB |
| Otras alternativas de generacion musical | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el modelo oficial del que deriva, ya que no se dispone de datos de otros modelos de generación musical en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible; al ser un modelo musical, los sesgos se manifestarían en estilos y convenciones musicales del dataset de entrenamiento.
- Las generaciones libres no son idénticas entre la implementación nativa y Python (el decoder forzado sí coincide con coseno superior a 0,9999998), por lo que la reproducibilidad exacta entre stacks no está garantizada.
- La longitud de contexto no está documentada; el modelo está orientado a ventanas cortas (ejemplos de 20 segundos y frames de 40 ms en streaming).
- Los prompts de texto de los ejemplos están en inglés; no se especifican los idiomas soportados para el condicionamiento textual.
- Uso comercial permitido bajo CC BY 4.0 con atribución a Google y a los autores originales de Magenta RealTime 3; el código upstream es Apache 2.0.
- El paquete q8_0 conserva algunos tensores en coma flotante, por lo que la reducción de tamaño no es total.
- Cambiar weight_type en la sesión puede añadir tiempo de preparación; se recomienda usar paquetes precuantizados.
- La validación se realizó en un build Debug con cuDNN; no se documentan métricas de producción en builds Release ni en otras GPU.
- duration_sec debe omitirse cuando se acompaña una grabación de entrada; usarlo de forma incorrecta provoca un error de configuración.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF
- Modelo oficial: https://huggingface.co/google/magenta-realtime-3
- Model card oficial: https://github.com/magenta/magenta-realtime/blob/main/MODEL-MRT3.md
- audio.cpp: https://github.com/0xShug0/audio.cpp
- Demo acoustic groove F16: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/resolve/main/demos/acoustic-groove-f16.wav
- Demo jazz funk F16: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/resolve/main/demos/jazz-funk-f16.wav
- Demo cinematic ambient Q8: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/resolve/main/demos/cinematic-ambient-q8_0.wav
- Demo electronic house Q8: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/resolve/main/demos/electronic-house-q8_0.wav
- Demo acoustic groove Q8: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/resolve/main/demos/acoustic-groove-q8_0.wav
- Demo acoustic groove Python oficial: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF/resolve/main/demos/acoustic-groove-python.wav
