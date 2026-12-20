# ArifiLabs/Whisper-Large-v3-Turbo-GGUF

## Resumen

Whisper-Large-v3-Turbo-GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático del habla openai/whisper-large-v3-turbo, publicada por ArifiLabs. Se trata de la variante "turbo" de Whisper Large v3, en la que OpenAI podó el decodificador a 4 capas, reduciendo los parámetros a aproximadamente 809 millones manteniendo cobertura multilingüe de 99 idiomas.

El artefacto concreto que distribuye ArifiLabs es un único fichero GGUF nativo en cuantización Q5_0 de 581,8 MiB, pensado para integrarse en el runtime C++20 llama-voice.cpp mediante la opción `--lazy-whisper-stt`. La propuesta de valor es doble: por un lado, ofrece una alternativa ligera y sin dependencias de Python para transcripción multilingüe; por otro, permite cargar el modelo bajo demanda (0 MiB de VRAM en reposo) para usarlo como respaldo de 99 idiomas cuando el STT principal no cubre el idioma solicitado.

Es relevante ahora porque reduce el coste de despliegue de un ASR multilingüe de calidad a un fichero de menos de 600 MB ejecutable en CPU o GPU modesta, con licencia MIT heredada del modelo base y un runtime abierto para integración en servidores locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), decodificador podado a 4 capas en la variante turbo |
| Parametros totales | 808.903.808 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Q5_0 (único fichero publicado, 581,8 MiB) |
| Idiomas soportados | 99 idiomas (según la model card del autor, heredado de Whisper Large v3 Turbo) |
| Licencia | MIT (pesos upstream); runtime y conversores bajo MITNC-1.0 |
| Formato de pesos | GGUF (nativo para llama-voice.cpp) |

## Arquitectura y entrenamiento

El modelo base es openai/whisper-large-v3-turbo, un sistema de reconocimiento automático del habla de tipo encoder-decoder basado en transformer. La variante turbo reduce el decodificador de 32 a 4 capas respecto a Whisper Large v3, lo que rebaja el total de parámetros a unos 809 millones y acelera la inferencia a costa de una pequeña pérdida de precisión en tareas de transcripción y traducción. El codificador mantiene la capacidad de procesar ventanas de audio de 30 segundos y el modelo conserva la cobertura multilingüe de 99 idiomas del original.

ArifiLabs no ha reentrenado el modelo: ha realizado una conversión a GGUF y una cuantización Q5_0 del checkpoint original. No se dispone de información sobre el dataset de entrenamiento, el número de tokens de audio vistos ni sobre si hubo ajuste fino con RLHF o DPO, ya que esos detalles pertenecen al modelo upstream y no se detallan en la información proporcionada. La innovación destacable de este repositorio es de ingeniería de despliegue: el GGUF está preparado para cargarse de forma perezosa (`--lazy-whisper-stt`) en llama-voice-server, de modo que no ocupa VRAM hasta que llega una petición en un idioma no cubierto por el STT principal.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 99 idiomas.
- Transcripción de audio en ventanas de 30 segundos, con la precisión característica de Whisper Large v3 Turbo.
- Traducción de audio a inglés (capacidad heredada de Whisper, aunque la model card no la detalla explícitamente).
- Carga perezosa bajo demanda en llama-voice-server: 0 MiB de VRAM en reposo y auto-carga solo cuando se solicita un idioma fuera de los 14 cubiertos por Cohere Transcribe 2.0 Nano.
- Ejecución sin Python mediante llama-voice-cli y llama-voice-server (runtime C++20/ggml).
- Integración como fallback de 99 idiomas junto a un STT primario de menor latencia.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento, por tratarse de un modelo exclusivamente ASR.

## Casos de uso

