# audio-cpp/Magenta-RealTime-3-GGUF

## Resumen

Magenta RealTime 3 GGUF es una conversión al formato GGUF del modelo google/magenta-realtime-3, un sistema de generación musical en tiempo real desarrollado por Google dentro del proyecto Magenta. El modelo original es de tipo audio-to-audio y permite generar acompañamientos musicales condicionados por una pista de audio de entrada y una descripción textual, así como generar música desde cero a partir de texto. La conversión la mantiene el usuario audio-cpp y está empaquetada para la librería nativa audio.cpp, sin dependencias de Python, JAX, ONNX, TensorFlow Lite ni MLX en inferencia.

El paquete incluye en un único fichero GGUF el transformer de acompañamiento, el códec SpectroStream (encoder y decoder), el modelo MusicCoCa, el tokenizador, la configuración y el contrato del modelo. Con 2.582.965.736 parámetros totales y un repositorio de 9,3 GB, está pensado para inferencia nativa en C++ con backend CUDA, CPU o Vulkan, y admite modo streaming con emisión de tramas de audio de 40 ms.

Su relevancia radica en que traslada un modelo musical de Google a un runtime C++ de bajo nivel con aceleración GPU, reduciendo el uso de VRAM (de unos 16,9 GB en la implementación oficial Python/JAX a unos 5,9 GB) y mejorando el tiempo real (RTF de 0,264 frente a 0,507 en acompañamiento). La licencia de los pesos es CC BY 4.0 con atribución a Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acompañamiento + códec SpectroStream + MusicCoCa (no se detalla la topología interna en la información disponible) |
| Parametros totales | 2.582.965.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, F32 (original); conversión en sesión a f32, f16, bf16, q8_0, q4_k |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 (pesos, con atribución a Google); código upstream Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo original combina un transformer de acompañamiento con un códec de audio neuronal (SpectroStream) que actúa como encoder y decoder, y con MusicCoCa, un componente de condicionamiento musical. La conversión GGUF empaqueta todos estos componentes junto con el tokenizador y la configuración en un solo fichero, de modo que la inferencia nativa no requiere frameworks de Python. El audio de entrada se procesa en mono o estéreo y la salida es estéreo a 48 kHz; las entradas que no están a 48 kHz se remuestrean en tiempo de ejecución mediante SOXR.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card de la conversión se centra en aspectos de empaquetado, cuantización y validación numérica frente a la implementación oficial, no en el proceso de entrenamiento. Como innovaciones destacables del paquete, el modo streaming consume audio de forma incremental y emite tramas de 40 ms, la primera trama del encoder se descarta por ser de cebado y la última trama incompleta del códec no se rellena. La validación reporta una similitud coseno de la forma de onda del decoder superior a 0,9999998 frente a Python al reproducir los mismos códigos de salida.

## Capacidades

- Generación de música a partir de texto (text-only music generation), con duración configurable mediante el parámetro duration_sec.
- Acompañamiento musical audio-to-audio: recibe una grabación y genera una pista de acompañamiento condicionada por texto (por ejemplo, target_role=bass).
- Condicionamiento por rol instrumental mediante opciones de petición (target_role).
- Generación con entrada enmascarada (masked-input generation) cuando se omite el audio de entrada.
- Modo streaming con consumo incremental de audio y emisión de tramas de 40 ms.
- Procesamiento de audio mono y estéreo, con salida estéreo a 48 kHz y remuestreo interno para entradas a otras frecuencias.
- Inferencia nativa en C++ sin Python, ONNX, TensorFlow Lite, JAX ni MLX.
- Backends CUDA, CPU y Vulkan (las comprobaciones de CPU y Vulkan se indican como superadas para completitud de audio de entrada).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de texto conversacional; el modelo es específicamente musical.

## Casos de uso

- Producción musical asistida: un compositor aporta una pista de guitarra o voz y el modelo genera un acompañamiento de bajo o armonía condicionado por una descripción textual como "warm acoustic guitar", integrándose en un DAW mediante la API de sesión C++.
- Herramientas de creación musical en tiempo real: con el modo streaming y tramas de 40 ms, el modelo puede alimentar aplicaciones de interpretación en vivo donde el acompañamiento se genera mientras el músico toca, sin retener la grabación completa.
- Aplicaciones de karaoke o jam sessions: el sistema recibe la interpretación del usuario y añade una base instrumental generada, con latencia de primera respuesta de audio (TTFA) de 19,2 ms en CUDA según la validación.
- Prototipado rápido de ideas musicales: generación text-only de fragmentos de 4 a 10 segundos para explorar arreglos antes de una producción completa.
- Despliegue en entornos con VRAM limitada: al reducir el pico de memoria a unos 5,9 GB frente a 16,9 GB de la implementación oficial, permite ejecutar generación musical en GPUs de consumo de gama alta.
- Integración en pipelines nativos sin Python: estudios o herramientas C++ que necesiten generación musical embebida pueden enlazar audio.cpp y cargar el GGUF directamente, evitando dependencias de JAX o TensorFlow.
- Investigación en generación musical: la conversión facilita experimentar con cuantizaciones (q8_0, q4_k) y comparar fidelidad frente al modelo original con métricas de similitud coseno.

