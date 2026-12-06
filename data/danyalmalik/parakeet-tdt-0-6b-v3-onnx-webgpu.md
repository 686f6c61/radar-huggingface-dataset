# danyalmalik/Parakeet-TDT-0.6B-v3-ONNX-WebGPU

## Resumen

Parakeet-TDT-0.6B-v3-ONNX-WebGPU es una conversión a formato ONNX del modelo de reconocimiento automático del habla Parakeet TDT 0.6B v3 de NVIDIA, publicada por el desarrollador independiente danyalmalik. El objetivo no es entrenar un modelo nuevo, sino empaquetar el original para que pueda ejecutarse directamente en un navegador web mediante el backend WebGPU de ONNX Runtime Web, dentro del proyecto Quick Inference del mismo autor. Esto permite transcripción de audio a texto sin servidor, sin instalación y con aceleración por GPU en el cliente.

El modelo subyacente emplea una arquitectura FastConformer como codificador y un decodificador de tipo token-and-duration transducer (TDT), con aproximadamente 0,6 mil millones de parámetros. Según la model card, cubre 16 kHz de audio de entrada y salida de texto en 25 idiomas europeos. La conversión incluye cuantización sin calibración: capas lineales del codificador en 4 bits, convoluciones en 8 bits y redes de predicción y conjunta en float32.

La relevancia de esta ficha radica en su enfoque de despliegue: demuestra que un ASR de calidad cercana al original (3,2 % WER frente a 3,3 % del modelo en float32 sobre 73 clips de validación de LibriSpeech) puede ejecutarse en el navegador con WebGPU. Es una pieza útil para aplicaciones web de transcripción en tiempo real, aunque con las limitaciones propias de una conversión comunitaria sin calibración y con muy poca tracción (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + token-and-duration transducer (TDT); exportado como tres grafos ONNX (encoder, decoder, joint) |
| Parametros totales | 0,6 mil millones (aproximado, según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada en ventanas; el codificador produce pasos de 80 ms) |
| Tipos de cuantizacion | Lineales del codificador en 4 bits (round-to-nearest, simétrico, bloques de 32, sin calibración); convoluciones en 8 bits; decoder y joint en float32 |
| Idiomas soportados | 25 idiomas europeos (según model card; lista concreta no disponible) |
| Licencia | CC BY 4.0 (heredada de nvidia/parakeet-tdt-0.6b-v3) |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, `joint.onnx`) más tokenizer y configs en JSON |
| Tamano del repo | 0,5 GB |
| Entrada de audio | 16 kHz, log-mel NeMo de 128 bandas, normalizado por banda |
| Salida | 8198 logits (8193 tokens + blank + 5 duraciones de 0 a 4 pasos) |

## Arquitectura y entrenamiento

El modelo original de NVIDIA combina un codificador FastConformer, una variante eficiente de Conformer con atención por bloques, con un decodificador transducer TDT que predice conjuntamente tokens y duraciones. La red de predicción es un LSTM de 2 capas con proyección, y la red conjunta fusiona la salida del codificador (640 dimensiones por paso de 80 ms) con la del decodificador para producir logits de token y de duración. La conversión divide el modelo en tres grafos ONNX independientes que replican el flujo de `ParakeetForTDT` de transformers; en float32 las transcripciones coinciden exactamente con las del original.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) en la información proporcionada. La model card solo documenta el proceso de conversión y cuantización, no el entrenamiento. La innovación técnica destacable es la cuantización sin calibración con bloques de 32 y la separación en tres grafos que permite ejecutar el decodificador paso a paso en el navegador, manteniendo el estado del LSTM como entradas y salidas explícitas.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, con entrada de audio a 16 kHz.
- Decodificación greedy token-and-duration transducer, equivalente a `generate` de transformers.
- Ejecución en navegador mediante ONNX Runtime Web con backend WebGPU, y también en CPU.
- Salida de texto con tokenizer y configuraciones originales de NVIDIA.
- No incluye tool calling, function calling, agentes ni razonamiento multi-paso.
- No incluye modo thinking, visión ni audio de salida.
- Capacidades multilingües limitadas al conjunto de idiomas europeos del modelo base (lista concreta no disponible).

## Casos de uso

