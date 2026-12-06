# danyalmalik/Moonshine-Streaming-Medium-ONNX-WebGPU

## Resumen

Moonshine-Streaming-Medium-ONNX-WebGPU es una conversión a formato ONNX del modelo de reconocimiento automático de voz Moonshine Streaming Medium, desarrollado originalmente por Moonshine AI y publicado en Hugging Face bajo el identificador UsefulSensors/moonshine-streaming-medium. Esta versión, publicada por el usuario danyalmalik, está específicamente optimizada para ejecutarse en el navegador mediante ONNX Runtime Web con el backend WebGPU, lo que permite inferencia de voz a texto directamente en el cliente sin depender de servidores.

El modelo resuelve el problema de la transcripción de audio en inglés en entornos web, con una arquitectura encoder-decoder que procesa audio a 16 kHz y genera texto de salida. La conversión divide el modelo en dos grafos ONNX: un encoder que procesa el audio en tramas de 5 ms y calcula las claves y valores de atención cruzada, y un decoder con caché de clave-valor para la generación autorregresiva. El modelo ha sido cuantizado sin calibración, con capas lineales en 8 bits y embeddings en 4 bits, manteniendo una precisión cercana al original.

La relevancia de esta ficha radica en su enfoque práctico: demuestra cómo llevar un modelo de ASR de tamaño medio a producción web con WebGPU, con un rendimiento medido de 4,5% de tasa de error de palabras en 73 clips de validación de LibriSpeech, ligeramente mejor que el 4,7% del modelo original en float32. El repositorio ocupa 0,3 GB y está bajo licencia MIT, lo que facilita su integración en aplicaciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine Streaming Medium), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada en tramas de 5 ms, sin límite explícito documentado) |
| Tipos de cuantizacion | Capas lineales 8-bit, embeddings 4-bit, convoluciones del encoder 8-bit (cuantización simétrica por bloques de 32, sin calibración) |
| Idiomas soportados | Inglés (según model card: "English speech recognition model") |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) |

## Arquitectura y entrenamiento

El modelo base Moonshine Streaming Medium es un transformer encoder-decoder diseñado para reconocimiento automático de voz en streaming. La versión ONNX mantiene la arquitectura original pero la reorganiza en dos grafos: el encoder procesa audio crudo en tramas de 5 ms y calcula las claves y valores de atención cruzada para cada capa del decoder, mientras que el decoder realiza pasos autorregresivos con caché de clave-valor. La atención de ventana deslizante del encoder se aplica mediante máscara de atención, y la función asinh se implementa manualmente como sign(x)·log(|x| + sqrt(x² + 1)) para sortear las limitaciones del exportador ONNX de PyTorch.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La cuantización se realizó sin calibración, con redondeo al más cercano y simetría por bloques de 32, y se optó por no cuantizar las capas lineales a 4 bits porque perdían demasiada precisión. Los archivos resultantes son modificaciones del original: sus salidas son cercanas pero no idénticas a las del modelo en float32.

## Capacidades

- Reconocimiento automático de voz en inglés: transcripción de audio a texto con entrada de 16 kHz.
- Procesamiento en streaming: el encoder trabaja con tramas de 5 ms, adecuado para aplicaciones de baja latencia.
- Decodificación greedy: genera tokens desde `<s>` (id 1) hasta `</s>` (id 2), con un límite de 6,5 tokens por segundo de audio más 10.
- Ejecución en navegador: compatible con ONNX Runtime Web y backend WebGPU para inferencia en cliente.
- Inferencia en CPU y GPU: funciona tanto en ONNX Runtime CPU como en Chrome con WebGPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés.

## Casos de uso

