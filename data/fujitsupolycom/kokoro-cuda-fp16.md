# FujitsuPolycom/kokoro-cuda-fp16

## Resumen

kokoro-cuda-fp16 es un paquete de inferencia precompilado para el modelo de síntesis de voz hexgrad/Kokoro-82M, publicado por FujitsuPolycom. No se trata de un modelo nuevo, sino de una redistribución optimizada de los pesos de Kokoro-82M en FP16, junto con los 54 embeddings de voz del modelo original, el vocabulario de fonemas IPA y binarios nativos para `aarch64` con arquitectura `sm_87` (Jetson Orin). El objetivo es permitir la ejecución de Kokoro sin Python, sin PyTorch y sin cuDNN, mediante un motor CUDA propio de 266 KiB que solo hace `dlopen("libcuda.so.1")`.

El modelo subyacente, Kokoro-82M, es un TTS de 82 millones de parámetros con arquitectura StyleTTS2 (encoder BERT para duración, decoder con bloques Snake y generación de F0 y ruido), capaz de generar audio a 24 kHz en ocho idiomas. Este paquete concreto resuelve el problema del despliegue en entornos embebidos: elimina las dependencias pesadas del stack de PyTorch y ofrece pesos ya plegados (`weight_norm` pre-folded, biases LSTM pre-sumados) listos para GEMM.

