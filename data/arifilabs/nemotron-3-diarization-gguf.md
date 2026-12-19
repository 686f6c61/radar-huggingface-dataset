# ArifiLabs/Nemotron-3-Diarization-GGUF

## Resumen

Nemotron-3-Diarization-GGUF es una cuantización en formato GGUF del modelo nvidia/Nemotron-3-Diarization, un diarizador de hablantes (speaker diarization) basado en Arrival-Order Speaker Cache (AOSC) que NVIDIA distribuye bajo licencia OpenMDW-1.1. La versión GGUF la publica ArifiLabs y está pensada para ejecutarse con su runtime nativo en C++20 sobre ggml, llama-voice.cpp, sin dependencias de Python.

El modelo resuelve el problema de segmentar y etiquetar quién habla en cada instante de una grabación de audio, con capacidad para hasta 8 hablantes solapados simultáneamente y una resolución temporal de 10 ms. Con 99.260.363 parámetros y un único fichero Q8_0 de 102,1 MiB, el paquete resultante es muy ligero y está orientado a diarización de reuniones y pódcasts, tanto en modo batch como en streaming.

Su relevancia práctica radica en el rendimiento reportado por el autor: 360,7x tiempo real sobre Vulkan y 139,9x tiempo real en CPU pura con 0 MiB de VRAM en modo auxiliar, con un 9,03 % de DER en el conjunto AMI. Esto lo hace apto para despliegues en máquinas sin GPU o con GPUs modestas dentro de pipelines de transcripción multi-hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arrival-Order Speaker Cache (AOSC), diarizador de hablantes en streaming; runtime ggml/C++20 (llama-voice.cpp) |
| Parametros totales | 99.260.363 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (resolución temporal de 10 ms; ventana de audio no especificada) |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada en este repo) |
| Idiomas soportados | No disponibles (la tarea es independiente del idioma; no se declaran idiomas) |
| Licencia | OpenMDW-1.1 (NVIDIA) |
| Formato de pesos | GGUF (fichero Nemotron-3-Diarization.q8_0.gguf, 102,1 MiB) |

## Arquitectura y entrenamiento

El modelo subyacente es nvidia/Nemotron-3-Diarization, descrito por el autor de la cuantización como un diarizador en streaming basado en Arrival-Order Speaker Cache (AOSC), capaz de manejar hasta 8 hablantes solapados simultáneamente con resolución de 10 ms. La cuantización GGUF no introduce cambios arquitectónicos: es una conversión de los pesos originales a Q8_0 para ejecutarse sobre ggml mediante el runtime llama-voice.cpp, que incluye el script de conversión tools/convert_nemotron_diarizer_to_gguf.py y la implementación src/models/nemotron_diarizer.cpp.

No se dispone de información sobre el número de tokens de audio utilizados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones más allá del propio mecanismo AOSC y la resolución temporal de 10 ms. El pipeline declarado en el Hub es automatic-speech-recognition, aunque la funcionalidad real es diarización de hablantes.

## Capacidades

- Diarización de hablantes en streaming con resolución de 10 ms.
- Manejo de hasta 8 hablantes solapados simultáneamente.
- Segmentación de audio multi-hablante para reuniones y pódcasts.
- Integración con transcripción: el CLI permite combinar la diarización con un modelo STT (por ejemplo, cohere-transcribe-2.0-nano-q5_0.gguf) para producir transcripciones etiquetadas por hablante.
- Identificación opcional de hablantes reales mediante el modelo complementario WeSpeaker-ResNet34-LM-GGUF, que sustituye etiquetas genéricas SPEAKER_0 por nombres inscritos.
- Ejecución nativa en C++20 sin Python, con soporte de Vulkan y CPU.
- Modo de cómputo auxiliar en CPU (--aux-cpu) con 0 MiB de VRAM.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo es específicamente de diarización.

## Casos de uso