- Transcripción en el navegador sin servidor: aplicaciones web que graban audio del micrófono y lo transcriben localmente con WebGPU, evitando enviar datos a un backend y reduciendo costes de infraestructura.
- Subtitulado de vídeo en cliente: procesar pistas de audio de contenido multimedia directamente en la pestaña del usuario, con pasos de 80 ms del codificador que permiten alineación temporal razonable.
- Herramientas de accesibilidad: dictado por voz en formularios web o editores de texto que funcionan offline una vez cargado el modelo (0,5 GB en caché).
- Prototipado rápido de ASR: validar pipelines de transcripción multilingüe en demos y notebooks sin depender de GPUs en servidor.
- Aplicaciones de privacidad sensible: transcripción de reuniones o notas de voz en entornos donde el audio no puede salir del dispositivo del usuario.
- Evaluación comparativa de despliegue: banco de pruebas para medir latencia y throughput de un ASR de 0,6 B en WebGPU frente a CPU, útil para decidir arquitecturas de inferencia en el borde.

## Benchmarks y rendimiento

| Modelo | Conjunto | WER | Entorno |
|---|---|---|---|
| Original (transformers, float32) | 73 clips de validación de LibriSpeech, greedy, normalizador inglés de Whisper | 3,3 % | CPU |
| Esta conversión ONNX cuantizada | Mismo conjunto y configuración | 3,2 % | ONNX Runtime CPU y Chrome con WebGPU |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de LLM, ya que el modelo es de ASR y no de generación de texto general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 0,5 GB, por lo que la huella en memoria es del orden de cientos de MB con la cuantización aplicada.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (por ejemplo, integradas recientes y dedicadas); en servidor, GPUs con soporte de ONNX Runtime como A100 o H100, aunque el diseño apunta a cliente.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs de consumo modernas y en muchas integradas, dado el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y CPU), ONNX Runtime nativo; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles; la model card solo confirma que los resultados en Chrome con WebGPU coinciden con CPU en el conjunto de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Parakeet-TDT-0.6B-v3-ONNX-WebGPU | ~0,6 B | 16 kHz, pasos de 80 ms | 25 europeos | CC BY 4.0 | ONNX Runtime Web (WebGPU/CPU) |
| nvidia/parakeet-tdt-0.6b-v3 (original) | ~0,6 B | 16 kHz | 25 europeos | CC BY 4.0 | NeMo, transformers, GPU servidor |
| Whisper large-v3 (referencia de la propia card para normalización) | ~1,55 B | 16 kHz, ventanas de 30 s | ~99 | MIT | múltiples (transformers, whisper.cpp, etc.) |
| Whisper small | ~0,24 B | 16 kHz, ventanas de 30 s | ~99 | MIT | múltiples, incluido navegador vía ONNX/WebGPU en proyectos comunitarios |

Los datos de parámetros y licencias de Whisper son de conocimiento general; la información proporcionada no incluye comparativas de WER entre estos modelos, por lo que no se aportan cifras comparativas adicionales.

## Limitaciones y advertencias

- Conversión comunitaria sin calibración: la cuantización 4/8 bits puede degradar la precisión en dominios distintos de LibriSpeech; el WER reportado se basa en solo 73 clips en inglés.
- Salidas no idénticas al original: la propia model card advierte que los resultados son cercanos pero no iguales.
- Cobertura lingüística limitada a 25 idiomas europeos; no apto para otros idiomas sin validación.
- Sin datos de sesgos, alucinación o robustez acústica en la información disponible; el riesgo de transcripciones erróneas en audio ruidoso o con acentos no evaluados es real.
- Licencia CC BY 4.0: permite uso comercial con atribución a NVIDIA y al autor de la conversión; hay que conservar el aviso de licencia y citar la modificación.
- Madurez baja: 0 descargas y 0 likes en el momento de la consulta; sin garantías de mantenimiento ni soporte.
- Dependencia de WebGPU: la disponibilidad del backend varía según navegador y sistema operativo; conviene prever fallback a CPU.
- No es un modelo de lenguaje: no genera texto libre, no razona ni soporta tool calling; su uso está acotado a ASR.

## Enlaces

- Hugging Face: https://huggingface.co/danyalmalik/Parakeet-TDT-0.6B-v3-ONNX-WebGPU
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime de exportación (qi-runtime): https://github.com/mdanyalmalik/qi-runtime
- Proyecto Quick Inference: https://github.com/mdanyalmalik/quick-inf
