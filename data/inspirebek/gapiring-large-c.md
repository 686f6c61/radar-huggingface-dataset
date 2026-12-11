# inspirebek/gapiring-large-c

## Resumen

Gapiring Large C es un motor de inferencia de síntesis de voz (text-to-speech) escrito íntegramente en C para el modelo uzbeko Gapiring Large v2, un modelo de 327 millones de parámetros derivado de Kyutai Pocket TTS. Lo desarrolla el usuario inspirebek y su propuesta no es un modelo nuevo, sino una reimplementación completa del pipeline de inferencia (text conditioner, language model principal, flow LM y decodificador Mimi) eliminando por completo la dependencia de ONNX Runtime. El resultado es un binario que solo necesita un compilador de C, libm y pthread para funcionar.

La relevancia del proyecto está en la eficiencia: según la model card, el motor reduce el tiempo de síntesis de 7581,2 ms a 2509,2 ms sobre el mismo Apple M5 (factor de tiempo real de 7,65x a 21,8x), recorta el peso de los ficheros de 345,9 MB a 217,4 MB y baja el pico de RAM de 786,8 MB a 358,1 MB, manteniendo una calidad casi idéntica medida por CER de ASR (0,2522 frente a 0,2565). Además, corre a velocidad cercana al tiempo real en un Snapdragon 675, lo que lo hace viable en dispositivos móviles de gama media.

