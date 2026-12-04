# moonbox-dev/parakeet-ultra-TensorRT

## Resumen

Parakeet Ultra TensorRT es una compilación a motores TensorRT del modelo de reconocimiento automático del habla Parakeet Ultra, desarrollado originalmente por Moondream como un ajuste posterior (post-training) del NVIDIA Parakeet TDT 0.6B v3. Esta versión la publica moonbox-dev y su objetivo es ofrecer inferencia acelerada sobre GPUs NVIDIA RTX sin necesidad de recompilar motores para cada tarjeta concreta. El modelo resuelve la transcripción de audio a texto en 25 idiomas europeos, con puntuación y mayúsculas incluidas, partiendo de entrada mono a 16 kHz.

La arquitectura subyacente es FastConformer-TDT (Token-and-Duration Transducer), un encoder Conformer con decodificación transducer que predice tanto tokens como duraciones. Mantiene los mismos 0,6 mil millones de parámetros, el mismo tokenizador y el mismo vocabulario que el modelo base de NVIDIA, por lo que la compilación a TensorRT no altera el comportamiento del modelo, solo la ruta de ejecución.

La relevancia de esta ficha está en el empaquetado: los motores son compatibles a nivel de hardware (Ampere y posteriores: RTX 30, 40 y 50) y a nivel de versión (cualquier TensorRT 10.x desde 10.13 mediante el runtime ligero), lo que evita reconstrucciones. El repositorio ocupa 2,7 GB e incluye un runner en numpy que no depende de PyTorch, lo que simplifica el despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 40 s de audio por inferencia (T de 10 a 4.000 frames de 10 ms) |
| Tipos de cuantizacion | fp16 (motores TensorRT); el modelo base ofrece builds ONNX int8 e int4 |
| Idiomas soportados | 25 idiomas europeos |
| Licencia | cc-by-4.0 |
| Formato de pesos | motores TensorRT (.engine) más tokenizer.json, mel_filters.npy y scripts en Python |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-TDT: un encoder Conformer que procesa características log-mel normalizadas de 128 dimensiones con frames de 10 ms, seguido de un decodificador transducer con red de predicción LSTM y una red conjunta (joint) que emite logits sobre 8.193 tokens más 5 logits de duración (0 a 4 frames). La salida del encoder tiene dimensión 640 y una resolución temporal reducida en un factor de 8. Esta compilación divide el modelo en tres motores TensorRT independientes: encoder, decoder y joint.

El modelo original es un post-entrenamiento de NVIDIA Parakeet TDT 0.6B v3, por lo que hereda su tokenizador, vocabulario y arquitectura. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica de esta versión es la compilación a TensorRT con compatibilidad de hardware y versión: los motores se construyen de forma compatible con Ampere y posteriores y con TensorRT 10.x desde 10.13, a cambio de una ligera pérdida de velocidad frente a un motor optimizado para una GPU concreta. Los casts de fp16 se pliegan en pesos fp32, de modo que la aritmética de los motores es fp32 como en el build ONNX.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio mono a 16 kHz.
- Transcripción con puntuación y mayúsculas incluidas.
- Soporte de 25 idiomas europeos.
- Decodificación greedy TDT implementada en numpy, equivalente a `ParakeetForTDT.generate` de transformers.
- Procesamiento de audio de hasta 40 segundos por inferencia.
- Ejecución sin PyTorch: solo requiere TensorRT, Polygraphy, numpy, tokenizers y soundfile.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa audio de hasta 40 segundos por inferencia con puntuación y mayúsculas, adecuado para dividir grabaciones largas en segmentos y generar actas legibles en varios idiomas europeos.
- Subtitulado automático de vídeo: su factor de tiempo real de 0,020 sobre una RTX 3080 Laptop permite transcribir material audiovisual mucho más rápido que en tiempo real, integrable en pipelines de postproducción.
- Atención al cliente con voz: la transcripción multilingüe permite convertir llamadas en texto para análisis de calidad, búsqueda y cumplimiento normativo en centros de contacto europeos.
- Indexación y búsqueda de archivos de audio: al transcribir con precisión y puntuación, el texto resultante se puede indexar en motores de búsqueda o sistemas RAG para recuperar fragmentos de audio por contenido.
- Investigación lingüística y corpus: el soporte de 25 idiomas europeos facilita la creación de corpus transcritos comparables entre lenguas con un único modelo.
- Despliegue en estaciones de trabajo con RTX: los motores compatibles con Ampere y posteriores permiten ejecutar ASR en equipos con RTX 30, 40 o 50 sin recompilar, útil para prototipos y entornos de laboratorio.
- Transcripción en entornos sin PyTorch: el runner en numpy y el runtime ligero de TensorRT simplifican el empaquetado en contenedores mínimos de producción.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a 400 clips de LibriSpeech test-clean, decodificación greedy, sobre una RTX 3080 Laptop GPU.

