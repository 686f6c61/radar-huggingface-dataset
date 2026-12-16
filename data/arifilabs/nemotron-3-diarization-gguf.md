# ArifiLabs/Nemotron-3-Diarization-GGUF

## Resumen

Nemotron-3-Diarization-GGUF es la conversión a formato GGUF del modelo nvidia/Nemotron-3-Diarization, un diarizador de hablantes con detección de solapamiento desarrollado originalmente por NVIDIA y empaquetado por ArifiLabs para su uso con el motor de inferencia en C++ llama-voice.cpp (v0.7.0+). El modelo resuelve el problema de la diarización de hablantes en audio multihablante, es decir, identificar quién habla en cada instante de una grabación, incluyendo situaciones en las que varios hablantes se solapan.

La relevancia de esta versión GGUF radica en que elimina por completo la dependencia de Python y del runtime NeMo, permitiendo ejecutar diarización de hasta 8 hablantes solapados con resolución de 10 ms por trama tanto en modo offline como en modo streaming causal (AOSC). Con aproximadamente 99,26 millones de parámetros y un tamaño de repositorio de 0,1 GB, el modelo está pensado para despliegues locales en hardware modesto, incluyendo CPU pura sin VRAM.

La arquitectura subyacente se basa en Sortformer, un enfoque de diarización end-to-end con detección de solapamiento, según indican las etiquetas del repositorio. El modelo se distribuye bajo licencia OpenMDW-1.1 (NVIDIA Open Model License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer (diarizacion end-to-end con deteccion de solapamiento) |
| Parametros totales | 99.260.363 (~99,26 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio con resolucion de 10 ms por trama) |
| Tipos de cuantizacion | q8_0 (verificado); otras cuantizaciones GGUF no disponibles en la informacion |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (NVIDIA Open Model License) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-3-Diarization emplea una arquitectura Sortformer, orientada a la diarización de hablantes end-to-end con detección de solapamiento. El modelo es capaz de rastrear hasta 8 hablantes solapados con una resolución de trama de 10 ms, y soporta tanto procesamiento offline de reuniones completas como modo streaming causal AOSC (Auto-Online Speaker Counting, según la nomenclatura del autor).

La conversión GGUF realizada por ArifiLabs está implementada en C++20 sobre la librería ggml, integrada en llama-voice.cpp v0.7.0+. No se dispone en la información proporcionada de datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento específicas más allá de la propia arquitectura Sortformer con detección de solapamiento.

## Capacidades

- Diarización de hablantes con hasta 8 hablantes solapados simultáneamente.
- Resolución temporal de 10 ms por trama.
- Detección de solapamiento entre hablantes (overlap detection).
- Modo offline para procesamiento de reuniones completas.
- Modo streaming causal AOSC para procesamiento en tiempo real.
- Generación de salidas en formato RTTM, SRT y JSON.
- Integración con nombres de hablantes inscritos mediante WeSpeaker en el servidor HTTP en vivo.
- Ejecución sin dependencias de Python ni del runtime NeMo.
- Ejecución en CPU pura (AVX-512) sin uso de VRAM, o en GPU vía Vulkan.
- No se mencionan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling, ya que el modelo es específicamente de diarización de audio.

## Casos de uso

- Actas de reuniones automáticas: el modelo puede procesar grabaciones de reuniones multihablante en modo offline y generar ficheros RTTM o SRT que identifiquen quién habla en cada segmento, gracias a su capacidad de rastrear hasta 8 hablantes con resolución de 10 ms.
- Transcripción con etiquetado de hablante: combinado con un sistema ASR, el modelo aporta las marcas de hablante necesarias para producir transcripciones anotadas por participante, usando la salida RTTM o JSON para alinear los segmentos.
- Sistemas de atención al cliente con identificación de agentes y clientes: en modo streaming AOSC, el modelo puede distinguir en tiempo real entre el operador y el usuario en una llamada, con detección de solapamiento cuando ambos hablan a la vez.
- Domótica y asistentes de voz locales: el ejemplo del autor muestra un perfil smart-home con llama-voice-server y WeSpeaker para reconocer nombres de hablantes inscritos, ejecutándose con 0 MiB de VRAM usando --aux-cpu.
- Análisis forense o de compliance de grabaciones: la detección de solapamiento y la resolución de 10 ms permiten identificar intervenciones simultáneas y patrones de conversación en auditorías de audio.
- Despliegue en dispositivos sin GPU: al ejecutarse en CPU pura con AVX-512 a 139,9x tiempo real y 0 MiB de VRAM, es adecuado para servidores sin acelerador o equipos embebidos que necesiten diarización local sin dependencias Python.
- Integración en pipelines de transcripción en producción: la salida en RTTM, SRT o JSON facilita la integración con sistemas existentes de subtitulado o indexación de audio.

## Benchmarks y rendimiento

Los benchmarks verificados por el autor en un equipo SER7 con el fichero Nemotron-3-Diarization.q8_0.gguf (102,1 MiB) son los siguientes:

| Modo / Backend | Velocidad en tiempo real | DER en AMI | Confusion de hablante | VRAM |
|---|---|---|---|---|
| Offline (Radeon 780M Vulkan0) | 360,7x RT | 9,03% | 0,03% | ~105 MiB |
| Offline (CPU pura AVX-512) | 139,9x RT | 9,03% | 0,03% | 0 MiB |
| Streaming AOSC (Vulkan0) | 28,0x RT | 10,73% | 0,00% | ~105 MiB |

No se han publicado en la información disponible resultados de benchmarks estándar de texto (MMLU, HumanEval, GSM8K, etc.), ya que el modelo es de diarización de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: ~105 MiB en GPU con el fichero q8_0 (102,1 MiB); 0 MiB en modo CPU pura.
- GPU recomendadas: el autor ha verificado el funcionamiento en una Radeon 780M integrada vía Vulkan0; no se especifican otras GPU, aunque al ser un modelo de ~100 MB debería caber en cualquier GPU consumer.
- Cabe en GPU consumer: sí, con un consumo de VRAM de aproximadamente 105 MiB, muy por debajo de cualquier GPU consumer actual.
- Opciones de despliegue: llama-voice.cpp v0.7.0+ (CLI y servidor HTTP), con soporte de descarga directa del GGUF mediante llama-voice-cli --download nemotron-diarizer. No se mencionan vLLM, llama.cpp estándar, Ollama ni TGI.
- Latencia y throughput estimados: 360,7x tiempo real en offline con Vulkan0, 139,9x tiempo real en offline con CPU AVX-512 y 28,0x tiempo real en streaming AOSC con Vulkan0.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de diarización (como pyannote, NeMo Sortformer original u otros) que permitan una comparativa cuantitativa fiable. Los únicos datos comparativos disponibles son los del propio modelo base nvidia/Nemotron-3-Diarization, del que esta versión es una conversión GGUF, por lo que no constituye una alternativa independiente.

## Limitaciones y advertencias

- El modelo está diseñado exclusivamente para diarización de hablantes; no genera texto ni realiza otras tareas de IA.
- El límite de hablantes rastreados es de 8; no se especifica el comportamiento con más hablantes.
- Los idiomas soportados no están disponibles en la información proporcionada.
- El DER en AMI es del 9,03% en offline y del 10,73% en streaming AOSC, lo que implica una tasa de error no despreciable en escenarios reales.
- La licencia OpenMDW-1.1 (NVIDIA Open Model License) impone condiciones específicas para uso comercial que deben revisarse antes de producción.
- La información sobre sesgos conocidos y riesgo de alucinación no está disponible en la documentación proporcionada.
- La dependencia del motor llama-voice.cpp v0.7.0+ limita el despliegue a ese runtime concreto; no se mencionan otras opciones de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Colección completa: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
