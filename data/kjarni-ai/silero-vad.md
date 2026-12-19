# kjarni-ai/silero-vad

## Resumen

`kjarni-ai/silero-vad` es un repositorio de Hugging Face que aloja el modelo Silero VAD 6.3 del Silero Team sin modificaciones, en formato safetensors (`silero_vad_16k.safetensors`), empaquetado para su uso con la librería nativa Kjarni. No es un modelo de generación de texto, sino un detector de actividad de voz (VAD) que, para cada ventana de 32 ms de audio a 16 kHz, devuelve una probabilidad de que haya habla.

El interés del repositorio es de integración y despliegue: permite ejecutar el VAD localmente desde una única librería nativa, sin depender de PyTorch ni de ONNX Runtime. El modelo pesa aproximadamente 1,2 MB y, según la model card, se ejecuta en un solo hilo de CPU a cientos de veces el tiempo real. Las probabilidades producidas coinciden con las del modelo oficial hasta 1e-5, y los segmentos de habla son idénticos, muestra a muestra, a los de `get_speech_timestamps`.

El modelo está pensado para pipelines de audio en los que la latencia, el consumo de recursos y la ausencia de dependencias pesadas son críticos: preprocesado de ASR, telefonía, grabación con detección de turno y agentes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de detección de actividad de voz (VAD); arquitectura interna no detallada en la información disponible |
| Parametros totales | 309.633 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa ventanas de 32 ms de audio a 16 kHz |
| Tipos de cuantizacion | No disponible; pesos en safetensors (tamaño del modelo ~1,2 MB) |
| Idiomas soportados | No disponible (el VAD es independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (`silero_vad_16k.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el procedimiento de entrenamiento del modelo: la model card indica explícitamente que se trata de Silero VAD 6.3 del Silero Team, sin cambios, extraído del paquete `silero-vad` con licencia MIT. Los únicos datos técnicos disponibles son el número de parámetros (309.633), el formato de pesos (safetensors) y el tamaño aproximado del artefacto (1,2 MB).

La innovación relevante no está en el modelo en sí, sino en su empaquetado y ejecución: Kjarni ofrece una implementación nativa que reproduce las salidas del modelo oficial (probabilidades con error máximo de 1e-5 y segmentos de habla idénticos a `get_speech_timestamps`) sin requerir PyTorch ni ONNX Runtime. El modelo opera sobre audio de 16 kHz y emite una probabilidad por cada ventana de 32 ms.

## Capacidades

- Detección de actividad de voz (VAD) sobre audio de 16 kHz con resolución de 32 ms.
- Salida de probabilidad de habla por ventana, apta para umbralización configurable.
- Segmentación de habla equivalente a `get_speech_timestamps` del paquete oficial de Silero.
- Ejecución completamente offline y local, sin llamadas a servicios externos.
- Inferencia en CPU con un solo hilo, a cientos de veces el tiempo real según la model card.
- Integración mediante librería nativa Kjarni con ejemplos para línea de comandos, Python, Rust, C#, C++ y Go.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multimodales.

## Casos de uso

- Preprocesado de pipelines de reconocimiento de voz (ASR): el VAD filtra silencios y ruido antes de enviar audio a un modelo ASR, reduciendo el coste computacional y las transcripciones vacías gracias a su resolución de 32 ms y su ejecución a cientos de veces el tiempo real.
- Telefonía y atención al cliente: detectar cuándo habla el usuario en una llamada para gestionar turnos de conversación y activar la grabación o el procesamiento solo cuando hay voz, con un modelo de 1,2 MB que cabe en cualquier servidor.
- Agentes de voz y asistentes locales: integrar el VAD en el bucle de captura de micrófono para activar la escucha solo ante habla, reduciendo el consumo y evitando procesar silencio.
- Edición y archivado de audio: generar marcas de tiempo de los segmentos con voz en grabaciones largas para indexación, subtitulado o recorte automático, aprovechando la equivalencia con `get_speech_timestamps`.
- Aplicaciones embebidas y de borde: al ejecutarse en un hilo de CPU sin PyTorch ni ONNX Runtime, es adecuado para dispositivos con recursos limitados donde no se puede desplegar un stack de deep learning completo.
- Control de calidad de datasets de audio: filtrar automáticamente clips sin habla o medir la proporción de voz en corpus de entrenamiento antes de alimentar modelos ASR o TTS.
- Detección de turno en sistemas de transcripción en tiempo real: usar las probabilidades por ventana de 32 ms para decidir cuándo cerrar un segmento y emitir una transcripción parcial o final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados por la model card son cualitativos y de fidelidad: las probabilidades coinciden con las del modelo oficial hasta 1e-5, los segmentos de habla son idénticos a los de `get_speech_timestamps` y la inferencia alcanza cientos de veces el tiempo real en un solo hilo de CPU.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa aproximadamente 1,2 MB y está diseñado para ejecutarse en CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente según la model card (un solo hilo, cientos de veces el tiempo real).
- Cabe en cualquier hardware, incluidos dispositivos embebidos y de borde, dado su tamaño de 1,2 MB y la ausencia de dependencias de PyTorch u ONNX Runtime.
- Opciones de despliegue: librería nativa Kjarni (con ejemplos en línea de comandos, Python, Rust, C#, C++ y Go); el modelo original también está disponible en el paquete `silero-vad` de Silero.
- Latencia y throughput: la model card indica ejecución a cientos de veces el tiempo real en un hilo de CPU; no se proporcionan cifras exactas de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, el modelo original Silero VAD (del que este repositorio es una copia sin cambios) se distribuye a través del paquete `silero-vad` con soporte para PyTorch y ONNX Runtime, mientras que esta versión está orientada a la ejecución con la librería nativa Kjarni sin esas dependencias.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/silero-vad | 309.633 | Ventanas de 32 ms a 16 kHz | MIT | Hugging Face (librería Kjarni) |
| Silero VAD (original) | No disponible | Ventanas de 32 ms a 16 kHz | MIT | Paquete `silero-vad`, GitHub |
| Otras alternativas VAD | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no documenta sesgos, tasas de error ni condiciones acústicas adversas (ruido, reverberación, códecs de telefonía); no hay datos publicados en la información disponible.
- El modelo está entrenado y empaquetado para audio de 16 kHz; no se documenta el comportamiento con otras frecuencias de muestreo.
- No se especifican los idiomas soportados, aunque un VAD es intrínsecamente independiente del idioma.
- La licencia MIT permite uso comercial, pero se recomienda conservar el aviso de copyright y consultar la licencia del proyecto original `snakers4/silero-vad`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de comunidad que lo respalde.
- La librería Kjarni es un requisito de integración para esta versión; fuera de ella, debe usarse el paquete oficial de Silero.
- Al ser una copia sin cambios del modelo oficial, cualquier limitación del Silero VAD 6.3 original aplica igualmente a este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/silero-vad
- Proyecto original Silero VAD: https://github.com/snakers4/silero-vad
- Kjarni: https://kjarni.ai
