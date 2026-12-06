# danyalmalik/Moonshine-Streaming-Tiny-ONNX-WebGPU

## Resumen

Moonshine-Streaming-Tiny-ONNX-WebGPU es una conversión a formato ONNX del modelo de reconocimiento automático del habla Moonshine Streaming Tiny de Moonshine AI, preparada por el desarrollador danyalmalik para su ejecución en navegador mediante el backend WebGPU de ONNX Runtime Web. El modelo original está orientado a transcripción de audio en inglés a 16 kHz, y esta versión mantiene esa funcionalidad pero reestructura el grafo computacional para permitir inferencia en el cliente web sin dependencia de servidores.

La conversión divide el modelo en dos grafos: un encoder que procesa audio en tramas de 5 ms y calcula las claves y valores de atención cruzada de cada capa del decoder, y un decoder por pasos con caché de clave-valor. Se ha aplicado cuantización sin calibración (redondeo al más cercano, simétrica, en bloques de 32), con capas lineales en 8 bits, embedding de tokens en 4 bits y convoluciones del encoder en 8 bits.

El resultado es un modelo ligero, con licencia MIT, pensado para aplicaciones de dictado y transcripción en tiempo real directamente en el navegador. La precisión se degrada ligeramente respecto al original: 10,9 % de tasa de error de palabras frente a 10,5 % en 73 clips de validación de LibriSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (Moonshine Streaming), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de entrada en tramas de 5 ms; sin límite de contexto textual especificado |
| Tipos de cuantizacion | lineales 8 bits, embedding de tokens 4 bits, convoluciones del encoder 8 bits (sin calibración, simétrica, bloques de 32) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

El modelo base es Moonshine Streaming Tiny de Moonshine AI, un sistema ASR encoder-decoder de tipo transformer diseñado para transcripción en streaming. La exportación a ONNX reescribe la atención de ventana deslizante del encoder tal como la aplica la librería transformers con máscara de atención, y separa el cálculo de las claves y valores de atención cruzada en el encoder para reutilizarlos en cada paso del decoder. La función `asinh`, ausente en el exportador ONNX de PyTorch, se implementa como `sign(x)·log(|x| + sqrt(x² + 1))`.

El decoder opera de forma autorregresiva con caché de clave-valor y posiciones rotatorias que comienzan en P. La decodificación es greedy desde el token de inicio (id 1) hasta el token de fin (id 2), con un máximo de 6,5 tokens por segundo de audio más 10. El audio se recorta a tramas completas de 5 ms. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo original en la documentación proporcionada.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz.
- Transcripción en streaming con procesamiento por tramas de 5 ms.
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU.
- Ejecución también en CPU a través de ONNX Runtime.
- Decodificación autorregresiva greedy con caché de clave-valor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en aplicaciones web: el modelo puede ejecutarse íntegramente en el navegador del usuario con WebGPU, transcribiendo audio en tramas de 5 ms sin enviar datos a un servidor, lo que resulta adecuado para herramientas de escritura asistida.
- Subtitulado en tiempo real de reuniones o clases: al procesar audio en streaming y generar hasta 6,5 tokens por segundo de audio, permite generar subtítulos en directo en inglés dentro de una aplicación web.
- Asistentes de voz en el cliente: la inferencia local elimina la latencia de red y las preocupaciones de privacidad, útil para comandos de voz en aplicaciones de productividad.
- Accesibilidad web: transcripción de contenido de audio para personas con discapacidad auditiva directamente en el navegador, sin infraestructura de servidor.
- Prototipado rápido de aplicaciones ASR: el formato ONNX y la licencia MIT facilitan la integración en demos y pruebas de concepto de reconocimiento de voz.
- Procesamiento de audio en entornos con conectividad limitada: al no requerir backend remoto, el modelo puede operar en aplicaciones web offline una vez cargados los grafos ONNX.

## Benchmarks y rendimiento

| Modelo | Conjunto de evaluacion | Tasa de error de palabras |
|---|---|---|
| Moonshine Streaming Tiny original (transformers, float32) | 73 clips de validacion de LibriSpeech | 10,5 % |
| Moonshine-Streaming-Tiny-ONNX-WebGPU (ONNX Runtime, CPU) | 73 clips de validacion de LibriSpeech | 10,9 % |
| Moonshine-Streaming-Tiny-ONNX-WebGPU (Chrome con WebGPU) | 73 clips de validacion de LibriSpeech | 10,9 % |

La evaluación emplea decodificación greedy y el normalizador de texto en inglés de Whisper. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es específico de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está cuantizado a 8 y 4 bits y está pensado para ejecución en navegador, por lo que su huella es reducida.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, GPUs integradas modernas o dedicadas con WebGPU habilitado); también funciona en CPU mediante ONNX Runtime.
- Cabe en GPU de consumo: sí, al estar diseñado para ejecutarse en el navegador con WebGPU, incluidas GPUs integradas.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU, ONNX Runtime en CPU, y el runtime qi-runtime de Quick Inference.
- Latencia y throughput estimados: no disponibles de forma numérica; la decodificación está limitada a 6,5 tokens por segundo de audio más 10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine-Streaming-Tiny-ONNX-WebGPU | no disponible | audio en tramas de 5 ms | 10,9 % WER en 73 clips de LibriSpeech | MIT | Hugging Face (ONNX) |
| Moonshine Streaming Tiny original | no disponible | audio en tramas de 5 ms | 10,5 % WER en 73 clips de LibriSpeech | MIT | Hugging Face (transformers) |
| Whisper Tiny | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | MIT | Hugging Face |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas como Whisper Tiny en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- La cuantización introduce una degradación de precisión: 10,9 % de WER frente a 10,5 % del original en float32.
- Los archivos son modificados y sus salidas son cercanas pero no idénticas a las del modelo original.
- La decodificación es greedy y está limitada a 6,5 tokens por segundo de audio más 10, lo que puede afectar a audios con habla muy rápida.
- El audio debe recortarse a tramas completas de 5 ms.
- Riesgo de alucinación y errores en condiciones de ruido no documentado en la información disponible.
- No se documentan sesgos específicos del modelo.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia del modelo base y las dependencias de ONNX Runtime Web.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Moonshine-Streaming-Tiny-ONNX-WebGPU
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-tiny
- Runtime qi-runtime: https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