## Benchmarks y rendimiento

Datos de validación publicados en la model card (medidos el 2026-12-09 en una RTX 5090 con ocho hilos y build Debug; los tiempos en caliente excluyen carga y compilación JIT):

| Generación musical text-only (4 segundos) | RTF en caliente | Aceleración |
|---|---:|---:|
| Python / JAX CUDA oficial | 0,391 | — |
| audio.cpp CUDA F16 | 0,257 | 1,52x |

| Acompañamiento guiado por audio (entrada de 8 segundos) | RTF en caliente | TTFA de cómputo | VRAM pico del proceso |
|---|---:|---:|---:|
| Python / JAX CUDA oficial | 0,507 | 63,3 ms | 16.946 MiB |
| audio.cpp CUDA F16 | 0,264 | 19,2 ms | 5.926 MiB |

El acompañamiento resulta 1,92x más rápido. El TTFA excluye la captura de audio en vivo y el búfer de reproducción. Las comprobaciones de CUDA se superaron para peticiones repetidas, reset, streaming y entrada en vivo; la salida offline y en vivo coincide exactamente dentro de la misma configuración nativa y la memoria se mantiene estable entre peticiones. Al reproducir los mismos códigos de salida, la similitud coseno de la forma de onda del decoder supera 0,9999998 frente a Python; los tokens del encoder y las generaciones en modo libre no son idénticos, con una similitud coseno del latente del encoder de 0,9992. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 5,9 GB de pico en CUDA con pesos F16 según la validación; el repositorio completo ocupa 9,3 GB, por lo que la variante Q8_0 o Q4_K reduce el almacenamiento y puede reducir la memoria en función de la conversión en sesión.
- GPU recomendadas: RTX 5090 (medida en la validación); por el rango de VRAM, cabría esperar GPUs de consumo de gama alta con 8 GB o más, aunque no se documentan pruebas en otros modelos concretos.
- Cabe en GPU de consumo: sí, según el pico de 5,9 GB reportado, siempre que se disponga de al menos esa cantidad de VRAM libre.
- Opciones de despliegue: runtime nativo audio.cpp (CLI audiocpp_cli y API de sesión C++), con backends CUDA, CPU y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el modelo es de audio y no de texto.
- Latencia y throughput: RTF de 0,257 en text-only y 0,264 en acompañamiento (CUDA F16, RTX 5090), con TTFA de cómputo de 19,2 ms y tramas de streaming de 40 ms. Los tiempos son de un build Debug, por lo que un build de release podría mejorar las cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RTF acompañamiento | VRAM pico | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| Magenta RealTime 3 GGUF (audio.cpp) | 2.582.965.736 | no disponible | 0,264 | 5.926 MiB | CC BY 4.0 | audio.cpp nativo (CUDA/CPU/Vulkan) |
| Magenta RealTime 3 oficial (Python/JAX) | no disponible en la información | no disponible | 0,507 | 16.946 MiB | CC BY 4.0 (pesos) | Python/JAX |
| Otros modelos de generación musical | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros sistemas de generación musical (por ejemplo, modelos de la familia MusicGen u otros) no está disponible en la información proporcionada. La única referencia cuantitativa es frente a la implementación oficial del propio modelo base.

## Limitaciones y advertencias

- La pull request de audio.cpp que da soporte a este modelo no se ha fusionado en la rama principal, según advierte la propia model card; el soporte puede ser inestable o cambiar.
- Los tokens del encoder y las generaciones en modo libre no son idénticos a la implementación oficial (similitud coseno del latente de 0,9992), por lo que pueden aparecer diferencias audibles menores en comparación con Python/JAX.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas; al ser un modelo musical, el riesgo de alucinación se traduce en contenido musical no fiable o incoherente, no evaluado en la información disponible.
- La longitud de contexto no está especificada, lo que limita la planificación de entradas largas.
- El uso comercial está permitido bajo CC BY 4.0 siempre que se atribuya a Google y a los autores originales de Magenta RealTime 3; el código upstream es Apache 2.0 y los paquetes convertidos conservan los términos del modelo original.
- La validación se realizó con un build Debug y en una única GPU (RTX 5090); el rendimiento en otras GPU, en CPU o en Vulkan no está cuantificado más allá de indicarse que las comprobaciones de completitud pasan.
- La conversión de pesos en sesión (por ejemplo, a q4_k) añade tiempo de preparación; se recomienda usar paquetes pre-cuantizados para evitarlo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/audio-cpp/Magenta-RealTime-3-GGUF
- Modelo oficial: https://huggingface.co/google/magenta-realtime-3
- Model card oficial: https://github.com/magenta/magenta-realtime/blob/main/MODEL-MRT3.md
- Runtime audio.cpp: https://github.com/0xShug0/audio.cpp
