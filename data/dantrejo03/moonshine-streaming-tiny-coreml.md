# dantrejo03/moonshine-streaming-tiny-coreml

## Resumen

Moonshine Streaming Tiny — Core ML es una conversión al formato Core ML del modelo de reconocimiento automático del habla Moonshine Streaming Tiny, desarrollado originalmente por Useful Sensors. La conversión la mantiene el usuario dantrejo03 y su objetivo es ejecutar ASR completamente en dispositivo sobre plataformas Apple (iOS, macOS y watchOS), aprovechando la Apple Neural Engine. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que empaqueta los pesos del modelo base en `.mlpackage` optimizados para el hardware de Apple.

El modelo resuelve el problema de la transcripción de voz sin conexión y con baja latencia en dispositivos con recursos limitados, incluyendo un Apple Watch Series 9, donde el autor reporta mediciones reales. Se ofrecen dos variantes: una de tipo batch (push-to-talk, recomendada por el autor) que transcribe hasta 15 segundos de audio, y una de streaming que procesa fragmentos de 80 ms y muestra texto mientras el usuario habla, con un límite de 15,36 segundos por emisión.

La relevancia actual reside en que demuestra que un modelo ASR de tamano tiny puede ejecutarse en el Neural Engine de un reloj inteligente manteniendo una precisión prácticamente idéntica a la del modelo original (4,32 % WER frente a 4,31 % en LibriSpeech test-clean). La licencia MIT del modelo base se conserva en la conversión, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Moonshine Streaming Tiny (encoder-decoder para ASR); conversión a Core ML con frontend de extracción de features y módulos de encoder/decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de hasta 15 s (batch) y 15,36 s por emisión (streaming), con chunks de 80 ms en streaming |
| Tipos de cuantizacion | no disponible (el repo se distribuye como `.mlpackage`; el tag indica `base_model:quantized`) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | Core ML `.mlpackage` (compilable a `.mlmodelc`); variantes `batch/*` y `streaming/*` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Moonshine Streaming Tiny de Useful Sensors, un modelo encoder-decoder para reconocimiento automático del habla disenado para inferencia en dispositivo. La conversión a Core ML separa el pipeline en un frontend de extracción de features acústicas y los módulos de encoder y decoder, empaquetados como `.mlpackage` para su compilación en Xcode. En la variante streaming, el frontend procesa audio en chunks de 80 ms y debe ejecutarse con `.cpuOnly`, ya que en el Neural Engine de un Series 9 calcula features incorrectas; el resto de módulos se ejecutan con `.cpuAndNeuralEngine`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos detalles remiten a la model card del modelo original. La innovación destacable de esta conversión es la especialización para la Apple Neural Engine y la inclusión de una ruta de streaming con latencia de 80 ms, además de un modo batch que procesa el audio mientras se graba y escribe la transcripción al finalizar.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz mono float32.
- Transcripción batch (push-to-talk) de grabaciones de hasta 15 segundos, con precisión equivalente al modelo original.
- Transcripción en streaming con chunks de 80 ms, mostrando texto mientras el usuario habla, hasta 15,36 segundos por emisión.
- Ejecución completamente en dispositivo, sin conexión a red, sobre iOS 18, macOS 15 y watchOS 11 o superior.
- Aprovechamiento de la Apple Neural Engine en Apple Watch Series 9 o posterior y en el resto de plataformas compatibles.
- Integración con Swift mediante el paquete `swift-moonshine-coreml` (solo para la variante batch).
- No soporta tool calling, function calling, agentes, visión, audio generativo ni capacidades multilingües más allá del inglés.

## Casos de uso

