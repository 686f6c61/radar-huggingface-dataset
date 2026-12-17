# ArifiLabs/AP-BWE-GGUF

## Resumen

AP-BWE-GGUF es una conversión a formato GGUF del modelo AP-BWE (Amplitude + Phase Speech Bandwidth Extension), desarrollado originalmente por yxlu-0102 (Lu et al.) y convertido por ArifiLabs para su uso con el runtime nativo en C++20 `llama-voice.cpp` sobre `ggml-vulkan`. El modelo resuelve un problema concreto de procesado de audio: la extensión determinista de ancho de banda de voz desde 8 kHz, 16 kHz o 24 kHz hasta 48 kHz, sin ruido añadido, mediante una arquitectura ConvNeXt de doble flujo con 8 capas y 29,76 millones de parámetros.

La relevancia de esta ficha radica en que ofrece una alternativa puramente en C++ a las implementaciones ONNX o Python de los modelos de superresolución de voz, con soporte para GPU vía Vulkan y CPU con AVX-512, y con tres checkpoints diferenciados según la frecuencia de muestreo de origen (telefonía, micrófono o TTS). El repositorio ocupa 0,1 GB y distribuye pesos cuantizados Q8_0 de 33,8 MiB por checkpoint, con una paridad de correlación de r = 0,99985 frente a la implementación ONNX FP32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt dual-stream de 8 capas (amplitud + fase) |
| Parametros totales | 29,76 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (único formato publicado) |
| Idiomas soportados | no disponible (procesado de audio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

AP-BWE emplea una arquitectura ConvNeXt de doble flujo con 8 capas y 29,76 millones de parámetros, diseñada para estimar simultáneamente la amplitud y la fase de las componentes de alta frecuencia ausentes en una señal de voz de ancho de banda limitado. La conversión a GGUF implementa fusión de parámetros gamma sin pérdidas, convoluciones depthwise con layout CWHN sin copia de memoria, soporte estéreo real (doble mono o Mid/Side coherente) y un bloqueo de banda baja con ventana coseno suave para evitar discontinuidades en la transición entre la banda original y la extendida.

El modelo original está publicado bajo licencia MIT por yxlu-0102 y el proceso de conversión y runtime nativo corre a cargo de ArifiLabs dentro del proyecto `llama-voice.cpp` (script `tools/convert_ap_bwe_to_gguf.py` y runtime `src/models/ap_bwe.cpp`). No se dispone en la información proporcionada de detalles sobre el conjunto de datos de entrenamiento, el número de tokens o muestras, ni sobre si se aplicó algún tipo de ajuste fino posterior.

## Capacidades

- Extensión de ancho de banda de voz de 8 kHz, 16 kHz o 24 kHz a 48 kHz con salida determinista y sin ruido añadido.
- Tres checkpoints especializados según la frecuencia de origen: `ap-bwe-8k-48k-q8_0.gguf` para telefonía, `ap-bwe-16k-48k-q8_0.gguf` para micrófono/notas de voz y `ap-bwe-24k-48k-q8_0.gguf` para máster de TTS.
- Soporte estéreo real: mezcla dual-mono o Mid/Side coherente.
- Bloqueo de banda baja con ventana coseno suave para transición continua entre la banda original y la extensión.
- Procesado audio-a-audio puro; no es un modelo de texto ni de lenguaje, por lo que no aplica tool calling, agentes ni razonamiento multi-paso.
- Ejecución nativa en C++20 sobre `ggml-vulkan` (GPU) o CPU con AVX-512.
- Servidor HTTP con carga diferida (`--lazy-ap-bwe`) que reporta 0 MiB de VRAM en reposo.

## Casos de uso

- Restauración de grabaciones telefónicas: usar `ap-bwe-8k-48k-q8_0.gguf` para convertir audio de call center o VoIP de 8 kHz a 48 kHz antes de su publicación o análisis, mejorando la inteligibilidad percibida sin introducir artefactos.
- Mejora de notas de voz y grabaciones de micrófono: aplicar `ap-bwe-16k-48k-q8_0.gguf` a audios de 16 kHz procedentes de móviles o reuniones para obtener una señal de 48 kHz apta para podcast o transcripción de mayor calidad.
- Máster de salida de TTS: emplear `ap-bwe-24k-48k-q8_0.gguf` sobre la salida de motores de síntesis de voz a 24 kHz para igualar la frecuencia de Nyquist de la fuente y entregar audio a 48 kHz en pipelines de locución automatizada.
- Integración en pipelines de producción en C++: desplegar `llama-voice-server --ap-bwe ... --lazy-ap-bwe` para ofrecer restauración de audio 48 kHz por HTTP sin dependencias de Python ni ONNX Runtime, con carga diferida que evita consumo de VRAM en reposo.
- Procesado por lotes en CPU: usar el modo AVX-512 (4-7x tiempo real) para reacondicionar archivos de audio históricos en servidores sin GPU, aprovechando la paridad r = 0,99985 frente a la referencia ONNX FP32.
- Post-procesado en aplicaciones de accesibilidad o transcripción: aplicar la extensión antes de un sistema ASR o de un reproductor para mejorar la calidad percibida en audios de baja frecuencia de muestreo.
- Restauración de audio estéreo: usar el soporte Mid/Side coherente para procesar grabaciones estéreo sin colapsar la imagen espacial.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Paridad frente a ONNX FP32 (correlación) | r = 0,99985 |
| Velocidad en Radeon 780M (Vulkan0) | 26-34x tiempo real |
| Velocidad en CPU AVX-512 | 4-7x tiempo real |
| Tamano por checkpoint Q8_0 | 33,8 MiB |

No se han publicado resultados de benchmarks perceptuales (MOS, PESQ, STOI) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; cada checkpoint Q8_0 ocupa 33,8 MiB en disco y el servidor con carga diferida reporta 0 MiB de VRAM en reposo.
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor ha verificado funcionamiento en Radeon 780M (Vulkan0). No se especifican modelos NVIDIA o AMD de gama alta, pero al ser un modelo de 29,76 M de parámetros cabe en cualquier GPU consumer.
- Cabe en GPU consumer: sí, en cualquier GPU con Vulkan, incluidas integradas.
- Opciones de despliegue: `llama-voice.cpp` (CLI `llama-voice-cli` y servidor `llama-voice-server`), con backend `ggml-vulkan` o CPU AVX-512.
- Latencia y throughput: 26-34x tiempo real en Radeon 780M Vulkan0 y 4-7x tiempo real en CPU AVX-512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AP-BWE-GGUF (este) | 29,76 M | no aplica | r = 0,99985 vs ONNX FP32; 26-34x RT en Vulkan | MIT | GGUF en HF, runtime C++ |
| AP-BWE original (yxlu-0102) | 29,76 M | no aplica | referencia ONNX FP32 | MIT | GitHub / ONNX |
| Otros modelos de BWE (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos comparables de extensión de ancho de banda de voz empaquetados en GGUF.

## Limitaciones y advertencias

- Modelo específico de audio: no es un modelo de lenguaje, por lo que no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K).
- Solo se publica cuantización Q8_0; no hay versiones Q4, Q5 ni FP16 en el repositorio.
- Es necesario emparejar el checkpoint con la frecuencia de origen (8k, 16k o 24k); usar el checkpoint equivocado puede degradar el resultado.
- El modelo no está entrenado para superresolución de música ni de audio general, solo de voz.
- Riesgo de artefactos en señales con ruido de fondo intenso o componentes no vocales; el autor describe la salida como "determinista, zero-hiss", pero no se documentan métricas perceptuales.
- Aunque la licencia es MIT (permite uso comercial), conviene revisar la atribución requerida al modelo original y al conversor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.
- No se documentan sesgos ni cobertura multilingüe porque el modelo procesa audio independientemente del idioma.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/AP-BWE-GGUF
- Modelo original y paper: https://github.com/yxlu-0102/AP-BWE
- Runtime y conversor C++: https://github.com/ArifiLabs/llama-voice.cpp
- Product hub: https://arifilabs.com/llama-voice-cpp/
