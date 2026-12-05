# dantrejo03/moonshine-streaming-tiny-coreml

## Resumen

Moonshine Streaming Tiny — Core ML es una conversión a Core ML del modelo de reconocimiento automático del habla Moonshine Streaming Tiny, desarrollado originalmente por Useful Sensors bajo licencia MIT. La conversión la publica el usuario dantrejo03 y su objetivo es permitir la transcripción de voz totalmente en el dispositivo en plataformas Apple (iOS, macOS y watchOS), aprovechando el Neural Engine. El modelo base es un sistema ASR ligero especializado en inglés, pensado para entornos con recursos limitados y baja latencia.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado optimizado para Apple: el repositorio contiene dos variantes, batch y streaming, que cubren dos patrones de uso distintos (transcripción push-to-talk y transcripción en tiempo real por fragmentos de 80 ms). El tamaño del repositorio es de aproximadamente 0,1 GB, lo que confirma su orientación a dispositivos de gama alta de consumo y wearables.

No se dispone de información sobre la arquitectura interna del modelo base (número de parámetros, tipo de transformer, datos de entrenamiento) en la documentación proporcionada; la model card se centra en los detalles de la conversión Core ML, los requisitos de plataforma y las métricas de precisión de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine Streaming Tiny; la conversión usa componentes encoder/decoder/frontend en Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (audio); ventana de audio de hasta 15 s en batch y hasta 15,36 s por emisión en streaming |
| Tipos de cuantizacion | no disponible (se distribuyen paquetes `.mlpackage`; no se detallan precisiones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage`, compilado a `.mlmodelc` en Xcode) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Moonshine Streaming Tiny (tipo de transformer, número de capas, dimensión oculta o composición del dataset). Lo que sí se documenta es la estructura de la conversión Core ML: un frontend de extracción de características, un encoder y un decoder, empaquetados como modelos Core ML independientes. En la variante streaming, el frontend procesa audio en fragmentos de 80 ms y debe ejecutarse con `.cpuOnly`, ya que en el Neural Engine de un Apple Watch Series 9 calcula características incorrectas; el resto de componentes puede ejecutarse con `.cpuAndNeuralEngine`.

El modelo base fue entrenado por Useful Sensors y liberado bajo licencia MIT; esta ficha no puede confirmar detalles de RLHF, número de tokens de entrenamiento ni composición del corpus, por lo que se marcan como no disponibles. La innovación principal de esta conversión es el diseño para el Neural Engine y la separación en dos flujos (batch y streaming) con requisitos de cómputo distintos.

## Capacidades

- Reconocimiento automático del habla en inglés, con transcripción de audio de 16 kHz mono float32.
- Modo batch (push-to-talk): el encoder procesa el audio mientras se graba y el decoder genera la transcripción al finalizar, con una ventana de hasta 15 s.
- Modo streaming: procesa audio en fragmentos de 80 ms y muestra texto mientras la persona habla, con hasta 15,36 s por emisión.
- Ejecución totalmente en el dispositivo, sin conexión a red, en iOS 18, macOS 15 y watchOS 11 o posteriores.
- Aprovechamiento del Neural Engine de Apple (con la excepción del frontend en streaming, que requiere CPU).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni razonamiento multi-paso; es un modelo estrictamente ASR.

## Casos de uso

- Dictado push-to-talk en aplicaciones iOS: la variante batch transcribe hasta 15 s de audio con una precisión prácticamente idéntica al modelo original (4,32 % WER frente a 4,31 %), y es la opción recomendada cuando el usuario espera el texto al terminar de hablar.
- Subtitulado en directo en el Apple Watch: la variante streaming permite mostrar palabras mientras la persona habla, con fragmentos de 80 ms, adecuada para conversaciones cortas en un wearable.
- Notas de voz transcritas sin conexión: al ejecutarse en el dispositivo, el audio no sale del terminal, lo que resulta útil para aplicaciones de privacidad y cumplimiento normativo.
- Asistentes de voz integrados en apps macOS: la ventana de 15 s y la latencia baja permiten comandos y consultas cortas sin enviar datos a la nube.
- Accesibilidad: transcripción de conversaciones cara a cara en tiempo real para personas con discapacidad auditiva, usando la variante streaming en iPhone o Apple Watch.
- Procesamiento por lotes de clips cortos en servidores macOS con Neural Engine: transcripción de audios de hasta 15 s en pipelines locales, sin dependencia de servicios externos.
- Aplicaciones de campo sin conectividad: grabación y transcripción de informes breves en dispositivos Apple desconectados, gracias a la ejecución 100 % local.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER en LibriSpeech test-clean (hasta 15 s), variante batch | 4,32 % |
| WER en LibriSpeech test-clean (hasta 15 s), modelo original | 4,31 % |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) ni métricas de latencia o throughput más allá de la indicación cualitativa de que la variante batch es más rápida desde el final de la grabación hasta el texto.

## Requisitos de hardware

- Plataformas: iOS 18, macOS 15 y watchOS 11 o posteriores; en Apple Watch, Series 9 o posterior.
- Unidades de cómputo: `.cpuAndNeuralEngine` para todos los componentes, salvo el `Frontend.mlpackage` de la variante streaming, que debe ejecutarse con `.cpuOnly`.
- VRAM: no aplica; el modelo se ejecuta en el Neural Engine y la CPU del dispositivo. El repositorio ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no aplica (no se usa GPU dedicada; se apoya en el Neural Engine de Apple).
- Cabe en dispositivos de consumo Apple (iPhone, iPad, Mac y Apple Watch Series 9 o posterior), no en GPU de escritorio convencionales.
- Despliegue: Core ML y Xcode; los `.mlpackage` deben compilarse a `.mlmodelc` dentro del target de la app, ya que un Apple Watch no puede compilarlos por sí mismo.
- Latencia y throughput: no se proporcionan cifras concretas; la model card solo indica que la variante batch es más rápida que la streaming desde el final de la grabación hasta la aparición del texto.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine Streaming Tiny — Core ML (esta ficha) | ASR conversión Core ML | en | 15 s batch / 15,36 s streaming | MIT | Hugging Face |
| Moonshine Streaming Tiny (original) | ASR | en | no disponible | MIT | Hugging Face (UsefulSensors) |
| Whisper (variantes pequeñas) | ASR | multilingüe | 30 s | MIT | Hugging Face (OpenAI) |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; no se aportan parámetros, WER ni latencias de los modelos comparados.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan otros idiomas.
- Ventana de audio limitada: 15 s en batch y 15,36 s por emisión en streaming, lo que obliga a segmentar audios largos.
- El frontend de la variante streaming debe ejecutarse en CPU; si se fuerza el Neural Engine en un Apple Watch Series 9, produce características incorrectas.
- Requiere compilar los `.mlpackage` a `.mlmodelc` en Xcode antes de instalar en el dispositivo; no es un artefacto listo para ejecutar directamente en watchOS.
- Depende de versiones recientes de los sistemas operativos Apple (iOS 18, macOS 15, watchOS 11) y de hardware con Neural Engine (Series 9 o posterior en reloj).
- No se dispone de información sobre sesgos, tasas de alucinación ni robustez ante acentos o ruido de fondo.
- Licencia MIT, que permite uso comercial, pero se recomienda revisar la model card del modelo base para detalles de atribución y condiciones.
- Al ser una conversión, cualquier mejora o corrección debe provenir del modelo base de Useful Sensors.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dantrejo03/moonshine-streaming-tiny-coreml
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-tiny
- Repositorio GitHub de la integración Swift: https://github.com/dantrejo03/swift-moonshine-coreml
- Organización Useful Sensors / Moonshine: https://huggingface.co/UsefulSensors
