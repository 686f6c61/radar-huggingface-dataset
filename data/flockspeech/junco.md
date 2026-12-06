# flockspeech/junco

## Resumen

Junco v0.1 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Flock Speech, diseñado específicamente para ejecutarse en CPU sin GPU, sin conexión de red y sin dependencias de PyTorch. Con solo 11,4 millones de parámetros en el modelo acústico y 13,5 millones en el vocoder Vocos, el paquete completo ocupa 44 MB en formato ONNX, lo que lo convierte en una opción viable para dispositivos de borde, sistemas embebidos y aplicaciones de accesibilidad que requieren privacidad y funcionamiento offline.

El modelo genera audio mono a 24 kHz a partir de texto en inglés estadounidense con una única voz femenina de estilo lectura neutra. Su arquitectura combina un modelo acústico compacto con un vocoder Vocos, y se distribuye con el decodificador en int8 y el codificador y vocoder en fp16 para minimizar el uso de recursos. La inferencia se realiza mediante ONNX Runtime en Linux, macOS y Windows, tanto en x86-64 como en ARM64.

La relevancia de Junco radica en su extrema ligereza y su licencia Apache-2.0 (con pesos del vocoder bajo MIT), que permite uso comercial sin restricciones significativas. Está pensado para lectores de pantalla, asistentes de voz, notificaciones, narración y cualquier escenario donde el texto no deba salir del dispositivo. No soporta clonación de voz ni otros idiomas, lo que acota su alcance pero también reduce riesgos de suplantación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico neuronal compacto + vocoder Vocos |
| Parámetros totales | 11,4M (modelo acústico) + 13,5M (vocoder) = 24,9M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (síntesis por frases, sin contexto declarado) |
| Tipos de cuantización | Decodificador int8, codificador y vocoder fp16 |
| Idiomas soportados | Inglés (EE. UU.) |
| Licencia | Apache-2.0 (pesos del vocoder MIT) |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 24 kHz mono |
| Voces | 1 (femenina, estilo lectura) |
| Tamaño de descarga | 44 MB |
| Runtime | ONNX Runtime en CPU (Linux, macOS, Windows; x86-64 y ARM64) |
| Versión | v0.1, noviembre de 2026 |

## Arquitectura y entrenamiento

Junco combina un modelo acústico compacto de 11,4M de parámetros con un vocoder Vocos de 13,5M de parámetros. El modelo acústico transforma el texto en representaciones acústicas intermedias, y el vocoder Vocos convierte esas representaciones en audio PCM a 24 kHz. La generación se realiza en 8 pasos por defecto (configurable a 4 para mayor velocidad con ligera pérdida de calidad), con una semilla fija por defecto para reproducibilidad. El texto se procesa frase a frase, lo que permite streaming de baja latencia pero impide que la prosodia se mantenga entre frases.

El entrenamiento se realizó sobre el dataset LJSpeech (keithito/lj_speech), que contiene audio de una única hablante femenina en inglés estadounidense con estilo de lectura. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La pronunciación se basa en las reglas de espeak-ng, lo que implica que no hay normalización de texto incorporada: los números, símbolos y abreviaturas deben escribirse en palabras para obtener una lectura correcta.

## Capacidades

- Generación de voz en inglés estadounidense a partir de texto, con salida mono a 24 kHz.
- Síntesis por frases con streaming: el audio se produce sentencia a sentencia para baja latencia.
- Control de velocidad de habla mediante el parámetro `speed` (1.2 equivale a un 20% más rápido).
- Control de pasos de generación (`steps`): 8 por defecto, 4 para aproximadamente 1,5× más velocidad con calidad ligeramente inferior.
- Reproducibilidad mediante semilla fija (`seed`), que elimina la pequeña variación aleatoria en la entrega.
- Ejecución completamente offline en CPU, sin GPU, red ni PyTorch.
- Uso de hasta 4 hilos de CPU configurables para ONNX Runtime.
- No soporta clonación de voz, cambios de idioma ni estilos emocionales o conversacionales.
- No dispone de tool calling, function calling ni capacidades de agente (es un modelo TTS, no un LLM).

## Casos de uso