- Transcripción de reuniones de equipo: combinar el diarizador con un modelo STT para obtener actas donde cada intervención quede etiquetada con su hablante; la resolución de 10 ms y el soporte de 8 hablantes solapados permiten reflejar solapamientos reales en discusiones.
- Pódcasts y entrevistas: procesar audio de varios participantes en batch con el CLI (--diarize + --stt) para generar transcripciones estructuradas por turno de palabra, aprovechando el rendimiento de 360,7x tiempo real en Vulkan.
- Diarización en vivo vía WebSocket: el autor indica que el modelo alimenta una UI de diarización en streaming, por lo que es adecuado para aplicaciones de transcripción en directo con latencia baja.
- Identificación de participantes conocidos: encadenar WeSpeaker-ResNet34-LM-GGUF para reemplazar etiquetas SPEAKER_0 por nombres reales en entornos corporativos con locutores recurrentes.
- Procesado en servidores sin GPU: con 0 MiB de VRAM en modo --aux-cpu y 139,9x tiempo real en CPU pura, es viable para despliegues en contenedores o máquinas modestas que deban procesar horas de audio.
- Análisis de grabaciones de atención al cliente o call centers: segmentar llamadas por interviniente (agente/cliente) antes de aplicar análisis de sentimiento o extracción de entidades sobre cada turno.
- Archivado y búsqueda de audio corporativo: indexar reuniones históricas por hablante y marca temporal para recuperación posterior, dado el reducido tamaño del modelo (102,1 MiB) que permite incluirlo en pipelines ligeros.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| DER en AMI | 9,03 % |
| Velocidad en Vulkan | 360,7x tiempo real |
| Velocidad en CPU pura | 139,9x tiempo real |
| VRAM en modo --aux-cpu | 0 MiB |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, en otros corpus como DIHARD o VoxConverse) ni comparaciones numéricas con otros diarizadores.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB en modo CPU auxiliar (--aux-cpu); el fichero Q8_0 ocupa 102,1 MiB en disco y debe cargarse en memoria.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta ejecución acelerada sobre Vulkan (360,7x tiempo real), lo que cubre GPUs compatibles con Vulkan de gama variada.
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo (102,1 MiB), aunque no se enumeran modelos concretos.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20/ggml con CLI llama-voice-cli); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 360,7x tiempo real en Vulkan y 139,9x tiempo real en CPU pura, según el autor.
- Integración: el CLI permite descargar el modelo con llama-voice-cli --download nemotron-diarizer --models-dir models y ejecutar la diarización junto con un modelo STT.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros diarizadores (por ejemplo, pyannote, NeMo diarizer o WeSpeaker). Como referencia interna del propio ecosistema del autor:

| Modelo | Funcion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Diarization-GGUF (Q8_0) | Diarizacion de hablantes, hasta 8 solapados | 102,1 MiB | OpenMDW-1.1 | Hugging Face (ArifiLabs) |
| WeSpeaker-ResNet34-LM-GGUF | Identificacion/embedding de hablante | No disponible | No disponible | Coleccion ArifiLabs |
| cohere-transcribe-2.0-nano-q5_0.gguf | Transcripcion STT | No disponible | No disponible | Coleccion ArifiLabs |

## Limitaciones y advertencias

- Solo se publica una cuantización Q8_0; no hay variantes de menor precisión (Q4, Q5) para reducir aún más el consumo.
- El rendimiento reportado (DER 9,03 % en AMI, velocidades de tiempo real) procede del autor de la cuantización y no se acompaña de una evaluación independiente en la información disponible.
- No se documentan sesgos conocidos, cobertura de idiomas ni comportamiento en acentos o condiciones de audio adversas.
- Riesgo de alucinación: al ser un diarizador y no un modelo generativo de texto, el riesgo se traslada a errores de asignación de hablante o de segmentación temporal, no a contenido inventado.
- La licencia OpenMDW-1.1 es la de NVIDIA; deben revisarse sus términos antes de uso comercial, aunque la información disponible no detalla restricciones concretas.
- El modelo depende del runtime llama-voice.cpp para su ejecución nativa; no se indica compatibilidad con llama.cpp estándar ni con otros motores GGUF.
- El pipeline declarado en el Hub es automatic-speech-recognition, lo que puede inducir a confusión: el modelo no transcribe, solo diariza.
- La integración con nombres reales requiere un modelo adicional (WeSpeaker-ResNet34-LM-GGUF); sin él, las salidas usan etiquetas genéricas tipo SPEAKER_0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
- Modelo original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
