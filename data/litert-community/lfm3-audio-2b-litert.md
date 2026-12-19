# litert-community/LFM3-Audio-2B-LiteRT

## Resumen

LFM3-Audio-2B-LiteRT es la conversión al formato LiteRT (`.litertlm` y grafos `.tflite`) del modelo multimodal de audio LFM3-Audio-2B de Liquid AI, publicada por la comunidad `litert-community`. El modelo original acepta texto o voz como entrada y produce texto, voz o ambos, cubriendo reconocimiento automático de voz (ASR), síntesis de voz (TTS), chat por voz, preguntas sobre grabaciones y llamadas a herramientas. Esta versión está pensada para ejecución totalmente local en dispositivos (Android y Mac) sin conexión de red.

La conversión se realizó con `litert-torch` y `litert-lm-builder` 0.18.1 y se ejecuta con LiteRT-LM 0.18.1 sobre LiteRT 2.3.0. El paquete principal es un único archivo `.litertlm` de 1,53 GB con decodificador int4, embedder int8 y un codificador de audio con pesos lineales en fp16, con una ventana de contexto de 2.048 tokens. La salida de voz requiere además cuatro grafos LiteRT adicionales y un bucle de inferencia implementado por la aplicación, ya que LiteRT-LM no puede alimentar embeddings de codebook directamente.

Su relevancia radica en que demuestra inferencia de un modelo de audio de 2B parámetros en teléfonos de gama alta con latencias interactivas: 40,61 tokens/s en decodificación en un Galaxy S26 y 0,40 s por segundo de voz sintetizada (factor de tiempo real 0,44). El modelo base declara 18 idiomas para transcripción, síntesis y traducción, aunque esta conversión solo se ha verificado en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de audio (any-to-any) de Liquid AI, convertido a LiteRT; decodificador int4, embedder int8, codificador de audio con pesos lineales fp16, decodificador de profundidad para codebooks de audio |
| Parametros totales | 2B (según el nombre del modelo base LFM3-Audio-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int4 (decodificador), int8 (embedder y pesos del pase de profundidad), fp16 (codificador de audio), fp32 (activaciones y codec) |
| Idiomas soportados | Inglés verificado en esta conversión; el modelo base declara 18 idiomas para transcripción, síntesis y traducción, y chat por voz solo en inglés |
| Licencia | lfm1.0 (licencia del modelo base, sin cambios) |
| Formato de pesos | `.litertlm` (1,53 GB) y grafos `.tflite` (depth proj, depth pass en fp32/int8/AOT NPU, frame embed, codec decoder) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal de audio: el modelo acepta texto o voz y genera texto, voz o ambos. En esta conversión LiteRT, el decodificador se cuantiza a int4 con un embedder int8 y un codificador de audio con pesos lineales en fp16. La generación de voz utiliza un esquema de decodificación por profundidad: cada trama de 80 ms se representa mediante 12 códigos de codebook que se revelan en tres pases del decodificador de profundidad, y un decodificador de codec convierte 12 tramas (0,96 s) de códigos en audio a 24 kHz.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La conversión incluye empaquetados AOT precompilados para NPU (Google Tensor G6, Qualcomm SM8850) y paquetes CPU dinámicos int8, además de subgrafos de voz para NPU y CPU.

## Capacidades

- Reconocimiento automático de voz (ASR): transcripción de audio a texto en inglés verificado.
- Síntesis de voz (TTS): generación de audio a 24 kHz mediante bucle de decodificación por profundidad y codec.
- Chat por voz: conversación hablada con respuestas en texto o voz (solo inglés).
- Preguntas sobre grabaciones: comprensión de audio de entrada para responder preguntas.
- Llamadas a herramientas (tool calls) según el modelo base.
- Entrada multimodal texto o voz; salida de texto, voz o ambas.
- Ejecución totalmente local sin red en Android y Mac.
- Traducción y transcripción multilingüe declaradas en el modelo base (18 idiomas), no verificadas en esta conversión.

## Casos de uso

- Asistentes de voz sin conexión en Android: el modelo procesa voz y genera respuestas habladas localmente; en un Galaxy S26 la síntesis de voz corre a 0,40 s por segundo de audio, lo que permite conversación interactiva sin enviar datos a la nube.
- Transcripción de notas de voz en el dispositivo: el codificador de audio procesa ventanas de 30 s en 94,4 ms en Galaxy S26 y 360,7 ms en Pixel 8a, adecuado para dictado y actas de reuniones con privacidad total.
- Preguntas sobre grabaciones: el modelo responde en texto a preguntas sobre un audio de entrada, útil para búsqueda y resumen en aplicaciones de grabadora o atención al cliente.
- Chat por voz en Mac: con 167,88 tokens/s en decodificación por WebGPU (M4 Max) y 0,27 s hasta el primer token, es viable para prototipos de escritorio y aplicaciones de accesibilidad.
- Integración de tool calling en asistentes de dispositivo: el modelo base soporta llamadas a herramientas, permitiendo agentes locales que consultan APIs o ejecutan acciones tras una petición hablada.
- Aplicaciones de accesibilidad: lectura en voz alta de texto generado o transcrito en tiempo real, con latencia de primer audio de 0,71 s en Galaxy S26 y 1,50 s en Pixel 8a.
- Procesamiento de audio en el borde con requisitos de privacidad: al no necesitar red y ocupar 1,53 GB el paquete principal, encaja en flujos donde los datos de voz no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, etc.) en la información disponible. Los datos de rendimiento medidos por el autor son los siguientes:

| Dispositivo | Tarea | Ejecución | Resultado |
|---|---|---|---|
| Galaxy S26 (SM8850, Android 16) | Texto: prefill 1.024 tokens + 256 tokens | GPU | prefill 1.295,4 tokens/s; decodificación 40,61 tokens/s; primer token 0,81-0,82 s |
| Galaxy S26 | Audio de entrada: ventana de 30 s | GPU | 94,4 ms por ventana (3,1 ms por segundo de audio) |
| Galaxy S26 | Salida de voz | decodificador CPU, pase de profundidad NPU, codec GPU | 0,40 s por segundo de voz; factor de tiempo real 0,44; primer audio 0,71 s |
| Pixel 8a (Tensor G3, Android 16) | Texto: respuestas cortas | GPU | decodificación 12,95 tokens/s (mediana de 7 respuestas); primer token 1,14 s |
| Pixel 8a | Audio de entrada: ventana de 30 s | GPU | 360,7 ms por ventana (12 ms por segundo de audio) |
| Pixel 8a | Salida de voz | decodificador y profundidad CPU (int8), codec GPU | 0,81 s por segundo de voz; factor de tiempo real 0,88; primer audio 1,50 s |
| Mac (Apple M4 Max) | Texto: prefill 1.024 tokens + 256 tokens | GPU (WebGPU) | prefill 3.898 tokens/s; decodificación 167,88 tokens/s; primer token 0,27 s |
| Mac (Apple M4 Max) | Texto: prefill 1.024 tokens + 256 tokens | CPU | prefill 354 tokens/s; decodificación 64,19 tokens/s; primer token 2,90 s |

## Requisitos de hardware

- El paquete principal `.litertlm` ocupa 1,53 GB; los grafos de voz adicionales suman aproximadamente 1,04 GB en total (depth proj 100,7 MB, depth pass fp32 334,1 MB o int8 84,6 MB, frame embed 198,3 MB, codec decoder 152,5 MB).
- Dispositivos verificados: Galaxy S26 (Snapdragon SM8850, NPU para el pase de profundidad), Pixel 8a (Tensor G3, CPU/GPU) y Mac con Apple M4 Max (CPU y GPU vía WebGPU).
- Paquetes AOT precompilados para NPU de Google Tensor G6 y Qualcomm SM8850, y paquetes CPU dinámicos int8.
- No se indica soporte verificado en GPU de consumo tipo RTX 4090 ni en servidores A100/H100; el formato LiteRT está orientado a dispositivos.
- Despliegue mediante LiteRT-LM 0.18.1 (API de inferencia) y LiteRT 2.3.0; la salida de voz exige un bucle propio en la aplicación que encadene los grafos `.tflite`.
- Latencia y throughput estimados: ver la tabla de benchmarks (40,61 tokens/s en Galaxy S26, 12,95 tokens/s en Pixel 8a, 167,88 tokens/s en M4 Max por WebGPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Audio-2B-LiteRT | 2B | 2.048 tokens | `.litertlm` + `.tflite` | lfm1.0 | Conversión on-device verificada en Android y Mac; salida de voz requiere bucle propio |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible | safetensors (modelo base) | lfm1.0 | Modelo original; declara 18 idiomas para transcripción, síntesis y traducción |
| Otros modelos de audio de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo se ha verificado el inglés en esta conversión; el chat por voz del modelo base también es solo en inglés.
- La ventana de contexto es de 2.048 tokens, corta para conversaciones largas o documentos extensos.
- LiteRT-LM por sí solo no genera voz: la salida de voz requiere implementar un bucle de inferencia con los grafos `.tflite` adicionales, lo que añade complejidad de integración.
- El pase de profundidad en NPU solo funciona en Snapdragon SM8850; en otros dispositivos se usa la variante int8 o fp32 en CPU.
- Licencia lfm1.0 con condiciones específicas; es necesario revisar el archivo LICENSE antes de un uso comercial.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.
- El rendimiento medido corresponde a dispositivos concretos (Galaxy S26, Pixel 8a, M4 Max); no hay datos para otros hardware.
- El repositorio ocupa 24,2 GB en total por los múltiples paquetes precompilados, aunque el paquete principal es de 1,53 GB.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
