# ArifiLabs/Nemotron-3-Diarization-GGUF

## Resumen

Nemotron-3-Diarization-GGUF es una cuantización en formato GGUF del modelo nvidia/Nemotron-3-Diarization, un sistema de diarización de hablantes (speaker diarization) desarrollado originalmente por NVIDIA y convertido por ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp. El modelo resuelve el problema de identificar "quién habla y cuándo" en grabaciones con múltiples participantes, incluso con hasta 8 voces solapándose simultáneamente y con una resolución temporal de 10 ms.

El original emplea la técnica AOSC (Arrival-Order Speaker Cache), orientada a streaming, lo que permite procesar audio de forma continua sin necesidad de disponer de la grabación completa. La versión GGUF cuenta con 99.260.363 parámetros en pesos completos y se distribuye como un único archivo Q8_0 de 102,1 MiB, lo que la hace viable en CPU sin GPU.

Su relevancia actual radica en que ofrece diarización en tiempo real a velocidades de 360,7x tiempo real en Vulkan y 139,9x en CPU, con un AMI DER del 9,03%, todo en un binario ligero y sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de diarización basado en AOSC, streaming; detalles de la red no especificados) |
| Parametros totales | 99.260.363 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (resolución temporal de 10 ms por segmento de audio) |
| Tipos de cuantizacion | Q8_0 (único archivo publicado); el autor anuncia migración futura a F16/F32 con el motor Sada |
| Idiomas soportados | No disponible (idioma-independiente al ser diarización de voz) |
| Licencia | OpenMDW-1.1 (pesos); runtime y scripts de conversión MITNC-1.0 |
| Formato de pesos | GGUF (102,1 MiB, Q8_0) |

## Arquitectura y entrenamiento

El modelo original de NVIDIA se basa en una arquitectura de diarización en streaming que utiliza Arrival-Order Speaker Cache (AOSC), capaz de manejar hasta 8 hablantes solapados con resolución de 10 ms. La versión publicada por ArifiLabs es una conversión directa a GGUF (relación quantized respecto al modelo base nvidia/Nemotron-3-Diarization), sin reentrenamiento ni ajuste fino adicional según la información disponible.

No se especifican en la model card los datos de entrenamiento (número de tokens de audio, composición del dataset, uso de RLHF/DPO), ni innovaciones técnicas adicionales más allá del propio mecanismo AOSC y la optimización en C++20/ggml que permite la inferencia nativa en Vulkan y CPU. El repositorio incluye checksums SHA-256 para verificar la integridad del archivo.

## Capacidades

- Diarización de hablantes en streaming, con hasta 8 hablantes solapados simultáneamente.
- Resolución temporal de 10 ms por segmento.
- Integración con transcripción automática (STT) en el mismo pipeline mediante llama-voice-cli.
- Ejecución nativa en C++20 sobre ggml, con backend Vulkan y CPU.
- Funcionamiento sin Python (quickstart en dos comandos).
- Compatibilidad con modelos auxiliares de enrollment (WeSpeaker-ResNet34-LM-GGUF) para sustituir etiquetas SPEAKER_0 por nombres reales.
- Uso en modo batch y en streaming mediante WebSocket (según la descripción del autor).

## Casos de uso

- Actas de reuniones: el modelo segmenta automáticamente a los participantes con hasta 8 voces solapadas, y se combina con un modelo STT para producir transcripciones etiquetadas por hablante.
- Podcasts y entrevistas: diarización de conversaciones largas en tiempo real, aprovechando el rendimiento superior a 360x RT en Vulkan para procesar audio de horas en segundos.
- Atención al cliente con grabaciones: identificación de agente y cliente en llamadas grabadas, con marca temporal a 10 ms para auditoría y análisis de calidad.
- Sistemas de transcripción en vivo: integración vía WebSocket para subtitulado o actas en directo con separación de voces, gracias a su naturaleza de streaming.
- Análisis forense y compliance: segmentación de grabaciones largas con múltiples intervinientes para localizar quién dijo qué en cada momento.
- Asistentes de voz locales: ejecución en CPU sin GPU (0 MiB de VRAM con `--aux-cpu`) para dispositivos embebidos o entornos sin aceleración gráfica.
- Investigación en procesamiento de audio: base ligera para experimentos de diarización o como componente previo a pipelines de ASR.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AMI DER | 9,03 % |
| Rendimiento GPU (Vulkan) | 275,4x en frío / 360,7x en caliente |
| Rendimiento CPU | 109,9x en frío / 139,9x en caliente (según la model card, 139,9x RT) |
| VRAM en modo `--aux-cpu` | 0 MiB |
| Tamano del archivo Q8_0 | 102,1 MiB |

Verificado sobre llama-voice.cpp v0.7.3. El repositorio enlaza a un comparador en vivo con 25 modelos adicionales (arifilabs.com/llama-voice-cpp/benchmarks.html), aunque los resultados de esos otros modelos no están recogidos en la model card.

## Requisitos de hardware

- VRAM: 0 MiB con `--aux-cpu` (ejecución íntegra en CPU); con Vulkan, el modelo Q8_0 de 102,1 MiB cabe en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con soporte Vulkan; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, dado el tamaño de 102,1 MiB.
- Despliegue: llama-voice.cpp v0.7.3 (runtime nativo C++20), con backends Vulkan y CPU.
- Latencia y throughput: 360,7x tiempo real en caliente con Vulkan y 139,9x en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Nemotron-3-Diarization-GGUF | 99,26 M | 10 ms, 8 hablantes solapados | AMI DER 9,03 %; 360,7x RT Vulkan | OpenMDW-1.1 | GGUF, llama-voice.cpp |
| nvidia/Nemotron-3-Diarization | No disponible | Igual (modelo base) | No disponible | OpenMDW-1.1 | Pesos originales en HF |
| Otros modelos de diarización | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de otras alternativas comparables con datos de benchmarks y licencia verificables.

## Limitaciones y advertencias

- El autor ha publicado un aviso de deprecación: las cuantizaciones Q8_0 y Q5_0 serán deprecadas cuando se lance el nuevo motor Sada (Vulkan, clean-room), que pasará estos modelos a pesos F16 y F32 sin pérdida. El repositorio permanecerá como archivo histórico.
- La cuantización Q8_0 introduce una pérdida de precisión respecto al modelo original, aunque el autor la considera adecuada para el tamaño del modelo.
- La model card no especifica sesgos conocidos ni datos sobre alucinación en diarización; en un modelo de segmentación, el riesgo se traduce en errores de atribución de hablante.
- No se informa de rendimiento por idioma ni de cobertura lingüística; el modelo es presumiblemente agnóstico al idioma al operar sobre características acústicas, pero no está documentado.
- La licencia OpenMDW-1.1 debe verificarse para usos comerciales concretos; los scripts de conversión y el runtime de ArifiLabs tienen licencia MITNC-1.0, distinta de la de los pesos.
- Aunque el modelo gestiona hasta 8 hablantes solapados, el comportamiento fuera de ese rango no está documentado.
- El repositorio depende de un runtime concreto (llama-voice.cpp v0.7.3) para su uso recomendado; no es directamente compatible con vLLM, TGI u Ollama según la información disponible.

## Enlaces

- Hugging Face (quantizacion): https://huggingface.co/ArifiLabs/Nemotron-3-Diarization-GGUF
- Modelo base original: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostración: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de GGUFs de voz: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Hub del producto: https://arifilabs.com/llama-voice-cpp/