| Modelo | WER | Transcripciones idénticas al build ONNX | Factor de tiempo real (RTF) |
|---|---|---|---|
| ONNX fp16 (CUDA) | 1,83 % | - | 0,025 |
| TensorRT fp16 | 1,83 % | 400 de 400 | 0,020 |

El criterio de aceptación fijado antes de la primera ejecución era un WER como máximo 1 punto por encima del build ONNX; el resultado lo iguala y mejora el RTF. El factor de tiempo real corresponde al pipeline completo; la extracción de características y las llamadas token a token del decoder y el joint se ejecutan desde Python, por lo que la mayor parte del tiempo se consume fuera del encoder.

## Requisitos de hardware

- VRAM estimada: el encoder ocupa 2,57 GB en fp16, más 69,3 MB del decoder y 54,9 MB del joint; en total, en torno a 2,7 GB de pesos, con overhead adicional de activaciones y runtime.
- GPU recomendadas: cualquier GPU NVIDIA Ampere o posterior (RTX 30, 40 y 50 series); los motores son compatibles a nivel de hardware y no requieren recompilación.
- Cabe en GPU de consumo: sí, en tarjetas RTX 30 series y superiores con suficiente VRAM (los benchmarks se realizaron en una RTX 3080 Laptop).
- Opciones de despliegue: TensorRT 10.13 o superior mediante `tensorrt-cu12` o `tensorrt-lean-cu12`, más Polygraphy, numpy, tokenizers y soundfile; el runner `trt_runner.py` no depende de PyTorch.
- Latencia y throughput: RTF de 0,020 en el pipeline completo sobre RTX 3080 Laptop, es decir, unas 50 veces más rápido que el tiempo real en ese hardware.
- No hay soporte int8 en estos motores: TensorRT requiere activaciones calibradas; para archivos más pequeños se remite a los builds ONNX int8 e int4 del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parakeet Ultra TensorRT (esta ficha) | 0,6 B | hasta 40 s de audio | 25 europeos | cc-by-4.0 | motores TensorRT |
| Parakeet Ultra (Moondream) | 0,6 B | hasta 40 s de audio | 25 europeos | cc-by-4.0 | safetensors / ONNX |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6 B | no disponible | 25 europeos | no disponible | safetensors |
| Build ONNX fp16 de Parakeet Ultra | 0,6 B | hasta 40 s de audio | 25 europeos | cc-by-4.0 | ONNX |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de benchmarks frente a otros modelos ASR de la competencia.

## Limitaciones y advertencias

- El modelo está pensado para audio mono a 16 kHz; otras frecuencias de muestreo o canales múltiples requieren preprocesado.
- La ventana de inferencia está limitada a 40 segundos por pasada (T de 10 a 4.000 frames); audios más largos deben segmentarse.
- No se dispone de información sobre sesgos concretos del modelo en la documentación proporcionada.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no representados en el entrenamiento o vocabulario técnico específico.
- El WER de referencia (1,83 %) se midió sobre LibriSpeech test-clean, un corpus relativamente limpio; el rendimiento en condiciones reales puede degradarse.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base de NVIDIA del que deriva.
- Los motores TensorRT requieren TensorRT 10.13 o superior y GPU Ampere o posterior; no funcionan en GPUs más antiguas ni en entornos sin NVIDIA.
- No hay soporte int8 en esta compilación, por lo que el tamaño de los motores no se puede reducir más allá de fp16 sin recurrir a los builds ONNX.
- La mayor parte del tiempo de ejecución se consume en Python (extracción de características y decodificación token a token), lo que limita las ganancias del encoder compilado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/parakeet-ultra-TensorRT
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Build TensorRT de referencia (Parakeet TDT 0.6B v3): https://huggingface.co/moonbox-dev/parakeet-tdt-0.6b-v3-TensorRT
