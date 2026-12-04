# moonbox-dev/voice-isolator-TensorRT

## Resumen

Voice Isolator TensorRT es una compilación del modelo Inworld Voice Isolator v1 a motores TensorRT, publicada por Moonbox para GPUs NVIDIA RTX. El modelo original, desarrollado por Inworld, es una red de aislamiento de voz que procesa audio mono a 48 kHz y elimina ruido, música y reverberación conservando la voz. Esta versión no reentrena el modelo: convierte el grafo ONNX del original en un motor TensorRT de precisión fp16 con compatibilidad de hardware (Ampere y posteriores) y de versión (TensorRT 10.x desde 10.13), de modo que no requiere recompilación por GPU.

La relevancia de esta ficha es práctica: el motor reduce el factor de tiempo real (RTF) de 0,26 en la build ONNX a 0,087 en TensorRT sobre una RTX 3080 Laptop, es decir, unas tres veces más rápido, manteniendo métricas de calidad prácticamente idénticas (PESQ 3,259, STOI 0,9553, SI-SDR 19,91 dB). El paquete incluye el motor (`model.engine`, 375,3 MB) y scripts en Python que reproducen el pipeline completo sin PyTorch, solo con TensorRT, Polygraphy y numpy.

El modelo subyacente tiene 64 millones de parámetros y una arquitectura band-split dual-path con transformers y Mamba bidireccional. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales de procesado de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band-split dual-path con transformers y Mamba bidireccional (a lo largo del tiempo y entre bandas); motor TensorRT derivado de ONNX |
| Parametros totales | 64 millones (modelo base Inworld Voice Isolator v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 1 a 8 s por llamada, con ventanas de 8 s solapadas 2 s y crossfades lineales para audio más largo |
| Tipos de cuantizacion | fp16 (pesos almacenados en fp16 y leídos como fp32; aritmética fp32). No hay int8: TensorRT lo requiere con activaciones calibradas |
| Idiomas soportados | No disponible (procesado de voz independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorRT engine (`model.engine`); scripts Python auxiliares; derivado de ONNX |
| Frecuencia de muestreo | 48 kHz mono (full-band) |
| STFT | n_fft 2048, hop 480, ventana Hann periódica, centrada |
| Entrada/salida del motor | `spec` [1, 1025, T, 2] (partes real e imaginaria) → `change` [1, 1025, T, 2] (corrección compleja); T entre 100 y 801 frames |
| Compatibilidad de hardware | Ampere y posteriores (RTX 30, 40 y 50) |
| Compatibilidad de version | TensorRT 10.x desde 10.13 (runtime lean) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo base es una red band-split dual-path: la señal se divide en bandas de frecuencia y se procesa con bloques transformer y capas Mamba bidireccionales que modelan dependencias tanto a lo largo del tiempo como entre bandas. Opera sobre el espectro STFT (n_fft 2048, hop 480, ventana Hann periódica, centrada) y devuelve una corrección compleja al espectro; el audio de salida es la entrada más la iSTFT de esa corrección. El pipeline mantiene en numpy el STFT, el iSTFT y el troceado en ventanas de 8 s con solape de 2 s y crossfades lineales.

Esta publicación no entrena el modelo: parte de Inworld Voice Isolator en la revisión `9b0285b3fe` y construye cada motor con el builder de TensorRT a partir del grafo ONNX publicado por Moonbox para la misma precisión. La red es *strongly typed*: cada tensor conserva la precisión que le asigna el grafo ONNX, de modo que un motor fp16 calcula en fp32 como la build ONNX. Las capas Mamba, cuyo selective scan aparece como un Scan de ONNX en el grafo, se ejecutan como un bucle de TensorRT. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Aislamiento de voz en audio mono a 48 kHz: conserva la voz y elimina ruido, música y reverberación.
- Procesado full-band (hasta 24 kHz de ancho de banda), adecuado para material de alta calidad.
- Manejo de audio de duración arbitraria mediante ventanas de 8 s con solape de 2 s y crossfades lineales; cada llamada al motor cubre de 1 a 8 s.
- Ejecución sin PyTorch: el runner usa TensorRT, Polygraphy y numpy, lo que simplifica el despliegue.
- Compatibilidad de motor entre GPUs Ampere y posteriores y entre versiones de TensorRT 10.x desde 10.13, sin recompilación.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades de texto, visión o audio generativo: es un modelo audio-a-audio especializado.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: el modelo elimina ruido de fondo, música y reverberación de pistas mono a 48 kHz, manteniendo la voz natural; el procesado por ventanas de 8 s permite tratar episodios completos sin cortes audibles.
- Preprocesado para reconocimiento automático de voz (ASR): aplicar el aislamiento antes de un motor ASR reduce el ruido y la música que degradan la transcripción, con un RTF de 0,087 que permite procesar en tiempo casi real por lotes.
- Videollamadas y reuniones remotas: el motor cabe en GPUs RTX 30/40/50 y puede integrarse en pipelines de captura para limpiar el micrófono antes de la codificación.
- Producción audiovisual: limpieza de diálogos grabados en localizaciones ruidosas antes de la mezcla, con métricas de calidad verificadas (PESQ 3,259, STOI 0,9553) frente a la referencia PyTorch fp32.
- Postproducción de contenido para redes: separación de voz y eliminación de música de fondo en clips, con salida a 48 kHz lista para plataformas.
- Archivística y restauración de audio: mejora de grabaciones históricas o de campo con ruido ambiental, procesando por ventanas y conservando la inteligibilidad (STOI 0,9553).
- Integración en servicios de transcripción y subtitulado: preprocesado por lotes en servidores con GPUs Ampere o superiores, sin dependencia de PyTorch en el entorno de inferencia.

## Benchmarks y rendimiento

Datos sobre VoiceBank-DEMAND test (824 archivos a 48 kHz) en una RTX 3080 Laptop GPU, según la model card:

| Modelo | PESQ | STOI | SI-SDR | Peor archivo vs build ONNX | RTF |
|---|---|---|---|---|---|
| Original (PyTorch fp32, CUDA) | 3,259 | 0,9553 | 19,91 dB | - | 0,22 |
| ONNX `fp16/` (CUDA) | 3,261 | 0,9553 | 19,91 dB | - | 0,26 |
| TensorRT `fp16/` | 3,259 | 0,9553 | 19,91 dB | -0,003 dB | 0,087 |

El proceso alcanzó un pico de 7,7 GB de memoria de sistema en Windows, incluida la memoria de GPU. El criterio de aceptación fijado antes de la primera ejecución (ningún archivo más de 0,5 dB de SI-SDR por debajo de la build ONNX) se cumple con margen: la peor diferencia es de -0,003 dB.

## Requisitos de hardware

- GPU: NVIDIA Ampere o posterior (RTX 30, 40 y 50 series); los motores son compatibles a nivel de hardware y de versión de TensorRT.
- VRAM estimada: no disponible de forma desglosada; el pico de memoria de sistema reportado es de 7,7 GB (incluida GPU) en la prueba con RTX 3080 Laptop.
- Cabe en GPUs de consumo de la serie RTX 30 en adelante; no se especifican requisitos para GPUs anteriores a Ampere.
- Software: TensorRT 10.13 o superior (`tensorrt-cu12` o `tensorrt-lean-cu12`), Polygraphy, numpy y soundfile para lectura de archivos.
- Despliegue: runner propio incluido (`trt_runner.py`, `pipeline_trt.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF de 0,087 en RTX 3080 Laptop, es decir, aproximadamente 11,5 veces más rápido que el tiempo real en esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Calidad (PESQ / STOI / SI-SDR) | RTF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voice Isolator TensorRT (esta ficha) | 64 M | 1-8 s por llamada | 3,259 / 0,9553 / 19,91 dB | 0,087 (RTX 3080 Laptop) | Apache 2.0 | Hugging Face |
| Inworld Voice Isolator ONNX fp16 | 64 M | 1-8 s por llamada | 3,261 / 0,9553 / 19,91 dB | 0,26 (RTX 3080 Laptop) | Apache 2.0 | Hugging Face |
| Inworld Voice Isolator original (PyTorch fp32) | 64 M | 1-8 s por llamada | 3,259 / 0,9553 / 19,91 dB | 0,22 (RTX 3080 Laptop) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de aislamiento de voz en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Solo acepta audio mono a 48 kHz; otras frecuencias deben remuestrearse antes.
- No acepta audio de menos de 1 s; el audio más largo se procesa por ventanas de 8 s con solape de 2 s, lo que puede introducir artefactos en las transiciones si el material es muy no estacionario.
- Los motores están compilados para Ampere y posteriores; no funcionan en GPUs anteriores ni con versiones de TensorRT inferiores a 10.13.
- No hay precisión int8; la única opción es fp16 con aritmética fp32, lo que limita la reducción de memoria y latencia adicional.
- El modelo está especializado en voz: puede degradar señales que no sean habla o eliminar componentes de voz que confunda con ruido.
- No se han publicado datos sobre sesgos por idioma, acento o tipo de voz en la información disponible; la evaluación se limita a VoiceBank-DEMAND.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de artefactos o supresión excesiva de voz en condiciones adversas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (TensorRT, Polygraphy).
- El rendimiento medido corresponde a una RTX 3080 Laptop; en otras GPUs la latencia puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/voice-isolator-TensorRT
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Modelo realtime ONNX de Moonbox: https://huggingface.co/moonbox-dev/voice-isolator-realtime-ONNX
- Motor fp16: https://huggingface.co/moonbox-dev/voice-isolator-TensorRT/blob/main/fp16/model.engine
- Script de pipeline: https://huggingface.co/moonbox-dev/voice-isolator-TensorRT/blob/main/fp16/pipeline.py
- Script de pipeline TensorRT: https://huggingface.co/moonbox-dev/voice-isolator-TensorRT/blob/main/fp16/pipeline_trt.py
- Runner TensorRT: https://huggingface.co/moonbox-dev/voice-isolator-TensorRT/blob/main/fp16/trt_runner.py
