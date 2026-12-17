# KovaML/GigaAM-v4-RNNT-ONNX-INT8

## Resumen

GigaAM-v4-RNNT-ONNX-INT8 es una exportación cuantizada del modelo de reconocimiento automático del habla ai-sage/GigaAM-v4 (revisión `rnnt`), publicada por KovaML. Convierte el encoder a ONNX y aplica cuantización dinámica INT8 a 138 capas `MatMul`, con el objetivo de ejecutar ASR local en CPU con bajo consumo de memoria y sin dependencias de PyTorch ni de Transformers.

El modelo mantiene la arquitectura dual-head RNN-T (dos cabezas de salida: `e2e` con puntuación y normalización de números, y `raw` en minúsculas sin formato) y está orientado a ruso e inglés. Su relevancia radica en el equilibrio entre tamaño y precisión: reduce el repositorio a 254 MB, el pico de RAM a 820 MB y mantiene un WER de 4,63 % en Golos (ruso) y 2,51 % en LibriSpeech clean (inglés), con una velocidad de 55,3× tiempo real sobre 4 hilos de CPU.

Es una opción práctica para despliegues en dispositivos sin GPU, entornos embebidos o servicios donde el coste de memoria y la ausencia de dependencias pesadas son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T dual-head (encoder + predictor + joint), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; inferencia de un solo paso hasta 30 s de audio (el runner divide a partir de 26 s) |
| Tipos de cuantizacion | INT8 dinámico (ONNX Runtime `quantize_dynamic`); también disponible la variante FP32 en el flujo de exportación |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`rnnt_encoder_int8.onnx`, `rnnt_advance.onnx`) |
| Tamano del repositorio | 0,3 GB (254 MB de pesos efectivos) |
| Entrada de audio | Log-Mel HTK de 64 bins, 16 kHz PCM16 WAV |
| Tokenizadores incluidos | SentencePiece `e2e` y `raw` |
| Hilos de CPU de referencia | 4 |

## Arquitectura y entrenamiento

El modelo original ai-sage/GigaAM-v4 emplea una arquitectura RNN-T (Recurrent Neural Network Transducer) con dos cabezas de decodificación que comparten encoder: una salida `e2e` que produce texto capitalizado, con puntuación y números en dígitos, y una salida `raw` en minúsculas que preserva los números tal como se pronuncian. La exportación ONNX mantiene el modelo de contexto completo (full-context), es decir, sin modo streaming.

La cuantización se aplica únicamente al encoder: 138 capas `MatMul` se convierten a `DynamicQuantizeLinear` + `MatMulInteger` mediante `onnxruntime.quantization.quantize_dynamic`. El runner `transcribe.py` calcula el espectrograma Log-Mel de 64 bins en NumPy y desactiva la arena de memoria de ONNX Runtime (`enable_cpu_mem_arena=False`) para devolver los buffers temporales al sistema operativo tras cada transcripción. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en ruso e inglés con dos formatos de salida simultáneos (`e2e` y `raw`).
- Salida `e2e` con capitalización, puntuación y normalización de números a dígitos.
- Salida `raw` en minúsculas con números escritos como palabras.
- Inferencia de un solo paso para audios de hasta 30 segundos.
- Segmentación automática de audios largos en pausas de RMS bajo (a partir de 26 s) en el runner incluido.
- Ejecución en CPU sin PyTorch ni Transformers, solo con ONNX Runtime.
- Modos de salida por CLI: texto plano, `--mode both` y `--json`.
- API Python mediante la clase `GigaAMOnnx`.
- No incluye VAD neuronal, timestamps a nivel de palabra ni modo streaming.

## Casos de uso

- Transcripción local en portátiles sin GPU: el modelo carga en 0,43 s y usa 406 MB de RAM tras la carga, por lo que puede ejecutarse en equipos con 8 GB de memoria mientras se realizan otras tareas.
- Servicios de subtitulado en ruso e inglés: con 55,3× tiempo real sobre 4 hilos, un audio de 10 minutos se transcribe en torno a 11 segundos, adecuado para pipelines de generación de subtítulos por lotes.
- Atención al cliente con grabaciones de llamadas: la salida `e2e` con puntuación y números en dígitos facilita el análisis posterior (extracción de importes, fechas, identificadores) sin postprocesado adicional.
- Procesamiento en dispositivos embebidos o edge: el repositorio de 254 MB y la ausencia de dependencias de PyTorch permiten integrarlo en imágenes Docker pequeñas o en dispositivos con recursos limitados.
- Pipelines de datos en servidores sin GPU: la velocidad de 1,5× respecto a PyTorch CPU y el menor pico de RAM (820 MB frente a 1.499 MB) reducen el coste por hora de transcripción masiva.
- Investigación y evaluación de ASR: al incluir las dos cabezas (`e2e` y `raw`) y tokenizadores SentencePiece, permite comparar normalización de texto y evaluación con referencias en palabras o dígitos.
- Integración en aplicaciones de escritorio: el runner CLI con salida `--json` simplifica la invocación desde procesos externos sin cargar un runtime de deep learning completo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 800 clips (400 de `SberDevices/Golos` en ruso, 26,9 min, 2.029 palabras; 400 de `LibriSpeech test-clean` en inglés, 53,8 min, 8.710 palabras), medidos en un MacBook Pro con Apple M5 Pro, 4 hilos de CPU:

