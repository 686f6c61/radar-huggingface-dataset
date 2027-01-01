# ai-forever/russian-omni-duplex

## Resumen

OMNIVIA (Omni-Modal Neural Interactive Voice & Intelligence Assistant) es el primer sistema omnicanal full-duplex de código abierto para ruso, desarrollado por ai-forever. Resuelve el problema de construir asistentes de voz conversacionales con escucha y habla simultáneas, interrupciones naturales y comprensión visual en tiempo real.

El sistema emplea una arquitectura en tándem con dos componentes diferenciados: un Talker que procesa audio en tramas de 80 ms y sintetiza voz clonada a partir de una grabación de referencia, y un Thinker (LLM intercambiable) que consume transcripciones de GigaAM v4, invoca herramientas y emite respuestas hacia el Talker. Los pesos del Talker se distribuyen en dos checkpoints (BF16 de 8,35 GB e INT8 de 5,68 GB), y el repositorio completo ocupa 14,5 GB.

Es relevante porque separa la capa de habla de la capa de razonamiento, permitiendo sustituir el backbone LLM sin reentrenar el modelo de voz, e incorpora clonación de voz, soporte de tool calling y un clasificador de visión que decide cuándo adjuntar imágenes.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tándem: Talker (speech, transformer con cabeza de control de turno y cabeza de síntesis) + Thinker (LLM externo intercambiable) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (8,35 GB) e INT8 (5,68 GB); en INT8 solo se cuantizan las proyecciones de las capas compartidas del Talker, las dos cabezas de salida y el códec de audio permanecen en BF16 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Otros: licencia personalizada `russian-omni-duplex` (consulta el fichero LICENSE) |
| Formato de pesos | `.ckpt` (PyTorch, librería NeMo), `.pt`, exportación ONNX, safetensors según tags del repositorio |

## Arquitectura y entrenamiento

OMNIVIA sigue una arquitectura en tándem con dos módulos desacoplados. El Talker procesa audio en tramas de 80 ms y dispone de dos cabezas de salida: una controla el inicio y la parada de la intervención del asistente (gestión de turnos), y otra sintetiza voz imitando el timbre de una grabación de referencia. El Thinker consume transcripciones generadas por el ASR GigaAM v4, puede invocar herramientas y emite su respuesta en streaming hacia el Talker. Con un Thinker con capacidad de visión, un clasificador decide si adjuntar una imagen o fotograma a la consulta del usuario.

El desacoplamiento entre Talker y Thinker es la innovación técnica principal: permite sustituir el backbone LLM (Qwen local vía vLLM, GigaChat u OpenRouter) sin necesidad de reentrenar el modelo de voz. El repositorio incluye un códec de audio y un codificador de hablante compartidos por ambos checkpoints. No se han detallado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Sí se indica que el modelo dispone de soporte para system prompts para controlar el estilo de habla y el comportamiento conversacional.

## Capacidades

- **Diálogo full-duplex:** escucha y habla simultáneamente con interrupciones naturales.
- **Gestión de turnos:** una cabeza dedicada decide cuándo el asistente empieza y termina de hablar.
- **Clonación de voz:** personalización del timbre mediante grabaciones de referencia.
- **Comprensión visual en tiempo real:** análisis de vídeo, con clasificador que decide cuándo incluir la imagen en la pregunta.
- **Tool calling:** soporte para herramientas personalizadas.
- **Transcripción ASR:** integración con GigaAM v4 como componente de reconocimiento de voz.
- **System prompts:** control del estilo de habla y del comportamiento conversacional.
- **Intercambiabilidad del LLM:** compatibilidad con thinkerts locales (Qwen vía vLLM), GigaChat u OpenRouter.
- **Idioma:** ruso (único idioma soportado).

## Casos de uso