El modelo cubre uzbeko e inglés, se distribuye con licencia MIT para el código y CC BY 4.0 para los pesos, y está pensado para despliegues embebidos y de bajos recursos donde instalar ONNX Runtime o un stack de Python no es una opción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en cuatro etapas (text conditioner, language model, flow LM, decodificador Mimi); adaptación de Kyutai Pocket TTS |
| Parametros totales | 327 millones (modelo base Gapiring Large v2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 group-128 (pack principal), int8 (convoluciones Mimi); referencia a int8 en el modelo original |
| Idiomas soportados | uzbeko (uz), inglés (en) |
| Licencia | MIT (código); CC BY 4.0 (pesos) |
| Formato de pesos | Ficheros `.bin` personalizados empaquetados desde el bundle ONNX original; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Gapiring Large v2 de islomov, es una adaptación de Kyutai Pocket TTS con 327 millones de parámetros. El pipeline consta de cuatro etapas secuenciales: un text conditioner que convierte el texto en representaciones, un language model principal, un flow LM para la generación acústica y un decodificador Mimi que produce el audio final. Gapiring Large C no reentrena el modelo: reimplementa toda la inferencia en C y repaqueta los pesos originales int8 en un pack int4 group-128 para el modelo principal y un pack int8 para las convoluciones de Mimi, sin sustituir en ningún momento por modelos más pequeños tipo Edge o Nano.

La innovación técnica está en el motor: kernels NEON, SME y AVX2/AVX-VNNI con selección en tiempo de ejecución por sondeo de CPUID, un pool de hilos propio, guardado y clonación de estado de voz, decodificación multi-secuencia por lotes y pipelining opcional de Mimi. La compilación en Apple Silicon puede activar rutas SME mediante `-march=+sme` con comprobación por sysctl (`GAP_NO_SME=1` las desactiva); en x86_64 los kernels AVX-VNNI solo se ejecutan tras la sonda de CPUID y son exactos a nivel entero respecto a AVX2. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original (número de tokens, composición, RLHF/DPO).

## Capacidades

- Síntesis de voz (text-to-speech) en uzbeko e inglés a partir de texto.
- Control de voz mediante ficheros de estado de voz (`voice.raw`) con soporte de guardado y clonación de estado.
- Generación determinista controlable por semilla (`seed`) en la CLI y en el wrapper de Python.
- Inferencia multi-hilo configurable (número de hilos como parámetro).
- Decodificación por lotes de múltiples secuencias (`stream_batch()` opcional en el wrapper Python).
- Pipelining opcional de la etapa Mimi para solapar etapas del pipeline.
- Ejecución sin dependencias en el núcleo: solo compilador de C, libm y pthread.
- Soporte multiplataforma verificado: macOS Apple Silicon, Linux x86_64, Windows x86_64 y Android arm64.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en aplicaciones móviles Android: el motor corre en un Snapdragon 675 a 53,7 ms por frame con 4 hilos en modo síncrono, lo que permite integrar lectura de texto en voz alta en apps de gama media sin depender de servicios en la nube.
- Asistentes de voz embebidos en uzbeko: al necesitar solo un compilador de C y libm, el binario puede desplegarse en dispositivos con recursos limitados donde instalar ONNX Runtime o Python no es viable.
- Lectura de contenido para accesibilidad: la ventana de contexto y el pipeline permiten convertir artículos o notificaciones a voz con una latencia de síntesis de aproximadamente 2,5 segundos para seis enunciados en Apple M5.
- Servidores de TTS de bajo coste: el pico de RAM de 358 MB y el factor de tiempo real de 21,8x permiten atender múltiples peticiones concurrentes en hardware modesto usando el pool de hilos y el benchmark de servidor incluido (`bench_server.py`).
- Integración en pipelines de CI/CD o herramientas de línea de comandos: la CLI `gap_tts` acepta pesos, voz, ids y parámetros como argumentos, lo que facilita automatizar la generación de audios en scripts de build o pruebas.
- Prototipado e investigación en TTS de bajos recursos: el código en C y los repaqueteros (`pack_weights.py`, `pack_textcond.py`, `pack_flow.py`, `pack_mimi8.py`, `pack_mimi.py`) permiten experimentar con la cuantización y el pipeline sin el stack de ONNX.
- Generación de voces para contenido en uzbeko: el soporte de clonación de estado de voz permite reutilizar un perfil de voz consistente en producciones de audio.

## Benchmarks y rendimiento

| Metrica | Gapiring Large v2 original (ONNX int8) | Gapiring Large C (motor C) |
|---|---|---|
| CER de ASR, media (menor es mejor) | 0,2565 | 0,2522 |
| Tiempo de sintesis, 6 enunciados (Apple M5) | 7581,2 ms (2 hilos) | 2509,2 ms (1 hilo) |
| Factor de tiempo real | 7,65x | 21,8x |
| Peso total de ficheros | 345,9 MB | 217,4 MB |
| Pico de RAM (benchmark) | 786,8 MB | 358,1 MB |
| Bucle por frame en movil (Snapdragon 675) | no medido | 53,7 ms a 4 hilos (sincrono) |

Condiciones declaradas por el autor: la velocidad procede de dos ejecuciones en caliente sobre el mismo Apple M5 con la misma carga de seis enunciados (original: 2 hilos, unos 58 s de audio; motor C: 1 hilo, 54,65 s de audio). La calidad proviene de una comparación separada con faster-whisper large-v3-turbo en Modal; el rango por enunciado del motor C es 0,149-0,396 y el del original solo se publica como media. En Windows x86_64 se midió un CER de 0,25 sobre una muestra de 7 palabras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 358,1 MB medido en el benchmark con el pack int4/int8.
- Almacenamiento: 217,4 MB de ficheros de pesos empaquetados.
- GPU recomendadas: no se documenta uso de GPU; el motor es de CPU con kernels NEON, SME, AVX2 y AVX-VNNI.
- Cabe en hardware de consumo: verificado en Apple Silicon (M5), x86_64 con AVX2 (y AVX-VNNI con sonda CPUID) y Android arm64 (Snapdragon 675).
- Opciones de despliegue: CLI `gap_tts` compilada con `cc` o `zig cc`, wrapper Python `PocketC` (requiere numpy, tokenizers, onnxruntime y soundfile solo para el wrapper y el benchmark), y servidor de benchmark `bench_server.py`.
- Latencia y throughput: 2509,2 ms para 6 enunciados (54,65 s de audio) en Apple M5 con 1 hilo, equivalente a 21,8x tiempo real; 53,7 ms por frame en Snapdragon 675 con 4 hilos.
- Compilación: `cc -O3 -ffast-math -march=native -std=gnu11 gap_tts.c cengine/gapiring_main.c -o gap_tts -lm -pthread` en macOS/Linux; `zig cc` para Windows y Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gapiring Large C | 327 M (base Gapiring Large v2) | no disponible | CER 0,2522; 21,8x tiempo real en Apple M5 | MIT (codigo) / CC BY 4.0 (pesos) | Hugging Face |
| Gapiring Large v2 (original, ONNX int8) | 327 M | no disponible | CER 0,2565; 7,65x tiempo real en Apple M5 | no disponible en la informacion | Hugging Face (islomov/gapi-uz-gapiring-v2) |
| Kyutai Pocket TTS | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

La comparación directa solo es posible frente al modelo original, ya que la información proporcionada no incluye datos de otros sistemas TTS en uzbeko ni de Pocket TTS más allá de su mención como base arquitectónica.

## Limitaciones y advertencias

- El modelo solo cubre uzbeko e inglés; no hay soporte documentado de otros idiomas.
- La calidad se midió con CER de ASR (0,2522 de media, rango 0,149-0,396 por enunciado), lo que indica errores de pronunciación o inteligibilidad no despreciables en algunos casos.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes, y el tamaño del repo figura como 0.0 GB; los pesos reales están en un repositorio separado (inspirebek/gapiring-large-c-model) con licencia CC BY 4.0, distinta de la MIT del código.
- La licencia CC BY 4.0 de los pesos exige atribución en usos derivados y comerciales; conviene revisar los términos antes de producción.
- El wrapper Python tiene una limitación declarada por el autor: su inicialización también busca (texto truncado en la model card) y depende de numpy, tokenizers, onnxruntime y soundfile, lo que contradice parcialmente la promesa de cero dependencias del núcleo.
- Las rutas SME en Apple Silicon y AVX-VNNI en x86_64 dependen de sondeo en tiempo de ejecución; en CPUs sin esas extensiones se usan rutas más lentas (AVX2 o genéricas).
- No hay datos publicados sobre sesgos, comportamiento fuera de dominio ni robustez ante texto con ruido o code-switching uzbeko-inglés.
- No se documentan benchmarks estándar de calidad TTS (MOS, WER humano) más allá del CER de ASR.
- El proyecto está en fase temprana (creado en diciembre de 2026 según los metadatos) y sin comunidad de usuarios verificable.

## Enlaces

- Repositorio del modelo: https://huggingface.co/inspirebek/gapiring-large-c
- Repositorio de pesos: https://huggingface.co/inspirebek/gapiring-large-c-model
- Modelo base: https://huggingface.co/islomov/gapi-uz-gapiring-v2
- Kyutai Pocket TTS (arquitectura de referencia): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