La relevancia actual radica en su huella mínima (226,83 MiB de asignación GPU total, sin allocaciones dinámicas por llamada) y su factor de tiempo real de 10,1 a 10,4× RTFx en una Jetson Orin Nano de 8 GiB. Es una opción práctica para TTS en dispositivos de borde con GPU NVIDIA, aunque el bundle de binarios solo cubre `aarch64 sm_87`; en otras plataformas hay que compilar desde el repositorio fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (encoder BERT para duración, decoder con bloques Snake, predicción de F0 y N) |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada en fonemas IPA) |
| Tipos de cuantizacion | FP16 (pesos empaquetados); FP32 para normas, biases, Snake alpha, F0, N y m_source |
| Idiomas soportados | en, es, fr, hi, it, ja, pt, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` propietario alineado a 256 bytes (447 tensores); no es safetensors ni GGUF |
| Vocabulario | 114 entradas IPA (`tokens.txt`) |
| Voces | 54 embeddings de hablante Kokoro v1.0 (54 × 510 × 256 FP16) |
| Frecuencia de muestreo | 24 kHz mono PCM |
| Tamano del repo | 0,2 GB (~170 MiB de bundle) |
| Huella GPU | 156,10 MiB pesos + 70,73 MiB scratchpad estático = 226,83 MiB |

## Arquitectura y entrenamiento

El modelo base Kokoro-82M emplea una arquitectura StyleTTS2 con un encoder de tipo BERT para la predicción de duración fonémica, un decoder que genera la forma de onda mediante bloques convolucionales con activaciones Snake, y cabezas auxiliares para F0 y ruido (`m_source`). Los pesos de este bundle están preprocesados: `weight_norm` plegado, biases de LSTM sumados previamente, matrices GEMM-ready para `ups.{0,1}` y tensores FP16 junto con normas y biases en FP32 para preservar estabilidad numérica. No se proporcionan datos sobre el corpus de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información disponible.

La innovación técnica del paquete no está en el modelo sino en el motor de inferencia: `libkokoro_cuda.so` (266,4 KiB) usa únicamente `dlopen("libcuda.so.1")` y no enlaza cuDNN ni PyTorch. La auditoría con `readelf -d` muestra dependencias solo de `libstdc++`, `libm`, `libgcc_s` y `libc`; en tiempo de ejecución, `/proc/self/maps` solo lista `libcuda.so.1` y `libkokoro_cuda.so`. Los embeddings de voz se cargan con `mmap`. El CLI opcional abre `libespeak-ng.so.1` en tiempo de ejecución vía `dlopen` para la conversión texto-fonema, sin enlazarlo ni redistribuirlo.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz mono PCM en ocho idiomas: inglés, español, francés, hindi, italiano, japonés, portugués y chino.
- 54 voces de hablante preentrenadas (embeddings Kokoro v1.0), seleccionables por nombre (por ejemplo, `af_heart`).
- Entrada directa en fonemas IPA mediante `--phonemes`, lo que permite operar sin espeak-ng.
- Conversión texto-fonema opcional mediante `dlopen` de la `libespeak-ng.so.1` del sistema.
- Ejecución sin Python, sin PyTorch y sin cuDNN, con cero allocaciones dinámicas por llamada.
- Inferencia determinista con paridad numérica alta frente a la referencia PyTorch FP32 (correlación de Pearson 0,9999+ en capas intermedias y 0,9922 en la forma de onda final).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Síntesis de voz en dispositivos de borde con Jetson Orin: el bundle incluye binarios `aarch64 sm_87` listos para ejecutar con `kokoro-cli`, sin instalar Python ni PyTorch, lo que simplifica el despliegue en robots, cámaras o pasarelas industriales.
- Lectura de avisos y notificaciones en sistemas embebidos: con 10,1–10,4× RTFx y 226,83 MiB de huella GPU, puede generar mensajes cortos en tiempo real en una Orin Nano de 8 GiB mientras la GPU atiende otras tareas.
- Asistentes de voz locales con privacidad: al no requerir servicios en la nube ni stack de PyTorch, el audio se sintetiza íntegramente en el dispositivo, útil en entornos sanitarios o industriales con datos sensibles.
- Audiolibros y contenido largo en ocho idiomas: las 54 voces y el soporte multilingüe permiten narrar textos en inglés, español, francés, hindi, italiano, japonés, portugués y chino con una sola instalación.
- Accesibilidad y lectores de pantalla: la entrada directa en fonemas IPA (`--phonemes`) permite control fino de la pronunciación en aplicaciones de asistencia a personas con discapacidad visual.
- Integración en pipelines de CI/CD o pruebas automatizadas: el CLI determinista y las sumas SHA-256 permiten generar audios de referencia reproducibles para tests de regresión de calidad de voz.
- Prototipado de interfaces conversacionales: sirve como capa TTS de un sistema mayor (por ejemplo, un LLM local) siempre que se le pasen los fonemas o el texto ya procesado, ya que no hace razonamiento ni tool calling.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| RTFx (Jetson Orin Nano 8 GiB, sm_87) | 10,1–10,4× a 24 kHz mono PCM |
| Correlacion Pearson vs. PyTorch FP32 (capas intermedias) | 0,9999+ (`bert_dur`, `d`, `F0_pred`, `N_pred`, `t_en`, `asr`, `dec_x`, `conv_post`) |
| Correlacion Pearson vs. PyTorch FP32 (forma de onda final) | 0,9922 |
| Huella GPU total | 226,83 MiB (156,10 MiB pesos + 70,73 MiB scratchpad) |
| Allocaciones dinamicas por llamada | cero |

No se han publicado resultados de benchmarks estándar (MOS, MCD, WER de ASR) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 226,83 MiB de asignación GPU total, sin allocaciones dinámicas por llamada.
- GPU verificada: Jetson Orin Nano 8 GiB con arquitectura `sm_87` (`aarch64`).
- Otras GPU SM80+: el bundle no incluye binarios; hay que compilar `libkokoro_cuda.so` y `kokoro-cli` desde el repositorio `kokoro-cuda` con `make` y reutilizar los mismos `kokoro_fp16.bin`, `voices_fp16.bin` y `tokens.txt`.
- Cabe en cualquier GPU consumer NVIDIA con SM80 o superior (RTX 30xx, 40xx, A100, H100) tras compilar, dado el reducido tamaño de pesos.
- Opciones de despliegue: CLI nativo `kokoro-cli` (zero-Python), biblioteca compartida `libkokoro_cuda.so` vía `dlopen`, o el stack original de Kokoro con PyTorch si se prefiere.
- Latencia y throughput: RTFx de 10,1–10,4× en Jetson Orin Nano 8 GiB; no se dispone de mediciones para otras GPU.
- Almacenamiento: bundle de ~170 MiB; repo de 0,2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| kokoro-cuda-fp16 (este) | 82 M | 8 | Apache 2.0 | Binarios `aarch64 sm_87` + CLI zero-Python | Pesos FP16 empaquetados, sin cuDNN ni PyTorch, 10,1–10,4× RTFx en Orin Nano |
| hexgrad/Kokoro-82M | 82 M | 8 | Apache 2.0 | PyTorch / ONNX | Modelo base original; requiere stack Python |
| Kokoro ONNX (variantes de la comunidad) | 82 M | 8 | Apache 2.0 | onnxruntime | Portabilidad a CPU y GPU sin CUDA nativo; rendimiento variable |
| Piper TTS | ~5–20 M por voz | decenas | MIT / GPL según voz | binario C++ | Muy ligero en CPU, pero menos voces y calidad distinta; no comparable en GPU |

No se dispone de datos de benchmarks comparativos directos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El bundle de binarios solo cubre `aarch64` con `sm_87` (Jetson Orin); en `x86_64` u otras GPU SM80+ hay que compilar desde el repositorio fuente.
- El formato de pesos es `.bin` propietario alineado a 256 bytes, no safetensors ni GGUF; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Es exclusivamente un modelo TTS: no hace razonamiento, tool calling, agentes ni procesamiento multimodal de entrada.
- La conversión texto-fonema depende de `libespeak-ng.so.1` (GPLv3) del sistema, abierta vía `dlopen`; para evitar cualquier dependencia GPL hay que pasar fonemas IPA manualmente con `--phonemes`.
- La paridad numérica con la referencia PyTorch FP32 es alta pero no exacta (0,9922 en la forma de onda final), lo que puede introducir diferencias audibles mínimas.
- No se han publicado métricas subjetivas de calidad (MOS) ni de inteligibilidad (WER de ASR) en la información disponible.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí puede producir pronunciaciones incorrectas en palabras fuera del vocabulario IPA o en idiomas con fonética compleja.
- Sesgos conocidos: no disponibles; al derivar de Kokoro-82M, hereda las características y posibles sesgos de sus datos de entrenamiento, no documentados aquí.
- La licencia Apache 2.0 permite uso comercial, pero la redistribución de `espeak-ng` no está cubierta por ella; el paquete no lo redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/kokoro-cuda-fp16
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio del motor: https://github.com/FujitsuPolycom/kokoro-cuda
