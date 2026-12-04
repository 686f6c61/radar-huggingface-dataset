# EricChen2005/Breeze-ASR-25-int8-ov

## Resumen

Breeze-ASR-25-int8-ov es una conversión a formato OpenVINO IR con compresión de pesos int8 del modelo MediaTek-Research/Breeze-ASR-25, un Whisper large-v2 afinado por MediaTek Research para mandarín taiwanés y para el cambio de código (code-switching) entre mandarín y inglés. El repositorio no entrena ni modifica los pesos: únicamente transforma el modelo original para que pueda ejecutarse sobre CPUs y GPUs integradas de Intel mediante OpenVINO GenAI, lo que reduce de forma notable el coste de despliegue en hardware sin GPU dedicada.

El modelo base es un transformer encoder-decoder de tipo Whisper large-v2, con arquitectura de atención estándar y decodificación autoregresiva con soporte de timestamps. Esta variante int8 está pensada para entornos de transcripción de voz en producción sobre portátiles y equipos de sobremesa con gráfica integrada, un escenario habitual en herramientas de subtitulado, actas de reuniones y asistentes de voz en el mercado taiwanés.

La relevancia actual del artefacto es práctica: demuestra que un modelo de reconocimiento de voz de gama alta puede ejecutarse con una precisión prácticamente idéntica a la de un runtime CUDA int8 (CTranslate2) sobre una GPU Intel Iris Xe, con un factor de tiempo de proceso de 0,34 frente al 0,11 de la referencia en una RTX 4050 Laptop. La licencia Apache-2.0 se hereda del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v2 (transformer encoder-decoder) convertido a OpenVINO IR |
| Parametros totales | no disponible (el modelo base Whisper large-v2 ronda los 1.550 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | int8 (compresion de pesos via optimum-cli export openvino) |
| Idiomas soportados | zh (mandarin taiwanes), en (con code-switching mandarin-ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v2, un transformer encoder-decoder con atención multi-cabeza estándar, entrenado originalmente por OpenAI para reconocimiento de voz multilingüe y posteriormente afinado por MediaTek Research sobre datos de mandarín taiwanés y de conversación con mezcla mandarín-inglés. Esta conversión concreta no aporta entrenamiento adicional: aplica una exportación con `optimum-cli export openvino` usando la tarea `automatic-speech-recognition-with-past` y compresión de pesos int8, generando un grafo OpenVINO IR optimizado para inferencia en CPU e iGPU Intel.

La innovación técnica del artefacto es la conversión en sí: permite ejecutar el pipeline `WhisperPipeline` de OpenVINO GenAI con decodificación greedy y timestamps, e integrar detección de actividad de voz (Silero VAD) sin penalización apreciable de precisión (95,10% con VAD frente a 95,19% sin él en la misma GPU). El autor documenta un comportamiento relevante: en GPU Intel Iris Xe, la búsqueda por haces (beam search) con pesos int8 degrada la salida (75,6% frente a 92,8% de precisión en una muestra de 4 minutos), mientras que en CPU el mismo ajuste funciona correctamente, por lo que recomienda decodificación greedy en GPU.

## Capacidades

- Transcripción de voz a texto en mandarín taiwanés y en inglés.
- Manejo de code-switching mandarín-inglés dentro de una misma intervención, capacidad para la que el modelo base fue específicamente afinado.
- Generación de timestamps a nivel de segmento (`return_timestamps=True`).
- Decodificación greedy y por haces (esta última solo recomendada en CPU).
- Integración con detección de actividad de voz (Silero VAD) para segmentar audio largo.
- Procesamiento de audio segmentado en intervenciones de hasta 15 s en las pruebas del autor.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción.
- Capacidades multilingües limitadas a los idiomas declarados (zh, en); no se documentan otros.

## Casos de uso

- Subtitulado automático de vídeo en mandarín taiwanés: el modelo genera timestamps por segmento, lo que permite alinear subtítulos con la pista de audio en herramientas de postproducción sin necesidad de GPU dedicada.
- Actas y resúmenes de reuniones: con segmentación por VAD y ventanas de hasta 15 s, se puede transcribir audio de reuniones largas en un portátil con Iris Xe a un factor de tiempo de 0,34, es decir, algo más de un tercio de la duración del audio.
- Atención al cliente en centros de contacto taiwaneses: la transcripción de llamadas con mezcla mandarín-inglés cubre el patrón real de habla de muchos clientes bilingües, y el despliegue en CPU abarata el escalado horizontal.
- Herramientas de accesibilidad en tiempo casi real: la decodificación greedy en iGPU ofrece latencia suficiente para subtitulado en directo de clases o charlas, con la salvedad de que la calidad absoluta debe validarse en el dominio concreto.
- Transcripción offline en equipos sin GPU dedicada: el formato OpenVINO IR permite distribuir la inferencia en flotas de portátiles corporativos con CPU Intel, sin dependencias de CUDA.
- Investigación en ASR code-switching: al ser una conversión fiel del modelo base con licencia Apache-2.0, sirve como referencia reproducible para comparar runtimes (OpenVINO frente a CTranslate2) sobre el mismo conjunto de evaluación.
- Preprocesado de corpus de voz para entrenamiento de otros modelos: la transcripción masiva en CPU con int8 reduce el coste energético frente a alternativas en GPU.

## Benchmarks y rendimiento

Datos medidos por el autor sobre la clase NTU ML 2021 (34,6 min, segmentada en intervenciones de hasta 15 s). La precisión se define como 1 − MER sobre caracteres chinos y palabras inglesas, ignorando puntuación.

| Runtime | Dispositivo | Precision | Tiempo de proceso / duracion del audio |
|---|---|---|---|
| CTranslate2 int8 (referencia) | NVIDIA RTX 4050 Laptop | 95,25% | 0,11 |
| OpenVINO int8, greedy | Intel Iris Xe (i7-13700H) | 95,19% | 0,34 |
| OpenVINO int8, greedy, timestamps + Silero VAD | Intel Iris Xe (i7-13700H) | 95,10% | 0,38 |
| OpenVINO int8, greedy | CPU (i7-13700H) | 95,22% | 0,48 |

El propio autor advierte que Breeze-ASR-25 se entrenó con parte de la misma serie de clases (NTUML2021), por lo que la precisión absoluta en este conjunto puede ser optimista; la comparación relevante es entre runtimes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,6 GB en int8, lo que da una cota superior del peso de los parámetros.
- GPU recomendadas: Intel Iris Xe (i7-13700H) como referencia medida; cualquier iGPU Intel compatible con OpenVINO GenAI.
- CPU: funciona en CPU Intel (i7-13700H medido) con un factor de tiempo de 0,48, aproximadamente el doble de rápido que tiempo real.
- GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD en este artefacto; el runtime es OpenVINO, orientado a hardware Intel.
- Despliegue: OpenVINO GenAI `WhisperPipeline` (dispositivo "GPU" o "CPU"); requiere OpenVINO 2026.5.0, openvino-genai 2026.5.0 y optimum-intel con transformers 5.x.
- Latencia y throughput: factor de tiempo de proceso de 0,34 en Iris Xe y 0,48 en CPU para audio segmentado en intervenciones de hasta 15 s.
- Advertencia de rendimiento: usar `num_beams=1` en GPU Intel; la búsqueda por haces con int8 en Iris Xe degrada la salida de forma severa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Breeze-ASR-25-int8-ov (este) | no disponible | ventana Whisper de 30 s | zh, en | Apache-2.0 | OpenVINO IR int8 | Optimizado para CPU/iGPU Intel |
| MediaTek-Research/Breeze-ASR-25 | no disponible | ventana Whisper de 30 s | zh, en | Apache-2.0 | safetensors (transformers) | Modelo original, requiere PyTorch/CUDA o CPU |
| Whisper large-v2 (OpenAI) | no disponible | ventana de 30 s | multilingue amplio | MIT (según el modelo original; no confirmado en la informacion proporcionada) | safetensors, GGUF, etc. | Referencia generalista; menor especialización en mandarín taiwanés |
| CTranslate2 int8 de Breeze-ASR-25 | no disponible | ventana Whisper de 30 s | zh, en | Apache-2.0 | CTranslate2 | Referencia de velocidad del autor en RTX 4050 (factor 0,11) |

## Limitaciones y advertencias

- El modelo está especializado en mandarín taiwanés y code-switching mandarín-inglés; su rendimiento en otros dialectos del chino o en inglés puro no está documentado.
- La precisión absoluta reportada puede estar inflada porque el conjunto de evaluación comparte origen con datos de entrenamiento (NTUML2021).
- En GPU Intel con pesos int8, la búsqueda por haces produce salidas degradadas; es obligatorio usar decodificación greedy en ese dispositivo.
- Riesgo de alucinación inherente a los modelos Whisper en audio con ruido, silencios largos o habla solapada; se recomienda VAD y validación posterior.
- No soporta tool calling, agentes, visión ni otras modalidades; es exclusivamente un modelo ASR.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial, pero conviene verificar los términos del modelo original de MediaTek Research y de Whisper large-v2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no procede de un canal oficial de MediaTek Research; es una conversión de un tercero.
- Dependencia de versiones concretas (OpenVINO 2026.5.0, openvino-genai 2026.5.0, transformers 5.x) que pueden romper la compatibilidad con entornos más antiguos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EricChen2005/Breeze-ASR-25-int8-ov
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Conjunto de evaluación citado por el autor: `generative-fusion-decoding/ml-lecture-2021-long` (no se proporciona URL directa en la informacion disponible)
