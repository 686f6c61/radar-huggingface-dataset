# danyalmalik/Moonshine-Streaming-Small-ONNX-WebGPU

## Resumen

Moonshine-Streaming-Small-ONNX-WebGPU es una exportación a ONNX del modelo de reconocimiento automático de voz Moonshine Streaming Small, desarrollado originalmente por Moonshine AI, preparada por el usuario danyalmalik para su ejecución en navegador mediante el backend WebGPU de ONNX Runtime Web. El modelo resuelve la transcripción de audio en inglés (16 kHz) a texto directamente en el cliente, sin necesidad de servidor, lo que resulta relevante para aplicaciones web de dictado, subtitulado o asistentes de voz con requisitos de privacidad.

La exportación divide el modelo original en dos grafos: un encoder que procesa audio en tramas de 5 ms y calcula las claves y valores de atención cruzada de cada capa del decoder, y un decoder con caché de clave-valor para la generación autorregresiva. Los pesos se cuantizan sin calibración (redondeo al más cercano, simétrico, bloques de 32): capas lineales a 8 bits, embedding de tokens a 4 bits y convoluciones del encoder a 8 bits.

El resultado ocupa 0,2 GB en el repositorio y mantiene una precisión cercana al original: sobre 73 clips de validación de LibriSpeech, el modelo original en float32 con transformers obtiene un WER del 5,8 %, frente al 6,1 % de estos ficheros ONNX. La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención de ventana deslizante (Moonshine Streaming), exportado a dos grafos ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada en tramas de 5 ms; S múltiplo de 80) |
| Tipos de cuantización | Lineales 8 bits, embedding de tokens 4 bits, convoluciones del encoder 8 bits; sin calibración, simétrico, bloques de 32 |
| Idiomas soportados | Inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) más tokenizer y configuraciones JSON |

## Arquitectura y entrenamiento

El modelo base es Moonshine Streaming Small, un sistema de reconocimiento de voz encoder-decoder de tipo transformer con atención de ventana deslizante, diseñado para transcripción en streaming. La exportación replica la arquitectura de transformers en PyTorch y la divide en dos grafos ONNX: el encoder recibe `input_values` float32 de forma `[1, S]` (con S múltiplo de 80) y produce, para cada capa del decoder, las claves y valores de atención cruzada `cross_key.{i}` y `cross_value.{i}` con forma `[1, kv_heads, F, head_dim]`, donde F = S / 320. El decoder recibe `input_ids` int64, las claves y valores cruzados, y las cachés `past_key.{i}` / `past_value.{i}`, y devuelve logits `[1, T, 32768]` junto con las cachés actualizadas.

Una innovación técnica destacable es la reescritura de la función `asinh` como `sign(x)·log(|x| + sqrt(x² + 1))`, dado que el exportador ONNX de PyTorch no la soporta. Las posiciones rotatorias comienzan en P. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card solo documenta el proceso de exportación y cuantización.

## Capacidades

- Reconocimiento automático de voz en inglés a partir de audio de 16 kHz.
- Procesamiento en streaming: el encoder trabaja con tramas de 5 ms y atención de ventana deslizante.
- Decodificación autorregresiva greedy con caché de clave-valor, desde el token `<s>` (id 1) hasta `</s>` (id 2).
- Generación de hasta 6,5 tokens por segundo de audio más 10 tokens adicionales.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU, y también en CPU.
- Tokenizador y configuraciones compatibles con el modelo original de transformers.
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Dictado por voz en aplicaciones web: el modelo puede transcribir audio del micrófono directamente en el navegador gracias a la ejecución con WebGPU, sin enviar datos a un servidor.
- Subtitulado en tiempo real de vídeos o reuniones: la arquitectura de streaming con tramas de 5 ms permite procesar audio de forma incremental y emitir texto conforme llega.
- Asistentes de voz con privacidad reforzada: al ejecutarse en el cliente, el audio no abandona el dispositivo, lo que encaja en sectores con requisitos de confidencialidad.
- Herramientas de accesibilidad: transcripción de voz a texto integrada en páginas web para usuarios con dificultades de escritura, sin dependencias de backend.
- Prototipado rápido de interfaces de voz: el formato ONNX y el tamaño de 0,2 GB facilitan desplegar demos en entornos web con ONNX Runtime Web.
- Procesamiento por lotes en CPU: los mismos grafos ONNX pueden ejecutarse en servidor con ONNX Runtime en CPU, útil para transcripciones offline de clips cortos en inglés.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluación | WER |
|---|---|---|
| Moonshine Streaming Small original (transformers, float32) | 73 clips de validación de LibriSpeech, decodificación greedy, normalizador de texto inglés de Whisper | 5,8 % |
| Moonshine-Streaming-Small-ONNX-WebGPU (ONNX Runtime, CPU) | 73 clips de validación de LibriSpeech, decodificación greedy, normalizador de texto inglés de Whisper | 6,1 % |
| Moonshine-Streaming-Small-ONNX-WebGPU (Chrome con WebGPU) | 73 clips de validación de LibriSpeech | 6,1 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de reconocimiento de voz.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB, por lo que la huella de memoria es reducida y compatible con GPUs integradas y discretas de gama baja.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, integradas modernas de Intel, AMD o Apple, y discretas NVIDIA); en servidor, GPUs con ONNX Runtime como A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, con amplio margen, al tratarse de un modelo pequeño cuantizado.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en navegador, ONNX Runtime en CPU, y el runtime Quick Inference (qi-runtime) del autor.
- Latencia y throughput: no se publican cifras de latencia; la decodificación genera como máximo 6,5 tokens por segundo de audio más 10, lo que acota el coste de generación.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moonshine-Streaming-Small-ONNX-WebGPU | ASR encoder-decoder streaming, ONNX cuantizado | Inglés | MIT | ONNX | Ejecutable en navegador con WebGPU; WER 6,1 % en LibriSpeech |
| Moonshine Streaming Small (original) | ASR encoder-decoder streaming | Inglés | MIT | Safetensors (transformers) | WER 5,8 % en float32; requiere Python y transformers |
| Whisper (variantes pequeñas) | ASR encoder-decoder | Multilingüe | MIT | Safetensors, GGUF, ONNX | No disponible en la información proporcionada para comparación directa de WER |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Los ficheros son modificados: sus salidas son cercanas, pero no idénticas, a las del modelo original, con un WER ligeramente superior (6,1 % frente a 5,8 %).
- La cuantización sin calibración puede degradar la precisión en dominios de audio distintos de LibriSpeech; las capas lineales en 4 bits perdieron demasiada precisión y se descartaron.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o vocabulario técnico, propio de los sistemas ASR.
- El modelo está pensado para audio de 16 kHz y tramas de 5 ms; el audio debe recortarse a tramas completas.
- El rendimiento en WebGPU depende de la implementación del navegador y del hardware; no se garantiza paridad entre navegadores.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Moonshine-Streaming-Small-ONNX-WebGPU
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-small
- Repositorio del runtime: https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
