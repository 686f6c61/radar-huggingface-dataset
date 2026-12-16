# AtomGradient/Qwen3-Chronos-TTS-0.6B

## Resumen

Qwen3-Chronos-TTS-0.6B es un paquete de pesos para síntesis de voz (text-to-speech) publicado por AtomGradient, derivado de los pesos de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice y adaptado para ejecutarse en el motor Chronos 0.6.15 sobre Apple Metal / Accelerate. El modelo está pensado para inferencia on-device en hardware Apple, con pesos en safetensors cuantizados a 6 bits y un tamaño de repositorio de 1,8 GB.

La relevancia de este paquete es su enfoque en despliegue local: no requiere GPU dedicada y se integra mediante el SDK `chronos-infer`, que expone una API de sesión TTS (`TTSSession`) con selección de voz (`voice_id`) e idioma. El nombre indica una base Qwen3 de 0,6B parámetros y una frecuencia de muestreo de 12 Hz en el modelo original de Qwen, aunque el autor no documenta la arquitectura interna ni el proceso de adaptación más allá de la conversión de pesos.

La información pública disponible es muy limitada: la model card apenas describe el procedimiento de ejecución, la procedencia de los pesos y el formato de cuantización. No se publican idiomas soportados, licencia explícita, benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete TTS derivado de Qwen3-TTS-12Hz-0.6B-CustomVoice; arquitectura interna no documentada) |
| Parametros totales | 0,6B (según el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (safetensors 6-bit) |
| Idiomas soportados | no disponible (el ejemplo de la model card usa `language="english"`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (6-bit), con manifiesto de ficheros y checksums SHA-256 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. La model card indica únicamente que se trata de una adaptación de los pesos de Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice para el backend Apple Metal / Accelerate del motor Chronos 0.6.15, empaquetados en safetensors con cuantización de 6 bits. El sufijo "12Hz" del modelo original sugiere una representación de audio a 12 Hz, pero el autor no detalla el tokenizador de audio ni el decodificador.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, ni si hubo etapas de ajuste fino, RLHF o DPO. La adaptación parece consistir en una conversión de formato y cuantización de los pesos originales para el runtime Chronos, no en un reentrenamiento. El repositorio incluye un fichero NOTICE.md con la atribución de los pesos originales, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida en PCM y frecuencia de muestreo reportada por el SDK.
- Selección de voz mediante el parámetro `voice_id` (el ejemplo muestra `voice_id="serena"`).
- Selección de idioma mediante el parámetro `language` (el ejemplo usa `"english"`; no se documenta la lista completa).
- Ejecución on-device en Apple Metal / Accelerate a través del SDK `chronos-infer==0.6.15`.
- Carga de pesos en formato safetensors 6-bit con verificación de integridad mediante SHA-256.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada o modo de pensamiento.

## Casos de uso

- Asistentes de voz locales en macOS/iOS: el modelo puede integrarse en aplicaciones nativas Apple para leer respuestas de un asistente sin enviar texto a servicios en la nube, gracias a la ejecución sobre Metal y Accelerate.
- Lectura de notificaciones y alertas del sistema: con 0,6B parámetros y pesos de 6 bits, es viable sintetizar mensajes cortos en tiempo real en un portátil o dispositivo Apple sin GPU dedicada.
- Accesibilidad: generación de voz para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual, ejecutándose completamente en el dispositivo.
- Prototipado de interfaces conversacionales: el SDK `TTSSession` permite iterar rápidamente sobre diálogos con distintos `voice_id` e idiomas antes de pasar a un modelo TTS mayor.
- Generación de avisos predefinidos en kioscos o terminales Apple: frases como confirmaciones de pedido o avisos de estado pueden sintetizarse localmente con baja dependencia de red.
- Evaluación de pipelines TTS on-device: útil para medir latencia y calidad de la cuantización a 6 bits en Apple Silicon antes de adoptar el modelo en producción.
- Integración en herramientas de línea de comandos: el ejemplo de la model card muestra un flujo `hf download` + script Python que imprime el número de muestras y la frecuencia de muestreo, adecuado para automatizar la generación de clips de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,8 GB con pesos safetensors de 6 bits, por lo que la huella en memoria será del orden de esa cifra más el overhead del runtime; no se confirma en la model card.
- GPU recomendadas: el backend documentado es Apple Metal / Accelerate, es decir, Apple Silicon (series M). No se mencionan GPU NVIDIA.
- Compatibilidad con GPU consumer: orientado a hardware Apple con Metal; no hay datos sobre RTX 4090 u otras GPU consumer.
- Opciones de despliegue: SDK `chronos-infer==0.6.15` con `TTSSession.open_apple(...)`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Chronos-TTS-0.6B | 0,6B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (AtomGradient) |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B (según nombre) | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (Qwen) |
| Alternativas TTS on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable identificable es el modelo original de Qwen del que derivan los pesos. La model card no ofrece datos de rendimiento ni de licencia para ninguno de los dos, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; antes de usar el modelo en producción o con fines comerciales debe consultarse el fichero NOTICE.md del repositorio y la licencia del modelo original de Qwen.
- La lista de idiomas soportados no está documentada; el único idioma mostrado en el ejemplo es el inglés.
- No hay benchmarks ni evaluaciones de calidad de voz publicadas, por lo que no se puede valorar la fidelidad o naturalidad de la síntesis.
- El paquete está restringido al backend Apple Metal / Accelerate; no se documenta soporte para CUDA, CPU genérica u otros runtimes.
- La cuantización a 6 bits puede degradar la calidad del audio respecto a los pesos originales; no se aportan métricas que lo cuantifiquen.
- El modelo depende de una versión concreta del SDK (`chronos-infer==0.6.15`); cambios de versión podrían romper la compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- No se documenta el proceso de adaptación de los pesos, lo que dificulta auditar posibles sesgos o artefactos introducidos en la conversión.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3-Chronos-TTS-0.6B
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Aviso de atribución de pesos: https://huggingface.co/AtomGradient/Qwen3-Chronos-TTS-0.6B/blob/main/NOTICE.md