- Transcripción multilingüe en servidores locales: desplegar llama-voice-server con este GGUF como STT principal cuando se necesita cubrir 99 idiomas sin depender de servicios en la nube, aprovechando que el fichero pesa menos de 600 MB y corre en CPU o GPU modesta.
- Respaldo de idiomas en pipelines de voz: usar Cohere Transcribe 2.0 Nano para los 14 idiomas principales (hasta 10 veces menor latencia en comandos cortos) y este Whisper como fallback automático cuando llega audio en un idioma no cubierto, gracias a `--lazy-whisper-stt`.
- Subtitulado y transcripción de reuniones: procesar grabaciones de audio en varios idiomas con un único modelo de 809 M de parámetros, sin necesidad de instalar PyTorch ni dependencias Python en el servidor.
- Atención al cliente por voz en entornos air-gapped: integrar el runtime C++20 en un servidor sin acceso a Internet para transcribir llamadas en idiomas minoritarios, manteniendo los datos de audio dentro de la infraestructura propia.
- Archivado y búsqueda de audio histórico: transcribir grandes volúmenes de grabaciones en distintos idiomas con un modelo pequeño y de licencia MIT, habilitando indexación textual posterior.
- Prototipado de asistentes de voz: usar llama-voice-cli para descargar y probar el modelo en dos comandos, evaluando la calidad de transcripción antes de comprometerse con un despliegue mayor.
- Cumplimiento y auditoría de contenido: transcribir audio sospechoso en idiomas poco comunes para revisión humana, aprovechando la cobertura de 99 idiomas y la posibilidad de ejecución local sin envío de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q5_0 ocupa 581,8 MiB en disco; con la carga perezosa de llama-voice-server el consumo en reposo es de 0 MiB de VRAM y se carga solo bajo demanda. El consumo en carga activa no se detalla en la información proporcionada, pero por tamaño del modelo (809 M de parámetros en Q5_0) es previsible que quepa holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre debería ser suficiente; el runtime también soporta ejecución en CPU vía ggml.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o GPU integrada con suficiente memoria libre, aunque no se dan cifras oficiales.
- Opciones de despliegue: llama-voice.cpp (llama-voice-cli y llama-voice-server), con la opción `--lazy-whisper-stt` para carga perezosa. No se mencionan vLLM, llama.cpp estándar, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que Cohere Transcribe 2.0 Nano ofrece hasta 10 veces menor latencia en comandos cortos, lo que sitúa a este Whisper como opción de respaldo más lenta pero con mayor cobertura de idiomas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Whisper-Large-v3-Turbo-GGUF (este) | 808,9 M | Ventana de 30 s (Whisper) | 99 | MIT (pesos) / MITNC-1.0 (runtime) | GGUF Q5_0 | Carga perezosa, 581,8 MiB |
| openai/whisper-large-v3-turbo | 809 M | Ventana de 30 s | 99 | MIT | Safetensors (PyTorch) | Modelo upstream, requiere Python/PyTorch |
| Cohere Transcribe 2.0 Nano GGUF | No disponible | No disponible | 14 | No disponible | GGUF Q5_0 | Hasta 10x menor latencia en comandos cortos, según la model card |
| Whisper Large v3 (sin turbo) | No disponible en la información | Ventana de 30 s | 99 | MIT | Safetensors / GGUF | Decodificador de 32 capas, mayor precisión y mayor coste |

## Limitaciones y advertencias

- La cuantización Q5_0 introduce una pérdida de precisión respecto al checkpoint original en safetensors; no se han publicado métricas de degradación (WER) en la información disponible.
- La variante turbo reduce el decodificador a 4 capas, lo que ya supone una pérdida de precisión frente a Whisper Large v3 completo, especialmente en traducción y audio difícil.
- El modelo está pensado como fallback de idiomas, no como STT principal: la propia model card reconoce mayor latencia que Cohere Transcribe 2.0 Nano en comandos cortos.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios largos o idiomas poco representados; no se documentan mitigaciones específicas en este repositorio.
- La licencia de los pesos es MIT, pero el runtime, los conversores y la documentación de ArifiLabs se distribuyen bajo MITNC-1.0 (MIT + cláusula anti-Claude). Equipos con escáneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmación por escrito.
- No se proporcionan datos sobre sesgos por idioma, acento o género en la información disponible.
- El repositorio tiene muy poca tracción (432 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado ni de comunidad que reporte problemas.
- La longitud de contexto no está documentada explícitamente; se asume la ventana de 30 segundos propia de Whisper, sin confirmación en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Whisper-Large-v3-Turbo-GGUF
- Modelo base upstream: https://huggingface.co/openai/whisper-large-v3-turbo
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Implementación Whisper STT en el runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/src/models/whisper_stt.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Colección Local Voice AI (GGUF): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
