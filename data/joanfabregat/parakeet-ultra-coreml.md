# joanfabregat/parakeet-ultra-coreml

## Resumen

`joanfabregat/parakeet-ultra-coreml` es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) Parakeet Ultra de Moondream, a su vez entrenado a partir de `nvidia/parakeet-tdt-0.6b-v3`. No es un modelo nuevo: el autor ha empaquetado los pesos en formato `.mlmodelc` compilado para ejecutarse de forma nativa en el ecosistema de Apple (Core ML), con el objetivo concreto de alimentar SpillQuill, una aplicación de dictado desarrollada por el mismo autor.

La relevancia de esta ficha es acotada pero clara: se trata de un artefacto de despliegue para macOS/iOS, no de un modelo de propósito general. El encoder se ha cuantizado a 8 bits y el decoder y el joint mantienen 16 bits, lo que reduce el repositorio a unos 0,7 GB y permite inferencia local en hardware Apple sin depender de servicios en la nube. La arquitectura subyacente es la de Parakeet TDT (Transducer con Token-and-Duration Transducer) de NVIDIA, orientada a transcripción de audio a texto en tiempo real.

Al no haberse publicado idiomas soportados, benchmarks ni detalles de entrenamiento en la información disponible, la ficha refleja únicamente lo verificable en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) de NVIDIA, convertida a Core ML |
| Parametros totales | no disponible (el modelo base se denomina `parakeet-tdt-0.6b-v3`, lo que sugiere ~0,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa fragmentos de audio de 15 o 30 segundos) |
| Tipos de cuantizacion | Encoder en 8 bits; decoder y joint en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo base es Parakeet Ultra de Moondream, entrenado a partir de `nvidia/parakeet-tdt-0.6b-v3`. La familia Parakeet TDT emplea una arquitectura transducer (encoder acústico + decoder predictivo + red conjunta) con predicción conjunta de token y duración, lo que permite emitir varios tokens por paso y reduce la latencia frente a transducers clásicos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO.

La conversión realizada por `joanfabregat` no implica reentrenamiento: los pesos se han transformado a Core ML compilado mediante la herramienta möbius de FluidInference. Los cambios documentados son tres: compilación a `.mlmodelc`, cuantización del encoder a 8 bits (decoder y joint a 16 bits) y exposición de dos variantes de entrada, `s15` y `s30`, para fragmentos de 15 y 30 segundos que comparten una única copia de los pesos. El pipeline incluye preprocesadores separados (`Preprocessor_15.mlmodelc`, `Preprocessor_30.mlmodelc`) que convierten audio mono a 16 kHz en la entrada del encoder, más un vocabulario en `parakeet_v3_vocab.json`.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio mono a 16 kHz.
- Procesamiento de fragmentos de audio de 15 o 30 segundos mediante dos variantes de preprocesador.
- Inferencia local en el ecosistema Apple a través de Core ML (`.mlmodelc`).
- Ejecución con pesos cuantizados (encoder 8 bits, decoder/joint 16 bits) para reducir huella de memoria.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Dictado en aplicaciones de escritorio macOS: SpillQuill, la app para la que se creó esta conversión, usa el modelo para transcribir voz a texto en local sin enviar audio a servidores externos, aprovechando Core ML para integrarse en el runtime de Apple.
- Transcripción de notas de voz en iOS/macOS: fragmentos de 15 o 30 segundos encajan con grabaciones cortas de reuniones o mensajes, y el formato `.mlmodelc` permite distribuirlo dentro de una app sin dependencias de Python.
- Subtitulado offline de vídeos cortos: el pipeline preprocesador + encoder + decoder/joint puede encadenarse sobre segmentos de audio extraídos de vídeo para generar transcripciones sin conexión.
- Accesibilidad: aplicaciones de apoyo a personas con dificultades motoras que prefieren entrada por voz, con inferencia local que evita latencia de red y problemas de privacidad.
- Procesamiento por lotes en Mac: transcripción de archivos de audio almacenados localmente usando el encoder de 30 segundos para reducir el número de llamadas al modelo.
- Prototipado de ASR en Swift: desarrolladores que quieran evaluar Parakeet TDT dentro de Xcode o en un playground de Core ML pueden usar estos `.mlmodelc` como punto de partida, aunque la disposición de archivos está pensada para el motor de SpillQuill.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,7 GB; con encoder a 8 bits y decoder/joint a 16 bits, la huella en memoria durante la inferencia debería situarse en el entorno de 0,5-1 GB, aunque no se ha publicado una cifra oficial.
- GPU recomendadas: hardware Apple con Neural Engine o GPU integrada (series M1, M2, M3, M4); Core ML puede ejecutar en CPU como alternativa.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon y en Macs Intel compatibles con Core ML; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: Core ML (`.mlmodelc`) en macOS/iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `joanfabregat/parakeet-ultra-coreml` | no disponible (~0,6 B por el nombre del base) | fragmentos de 15 o 30 s | CC BY 4.0 | Core ML (`.mlmodelc`) | Hugging Face |
| `moondream/parakeet-ultra` | no disponible | no disponible | CC BY 4.0 | no disponible | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | ~0,6 B | no disponible | CC BY 4.0 | no disponible | Hugging Face |

La comparativa se limita a la cadena de derivación documentada; no se dispone de datos de rendimiento ni de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo entrenado: cualquier sesgo o limitación de Parakeet Ultra y de `nvidia/parakeet-tdt-0.6b-v3` se hereda íntegramente.
- La disposición de archivos está pensada para el motor de SpillQuill; otras aplicaciones que ejecuten Parakeet en Core ML pueden no aceptar estos `.mlmodelc` sin adaptaciones.
- La cuantización del encoder a 8 bits puede introducir una degradación de precisión frente al modelo original en 16 bits; no se han publicado métricas comparativas.
- No se documentan idiomas soportados, por lo que no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en ASR: como todo modelo transducer, puede generar texto plausible en segmentos con ruido, silencio o audio fuera de dominio.
- Restricciones de licencia: CC BY 4.0 exige atribución a Moondream y NVIDIA; NVIDIA y Moondream no han avalado esta versión concreta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (23 de diciembre de 2026): no hay evidencia de uso en producción ni de mantenimiento continuado.
- No apto para tareas fuera de ASR (no es un LLM, no soporta generación de texto libre ni tool calling).

## Enlaces

- Hugging Face: https://huggingface.co/joanfabregat/parakeet-ultra-coreml
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Aplicación SpillQuill: https://github.com/joanfabregat/spillquill
- Herramienta de conversión möbius: https://github.com/FluidInference/mobius
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
