# litert-community/LFM3-Audio-2B-LiteRT

## Resumen

LFM3-Audio-2B-LiteRT es la conversión al formato LiteRT (`.litertlm` y grafos `.tflite`) del modelo multimodal de audio LFM3-Audio-2B de Liquid AI, orientada a ejecución local en dispositivos Android y Mac sin conexión a red. El paquete lo mantiene la comunidad `litert-community` y permite entrada de texto o voz y salida de texto (y, con grafos adicionales y un bucle propio en la aplicación, también voz) mediante LiteRT-LM 0.18.1 sobre LiteRT 2.3.0.

El modelo resuelve tareas de reconocimiento de voz (ASR), síntesis de voz (TTS), chat por voz, preguntas sobre grabaciones y llamadas a herramientas, todo en el propio dispositivo. La conversión está cuantizada a int4 en el decodificador, int8 en el embedder y fp16 en los pesos lineales del codificador de audio, con una ventana de contexto de 2.048 tokens y un tamaño de 1,53 GB para el fichero principal.

Su relevancia actual radica en que demuestra que un modelo de audio de 2.000 millones de parámetros puede ejecutarse en tiempo real en un smartphone de gama alta (0,40 s por segundo de voz generada en un Galaxy S26, factor de tiempo real 0,44) y en un Pixel 8a (0,81 s por segundo de voz, factor 0,88), sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LFM3-Audio-2B de Liquid AI; decodificador, embedder, codificador de audio y decodificador de profundidad para el códec de voz) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Decodificador int4, embedder int8, pesos lineales del codificador de audio fp16; grafos de voz en float32 e int8; paquetes AOT para NPU |
| Idiomas soportados | Inglés (verificado). El modelo base declara 18 idiomas para transcripción, síntesis y traducción, y chat de voz solo en inglés |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.tflite` (grafos LiteRT) |
| Tamano del repo | 24,2 GB |
| Pipeline | any-to-any |
| Libreria | litert-lm |
| Descargas / likes | 1.588 / 6 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-Audio-2B más allá de su naturaleza multimodal de audio (entrada de texto o voz, salida de texto o voz). El paquete LiteRT distribuye el modelo como un fichero `.litertlm` que contiene el decodificador int4, el embedder int8, el codificador de audio con pesos lineales en fp16, el tokenizador (idéntico byte a byte al `tokenizer.json` del repositorio original) y la plantilla de chat.

La generación de voz requiere un bucle propio en la aplicación, ya que LiteRT-LM no puede alimentar embeddings directamente: en modo voz, la siguiente entrada es la suma de 12 embeddings de codebook, que la aplicación debe construir. Para ello se proporcionan grafos separados: proyección del último estado oculto del decodificador (`depth_proj`), pasadas del decodificador de profundidad (tres pasadas revelan los 12 códigos de un fotograma de 80 ms), embedding de fotograma (`frame_embed`) y decodificador del códec de audio (12 fotogramas, 0,96 s de códigos a audio de 24 kHz por llamada). Se incluyen variantes int8 y float32, así como paquetes AOT para NPU Snapdragon SM8850 y Google Tensor G6. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de voz (ASR) y transcripción a texto.
- Síntesis de voz (TTS) mediante bucle de aplicación con los grafos LiteRT adicionales.
- Chat de voz (solo inglés según la model card).
- Preguntas y respuestas sobre grabaciones de audio.
- Generación de texto a partir de texto.
- Llamadas a herramientas (tool calls).
- Traducción y transcripción multilingüe según el modelo base (18 idiomas declarados), aunque la conversión solo se ha verificado en inglés.
- Ejecución totalmente local sin red en Android y Mac (CPU, GPU y NPU en chips compatibles).

## Casos de uso

- Asistentes de voz sin conexión en Android: el modelo transcribe y responde en el propio dispositivo con 2.048 tokens de contexto, útil en escenarios sin cobertura o con requisitos de privacidad.
- Dictado y transcripción en tiempo real: el codificador de audio procesa una ventana de 30 s en 94,4 ms en Galaxy S26 (3,1 ms por segundo de audio), lo que permite transcripción continua en directo.
- Lectura de respuestas en voz alta: con los grafos de TTS se genera voz a 0,40 s por segundo de audio en Galaxy S26, adecuado para navegación, accesibilidad o notificaciones habladas.
- Preguntas sobre grabaciones: el modelo responde en texto a preguntas sobre un audio de entrada, aplicable a actas de reuniones, notas de voz o revisión de llamadas.
- Automatización con tool calling en el dispositivo: el soporte de llamadas a herramientas permite integrar el modelo en flujos de una app móvil (calendario, contactos, búsqueda local) sin enviar datos a servidores.
- Aplicaciones de accesibilidad: transcripción y síntesis local para personas con discapacidad auditiva o del habla, con latencia baja y sin dependencia de conectividad.
- Prototipado en Mac: con 167,88 tokens/s en decodificación por GPU (WebGPU) en un M4 Max, es viable para desarrollo y pruebas de flujos de voz antes de portar a móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas de ejecución proporcionadas son las siguientes:

| Dispositivo | Tarea | Hardware | Resultado |
|---|---|---|---|
| Galaxy S26 (Snapdragon SM8850) | Texto: prefill 1.024 tokens + 256 tokens | GPU | Prefill 1.295,4 tokens/s; decode 40,61 tokens/s; primer token en 0,81–0,82 s |
| Galaxy S26 | Entrada de audio: ventana de 30 s | GPU | 94,4 ms por ventana (3,1 ms por segundo de audio) |
| Galaxy S26 | Salida de voz | Decodificador CPU, pasada de profundidad NPU, códec GPU | 0,40 s por segundo de voz (RTF 0,44); primer audio en 0,71 s |
| Pixel 8a (Tensor G3) | Texto: respuestas cortas | GPU | Decode 12,95 tokens/s (mediana de 7 respuestas); primer token en 1,14 s |
| Pixel 8a | Entrada de audio: ventana de 30 s | GPU | 360,7 ms por ventana (12 ms por segundo de audio) |
| Pixel 8a | Salida de voz | Decodificador y profundidad CPU (int8), códec GPU | 0,81 s por segundo de voz (RTF 0,88); primer audio en 1,50 s |
| Mac (Apple M4 Max) | Texto: prefill 1.024 tokens + 256 tokens | GPU (WebGPU) | Prefill 3.898 tokens/s; decode 167,88 tokens/s; primer token en 0,27 s |
| Mac (Apple M4 Max) | Texto: prefill 1.024 tokens + 256 tokens | CPU | Prefill 354 tokens/s |

## Requisitos de hardware

- VRAM/almacenamiento: el fichero principal `.litertlm` ocupa 1,53 GB; los grafos de voz suman aproximadamente 0,5–0,9 GB según la variante (float32 o int8). El repositorio completo ocupa 24,2 GB por incluir paquetes AOT adicionales.
- Dispositivos verificados: Galaxy S26 (Snapdragon SM8850, Android 16) y Pixel 8a (Tensor G3, Android 16) en Android; Apple M4 Max en Mac (CPU y GPU vía WebGPU).
- Aceleración NPU: paquetes AOT específicos para Snapdragon SM8850 y Google Tensor G6.
- Despliegue: LiteRT-LM 0.18.1 con LiteRT 2.3.0; la salida de voz requiere un bucle propio en la aplicación con los grafos `.tflite` adicionales.
- Latencia y throughput: ver tabla de benchmarks (40,61 tokens/s en Galaxy S26, 12,95 tokens/s en Pixel 8a, 167,88 tokens/s en M4 Max; RTF de voz 0,44 y 0,88 respectivamente).
- No se proporcionan requisitos para GPU de escritorio (A100, H100, RTX 4090) ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La única referencia directa es el modelo base sin cuantizar:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-LiteRT | 2B | 2.048 tokens | `.litertlm` + `.tflite` | lfm1.0 | Hugging Face (litert-community) |
| LiquidAI/LFM3-Audio-2B (base) | 2B | No disponible | No disponible | lfm1.0 | Hugging Face (LiquidAI) |

## Limitaciones y advertencias

- Solo se ha verificado el funcionamiento en inglés; aunque el modelo base declara 18 idiomas, la conversión LiteRT no ha sido validada en otros idiomas.
- El chat de voz del modelo base está limitado a inglés.
- La generación de voz no funciona solo con LiteRT-LM: requiere implementar un bucle en la aplicación y cargar cuatro grafos adicionales, lo que añade complejidad de integración.
- Contexto limitado a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo de alucinación y sesgos no cuantificados en la información disponible.
- La licencia lfm1.0 es "other": deben revisarse sus términos antes de uso comercial.
- Las métricas de rendimiento corresponden a dispositivos concretos (Galaxy S26, Pixel 8a, M4 Max); en hardware inferior el RTF de voz en el Pixel 8a (0,88) está cerca del límite de tiempo real.
- Los paquetes AOT para NPU solo funcionan en los chips indicados (SM8850, Tensor G6); en otros dispositivos se usan las variantes CPU/GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
