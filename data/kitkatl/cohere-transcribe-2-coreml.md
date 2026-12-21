# KitKatL/cohere-transcribe-2-coreml

## Resumen

KitKatL/cohere-transcribe-2-coreml es una conversión a Core ML del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs. El autor, KitKatL, ha exportado los pesos a formato Core ML para su uso en la aplicación LiveTranscriber en iOS 18 y macOS 15 o versiones posteriores. El problema que resuelve es permitir la inferencia local de transcripción de voz en dispositivos Apple sin necesidad de conexión a servidores externos ni de infraestructura de GPU dedicada.

La conversión divide la arquitectura en dos modelos Core ML compilados: un encoder que recibe características log-mel y produce claves y valores de atención cruzada, logits CTC y logits de límites de palabra; y un decoder autorregresivo de un solo paso con caché de autoatención en estado Core ML (MLState). Los pesos utilizan cuantización paletizada de 4 bits y no se ha realizado ningún reentrenamiento respecto al modelo original. El repositorio ocupa 1,2 GB y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra la viabilidad de ejecutar modelos de transcripción de voz de calidad en el ecosistema Apple con cuantización agresiva, lo que facilita aplicaciones de accesibilidad, notas de voz y transcripción en tiempo real en dispositivos de consumo sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atención cruzada y CTC (conversión Core ML del modelo Cohere Transcribe 2.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Paletizada de 4 bits (4-bit palettized quantization) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML compilado (.mlmodelc) con model.json y tokenizer.json |

## Arquitectura y entrenamiento

El modelo original Cohere Transcribe 2.0 emplea una arquitectura encoder-decoder con mecanismos de atención cruzada, complementada con salidas CTC y logits de límites de palabra para el alineamiento temporal. La conversión a Core ML separa el encoder y el decoder en dos modelos compilados independientes: el encoder procesa características log-mel y genera claves y valores de atención cruzada junto con los logits CTC y de límites de palabra; el decoder ejecuta un paso autorregresivo manteniendo su caché de autoatención en el estado de Core ML (MLState).

No se realizó reentrenamiento alguno durante la conversión. Los únicos cambios respecto al modelo original son la cuantización paletizada de 4 bits de los pesos y la exportación a formato Core ML. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. Los tokenizadores originales se mantienen sin cambios en tokenizer.json y alignment_tokenizer/tokenizer.json.

## Capacidades

- Reconocimiento automático del habla (ASR) con salida de transcripción de texto.
- Generación de logits CTC y logits de límites de palabra para alineamiento temporal.
- Decodificación autorregresiva con caché de autoatención gestionada mediante MLState.
- Soporte de prompts de idioma incluidos en model.json.
- Ejecución local en dispositivos Apple con iOS 18 y macOS 15 o posteriores.
- Inferencia sin conexión a red ni dependencia de servidores externos.
- No se dispone de información sobre soporte de tool calling, agentes, visión u otras capacidades multimodales.

## Casos de uso

- Transcripción de voz en tiempo real en aplicaciones iOS: el modelo puede integrarse en apps nativas para convertir audio en texto localmente, aprovechando la ejecución en el Neural Engine de los dispositivos Apple y eliminando la latencia de red y los costes de servidor.
- Notas de voz y dictado en macOS: los usuarios pueden dictar texto en aplicaciones de escritorio sin enviar audio a la nube, lo que mejora la privacidad y permite su uso en entornos sin conectividad.
- Accesibilidad para personas con discapacidad auditiva: la transcripción local en el dispositivo permite generar subtítulos en tiempo real durante conversaciones presenciales o reproducción de audio, con la ventaja de no requerir conexión.
- Aplicaciones de reuniones y conferencias: integración en apps de grabación de reuniones para generar actas y resúmenes transcritos localmente, reduciendo la exposición de datos confidenciales a servicios externos.
- Subtitulado de contenido audiovisual en dispositivos Apple: el modelo puede procesar pistas de audio de vídeos para generar subtítulos automáticos con marcas de tiempo gracias a los logits de límites de palabra.
- Asistentes de voz offline: integración en flujos de comandos por voz en aplicaciones de productividad o domótica que funcionan sin conexión, donde la latencia y la privacidad son críticas.
- Investigación en ASR en dispositivos: el modelo sirve como referencia para estudiar el impacto de la cuantización de 4 bits en la precisión de transcripción en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que el modelo está diseñado para ejecutarse en el Neural Engine y la memoria unificada de dispositivos Apple; el repositorio ocupa 1,2 GB en disco.
- GPU recomendadas: no aplica; el modelo está orientado a chips Apple Silicon (serie M) y chips A de iPhone/iPad con Neural Engine.
- Compatibilidad con GPU de consumo: no está diseñado para GPUs NVIDIA o AMD; la ejecución se realiza mediante Core ML en hardware Apple.
- Opciones de despliegue: Core ML en iOS 18 y macOS 15 o posteriores; integración en aplicaciones mediante el framework Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| KitKatL/cohere-transcribe-2-coreml | no disponible | no disponible | Core ML (.mlmodelc) | Apache 2.0 | Apple (iOS 18, macOS 15) |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | no disponible | Apache 2.0 | Multiplataforma (modelo original) |
| Whisper (OpenAI) | 39M-1.55B según variante | 30 s de audio | PyTorch, GGUF, Core ML (conversiones de terceros) | MIT | Multiplataforma |
| Parakeet (NVIDIA) | no disponible | no disponible | NeMo, ONNX | no disponible | GPU NVIDIA |

La comparativa se limita a los datos disponibles; no se dispone de información detallada sobre parámetros ni contexto del modelo base Cohere Transcribe 2.0 en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre los idiomas soportados; la model card menciona prompts de idioma en model.json, pero no especifica cuáles.
- La cuantización paletizada de 4 bits puede degradar la precisión de transcripción respecto al modelo original en fp16 o fp32; no se han publicado métricas comparativas.
- El modelo está restringido a plataformas Apple (iOS 18 y macOS 15 o posteriores); no es portable a otros sistemas sin reconversión.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento en audio con ruido o acentos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Cohere Labs y se recomienda revisar los términos del modelo original.
- El repositorio tiene solo 20 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- No se dispone de información sobre el rendimiento en tiempo real ni sobre requisitos mínimos de hardware específicos dentro del ecosistema Apple.

## Enlaces

- Hugging Face: https://huggingface.co/KitKatL/cohere-transcribe-2-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicación LiveTranscriber: https://apps.apple.com/app/id6785515364
- Cohere Labs: https://huggingface.co/CohereLabs