| Build | RU Golos `e2e` WER | RU Golos `raw` WER | EN LibriSpeech `clean` `e2e` WER | EN LibriSpeech `clean` `raw` WER |
|---|---:|---:|---:|---:|
| PyTorch CPU | 4,44 % (90/2.029) | 3,99 % (81/2.029) | 2,58 % (225/8.710) | 2,20 % (192/8.710) |
| ONNX FP32 | 4,44 % (90/2.029) | 3,99 % (81/2.029) | 2,58 % (225/8.710) | 2,20 % (192/8.710) |
| ONNX INT8 | 4,63 % (94/2.029) | 4,09 % (83/2.029) | 2,51 % (219/8.710) | 2,19 % (191/8.710) |

| Build (4 hilos CPU) | Disco | Carga | RAM tras carga | Pico RAM | Velocidad (80,7 min) |
|---|---:|---:|---:|---:|---:|
| PyTorch original | 486 MB | 2,72 s | 1.228 MB | 1.499 MB | 36,8× (RTF 0,0272) |
| ONNX FP32 | 966 MB | 0,54 s | 1.316 MB | 1.891 MB | 62,8× (RTF 0,0159) |
| ONNX INT8 | 254 MB | 0,43 s | 406 MB | 820 MB | 55,3× (RTF 0,0181) |

Coincidencia entre builds: ONNX FP32 igualó a PyTorch CPU en 800/800 clips; ONNX INT8 coincidió con PyTorch CPU en 755/800 (94,4 %) en modo `raw` y 684/800 (85,5 %) en modo `e2e`, con diferencias mayoritariamente de puntuación o mayúsculas.

## Requisitos de hardware

- VRAM: no aplica; es una build orientada a CPU. En GPU podría ejecutarse con ONNX Runtime, pero no hay datos publicados.
- RAM: 406 MB tras la carga y 820 MB de pico medido en el benchmark; se recomienda al menos 1 GB libre para holgura.
- CPU: el benchmark usa 4 hilos; con más hilos el throughput debería aumentar, aunque no se publican cifras.
- GPU recomendadas: no disponible; el diseño es explícitamente CPU-first.
- Cabe en cualquier portátil o equipo de escritorio moderno con 1 GB de RAM disponible, incluidos equipos sin GPU dedicada.
- Despliegue: ONNX Runtime (incluido en `requirements.txt`), con CLI `transcribe.py` o clase Python `GigaAMOnnx`. No es compatible con `transformers.AutoModel`.
- Latencia y throughput: 55,3× tiempo real (RTF 0,0181) sobre 4 hilos de CPU; carga del modelo en 0,43 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KovaML/GigaAM-v4-RNNT-ONNX-INT8 | no disponible | hasta 30 s por paso | WER 4,63 % RU / 2,51 % EN | MIT | Hugging Face |
| ai-sage/GigaAM-v4 (PyTorch, `rnnt`) | no disponible | hasta 30 s (incluye streaming y VAD) | WER 4,44 % RU / 2,58 % EN | no disponible en la información | Hugging Face |
| ONNX FP32 de GigaAM-v4 | no disponible | hasta 30 s | WER 4,44 % RU / 2,58 % EN | MIT (derivada) | exportación del mismo autor |
| Whisper (familia) | no disponible en la información | 30 s por ventana | no disponible en la información | MIT (variantes abiertas) | Hugging Face |

La comparativa con Whisper se incluye como referencia de categoría ASR multilingüe, pero no se dispone de cifras directas en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo exportación full-context: no incluye modo streaming (`future_context_ms`), VAD neuronal (`vad.safetensors`) ni timestamps a nivel de palabra del paquete PyTorch.
- Inferencia de un solo paso limitada a 30 segundos; audios más largos se dividen en pausas de RMS bajo, lo que puede fragmentar palabras si no hay silencios claros.
- Idiomas evaluados únicamente ruso e inglés; no hay datos de rendimiento en otros idiomas.
- La cuantización INT8 introduce una degradación de +0,10–0,20 puntos porcentuales de WER en ruso y cambios mínimos en inglés; en modo `e2e` el 14,5 % de los clips difieren del original, principalmente en puntuación y mayúsculas.
- No es cargable con `transformers.AutoModel`; requiere el runner incluido o ONNX Runtime directamente.
- Los benchmarks se midieron en un Apple M5 Pro con macOS; el rendimiento en otras CPU (x86, ARM) puede variar y no se publican cifras.
- Licencia MIT: permite uso comercial con atribución, pero conviene revisar la licencia del modelo base ai-sage/GigaAM-v4, no detallada en la información disponible.
- Riesgo de alucinación en ASR: como todo modelo de reconocimiento, puede generar texto plausible en segmentos con ruido o silencio; no se documentan mecanismos de confianza por palabra.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KovaML/GigaAM-v4-RNNT-ONNX-INT8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Documentación de uso detallada: USAGE.md dentro del repositorio
- Dataset Golos: SberDevices/Golos (referenciado en la model card)
- Dataset LibriSpeech test-clean (referenciado en la model card)