- Dictado push-to-talk en aplicaciones iOS: la variante batch procesa el audio durante la grabación y escribe la transcripción al terminar, lo que reduce la espera percibida en grabaciones de hasta 15 segundos.
- Subtitulado en vivo en el reloj: la variante streaming muestra palabras a medida que se pronuncian con chunks de 80 ms, adecuada para notas rápidas de voz en watchOS.
- Asistentes de voz sin conexión: al ejecutarse íntegramente en dispositivo, permite transcribir comandos sin enviar audio a la nube, lo que ayuda con la privacidad y el consumo de red.
- Aplicaciones de accesibilidad: transcripción de voz a texto en tiempo real para personas con dificultades de escritura, aprovechando la Neural Engine para minimizar el consumo energético.
- Notas de voz y diarios personales: integración en apps de macOS o iOS que convierten grabaciones cortas en texto editable sin depender de servicios externos.
- Prototipado de ASR en wearables: sirve como referencia medible (WER y latencia sobre Series 9) para equipos que evalúan desplegar reconocimiento de voz en relojes inteligentes.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| LibriSpeech test-clean (hasta 15 s), WER | Conversión batch Core ML | 4,32 % |
| LibriSpeech test-clean (hasta 15 s), WER | Moonshine Streaming Tiny original | 4,31 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni mediciones de latencia o throughput más allá de la comparación cualitativa entre batch y streaming y del tamano de chunk de 80 ms.

## Requisitos de hardware

- Sistemas operativos: iOS 18, macOS 15, watchOS 11 o superior; en Apple Watch, Series 9 o posterior.
- Unidades de cómputo: `.cpuAndNeuralEngine` para todos los módulos, salvo el `Frontend.mlpackage` de la variante streaming, que debe ejecutarse con `.cpuOnly`.
- VRAM: no aplica; el modelo se ejecuta en memoria unificada del dispositivo. El repositorio ocupa 0,1 GB, lo que da una idea del orden de magnitud de los artefactos.
- GPU recomendadas: no aplica; el objetivo es la Apple Neural Engine y la CPU del dispositivo Apple.
- Cabe en hardware de consumo: sí, en iPhone, iPad, Mac con Apple Silicon y Apple Watch Series 9 o posterior.
- Despliegue: Core ML, con compilación de `.mlpackage` a `.mlmodelc` en Xcode (el reloj no puede compilarlos por sí mismo) y paquete Swift `swift-moonshine-coreml` para la variante batch.
- Latencia y throughput: no se publican cifras concretas; el autor indica que la variante batch es más rápida desde el final de la grabación hasta el texto y que la streaming procesa chunks de 80 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Despliegue en dispositivo |
|---|---|---|---|---|---|
| Moonshine Streaming Tiny — Core ML (esta ficha) | no disponible | 15 s batch / 15,36 s streaming | en | MIT | Core ML, Apple Neural Engine |
| Moonshine Streaming Tiny (UsefulSensors) | no disponible | no disponible | en | MIT | Requiere conversión propia |
| Whisper tiny (OpenAI) | no disponible | 30 s | multilingüe | MIT | Posible vía Core ML/ONNX, no específico para Neural Engine |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de WER solo permiten comparar esta conversión con su propio modelo base.

## Limitaciones y advertencias

- Solo admite inglés; no hay soporte multilingüe.
- Ventana de audio limitada: 15 segundos en batch y 15,36 segundos por emisión en streaming, lo que obliga a segmentar grabaciones largas.
- La variante streaming no cuenta con paquete Swift que la integre, por lo que requiere trabajo de integración adicional.
- El frontend de streaming debe ejecutarse en CPU; en el Neural Engine de un Series 9 produce features incorrectas, lo que puede degradar la transcripción si se configura mal.
- El dispositivo no puede compilar `.mlpackage`; es necesario incluirlos en el target de Xcode para generar `.mlmodelc`.
- Riesgo de alucinación y errores en audio con ruido, acentos no nativos o vocabulario especializado; no se documentan sesgos específicos.
- El repositorio contiene únicamente conversiones Core ML; los detalles de entrenamiento, evaluación y licencia remiten al modelo base, cuya licencia MIT se conserva y permite uso comercial.
- No hay métricas publicadas de latencia, consumo energético ni throughput, lo que limita la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dantrejo03/moonshine-streaming-tiny-coreml
- Modelo base en Hugging Face: https://huggingface.co/UsefulSensors/moonshine-streaming-tiny
- Repositorio de conversión y mediciones: https://github.com/dantrejo03/moonshine-coreml
- Paquete Swift para la variante batch: https://github.com/dantrejo03/swift-moonshine-coreml
- Organización Useful Sensors / Moonshine: https://huggingface.co/UsefulSensors