- Lectores de pantalla y herramientas de accesibilidad: Junco puede integrarse en aplicaciones de lectura para personas con discapacidad visual, ya que funciona offline en CPU y mantiene el texto en el dispositivo, preservando la privacidad del contenido leído.
- Asistentes de voz en dispositivos de borde: en altavoces inteligentes, robots o kioscos sin conexión, el modelo genera respuestas habladas en tiempo real con una latencia baja gracias a la síntesis por frases y a su reducido tamaño de 44 MB.
- Notificaciones y alertas verbales: sistemas de monitorización, domótica o vehículos pueden convertir mensajes de texto en audio con una voz neutra y clara, sin depender de servicios en la nube ni de conectividad.
- Narración de contenido en aplicaciones móviles o de escritorio: artículos, correos o mensajes largos pueden leerse en voz alta frase a frase, con control de velocidad para adaptarse al usuario.
- Servidores solo CPU con restricciones de coste: en entornos donde no hay GPU disponible, Junco ofrece síntesis más rápida que tiempo real en una CPU convencional, adecuado para pipelines de generación de audio bajo demanda.
- Prototipado e investigación en TTS de pequeño tamaño: investigadores pueden usar el modelo como base para experimentar con vocoders, cuantización o técnicas de normalización de texto, dado su formato ONNX abierto y su licencia permisiva.
- Sistemas embebidos y Raspberry Pi: el soporte para ARM64 y su huella de 44 MB permiten desplegar síntesis de voz en placas como Raspberry Pi para proyectos de domótica, señalización o interactividad local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no aplica; no requiere GPU.
- ¿Cabe en GPU de consumo? No es relevante, ya que la inferencia es exclusivamente en CPU.
- Memoria RAM estimada: no disponible explícitamente, pero el paquete de 44 MB y los 24,9M de parámetros totales sugieren un consumo de memoria muy reducido (del orden de cientos de MB incluyendo el runtime de ONNX).
- Opciones de despliegue: ONNX Runtime en CPU (Linux, macOS, Windows; x86-64 y ARM64), paquete Python `flockspeech` (instalable con `pip install flockspeech`), uso directo de los archivos ONNX del repositorio.
- Latencia y throughput: el modelo genera audio más rápido que tiempo real en una CPU convencional según la model card; no se proporcionan cifras concretas de latencia o throughput.
- Hilos de CPU: hasta 4 hilos configurables para ONNX Runtime.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Junco se posiciona como un TTS ultraligero para CPU, pero no se han facilitado datos de otros modelos de la misma categoría (por ejemplo, Piper, Coqui TTS o modelos ONNX de tamaño similar) que permitan una comparación rigurosa con parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sin normalización de texto: los números, monedas, fechas y abreviaturas deben escribirse en palabras ("five dollars", no "$5"; "Doctor", no "Dr."). Los dígitos y símbolos sin expandir se leen según las reglas de espeak-ng, lo que puede producir resultados no deseados.
- Pronunciación basada en espeak-ng: nombres raros, marcas y homógrafos como "read" o "lead" pueden pronunciarse incorrectamente.
- Una sola voz y un solo acento: el modelo aprendió de una única hablante de inglés estadounidense; no hay clonación de voz ni otros idiomas.
- Audio de formato largo: la síntesis es frase a frase, por lo que la prosodia no se mantiene entre frases.
- Frecuencias altas brillantes: aproximadamente el 14% de la energía de Junco está por encima de 4 kHz, frente al 2% de grabaciones reales, lo que puede sonar ligeramente brillante o con siseo en algunos sistemas de reproducción.
- Riesgo de uso indebido: aunque el modelo tiene una voz fija y no puede clonar hablantes (lo que limita la suplantación), se recomienda informar a los oyentes cuando la voz es sintética y no usar el modelo para fraude, acoso o suplantación engañosa.
- Licencia: Apache-2.0 para el modelo, MIT para los pesos del vocoder; permite uso comercial, pero se debe revisar la atribución correspondiente.
- Sin datos de benchmarks: no hay métricas publicadas de calidad objetiva (MOS, WER, etc.) en la información disponible.

## Enlaces

- [Hugging Face: flockspeech/junco](https://huggingface.co/flockspeech/junco)
- [Paquete Python flockspeech en PyPI](https://pypi.org/project/flockspeech/)
- [Modelo Goldfinch (voz conversacional de Flock Speech)](https://huggingface.co/flockspeech/goldfinch)
- [Dataset LJSpeech (keithito/lj_speech)](https://huggingface.co/datasets/keithito/lj_speech)
- [Muestras de audio: greeting.wav](https://huggingface.co/flockspeech/junco/resolve/main/samples/greeting.wav)
- [Muestras de audio: assistant.wav](https://huggingface.co/flockspeech/junco/resolve/main/samples/assistant.wav)
- [Muestras de audio: story.wav](https://huggingface.co/flockspeech/junco/resolve/main/samples/story.wav)
- [Muestras de audio: news.wav](https://huggingface.co/flockspeech/junco/resolve/main/samples/news.wav)