- Transcripción de voz en aplicaciones web: el modelo puede integrarse en un navegador mediante ONNX Runtime Web para convertir audio del micrófono en texto en tiempo real, sin enviar datos a un servidor, lo que mejora la privacidad y reduce la latencia.
- Subtitulado automático de vídeos en el cliente: al procesar audio en tramas de 5 ms y generar texto de forma incremental, es adecuado para generar subtítulos en directo en reproductores web o herramientas de edición.
- Asistentes de voz en páginas web: permite implementar dictado por voz en formularios, chats o herramientas de accesibilidad directamente en el navegador, aprovechando WebGPU para acelerar la inferencia.
- Herramientas de accesibilidad: transcripción de voz a texto para personas con discapacidad auditiva en entornos web, con la ventaja de que el procesamiento local evita dependencias de red.
- Aplicaciones de notas de voz: conversión de grabaciones de audio en texto dentro de una aplicación web progresiva (PWA), usando el modelo cuantizado para reducir el consumo de memoria y ancho de banda.
- Prototipado rápido de ASR: investigadores y desarrolladores pueden desplegar el modelo en demos web sin infraestructura de servidor, gracias a los archivos ONNX y la licencia MIT.
- Integración en pipelines de CI/CD para pruebas de voz: el modelo puede ejecutarse en entornos de integración continua con ONNX Runtime para validar transcripciones en pruebas automatizadas.

## Benchmarks y rendimiento

| Benchmark | Modelo original (transformers, float32) | Esta versión ONNX (CPU y WebGPU) |
|---|---|---|
| LibriSpeech validation (73 clips, WER, greedy, normalizador inglés de Whisper) | 4,7% | 4,5% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere que el modelo cuantizado puede caber en GPUs de consumo con 4-8 GB de VRAM, pero no se especifica.
- GPU recomendadas: no disponible. La model card menciona ejecución en Chrome con WebGPU y en CPU con ONNX Runtime, sin detallar modelos concretos.
- Compatibilidad con GPU de consumo: probablemente sí, dado el tamaño del repositorio (0,3 GB) y la cuantización agresiva, pero no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y CPU), Chrome con WebGPU, y el runtime Quick Inference (qi-runtime) del autor.
- Latencia y throughput: no se proporcionan métricas de latencia ni throughput más allá del límite de decodificación de 6,5 tokens por segundo de audio más 10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (LibriSpeech) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moonshine-Streaming-Medium-ONNX-WebGPU | no disponible | no disponible | 4,5% (73 clips) | MIT | Hugging Face |
| Moonshine Streaming Medium (original) | no disponible | no disponible | 4,7% (73 clips) | MIT | Hugging Face |
| Whisper (variantes) | no disponible en la información | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos suficientes para una comparativa detallada con alternativas de la misma categoría. La información proporcionada solo permite comparar esta versión ONNX con su modelo base original.

## Limitaciones y advertencias

- Solo soporta inglés: la model card indica explícitamente que es un modelo de reconocimiento de voz en inglés, sin capacidades multilingües documentadas.
- Precisión limitada por cuantización: aunque el WER medido es ligeramente mejor que el original en la muestra de 73 clips, las salidas no son idénticas y pueden degradarse en otros dominios o acentos.
- Sin calibración en la cuantización: la cuantización se realizó sin calibración, lo que puede afectar la robustez en distribuciones de audio no representadas.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright y la licencia original.
- Dependencia de WebGPU: la ejecución en navegador requiere un navegador compatible con WebGPU (como Chrome) y puede no funcionar en todos los dispositivos.
- Riesgo de alucinación: no se documenta, pero como todo modelo generativo de ASR, puede producir transcripciones incorrectas en audio con ruido o habla solapada.
- Sin información sobre sesgos: no se han publicado análisis de sesgos en la información disponible.
- Modelo modificado: los archivos son modificaciones del original y el autor advierte que las salidas son cercanas pero no idénticas.

## Enlaces

- Hugging Face: https://huggingface.co/danyalmalik/Moonshine-Streaming-Medium-ONNX-WebGPU
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-streaming-medium
- Repositorio qi-runtime: https://github.com/mdanyalmalik/qi-runtime
- Repositorio Quick Inference: https://github.com/mdanyalmalik/quick-inf