- **Asistente de voz en atención al cliente:** el Talker mantiene conversación full-duplex con interrupciones naturales, de forma que el usuario puede interrumpir al bot en mitad de una respuesta; el Thinker ejecuta tool calls para consultar el estado de un pedido y responde en streaming al Talker.
- **Centralita telefónica con clonación de voz:** el modelo puede reproducir el timbre de un agente humano grabado, permitiendo personalizar la identidad vocal del asistente por marca o por cliente sin reentrenar el modelo.
- **Asistente con comprensión visual en videollamada:** el clasificador decide cuándo adjuntar un fotograma relevante (por ejemplo, un documento o un producto mostrado por el usuario) a la consulta enviada al Thinker con visión.
- **Copiloto de herramientas en produccion:** el soporte de tool calling permite al Thinker consultar APIs internas (calendario, ticketing, bases de datos) mientras el Talker mantiene el turno de voz en tiempo real.
- **Sistema de dictado y transcripción interactiva:** el pipeline integra GigaAM v4 y puede transcribir mientras el asistente confirma o reformula, útil para actas de reuniones con corrección en directo.
- **Integración con LLM remoto en despliegues con GPU local:** el Talker se ejecuta en GPU local y el Thinker puede residir en un servicio hospedado (GigaChat, OpenRouter), facilitando arquitecturas híbridas donde la voz no sale del entorno local.
- **Investigación en interacción voz-portavoz ruso:** el modelo sirve como referencia abierta en ruso para estudiar diálogo full-duplex, dado que hasta ahora las alternativas solían ser propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** aproximadamente 8,35 GB para el checkpoint BF16 del Talker y 5,68 GB para INT8, según el tamaño en disco indicado en la model card. A esto hay que añadir los requisitos del Thinker si se ejecuta en local (el checkpoint Qwen con vLLM ocupa VRAM adicional separada).
- **Sistema operativo y GPU:** Linux x86-64 y GPU NVIDIA con driver compatible con CUDA 13.
- **GPU recomendadas:** no especificadas en la información disponible. Por tamaño de los checkpoints, el Talker INT8 (5,68 GB) cabría en una GPU consumer moderna con 8-16 GB de VRAM; el BF16 (8,35 GB) requiere al menos 10-12 GB de VRAM si se ejecuta con holgura. No se indica compatibilidad con modelos concretos (A100, H100, RTX 4090).
- **Despliegue:** el Talker corre localmente con NeMo/PyTorch; el Thinker local se ejecuta con vLLM. Se distribuyen exportaciones ONNX y un demo en navegador accesible desde los repositorios.
- **Latencia y throughput:** no disponibles. El tamaño de trama del Talker es de 80 ms, lo que marca la granularidad temporal de la interacción.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada para un asistente full-duplex abierto en ruso. Se indica a continuación como referencia el componente ASR integrado:

| Modelo | Rol | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| OMNIVIA (ai-forever/russian-omni-duplex) | Asistente voz full-duplex omnicanal | Ruso | Personalizada russian-omni-duplex | Hugging Face |
| GigaAM v4 (ai-sage/GigaAM-v4) | ASR (componente de OMNIVIA) | Ruso | No disponible | Hugging Face |
| Thinkerts compatibles (Qwen local, GigaChat, OpenRouter) | LLM backbone del Thinker | Multilingüe | Según el LLM elegido | vLLM / API |

## Limitaciones y advertencias

- **Idioma único:** solo soporta ruso según los metadatos y la model card; cualquier uso en otros idiomas no está respaldado.
- **Licencia restrictiva o personalizada:** la licencia es `russian-omni-duplex`, no estándar; es imprescindible revisar el fichero LICENSE antes de usar en producción o de forma comercial.
- **Dependencia de GPU NVIDIA y Linux x86-64:** no hay indicación de soporte para Apple Silicon, ROCm ni Windows.
- **Requisito de CUDA 13:** limita el despliegue a drivers recientes.
- **Alucinación:** el Thinker es un LLM externo; el riesgo de alucinación depende del backbone seleccionado y de la calidad de la transcripción de GigaAM v4. La conversión voz→texto→voz puede amplificar errores en cadenas de tool calling.
- **Privacidad en el Thinker:** si se usa el Thinker alojado (OpenRouter, GigaChat), el audio se transcribe en local pero la consulta de texto sale del entorno.
- **Datos de entrenamiento y benchmarks ausentes:** no hay información pública sobre dataset, número de tokens, evaluación comparativa ni métricas de latencia.
- **Madurez:** el modelo se publicó el 24/12/2026 y se actualizó el 29/12/2026, por lo que la documentación y el ecosistema de despliegue pueden estar en evolución.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/russian-omni-duplex
- Repositorio GitHub: https://github.com/ai-forever/russian-omni-duplex
- Informe técnico arXiv: https://arxiv.org/abs/2612.45296
- Demo: https://mlrnd.ru/?technology=omnivia
- Artículo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1126616/
- Checkpoint BF16: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/talker/weights.ckpt
- Checkpoint INT8: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/talker/weights-int8.pt
- Clasificador de visión: https://huggingface.co/ai-forever/russian-omni-duplex/tree/main/vision
- ASR GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4
- Licencia: https://huggingface.co/ai-forever/russian-omni-duplex/blob/main/LICENSE
